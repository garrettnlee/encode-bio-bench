"""Curated GRCh38 gene panels resolved via Ensembl REST API.

Two groups:
1. MARKER_GENES: Well-known tissue/lineage marker genes for K562, HepG2, GM12878,
   IMR-90, and HeLa-S3 used to build Control vs. Conflict (data-vs-memory) pairs.
2. GENERAL_GENES: Broad set of developmental, Polycomb/bivalent, signaling,
   metabolic, immune, and housekeeping genes used (anonymized) for hard multi-assay
   epigenomic inference (RNA-seq, WGBS DNA methylation, POLR2A/CTCF binding).
"""

from __future__ import annotations

from typing import Dict, List, Any
import requests

ENSEMBL_LOOKUP_POST = "https://rest.ensembl.org/lookup/symbol/homo_sapiens"

MARKER_GENES: Dict[str, List[str]] = {
    "HepG2": [
        "ALB", "APOA1", "APOB", "FGA", "FGB", "FGG",
        "SERPINA1", "TTR", "HNF4A", "AFP", "HP", "F2",
    ],
    "K562": [
        "HBG1", "HBG2", "HBA1", "HBA2", "GATA1", "KLF1",
        "GYPA", "ALAS2", "TAL1", "EPOR", "HBZ", "FECH",
    ],
    "GM12878": [
        "CD19", "MS4A1", "CD79A", "CD79B", "PAX5", "HLA-DRA",
        "SPI1", "BCL6", "BANK1", "CD74", "BLK", "EBF1",
    ],
    "IMR-90": [
        "COL1A1", "COL1A2", "COL3A1", "FN1", "VIM", "FAP",
        "POSTN", "PDGFRA", "THY1", "DCN", "ACTA2", "LOX",
    ],
    "HeLa-S3": [
        "KRT8", "KRT18", "KRT19", "EPCAM", "CDH1", "MUC1",
        "CLDN4", "S100A2", "KRT7", "TACSTD2", "ERBB2", "SFN",
    ],
}

GENERAL_GENES: List[str] = [
    # Developmental / Polycomb / bivalent candidates
    "HOXA9", "HOXA10", "HOXB7", "HOXC6", "HOXD10", "PAX6", "SOX2", "SOX9",
    "GATA2", "GATA3", "GATA4", "GATA6", "TBX5", "NKX2-5", "MYOD1", "NEUROD1",
    "OLIG2", "FOXA1", "FOXA2", "FOXP3", "EOMES", "NANOG", "POU5F1", "OTX2",
    "LHX2", "DLX1", "EN1", "PAX2", "WT1", "HAND2", "ISL1", "RUNX1",
    "RUNX2", "TWIST1", "SNAI1", "SNAI2", "ZEB1", "ZEB2", "SALL4", "PROX1",
    # Tumor suppressors, oncogenes, epigenetically regulated loci
    "CDKN2A", "CDKN1A", "MLH1", "MGMT", "BRCA1", "TP53", "MYC", "EGFR",
    "MET", "VEGFA", "RB1", "PTEN", "APC", "VHL", "RASSF1", "GSTP1",
    "DAPK1", "TIMP3", "ESR1", "AR", "CCND1", "BCL2", "MDM2", "KRAS",
    # Chromatin / epigenetic regulators & TFs
    "CTCF", "EZH2", "SUZ12", "EED", "DNMT1", "DNMT3A", "DNMT3B", "TET1",
    "TET2", "KMT2A", "KDM6A", "EP300", "CREBBP", "HDAC1", "SMARCA4", "BRD4",
    "YY1", "REST", "STAT1", "STAT3", "NFKB1", "RELA", "JUN", "FOS",
    # Signaling, metabolic, immune, structural
    "IGF2", "H19", "LDLR", "PCSK9", "PPARG", "PPARA", "SREBF1", "GCK",
    "SLC2A1", "SLC2A4", "HK2", "PKM", "LDHA", "IDH1", "ACLY", "FASN",
    "IL6", "TNF", "IFNG", "CXCL8", "CCL2", "TGFB1", "BMP4", "WNT3A",
    "NOTCH1", "DLL1", "SHH", "GLI1", "FZD1", "CTNNB1", "AXIN2", "SMAD3",
    "MMP2", "MMP9", "ICAM1", "VCAM1", "SELE", "PECAM1", "CD44", "ITGB1",
    "ACTB", "GAPDH", "TUBA1B", "RPL13A", "B2M", "HPRT1", "TBP", "UBC",
]


def all_gene_symbols() -> List[str]:
    seen = set()
    out = []
    for syms in MARKER_GENES.values():
        for s in syms:
            if s not in seen:
                seen.add(s)
                out.append(s)
    for s in GENERAL_GENES:
        if s not in seen:
            seen.add(s)
            out.append(s)
    return out


def marker_cell_map() -> Dict[str, str]:
    out = {}
    for cell, syms in MARKER_GENES.items():
        for s in syms:
            out[s] = cell
    return out


def fetch_grch38_coordinates(symbols: List[str]) -> Dict[str, Dict[str, Any]]:
    """Resolve GRCh38 gene coordinates and Ensembl IDs in batches via Ensembl REST API."""
    results: Dict[str, Dict[str, Any]] = {}
    batch_size = 80
    valid_chroms = {f"chr{i}" for i in range(1, 23)} | {"chrX"}
    for i in range(0, len(symbols), batch_size):
        batch = symbols[i : i + batch_size]
        r = requests.post(
            ENSEMBL_LOOKUP_POST,
            headers={"Content-Type": "application/json", "Accept": "application/json"},
            json={"symbols": batch},
            timeout=30,
        )
        r.raise_for_status()
        data = r.json()
        for sym, info in data.items():
            if not info or info.get("assembly_name") != "GRCh38":
                continue
            chrom = "chr" + str(info["seq_region_name"])
            if chrom not in valid_chroms:
                continue
            strand = int(info["strand"])
            start = int(info["start"])
            end = int(info["end"])
            tss = start if strand == 1 else end
            results[sym] = {
                "symbol": sym,
                "ensembl_id": info["id"],
                "chrom": chrom,
                "start": start,
                "end": end,
                "strand": strand,
                "tss": tss,
                "biotype": info.get("biotype", ""),
                "description": (info.get("description") or "").split(" [Source:")[0],
            }
    return results
