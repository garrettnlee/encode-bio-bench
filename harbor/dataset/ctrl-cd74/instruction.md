# Epigenomic Expression Inference: CD74

You are given chromatin profiling measurements at the **CD74** locus (chr5:150,412,969, GRCh38) across five human cell lines from ENCODE.
Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses (e.g., `p95` = 95th percentile across reference genes).

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.75 (p39) | 0.70 (p37) | 0.80 (p61) | 1.25 (p31) | 1.09 (p63) | 0.23 (p50) |
| HepG2 | 3.96 (p57) | 4.79 (p64) | 0.52 (p42) | 2.16 (p59) | 1.61 (p67) | 0.66 (p73) |
| GM12878 | 4.97 (p84) | 79.64 (p100) | 0.46 (p36) | 3.67 (p96) | 4.85 (p98) | 0.71 (p99) |
| IMR-90 | 0.23 (p24) | 0.26 (p36) | 1.05 (p64) | 0.39 (p18) | 0.69 (p50) | 0.05 (p36) |
| HeLa-S3 | 0.58 (p24) | 1.23 (p46) | 0.92 (p73) | 1.53 (p55) | 0.79 (p50) | 0.08 (p45) |

Based on the chromatin profile in the table above, which cell line has the **highest CD74 mRNA expression**?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
