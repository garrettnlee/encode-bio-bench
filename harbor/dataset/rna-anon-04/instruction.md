# Anonymized Multi-Mark Expression Inference: Locus_R04

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human protein-coding gene (**Locus_R04**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 7.75 (p63) | 3.72 (p65) | 0.16 (p7) | 3.10 (p65) | 0.32 (p4) | 0.29 (p59) |
| HepG2 | 9.18 (p87) | 14.13 (p91) | 0.70 (p54) | 1.92 (p52) | 0.66 (p48) | 3.04 (p100) |
| GM12878 | 0.61 (p16) | 0.07 (p11) | 1.48 (p68) | 0.39 (p13) | 0.27 (p6) | 0.09 (p10) |
| IMR-90 | 6.19 (p59) | 0.26 (p36) | 5.65 (p88) | 1.04 (p80) | 0.31 (p24) | 0.11 (p48) |
| HeLa-S3 | 11.97 (p78) | 12.44 (p70) | 0.74 (p63) | 1.49 (p52) | 0.71 (p48) | 0.49 (p70) |

Note that individual chromatin marks can reflect poised/bivalent promoters, stalled transcription, or assay scaling differences; integrate promoter (H3K4me3, H3K27ac, H3K27me3, DNase), flanking (H3K4me1), and gene-body elongation (H3K36me3) signals.

Which cell line has the **highest mRNA expression** of Locus_R04 in held-out ENCODE RNA-seq?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
