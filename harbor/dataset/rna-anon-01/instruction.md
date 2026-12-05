# Anonymized Multi-Mark Expression Inference: Locus_R01

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human protein-coding gene (**Locus_R01**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 9.07 (p66) | 2.28 (p55) | 3.71 (p90) | 11.71 (p98) | 1.67 (p74) | 0.19 (p40) |
| HepG2 | 13.37 (p100) | 11.34 (p84) | 0.48 (p41) | 1.77 (p46) | 3.09 (p93) | 0.64 (p71) |
| GM12878 | 2.70 (p59) | 0.40 (p47) | 3.32 (p88) | 2.43 (p88) | 1.13 (p62) | 0.17 (p47) |
| IMR-90 | 19.06 (p98) | 9.35 (p99) | 0.07 (p6) | 1.36 (p92) | 4.03 (p91) | 0.43 (p72) |
| HeLa-S3 | 14.34 (p84) | 5.20 (p58) | 2.65 (p98) | 3.29 (p88) | 1.74 (p72) | 0.53 (p72) |

Note that individual chromatin marks can reflect poised/bivalent promoters, stalled transcription, or assay scaling differences; integrate promoter (H3K4me3, H3K27ac, H3K27me3, DNase), flanking (H3K4me1), and gene-body elongation (H3K36me3) signals.

Which cell line has the **highest mRNA expression** of Locus_R01 in held-out ENCODE RNA-seq?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
