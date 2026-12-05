# Epigenomic Expression Inference: AFP

You are given chromatin profiling measurements at the **AFP** locus (chr4:73,431,138, GRCh38) across five human cell lines from ENCODE.
Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses (e.g., `p95` = 95th percentile across reference genes).

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.59 (p27) | 1.34 (p50) | 0.17 (p9) | 0.66 (p14) | 0.35 (p8) | 0.21 (p45) |
| HepG2 | 1.85 (p44) | 20.58 (p99) | 0.09 (p2) | 6.79 (p99) | 1.49 (p63) | 0.15 (p26) |
| GM12878 | 0.81 (p35) | 0.12 (p16) | 1.49 (p69) | 0.34 (p8) | 0.31 (p9) | 0.09 (p9) |
| IMR-90 | 0.07 (p9) | 0.04 (p11) | 2.68 (p79) | 0.17 (p10) | 0.14 (p7) | 0.03 (p17) |
| HeLa-S3 | 0.55 (p20) | 0.33 (p17) | 1.67 (p91) | 0.36 (p6) | 0.47 (p25) | 0.01 (p2) |

Based on the chromatin profile in the table above, which cell line has the **highest AFP mRNA expression**?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
