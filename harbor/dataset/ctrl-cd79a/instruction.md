# Epigenomic Expression Inference: CD79A

You are given chromatin profiling measurements at the **CD79A** locus (chr19:41,877,104, GRCh38) across five human cell lines from ENCODE.
Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses (e.g., `p95` = 95th percentile across reference genes).

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.62 (p31) | 2.38 (p56) | 0.53 (p54) | 5.41 (p86) | 0.37 (p12) | 0.34 (p65) |
| HepG2 | 0.60 (p16) | 0.63 (p42) | 1.89 (p80) | 2.18 (p60) | 0.39 (p24) | 0.19 (p37) |
| GM12878 | 4.60 (p79) | 38.20 (p100) | 0.49 (p39) | 4.31 (p98) | 2.95 (p88) | 0.30 (p68) |
| IMR-90 | 0.29 (p28) | 0.21 (p34) | 2.37 (p76) | 0.36 (p15) | 0.38 (p29) | 0.04 (p31) |
| HeLa-S3 | 0.45 (p10) | 0.36 (p20) | 0.87 (p71) | 0.48 (p16) | 0.18 (p4) | 0.03 (p31) |

Based on the chromatin profile in the table above, which cell line has the **highest CD79A mRNA expression**?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
