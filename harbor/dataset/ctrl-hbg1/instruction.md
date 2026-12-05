# Epigenomic Expression Inference: HBG1

You are given chromatin profiling measurements at the **HBG1** locus (chr11:5,249,859, GRCh38) across five human cell lines from ENCODE.
Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses (e.g., `p95` = 95th percentile across reference genes).

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 7.24 (p61) | 2.75 (p58) | 0.12 (p4) | 0.92 (p20) | 1.37 (p69) | 0.22 (p47) |
| HepG2 | 0.38 (p7) | 0.27 (p7) | 0.28 (p8) | 0.14 (p3) | 0.13 (p2) | 0.07 (p4) |
| GM12878 | 0.40 (p4) | 0.18 (p25) | 0.64 (p44) | 0.28 (p4) | 0.07 (p2) | 0.10 (p14) |
| IMR-90 | 0.10 (p13) | 0.14 (p31) | 0.26 (p40) | 0.94 (p72) | 0.09 (p2) | 0.02 (p4) |
| HeLa-S3 | 0.43 (p9) | 0.18 (p3) | 0.58 (p43) | 0.39 (p7) | 0.20 (p4) | 0.01 (p6) |

Based on the chromatin profile in the table above, which cell line has the **highest HBG1 mRNA expression**?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
