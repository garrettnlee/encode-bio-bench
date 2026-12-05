# Epigenomic Expression Inference: KRT7

You are given chromatin profiling measurements at the **KRT7** locus (chr12:52,232,520, GRCh38) across five human cell lines from ENCODE.
Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses (e.g., `p95` = 95th percentile across reference genes).

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.33 (p5) | 0.38 (p11) | 4.59 (p94) | 0.72 (p18) | 0.51 (p28) | 0.13 (p14) |
| HepG2 | 0.26 (p3) | 0.17 (p1) | 2.60 (p87) | 0.41 (p12) | 0.42 (p26) | 0.16 (p30) |
| GM12878 | 0.57 (p12) | 0.20 (p27) | 3.74 (p94) | 0.45 (p18) | 0.67 (p42) | 0.12 (p32) |
| IMR-90 | 0.13 (p18) | 1.46 (p52) | 0.41 (p50) | 2.00 (p100) | 0.27 (p18) | 0.07 (p43) |
| HeLa-S3 | 11.82 (p77) | 50.25 (p97) | 0.61 (p48) | 8.75 (p100) | 3.19 (p94) | 1.50 (p95) |

Based on the chromatin profile in the table above, which cell line has the **highest KRT7 mRNA expression**?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
