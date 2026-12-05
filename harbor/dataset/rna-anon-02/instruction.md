# Anonymized Multi-Mark Expression Inference: Locus_R02

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human protein-coding gene (**Locus_R02**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.58 (p26) | 0.58 (p28) | 1.86 (p78) | 0.20 (p3) | 0.51 (p27) | 0.14 (p20) |
| HepG2 | 0.75 (p25) | 0.43 (p27) | 1.24 (p70) | 0.30 (p9) | 0.46 (p35) | 0.14 (p22) |
| GM12878 | 0.59 (p14) | 0.00 (p3) | 1.14 (p63) | 0.36 (p11) | 0.44 (p20) | 0.10 (p16) |
| IMR-90 | 0.03 (p3) | 0.02 (p7) | 1.29 (p68) | 0.08 (p2) | 1.18 (p57) | 0.03 (p20) |
| HeLa-S3 | 0.61 (p29) | 0.41 (p24) | 1.79 (p92) | 0.46 (p14) | 0.51 (p34) | 0.02 (p20) |

Note that individual chromatin marks can reflect poised/bivalent promoters, stalled transcription, or assay scaling differences; integrate promoter (H3K4me3, H3K27ac, H3K27me3, DNase), flanking (H3K4me1), and gene-body elongation (H3K36me3) signals.

Which cell line has the **highest mRNA expression** of Locus_R02 in held-out ENCODE RNA-seq?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
