# Epigenomic Expression Inference: ALB

You are given chromatin profiling measurements at the **ALB** locus (chr4:73,397,114, GRCh38) across five human cell lines from ENCODE.
Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses (e.g., `p95` = 95th percentile across reference genes).

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.43 (p11) | 0.66 (p35) | 0.48 (p52) | 0.67 (p15) | 0.34 (p7) | 0.20 (p42) |
| HepG2 | 1.21 (p38) | 6.82 (p72) | 0.40 (p26) | 7.18 (p100) | 1.26 (p61) | 0.12 (p16) |
| GM12878 | 0.82 (p35) | 0.25 (p32) | 0.98 (p57) | 0.42 (p17) | 0.27 (p7) | 0.07 (p3) |
| IMR-90 | 0.08 (p10) | 0.06 (p17) | 1.25 (p67) | 0.11 (p4) | 0.09 (p2) | 0.02 (p8) |
| HeLa-S3 | 0.48 (p13) | 0.18 (p4) | 1.85 (p93) | 0.30 (p4) | 0.42 (p16) | 0.01 (p5) |

Based on the chromatin profile in the table above, which cell line has the **highest ALB mRNA expression**?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
