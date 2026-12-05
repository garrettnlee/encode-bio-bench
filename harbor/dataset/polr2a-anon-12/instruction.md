# Anonymized RNA Polymerase II Binding Inference: Locus_P12

You are given real ENCODE GRCh38 histone modification and DNase-seq measurements at an anonymized human gene promoter (**Locus_P12**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 1.00 (p45) | 1.53 (p52) | 0.24 (p18) | 1.88 (p48) | 0.82 (p55) | 0.40 (p73) |
| HepG2 | 6.92 (p76) | 10.22 (p83) | 0.25 (p5) | 3.32 (p86) | 0.75 (p50) | 2.19 (p98) |
| GM12878 | 0.89 (p39) | 0.16 (p24) | 1.28 (p66) | 0.57 (p24) | 0.40 (p15) | 0.11 (p21) |
| IMR-90 | 0.66 (p38) | 0.53 (p44) | 0.82 (p60) | 0.54 (p26) | 0.19 (p11) | 0.06 (p38) |
| HeLa-S3 | 0.90 (p44) | 0.96 (p45) | 0.62 (p50) | 1.19 (p46) | 0.50 (p32) | 0.12 (p48) |

Held-out ENCODE POLR2A (RNA Polymerase II) ChIP-seq measured promoter Pol II occupancy across these five cell lines at Locus_P12.
Which cell line has the **highest promoter POLR2A (RNA Pol II) occupancy** at Locus_P12?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
