# Anonymized RNA Polymerase II Binding Inference: Locus_P15

You are given real ENCODE GRCh38 histone modification and DNase-seq measurements at an anonymized human gene promoter (**Locus_P15**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 3.13 (p53) | 0.70 (p37) | 1.49 (p72) | 4.19 (p78) | 0.33 (p5) | 0.20 (p43) |
| HepG2 | 5.83 (p68) | 5.28 (p66) | 0.65 (p50) | 2.07 (p56) | 1.64 (p68) | 1.18 (p89) |
| GM12878 | 0.48 (p6) | 0.07 (p9) | 2.20 (p75) | 0.38 (p13) | 0.77 (p50) | 0.12 (p26) |
| IMR-90 | 0.17 (p22) | 0.02 (p7) | 6.14 (p91) | 0.38 (p17) | 0.51 (p38) | 0.03 (p10) |
| HeLa-S3 | 0.23 (p1) | 0.24 (p9) | 0.32 (p8) | 0.16 (p2) | 0.09 (p2) | 0.01 (p2) |

Held-out ENCODE POLR2A (RNA Polymerase II) ChIP-seq measured promoter Pol II occupancy across these five cell lines at Locus_P15.
Which cell line has the **highest promoter POLR2A (RNA Pol II) occupancy** at Locus_P15?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
