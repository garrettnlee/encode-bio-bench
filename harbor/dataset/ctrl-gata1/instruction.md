# Epigenomic Expression Inference: GATA1

You are given chromatin profiling measurements at the **GATA1** locus (chrX:48,783,122, GRCh38) across five human cell lines from ENCODE.
Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses (e.g., `p95` = 95th percentile across reference genes).

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 1.27 (p48) | 3.08 (p59) | 0.29 (p29) | 3.67 (p71) | 2.31 (p85) | 0.28 (p57) |
| HepG2 | 0.27 (p4) | 0.24 (p6) | 0.35 (p17) | 0.42 (p12) | 0.36 (p19) | 0.06 (p4) |
| GM12878 | 0.63 (p17) | 0.36 (p45) | 0.83 (p50) | 0.29 (p5) | 0.56 (p30) | 0.09 (p9) |
| IMR-90 | 0.06 (p7) | 0.03 (p8) | 2.01 (p74) | 0.14 (p8) | 0.28 (p20) | 0.02 (p7) |
| HeLa-S3 | 0.60 (p27) | 0.44 (p29) | 0.94 (p74) | 0.71 (p32) | 0.45 (p20) | 0.02 (p20) |

Based on the chromatin profile in the table above, which cell line has the **highest GATA1 mRNA expression**?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
