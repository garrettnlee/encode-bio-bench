# Anonymized RNA Polymerase II Binding Inference: Locus_P07

You are given real ENCODE GRCh38 histone modification and DNase-seq measurements at an anonymized human gene promoter (**Locus_P07**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 7.96 (p63) | 3.56 (p63) | 0.29 (p30) | 6.22 (p93) | 1.12 (p64) | 0.39 (p71) |
| HepG2 | 5.31 (p64) | 5.58 (p68) | 0.54 (p45) | 2.27 (p63) | 2.28 (p82) | 1.03 (p86) |
| GM12878 | 2.34 (p58) | 0.57 (p53) | 1.77 (p71) | 1.28 (p50) | 0.72 (p46) | 0.40 (p79) |
| IMR-90 | 1.93 (p48) | 0.35 (p41) | 1.55 (p71) | 0.51 (p24) | 0.35 (p28) | 0.32 (p65) |
| HeLa-S3 | 8.11 (p63) | 7.70 (p63) | 0.82 (p68) | 1.23 (p47) | 0.49 (p29) | 0.62 (p78) |

Held-out ENCODE POLR2A (RNA Polymerase II) ChIP-seq measured promoter Pol II occupancy across these five cell lines at Locus_P07.
Which cell line has the **highest promoter POLR2A (RNA Pol II) occupancy** at Locus_P07?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
