# Anonymized RNA Polymerase II Binding Inference: Locus_P13

You are given real ENCODE GRCh38 histone modification and DNase-seq measurements at an anonymized human gene promoter (**Locus_P13**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 5.00 (p56) | 3.61 (p64) | 0.28 (p26) | 2.13 (p54) | 2.97 (p92) | 0.35 (p67) |
| HepG2 | 2.96 (p52) | 3.12 (p60) | 0.44 (p33) | 2.42 (p72) | 2.55 (p86) | 0.88 (p82) |
| GM12878 | 3.26 (p65) | 3.87 (p62) | 0.39 (p30) | 1.59 (p64) | 3.30 (p89) | 0.34 (p74) |
| IMR-90 | 3.70 (p54) | 1.60 (p55) | 0.29 (p42) | 0.66 (p40) | 3.70 (p89) | 0.80 (p87) |
| HeLa-S3 | 4.58 (p53) | 7.63 (p62) | 0.64 (p52) | 1.88 (p65) | 2.79 (p92) | 0.64 (p79) |

Held-out ENCODE POLR2A (RNA Polymerase II) ChIP-seq measured promoter Pol II occupancy across these five cell lines at Locus_P13.
Which cell line has the **highest promoter POLR2A (RNA Pol II) occupancy** at Locus_P13?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
