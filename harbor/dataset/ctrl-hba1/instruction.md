# Epigenomic Expression Inference: HBA1

You are given chromatin profiling measurements at the **HBA1** locus (chr16:176,660, GRCh38) across five human cell lines from ENCODE.
Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses (e.g., `p95` = 95th percentile across reference genes).

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 6.18 (p59) | 1.95 (p54) | 0.20 (p11) | 6.12 (p92) | 0.82 (p55) | 0.56 (p91) |
| HepG2 | 0.61 (p17) | 0.18 (p2) | 1.52 (p76) | 1.18 (p34) | 0.22 (p4) | 0.18 (p33) |
| GM12878 | 0.39 (p3) | 0.10 (p12) | 2.48 (p78) | 0.62 (p26) | 0.40 (p16) | 0.13 (p39) |
| IMR-90 | 0.31 (p29) | 0.05 (p14) | 4.59 (p84) | 0.70 (p46) | 0.15 (p8) | 0.04 (p28) |
| HeLa-S3 | 0.90 (p44) | 0.62 (p40) | 0.98 (p76) | 1.63 (p58) | 0.07 (p1) | 0.07 (p44) |

Based on the chromatin profile in the table above, which cell line has the **highest HBA1 mRNA expression**?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
