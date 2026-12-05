# Epigenomic Expression Inference: SERPINA1

You are given chromatin profiling measurements at the **SERPINA1** locus (chr14:94,391,024, GRCh38) across five human cell lines from ENCODE.
Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses (e.g., `p95` = 95th percentile across reference genes).

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.33 (p4) | 0.36 (p9) | 1.82 (p76) | 0.26 (p6) | 0.49 (p23) | 0.10 (p3) |
| HepG2 | 0.98 (p33) | 3.98 (p61) | 0.33 (p15) | 6.93 (p100) | 2.63 (p90) | 0.27 (p52) |
| GM12878 | 0.71 (p26) | 0.38 (p46) | 0.93 (p54) | 1.26 (p49) | 0.66 (p40) | 0.13 (p37) |
| IMR-90 | 0.05 (p6) | 0.26 (p37) | 0.68 (p58) | 0.88 (p64) | 0.23 (p15) | 0.05 (p35) |
| HeLa-S3 | 0.50 (p15) | 0.72 (p43) | 1.99 (p95) | 0.58 (p24) | 0.40 (p14) | 0.03 (p34) |

Based on the chromatin profile in the table above, which cell line has the **highest SERPINA1 mRNA expression**?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
