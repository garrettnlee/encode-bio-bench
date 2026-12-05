# Epigenomic Expression Inference: THY1

You are given chromatin profiling measurements at the **THY1** locus (chr11:119,424,985, GRCh38) across five human cell lines from ENCODE.
Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses (e.g., `p95` = 95th percentile across reference genes).

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.52 (p19) | 0.71 (p39) | 1.09 (p66) | 2.28 (p57) | 0.98 (p60) | 0.13 (p17) |
| HepG2 | 0.43 (p10) | 0.52 (p36) | 0.31 (p11) | 0.53 (p15) | 0.84 (p52) | 0.14 (p23) |
| GM12878 | 0.59 (p14) | 0.24 (p31) | 1.95 (p73) | 1.48 (p61) | 0.68 (p43) | 0.12 (p29) |
| IMR-90 | 0.69 (p38) | 0.50 (p42) | 0.40 (p47) | 0.90 (p66) | 1.86 (p69) | 0.07 (p42) |
| HeLa-S3 | 0.43 (p10) | 0.34 (p17) | 0.45 (p29) | 0.42 (p11) | 0.47 (p26) | 0.02 (p13) |

Based on the chromatin profile in the table above, which cell line has the **highest THY1 mRNA expression**?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
