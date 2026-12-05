# Anonymized RNA Polymerase II Binding Inference: Locus_P09

You are given real ENCODE GRCh38 histone modification and DNase-seq measurements at an anonymized human gene promoter (**Locus_P09**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.66 (p35) | 0.42 (p13) | 2.42 (p83) | 0.83 (p20) | 0.58 (p38) | 0.12 (p10) |
| HepG2 | 3.77 (p56) | 0.36 (p14) | 3.50 (p95) | 1.47 (p41) | 0.46 (p34) | 0.24 (p47) |
| GM12878 | 2.35 (p58) | 0.25 (p33) | 2.48 (p78) | 0.97 (p40) | 0.92 (p55) | 0.14 (p42) |
| IMR-90 | 1.66 (p45) | 0.09 (p24) | 8.34 (p97) | 0.86 (p62) | 0.50 (p37) | 0.07 (p42) |
| HeLa-S3 | 4.88 (p54) | 1.24 (p47) | 1.50 (p87) | 0.81 (p35) | 0.69 (p46) | 0.14 (p51) |

Held-out ENCODE POLR2A (RNA Polymerase II) ChIP-seq measured promoter Pol II occupancy across these five cell lines at Locus_P09.
Which cell line has the **highest promoter POLR2A (RNA Pol II) occupancy** at Locus_P09?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
