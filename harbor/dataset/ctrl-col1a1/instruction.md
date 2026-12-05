# Epigenomic Expression Inference: COL1A1

You are given chromatin profiling measurements at the **COL1A1** locus (chr17:50,201,704, GRCh38) across five human cell lines from ENCODE.
Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses (e.g., `p95` = 95th percentile across reference genes).

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 2.82 (p52) | 0.89 (p44) | 2.67 (p86) | 3.57 (p69) | 0.74 (p50) | 0.38 (p70) |
| HepG2 | 1.21 (p39) | 0.57 (p39) | 3.77 (p97) | 0.77 (p22) | 0.50 (p39) | 0.43 (p62) |
| GM12878 | 1.28 (p47) | 0.47 (p50) | 3.36 (p88) | 1.22 (p46) | 1.58 (p71) | 0.24 (p57) |
| IMR-90 | 11.67 (p76) | 7.20 (p94) | 0.08 (p11) | 1.95 (p98) | 5.36 (p99) | 0.73 (p86) |
| HeLa-S3 | 4.59 (p53) | 10.79 (p66) | 1.25 (p83) | 2.48 (p79) | 2.58 (p89) | 0.42 (p69) |

Based on the chromatin profile in the table above, which cell line has the **highest COL1A1 mRNA expression**?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
