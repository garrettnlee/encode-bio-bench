# Anonymized RNA Polymerase II Binding Inference: Locus_P01

You are given real ENCODE GRCh38 histone modification and DNase-seq measurements at an anonymized human gene promoter (**Locus_P01**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 8.03 (p64) | 0.76 (p42) | 2.63 (p85) | 5.71 (p89) | 0.94 (p57) | 0.20 (p44) |
| HepG2 | 7.73 (p81) | 7.16 (p74) | 1.03 (p64) | 3.26 (p86) | 1.57 (p65) | 0.37 (p60) |
| GM12878 | 3.68 (p68) | 2.65 (p60) | 2.09 (p74) | 1.31 (p53) | 1.18 (p65) | 0.27 (p65) |
| IMR-90 | 12.65 (p81) | 1.42 (p52) | 3.10 (p80) | 0.77 (p56) | 1.93 (p69) | 0.10 (p48) |
| HeLa-S3 | 6.30 (p56) | 2.79 (p53) | 0.68 (p57) | 1.30 (p48) | 0.91 (p56) | 0.11 (p48) |

Held-out ENCODE POLR2A (RNA Polymerase II) ChIP-seq measured promoter Pol II occupancy across these five cell lines at Locus_P01.
Which cell line has the **highest promoter POLR2A (RNA Pol II) occupancy** at Locus_P01?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
