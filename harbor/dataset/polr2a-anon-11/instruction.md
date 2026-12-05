# Anonymized RNA Polymerase II Binding Inference: Locus_P11

You are given real ENCODE GRCh38 histone modification and DNase-seq measurements at an anonymized human gene promoter (**Locus_P11**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 8.27 (p64) | 2.62 (p57) | 0.44 (p50) | 5.62 (p88) | 0.76 (p51) | 0.50 (p84) |
| HepG2 | 5.68 (p67) | 1.79 (p54) | 0.87 (p59) | 2.90 (p79) | 0.45 (p32) | 0.50 (p64) |
| GM12878 | 3.81 (p69) | 4.54 (p64) | 0.62 (p44) | 3.19 (p94) | 1.19 (p66) | 0.46 (p87) |
| IMR-90 | 5.68 (p58) | 2.38 (p60) | 0.34 (p45) | 1.45 (p93) | 0.54 (p43) | 0.52 (p77) |
| HeLa-S3 | 7.65 (p62) | 10.76 (p66) | 0.95 (p76) | 3.37 (p89) | 0.45 (p20) | 0.41 (p68) |

Held-out ENCODE POLR2A (RNA Polymerase II) ChIP-seq measured promoter Pol II occupancy across these five cell lines at Locus_P11.
Which cell line has the **highest promoter POLR2A (RNA Pol II) occupancy** at Locus_P11?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
