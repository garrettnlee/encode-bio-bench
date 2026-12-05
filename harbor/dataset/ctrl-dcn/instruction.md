# Epigenomic Expression Inference: DCN

You are given chromatin profiling measurements at the **DCN** locus (chr12:91,183,217, GRCh38) across five human cell lines from ENCODE.
Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses (e.g., `p95` = 95th percentile across reference genes).

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.75 (p40) | 0.61 (p31) | 0.38 (p42) | 0.22 (p4) | 0.34 (p6) | 0.10 (p5) |
| HepG2 | 0.91 (p31) | 0.44 (p28) | 0.55 (p45) | 0.26 (p7) | 0.29 (p10) | 0.08 (p7) |
| GM12878 | 0.65 (p19) | 0.18 (p26) | 0.89 (p52) | 0.38 (p12) | 0.24 (p5) | 0.09 (p7) |
| IMR-90 | 10.43 (p72) | 8.79 (p97) | 0.11 (p27) | 1.10 (p81) | 4.53 (p95) | 0.28 (p63) |
| HeLa-S3 | 0.68 (p35) | 0.21 (p6) | 0.40 (p19) | 0.87 (p38) | 0.58 (p40) | 0.03 (p31) |

Based on the chromatin profile in the table above, which cell line has the **highest DCN mRNA expression**?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
