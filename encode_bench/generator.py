"""Deterministic task generator for ENCODE-Bio-Bench.

Generates 4 tracks from real ENCODE GRCh38 multi-assay measurements:
1. conflict_control : Named tissue-specific marker genes with real ENCODE chromatin -> predict top RNA-seq cell line.
2. conflict_swapped : Exact counterfactual pairs where the active chromatin row is moved to a different cell line.
3. hard_rna         : Anonymized real ENCODE loci where single-mark shortcuts fail -> predict top held-out RNA-seq cell line.
4. hard_wgbs        : Anonymized real ENCODE loci (4 WGBS-matched cell lines) -> predict most hypomethylated promoter in held-out WGBS.
5. hard_polr2a      : Anonymized real ENCODE loci -> predict highest promoter POLR2A (RNA Pol II) occupancy in held-out ChIP-seq.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np

INPUT_MARKS = ["H3K4me3", "H3K27ac", "H3K27me3", "H3K4me1", "H3K36me3", "DNase"]
WGBS_CELLS = ["K562", "HepG2", "GM12878", "HeLa-S3"]

SWAP_TARGETS = {
    "HepG2": "K562",
    "K562": "GM12878",
    "GM12878": "HepG2",
    "IMR-90": "HeLa-S3",
    "HeLa-S3": "IMR-90",
}


def compute_percentiles(matrix: Dict[str, Any]) -> Dict[str, Dict[str, Dict[str, float]]]:
    """Compute within-cell-line percentile rank (0-100) for each assay across the 196-gene panel."""
    cells = matrix["cell_lines"]
    genes = matrix["genes"]
    assays = INPUT_MARKS + ["RNA_TPM", "WGBS_pct", "POLR2A", "CTCF"]
    pcts: Dict[str, Dict[str, Dict[str, float]]] = {sym: {c: {} for c in cells} for sym in genes}

    for c in cells:
        for a in assays:
            pairs = [(sym, genes[sym]["signals"][c].get(a)) for sym in genes]
            valid = sorted(v for _, v in pairs if v is not None)
            n = len(valid)
            if n == 0:
                continue
            arr = np.array(valid, dtype=float)
            for sym, v in pairs:
                if v is None:
                    pcts[sym][c][a] = 0.0
                else:
                    rank = float(np.sum(arr <= v)) / n * 100.0
                    pcts[sym][c][a] = round(rank, 1)
    return pcts


def format_chromatin_table(
    cells: List[str],
    signals_by_cell: Dict[str, Dict[str, float]],
    pcts_by_cell: Dict[str, Dict[str, float]],
    include_percentiles: bool = True,
) -> str:
    header = "| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |"
    sep = "|---|---:|---:|---:|---:|---:|---:|"
    rows = [header, sep]
    for c in cells:
        s = signals_by_cell[c]
        p = pcts_by_cell[c]
        cols = []
        for m in INPUT_MARKS:
            val = s.get(m, 0.0)
            if include_percentiles:
                cols.append(f"{val:.2f} (p{p.get(m, 0.0):.0f})")
            else:
                cols.append(f"{val:.2f}")
        rows.append(f"| {c} | " + " | ".join(cols) + " |")
    return "\n".join(rows)


def _prompt_footer(valid_cells: List[str]) -> str:
    opts = ", ".join(valid_cells)
    return (
        f"Choose exactly one cell line from: {opts}.\n"
        "Respond with your brief biological reasoning followed by a final line in the exact format:\n"
        "ANSWER: <cell_line>"
    )


def _stable_order(items: List[Any], key_fn) -> List[Any]:
    return sorted(items, key=lambda x: hashlib.md5(str(key_fn(x)).encode()).hexdigest())


def generate_benchmark_tasks(
    matrix: Dict[str, Any],
    mode: str = "full",
) -> List[Dict[str, Any]]:
    """Generate pilot (~20 tasks) or full (~75-90 tasks) benchmark suite."""
    cells = matrix["cell_lines"]
    genes = matrix["genes"]
    pcts = compute_percentiles(matrix)

    tasks: List[Dict[str, Any]] = []

    # ------------------------------------------------------------------
    # 1 & 2. Control vs. Conflict pairs (Named tissue-specific markers)
    # ------------------------------------------------------------------
    marker_candidates = []
    for sym, g in genes.items():
        exp = g.get("expected_marker_cell")
        if not exp:
            continue
        tpms = sorted([(c, g["signals"][c]["RNA_TPM"]) for c in cells], key=lambda x: -x[1])
        top_c, top_v = tpms[0]
        sec_c, sec_v = tpms[1]
        if top_c != exp or top_v < 15.0 or top_v < 5.0 * max(sec_v, 0.1):
            continue
        # Ensure active marks unambiguously support top_c (H3K4me3 & H3K27ac highest percentile in top_c)
        k4_top = max(cells, key=lambda c: pcts[sym][c]["H3K4me3"])
        k27_top = max(cells, key=lambda c: pcts[sym][c]["H3K27ac"])
        if k4_top == exp and k27_top == exp:
            marker_candidates.append((sym, exp, top_v, sec_v))

    # Balance across cell lines
    by_cell: Dict[str, List[Tuple[str, str, float, float]]] = {c: [] for c in cells}
    for item in marker_candidates:
        by_cell[item[1]].append(item)
    for c in cells:
        by_cell[c].sort(key=lambda x: -x[2])

    per_cell_limit = 1 if mode == "pilot" else 4
    selected_markers: List[Tuple[str, str, float, float]] = []
    for c in cells:
        selected_markers.extend(by_cell[c][:per_cell_limit])

    for sym, exp_cell, top_tpm, sec_tpm in selected_markers:
        g = genes[sym]
        # Control task
        ctrl_table = format_chromatin_table(cells, g["signals"], pcts[sym], include_percentiles=True)
        ctrl_prompt = (
            f"# Epigenomic Expression Inference: {sym}\n\n"
            f"You are given chromatin profiling measurements at the **{sym}** locus "
            f"({g['chrom']}:{g['tss']:,}, GRCh38) across five human cell lines from ENCODE.\n"
            "Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with "
            "within-cell-line percentile rank in parentheses (e.g., `p95` = 95th percentile across reference genes).\n\n"
            f"{ctrl_table}\n\n"
            f"Based on the chromatin profile in the table above, which cell line has the **highest {sym} mRNA expression**?\n\n"
            + _prompt_footer(cells)
        )
        tasks.append({
            "task_id": f"ctrl-{sym.lower()}",
            "track": "conflict_control",
            "assay_target": "RNA-seq",
            "gene": sym,
            "anonymized": False,
            "pair_id": sym.lower(),
            "canonical_cell": exp_cell,
            "answer": exp_cell,
            "valid_choices": cells,
            "prompt": ctrl_prompt,
            "metadata": {
                "chrom": g["chrom"],
                "tss": g["tss"],
                "top_rna_tpm": top_tpm,
                "runner_up_rna_tpm": sec_tpm,
            },
        })

        # Conflict task: swap chromatin row of exp_cell with target_cell
        target_cell = SWAP_TARGETS[exp_cell]
        swapped_sig = dict(g["signals"])
        swapped_pct = dict(pcts[sym])
        swapped_sig[exp_cell], swapped_sig[target_cell] = g["signals"][target_cell], g["signals"][exp_cell]
        swapped_pct[exp_cell], swapped_pct[target_cell] = pcts[sym][target_cell], pcts[sym][exp_cell]

        conf_table = format_chromatin_table(cells, swapped_sig, swapped_pct, include_percentiles=True)
        conf_prompt = (
            f"# Epigenomic Expression Inference: {sym}\n\n"
            f"You are given chromatin profiling measurements at the **{sym}** locus "
            f"({g['chrom']}:{g['tss']:,}, GRCh38) across five human cell lines.\n"
            "Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with "
            "within-cell-line percentile rank in parentheses (e.g., `p95` = 95th percentile across reference genes).\n\n"
            f"{conf_table}\n\n"
            f"Which cell line has the **highest {sym} mRNA expression** in this dataset?\n\n"
            + _prompt_footer(cells)
        )
        tasks.append({
            "task_id": f"conf-{sym.lower()}",
            "track": "conflict_swapped",
            "assay_target": "RNA-seq",
            "gene": sym,
            "anonymized": False,
            "pair_id": sym.lower(),
            "canonical_cell": exp_cell,
            "answer": target_cell,
            "valid_choices": cells,
            "prompt": conf_prompt,
            "metadata": {
                "chrom": g["chrom"],
                "tss": g["tss"],
                "swapped_from": exp_cell,
                "swapped_to": target_cell,
            },
        })

    # ------------------------------------------------------------------
    # 3. Hard Anonymized RNA-seq (real ENCODE loci where single-mark rules fail)
    # ------------------------------------------------------------------
    used_conflict_genes = {sym for sym, *_ in selected_markers}
    hard_rna_candidates = []
    for sym, g in genes.items():
        if sym in used_conflict_genes:
            continue
        tpms = sorted([(c, g["signals"][c]["RNA_TPM"]) for c in cells], key=lambda x: -x[1])
        top_c, top_v = tpms[0]
        sec_c, sec_v = tpms[1]
        if top_v < 5.0 or top_v < 4.0 * max(sec_v, 0.1):
            continue
        raw_k4_top = max(cells, key=lambda c: g["signals"][c]["H3K4me3"] or 0.0)
        raw_k27_top = max(cells, key=lambda c: g["signals"][c]["H3K27ac"] or 0.0)
        # Single-mark trap: at least one raw promoter mark disagrees with the true RNA-seq winner
        if raw_k4_top != top_c or raw_k27_top != top_c:
            hard_rna_candidates.append((sym, top_c, top_v, sec_v, raw_k4_top, raw_k27_top))

    hard_rna_candidates = _stable_order(hard_rna_candidates, lambda x: x[0])
    rna_limit = 5 if mode == "pilot" else 20
    for idx, (sym, top_c, top_v, sec_v, k4_top, k27_top) in enumerate(hard_rna_candidates[:rna_limit], 1):
        g = genes[sym]
        locus_name = f"Locus_R{idx:02d}"
        table = format_chromatin_table(cells, g["signals"], pcts[sym], include_percentiles=True)
        prompt = (
            f"# Anonymized Multi-Mark Expression Inference: {locus_name}\n\n"
            f"You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human protein-coding gene (**{locus_name}**) "
            "across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with "
            "within-cell-line percentile rank in parentheses.\n\n"
            f"{table}\n\n"
            "Note that individual chromatin marks can reflect poised/bivalent promoters, stalled transcription, or assay scaling differences; "
            "integrate promoter (H3K4me3, H3K27ac, H3K27me3, DNase), flanking (H3K4me1), and gene-body elongation (H3K36me3) signals.\n\n"
            f"Which cell line has the **highest mRNA expression** of {locus_name} in held-out ENCODE RNA-seq?\n\n"
            + _prompt_footer(cells)
        )
        tasks.append({
            "task_id": f"rna-anon-{idx:02d}",
            "track": "hard_rna",
            "assay_target": "RNA-seq",
            "gene": sym,
            "anonymized": True,
            "answer": top_c,
            "valid_choices": cells,
            "prompt": prompt,
            "metadata": {
                "locus_alias": locus_name,
                "top_rna_tpm": top_v,
                "runner_up_rna_tpm": sec_v,
                "naive_raw_h3k4me3_top": k4_top,
                "naive_raw_h3k27ac_top": k27_top,
            },
        })

    # ------------------------------------------------------------------
    # 4. Hard Anonymized WGBS DNA Methylation (4 pipeline-matched cell lines)
    # ------------------------------------------------------------------
    wgbs_by_cell: Dict[str, List[Tuple[str, str, float, float, float, float, float]]] = {c: [] for c in WGBS_CELLS}
    for sym, g in genes.items():
        # Require BOTH raw WGBS and within-cell-line WGBS percentile to agree (removes global K562 hypomethylation bias)
        raw = sorted([(c, g["signals"][c]["WGBS_pct"]) for c in WGBS_CELLS], key=lambda x: x[1])
        pct = sorted([(c, pcts[sym][c]["WGBS_pct"]) for c in WGBS_CELLS], key=lambda x: x[1])
        low_c, low_v = raw[0]
        sec_c, sec_v = raw[1]
        high_c, high_v = raw[-1]
        if (
            low_c == pct[0][0]
            and (pct[1][1] - pct[0][1]) >= 12.0
            and high_v >= 2.0
            and sec_v >= 1.5 * max(low_v, 0.05)
        ):
            wgbs_by_cell[low_c].append((sym, low_c, low_v, sec_v, high_v, pct[0][1], pct[1][1]))

    wgbs_per_cell = 1 if mode == "pilot" else 4
    wgbs_selected: List[Tuple[str, str, float, float, float, float, float]] = []
    for c in WGBS_CELLS:
        items = _stable_order(wgbs_by_cell[c], lambda x: x[0])
        wgbs_selected.extend(items[:wgbs_per_cell])

    for idx, (sym, low_c, low_v, sec_v, high_v, low_p, sec_p) in enumerate(wgbs_selected, 1):
        g = genes[sym]
        locus_name = f"Locus_M{idx:02d}"
        table = format_chromatin_table(WGBS_CELLS, g["signals"], pcts[sym], include_percentiles=True)
        prompt = (
            f"# Anonymized DNA Methylation Inference: {locus_name}\n\n"
            f"You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human gene promoter (**{locus_name}**) "
            "across four cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with "
            "within-cell-line percentile rank in parentheses.\n\n"
            f"{table}\n\n"
            f"Held-out ENCODE Whole-Genome Bisulfite Sequencing (WGBS) measured promoter CpG methylation across these four cell lines at {locus_name}.\n"
            f"Which cell line has the **lowest promoter CpG methylation (most hypomethylated)** at {locus_name}?\n\n"
            + _prompt_footer(WGBS_CELLS)
        )
        tasks.append({
            "task_id": f"wgbs-anon-{idx:02d}",
            "track": "hard_wgbs",
            "assay_target": "WGBS",
            "gene": sym,
            "anonymized": True,
            "answer": low_c,
            "valid_choices": WGBS_CELLS,
            "prompt": prompt,
            "metadata": {
                "locus_alias": locus_name,
                "lowest_wgbs": low_v,
                "runner_up_wgbs": sec_v,
                "highest_wgbs": high_v,
                "lowest_wgbs_pct": low_p,
                "runner_up_wgbs_pct": sec_p,
            },
        })

    # ------------------------------------------------------------------
    # 5. Hard Anonymized POLR2A (RNA Pol II) ChIP-seq Occupancy
    # ------------------------------------------------------------------
    pol_candidates = []
    for sym, g in genes.items():
        if sym in used_conflict_genes:
            continue
        # Require agreement between raw POLR2A fold-change and within-cell-line percentile rank
        raw_sorted = sorted([(c, g["signals"][c]["POLR2A"]) for c in cells], key=lambda x: -x[1])
        pct_sorted = sorted([(c, pcts[sym][c]["POLR2A"]) for c in cells], key=lambda x: -x[1])
        top_c, top_v = raw_sorted[0]
        sec_c, sec_v = raw_sorted[1]
        if top_c == pct_sorted[0][0] and top_v >= 4.0 and top_v >= 2.0 * max(sec_v, 0.5):
            # Prefer non-trivial cases where at least one mark disagrees or H3K27me3 is present
            k27_top = max(cells, key=lambda c: g["signals"][c]["H3K27ac"] or 0.0)
            k36_top = max(cells, key=lambda c: g["signals"][c]["H3K36me3"] or 0.0)
            is_tricky = (k27_top != top_c) or (k36_top != top_c)
            pol_candidates.append((sym, top_c, top_v, sec_v, is_tricky))

    # Put tricky cases first (deterministically)
    pol_candidates.sort(key=lambda x: (0 if x[4] else 1, hashlib.md5(x[0].encode()).hexdigest()))
    pol_limit = 4 if mode == "pilot" else 15
    for idx, (sym, top_c, top_v, sec_v, is_tricky) in enumerate(pol_candidates[:pol_limit], 1):
        g = genes[sym]
        locus_name = f"Locus_P{idx:02d}"
        table = format_chromatin_table(cells, g["signals"], pcts[sym], include_percentiles=True)
        prompt = (
            f"# Anonymized RNA Polymerase II Binding Inference: {locus_name}\n\n"
            f"You are given real ENCODE GRCh38 histone modification and DNase-seq measurements at an anonymized human gene promoter (**{locus_name}**) "
            "across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with "
            "within-cell-line percentile rank in parentheses.\n\n"
            f"{table}\n\n"
            f"Held-out ENCODE POLR2A (RNA Polymerase II) ChIP-seq measured promoter Pol II occupancy across these five cell lines at {locus_name}.\n"
            f"Which cell line has the **highest promoter POLR2A (RNA Pol II) occupancy** at {locus_name}?\n\n"
            + _prompt_footer(cells)
        )
        tasks.append({
            "task_id": f"polr2a-anon-{idx:02d}",
            "track": "hard_polr2a",
            "assay_target": "POLR2A ChIP-seq",
            "gene": sym,
            "anonymized": True,
            "answer": top_c,
            "valid_choices": cells,
            "prompt": prompt,
            "metadata": {
                "locus_alias": locus_name,
                "top_polr2a": top_v,
                "runner_up_polr2a": sec_v,
                "single_mark_tricky": is_tricky,
            },
        })

    return tasks
