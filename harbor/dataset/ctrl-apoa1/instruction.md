# Epigenomic Expression Inference: APOA1

You are given chromatin profiling measurements at the **APOA1** locus (chr11:116,842,065, GRCh38) across five human cell lines from ENCODE.
Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses (e.g., `p95` = 95th percentile across reference genes).

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.55 (p24) | 0.67 (p36) | 0.40 (p44) | 1.89 (p48) | 0.66 (p45) | 0.17 (p35) |
| HepG2 | 1.42 (p41) | 7.64 (p76) | 0.30 (p9) | 4.85 (p97) | 0.64 (p46) | 0.24 (p47) |
| GM12878 | 0.59 (p15) | 0.13 (p20) | 0.40 (p31) | 0.43 (p18) | 0.72 (p46) | 0.08 (p3) |
| IMR-90 | 0.11 (p16) | 0.29 (p37) | 0.42 (p50) | 0.43 (p19) | 0.25 (p16) | 0.03 (p22) |
| HeLa-S3 | 0.32 (p4) | 0.47 (p32) | 0.45 (p28) | 0.41 (p9) | 0.31 (p9) | 0.02 (p23) |

Based on the chromatin profile in the table above, which cell line has the **highest APOA1 mRNA expression**?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
