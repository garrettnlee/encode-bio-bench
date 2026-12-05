# Epigenomic Expression Inference: HBG2

You are given chromatin profiling measurements at the **HBG2** locus (chr11:5,505,605, GRCh38) across five human cell lines from ENCODE.
Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses (e.g., `p95` = 95th percentile across reference genes).

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 9.28 (p67) | 3.92 (p66) | 0.24 (p18) | 2.16 (p55) | 1.55 (p72) | 0.35 (p66) |
| HepG2 | 0.46 (p11) | 0.40 (p20) | 1.68 (p78) | 0.24 (p5) | 0.32 (p13) | 0.07 (p6) |
| GM12878 | 0.75 (p28) | 0.13 (p18) | 1.10 (p61) | 0.42 (p16) | 0.38 (p13) | 0.13 (p39) |
| IMR-90 | 0.05 (p5) | 0.12 (p27) | 1.47 (p70) | 0.11 (p5) | 0.22 (p13) | 0.03 (p17) |
| HeLa-S3 | 0.80 (p40) | 0.37 (p22) | 1.54 (p89) | 0.48 (p15) | 0.48 (p28) | 0.04 (p36) |

Based on the chromatin profile in the table above, which cell line has the **highest HBG2 mRNA expression**?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
