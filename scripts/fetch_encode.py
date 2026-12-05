#!/usr/bin/env python3
"""Fetch real ENCODE GRCh38 multi-assay signals across 5 Tier-1 human cell lines.

Outputs:
- data/encode_catalog.json : Exact ENCODE experiment & file accessions (provenance)
- data/gene_matrix.json    : Per-gene, per-cell-line chromatin + held-out assay values
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from encode_bench.encode_api import (
    CELL_LINES,
    build_catalog,
    fetch_rna_tpm,
    query_bigwig_windows,
)
from encode_bench.genes import all_gene_symbols, fetch_grch38_coordinates, marker_cell_map


def main() -> None:
    data_dir = ROOT / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    print("1/4 Resolving GRCh38 gene coordinates via Ensembl REST API...")
    symbols = all_gene_symbols()
    coords = fetch_grch38_coordinates(symbols)
    print(f"    Resolved {len(coords)}/{len(symbols)} GRCh38 genes.")

    print("2/4 Resolving ENCODE GRCh38 experiment & file accessions...")
    cat_path = data_dir / "encode_catalog.json"
    if cat_path.exists():
        catalog = json.loads(cat_path.read_text())
        print(f"    Loaded cached data/encode_catalog.json ({len(catalog)} cell lines x 10 assays).")
    else:
        catalog = build_catalog()
        cat_path.write_text(json.dumps(catalog, indent=2))
        print(f"    Saved data/encode_catalog.json ({len(catalog)} cell lines x 10 assays).")

    ordered_genes = [coords[s] for s in symbols if s in coords]
    ensembl_ids = [g["ensembl_id"] for g in ordered_genes]

    # Genomic windows:
    # - Promoter window: TSS +/- 1500 bp (H3K4me3, H3K27ac, H3K27me3, DNase, WGBS, POLR2A, CTCF)
    # - Promoter-flank / proximal enhancer window: TSS +/- 5000 bp (H3K4me1)
    # - Gene-body window: TSS+1000 to gene end (H3K36me3)
    promoter_windows = [(g["chrom"], max(0, g["tss"] - 1500), g["tss"] + 1500) for g in ordered_genes]
    flank_windows = [(g["chrom"], max(0, g["tss"] - 5000), g["tss"] + 5000) for g in ordered_genes]
    body_windows = []
    for g in ordered_genes:
        if g["end"] - g["start"] > 2000:
            if g["strand"] == 1:
                body_windows.append((g["chrom"], g["start"] + 1000, g["end"]))
            else:
                body_windows.append((g["chrom"], g["start"], g["end"] - 1000))
        else:
            body_windows.append((g["chrom"], g["start"], g["end"]))

    m_map = marker_cell_map()
    matrix = {
        "assembly": "GRCh38",
        "cell_lines": CELL_LINES,
        "windows": {
            "promoter": "TSS +/- 1.5 kb (H3K4me3, H3K27ac, H3K27me3, DNase, WGBS, POLR2A, CTCF)",
            "flank": "TSS +/- 5.0 kb (H3K4me1)",
            "gene_body": "TSS+1kb to TES (H3K36me3)",
        },
        "genes": {
            g["symbol"]: {
                **g,
                "expected_marker_cell": m_map.get(g["symbol"]),
                "signals": {cell: {} for cell in CELL_LINES},
            }
            for g in ordered_genes
        },
    }

    print("3/4 Extracting real ENCODE signals via pybbi streaming + RNA-seq TSVs...")
    for cell in CELL_LINES:
        print(f"    [{cell}] RNA-seq TPM...")
        tpms = fetch_rna_tpm(catalog[cell]["RNA"], ensembl_ids)
        for g in ordered_genes:
            matrix["genes"][g["symbol"]]["signals"][cell]["RNA_TPM"] = tpms.get(g["ensembl_id"], 0.0)

        bw_specs = [
            ("H3K4me3", promoter_windows, "mean"),
            ("H3K27ac", promoter_windows, "mean"),
            ("H3K27me3", promoter_windows, "mean"),
            ("H3K4me1", flank_windows, "mean"),
            ("H3K36me3", body_windows, "mean"),
            ("DNase", promoter_windows, "mean"),
            ("WGBS_pct", promoter_windows, "mean"),
            ("POLR2A", promoter_windows, "mean"),
            ("CTCF", promoter_windows, "mean"),
        ]
        for assay_key, wins, summ in bw_specs:
            cat_key = "WGBS" if assay_key == "WGBS_pct" else assay_key
            s3_url = catalog[cell][cat_key]["s3_url"]
            vals = query_bigwig_windows(s3_url, wins, summary=summ)
            for g, v in zip(ordered_genes, vals):
                matrix["genes"][g["symbol"]]["signals"][cell][assay_key] = v
            non_null = sum(1 for v in vals if v is not None)
            print(f"    [{cell}] {assay_key:10s}: {non_null}/{len(vals)} loci")

    print("4/4 Writing data/gene_matrix.json...")
    (data_dir / "gene_matrix.json").write_text(json.dumps(matrix, indent=2))
    print("Done! Saved real ENCODE multi-assay matrix.")


if __name__ == "__main__":
    main()
