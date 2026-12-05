# Epigenomic Expression Inference: COL1A2

You are given chromatin profiling measurements at the **COL1A2** locus (chr7:94,394,360, GRCh38) across five human cell lines from ENCODE.
Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses (e.g., `p95` = 95th percentile across reference genes).

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.77 (p41) | 0.81 (p43) | 1.61 (p74) | 1.12 (p25) | 0.40 (p12) | 0.21 (p46) |
| HepG2 | 0.59 (p16) | 0.40 (p22) | 1.39 (p74) | 0.57 (p16) | 0.33 (p14) | 0.14 (p24) |
| GM12878 | 1.14 (p44) | 0.34 (p43) | 2.40 (p76) | 0.66 (p29) | 0.35 (p11) | 0.17 (p47) |
| IMR-90 | 12.29 (p79) | 11.49 (p100) | 0.08 (p17) | 1.13 (p84) | 5.70 (p100) | 1.17 (p97) |
| HeLa-S3 | 0.59 (p26) | 0.46 (p30) | 0.59 (p44) | 0.63 (p29) | 0.65 (p45) | 0.07 (p43) |

Based on the chromatin profile in the table above, which cell line has the **highest COL1A2 mRNA expression**?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
