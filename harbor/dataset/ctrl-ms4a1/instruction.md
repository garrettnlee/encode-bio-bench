# Epigenomic Expression Inference: MS4A1

You are given chromatin profiling measurements at the **MS4A1** locus (chr11:60,455,752, GRCh38) across five human cell lines from ENCODE.
Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses (e.g., `p95` = 95th percentile across reference genes).

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.61 (p29) | 0.48 (p18) | 1.01 (p65) | 0.28 (p7) | 0.57 (p35) | 0.15 (p28) |
| HepG2 | 0.41 (p9) | 0.39 (p17) | 1.07 (p65) | 0.14 (p2) | 0.38 (p22) | 0.12 (p16) |
| GM12878 | 4.59 (p79) | 20.21 (p90) | 0.11 (p2) | 2.04 (p80) | 2.87 (p87) | 0.47 (p88) |
| IMR-90 | 0.11 (p13) | 0.00 (p4) | 0.15 (p34) | 0.04 (p1) | 0.11 (p3) | 0.03 (p12) |
| HeLa-S3 | 0.75 (p38) | 0.43 (p28) | 1.59 (p90) | 0.26 (p3) | 0.56 (p39) | 0.03 (p26) |

Based on the chromatin profile in the table above, which cell line has the **highest MS4A1 mRNA expression**?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
