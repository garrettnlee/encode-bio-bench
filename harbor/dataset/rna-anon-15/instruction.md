# Anonymized Multi-Mark Expression Inference: Locus_R15

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human protein-coding gene (**Locus_R15**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.86 (p43) | 0.41 (p12) | 4.33 (p92) | 1.98 (p50) | 0.36 (p10) | 0.19 (p40) |
| HepG2 | 1.88 (p45) | 1.01 (p50) | 1.84 (p80) | 1.60 (p43) | 0.38 (p24) | 0.19 (p34) |
| GM12878 | 1.46 (p48) | 0.15 (p22) | 3.47 (p90) | 0.58 (p24) | 0.46 (p23) | 0.17 (p49) |
| IMR-90 | 13.87 (p87) | 6.41 (p91) | 0.10 (p24) | 0.64 (p39) | 3.94 (p90) | 0.53 (p78) |
| HeLa-S3 | 8.96 (p64) | 7.25 (p62) | 0.43 (p24) | 4.44 (p95) | 1.58 (p69) | 0.74 (p81) |

Note that individual chromatin marks can reflect poised/bivalent promoters, stalled transcription, or assay scaling differences; integrate promoter (H3K4me3, H3K27ac, H3K27me3, DNase), flanking (H3K4me1), and gene-body elongation (H3K36me3) signals.

Which cell line has the **highest mRNA expression** of Locus_R15 in held-out ENCODE RNA-seq?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
