# Anonymized RNA Polymerase II Binding Inference: Locus_P03

You are given real ENCODE GRCh38 histone modification and DNase-seq measurements at an anonymized human gene promoter (**Locus_P03**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 1.04 (p46) | 1.39 (p51) | 0.50 (p53) | 3.57 (p69) | 2.61 (p88) | 0.23 (p50) |
| HepG2 | 2.83 (p50) | 15.73 (p95) | 0.38 (p22) | 4.70 (p95) | 1.68 (p69) | 0.82 (p79) |
| GM12878 | 0.80 (p32) | 0.24 (p31) | 2.99 (p83) | 0.65 (p28) | 0.62 (p37) | 0.13 (p34) |
| IMR-90 | 0.54 (p36) | 1.99 (p58) | 0.94 (p61) | 1.65 (p97) | 1.16 (p56) | 0.12 (p49) |
| HeLa-S3 | 3.84 (p50) | 17.76 (p77) | 0.71 (p62) | 7.42 (p99) | 2.90 (p93) | 1.73 (p97) |

Held-out ENCODE POLR2A (RNA Polymerase II) ChIP-seq measured promoter Pol II occupancy across these five cell lines at Locus_P03.
Which cell line has the **highest promoter POLR2A (RNA Pol II) occupancy** at Locus_P03?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
