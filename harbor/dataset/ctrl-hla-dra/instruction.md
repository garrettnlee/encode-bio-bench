# Epigenomic Expression Inference: HLA-DRA

You are given chromatin profiling measurements at the **HLA-DRA** locus (chr6:32,439,870, GRCh38) across five human cell lines from ENCODE.
Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses (e.g., `p95` = 95th percentile across reference genes).

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.71 (p38) | 0.52 (p23) | 1.40 (p71) | 0.25 (p5) | 0.44 (p16) | 0.18 (p37) |
| HepG2 | 0.59 (p15) | 0.52 (p36) | 1.31 (p72) | 0.17 (p3) | 0.36 (p20) | 0.10 (p10) |
| GM12878 | 4.15 (p72) | 25.72 (p96) | 0.23 (p11) | 2.70 (p92) | 4.38 (p97) | 0.56 (p93) |
| IMR-90 | 0.09 (p11) | 0.00 (p4) | 0.98 (p62) | 0.12 (p6) | 0.20 (p12) | 0.04 (p34) |
| HeLa-S3 | 0.61 (p29) | 0.28 (p13) | 2.01 (p95) | 0.49 (p16) | 0.47 (p26) | 0.06 (p42) |

Based on the chromatin profile in the table above, which cell line has the **highest HLA-DRA mRNA expression**?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
