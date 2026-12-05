"""ENCODE REST API catalog builder and remote GRCh38 signal extractor (via pybbi)."""

from __future__ import annotations

import io
import math
from typing import Any, Dict, List, Optional, Tuple

import bbi
import numpy as np
import pandas as pd
import requests

ENCODE_BASE = "https://www.encodeproject.org"
HEADERS = {"Accept": "application/json"}

CELL_LINES = ["K562", "HepG2", "GM12878", "IMR-90", "HeLa-S3"]

# Verified whole-cell, untreated, released GRCh38 ENCODE experiment accessions.
# Using pinned accessions guarantees 100% reproducible provenance across runs.
PINNED_EXPERIMENTS: Dict[str, Dict[str, str]] = {
    "K562": {
        "H3K4me3": "ENCSR668LDD",
        "H3K27ac": "ENCSR000AKP",
        "H3K27me3": "ENCSR000EWB",
        "H3K4me1": "ENCSR000EWC",
        "H3K36me3": "ENCSR000DWB",
        "DNase": "ENCSR227NUB",
        "RNA": "ENCSR545DKY",
        "WGBS": "ENCSR765JPC",
        "POLR2A": "ENCSR031TFS",
        "CTCF": "ENCSR000DWE",
    },
    "HepG2": {
        "H3K4me3": "ENCSR575RRX",
        "H3K27ac": "ENCSR000AMO",
        "H3K27me3": "ENCSR000DUE",
        "H3K4me1": "ENCSR000APV",
        "H3K36me3": "ENCSR000DUD",
        "DNase": "ENCSR094FWH",
        "RNA": "ENCSR561FEE",
        "WGBS": "ENCSR786DCL",
        "POLR2A": "ENCSR000EEM",
        "CTCF": "ENCSR000DUG",
    },
    "GM12878": {
        "H3K4me3": "ENCSR057BWO",
        "H3K27ac": "ENCSR000AKC",
        "H3K27me3": "ENCSR000DRX",
        "H3K4me1": "ENCSR000AKF",
        "H3K36me3": "ENCSR000DRW",
        "DNase": "ENCSR581CCT",
        "RNA": "ENCSR843RJV",
        "WGBS": "ENCSR890UQO",
        "POLR2A": "ENCSR000EAD",
        "CTCF": "ENCSR000DZN",
    },
    "IMR-90": {
        "H3K4me3": "ENCSR087PFU",
        "H3K27ac": "ENCSR002YRE",
        "H3K27me3": "ENCSR431UUY",
        "H3K4me1": "ENCSR831JSP",
        "H3K36me3": "ENCSR437ORF",
        "DNase": "ENCSR477RTP",
        "RNA": "ENCSR000CTQ",
        "WGBS": "ENCSR467QPI",
        "POLR2A": "ENCSR000EFK",
        "CTCF": "ENCSR000EFI",
    },
    "HeLa-S3": {
        "H3K4me3": "ENCSR340WQU",
        "H3K27ac": "ENCSR000AOC",
        "H3K27me3": "ENCSR000APB",
        "H3K4me1": "ENCSR000APW",
        "H3K36me3": "ENCSR000AOD",
        "DNase": "ENCSR959ZXU",
        "RNA": "ENCSR552EGO",
        "WGBS": "ENCSR550RTN",
        "POLR2A": "ENCSR000EZL",
        "CTCF": "ENCSR000DLO",
    },
}


def resolve_s3_url(encode_href: str) -> str:
    """Resolve ENCODE @@download redirect to a clean public S3 URL for pybbi streaming."""
    url = ENCODE_BASE + encode_href if encode_href.startswith("/") else encode_href
    r = requests.get(url, allow_redirects=False, timeout=30)
    if r.status_code in (301, 302, 303, 307, 308) and "Location" in r.headers:
        return r.headers["Location"].split("?")[0]
    r.raise_for_status()
    return r.url.split("?")[0]


def select_experiment_file(exp_acc: str, assay: str) -> Dict[str, Any]:
    """Select the primary released GRCh38 file for an ENCODE experiment."""
    r = requests.get(f"{ENCODE_BASE}/experiments/{exp_acc}/?format=json", headers=HEADERS, timeout=30)
    r.raise_for_status()
    exp = r.json()
    files = [
        f for f in exp.get("files", [])
        if f.get("assembly") == "GRCh38" and f.get("status") == "released"
    ]

    if assay == "RNA":
        candidates = [
            f for f in files
            if f.get("file_format") == "tsv" and f.get("output_type") == "gene quantifications"
        ]
        # Prefer RSEM files with biological replicate 1 (and also collect rep 2 if available)
        candidates.sort(key=lambda f: (len(f.get("biological_replicates") or []), f.get("accession", "")))
        if not candidates:
            raise RuntimeError(f"No GRCh38 gene quantifications TSV for {exp_acc}")
        selected = candidates[:2]
        return {
            "experiment": exp_acc,
            "files": [
                {
                    "accession": f["accession"],
                    "href": f["href"],
                    "output_type": f.get("output_type"),
                    "replicates": f.get("biological_replicates"),
                }
                for f in selected
            ],
        }

    if assay == "WGBS":
        # Prefer plus strand methylation state at CpG (symmetric CpG methylation %)
        candidates = [
            f for f in files
            if f.get("file_format") == "bigWig"
            and f.get("output_type") in ("plus strand methylation state at CpG", "methylation state at CpG", "signal")
        ]
        priority = {"plus strand methylation state at CpG": 0, "methylation state at CpG": 1, "signal": 2}
        candidates.sort(key=lambda f: (priority.get(f.get("output_type"), 9), f.get("accession", "")))
        if not candidates:
            raise RuntimeError(f"No GRCh38 WGBS bigWig for {exp_acc}")
        f = candidates[0]
        return {
            "experiment": exp_acc,
            "accession": f["accession"],
            "href": f["href"],
            "s3_url": resolve_s3_url(f["href"]),
            "output_type": f.get("output_type"),
        }

    if assay == "DNase":
        candidates = [
            f for f in files
            if f.get("file_format") == "bigWig"
            and f.get("output_type") in ("read-depth normalized signal", "signal")
        ]
        candidates.sort(key=lambda f: (0 if f.get("output_type") == "read-depth normalized signal" else 1, -len(f.get("biological_replicates") or [])))
        if not candidates:
            raise RuntimeError(f"No GRCh38 DNase bigWig for {exp_acc}")
        f = candidates[0]
        return {
            "experiment": exp_acc,
            "accession": f["accession"],
            "href": f["href"],
            "s3_url": resolve_s3_url(f["href"]),
            "output_type": f.get("output_type"),
        }

    # Histone ChIP-seq & TF ChIP-seq: prefer merged replicates fold change over control
    candidates = [
        f for f in files
        if f.get("file_format") == "bigWig" and f.get("output_type") == "fold change over control"
    ]
    candidates.sort(key=lambda f: (-len(f.get("biological_replicates") or []), f.get("accession", "")))
    if not candidates:
        raise RuntimeError(f"No GRCh38 fold-change bigWig for {exp_acc} ({assay})")
    f = candidates[0]
    return {
        "experiment": exp_acc,
        "accession": f["accession"],
        "href": f["href"],
        "s3_url": resolve_s3_url(f["href"]),
        "output_type": f.get("output_type"),
        "replicates": f.get("biological_replicates"),
    }


def build_catalog() -> Dict[str, Dict[str, Any]]:
    catalog: Dict[str, Dict[str, Any]] = {}
    for cell, assays in PINNED_EXPERIMENTS.items():
        catalog[cell] = {}
        for assay, exp_acc in assays.items():
            catalog[cell][assay] = select_experiment_file(exp_acc, assay)
    return catalog


def fetch_rna_tpm(rna_entry: Dict[str, Any], ensembl_ids: List[str]) -> Dict[str, float]:
    """Download ENCODE gene quantification TSV(s) and return mean TPM per Ensembl gene ID."""
    target_set = set(ensembl_ids)
    accum: Dict[str, List[float]] = {eid: [] for eid in ensembl_ids}
    for f in rna_entry["files"]:
        url = ENCODE_BASE + f["href"]
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        df = pd.read_csv(io.StringIO(r.text), sep="\t", usecols=["gene_id", "TPM"])
        df["base_id"] = df["gene_id"].astype(str).str.split(".").str[0]
        sub = df[df["base_id"].isin(target_set)]
        for eid, tpm in zip(sub["base_id"], sub["TPM"]):
            accum[eid].append(float(tpm))
    return {
        eid: round(float(np.mean(vals)), 3) if vals else 0.0
        for eid, vals in accum.items()
    }


def query_bigwig_windows(
    s3_url: str,
    windows: List[Tuple[str, int, int]],
    summary: str = "mean",
) -> List[Optional[float]]:
    """Stream mean signal over genomic windows from a remote ENCODE GRCh38 bigWig."""
    import signal
    signal.signal(signal.SIGPIPE, signal.SIG_IGN)
    # Plain HTTP avoids UCSC libcurl/OpenSSL SIGPIPE on long-lived S3 range requests
    url = s3_url.replace("https://encode-public.s3.amazonaws.com/", "http://encode-public.s3.amazonaws.com/")
    out: List[Optional[float]] = []
    with bbi.open(url) as bw:
        chromsizes = bw.chromsizes
        for chrom, start, end in windows:
            if chrom not in chromsizes:
                out.append(None)
                continue
            cstart = max(0, int(start))
            cend = min(int(chromsizes[chrom]), int(end))
            if cend <= cstart:
                out.append(None)
                continue
            val = bw.fetch(chrom, cstart, cend, bins=1, summary=summary)[0]
            if val is None or (isinstance(val, float) and math.isnan(val)):
                out.append(None)
            else:
                out.append(round(float(val), 3))
    return out
