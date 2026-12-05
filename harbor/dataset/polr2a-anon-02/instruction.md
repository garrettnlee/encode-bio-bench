# Anonymized RNA Polymerase II Binding Inference: Locus_P02

You are given real ENCODE GRCh38 histone modification and DNase-seq measurements at an anonymized human gene promoter (**Locus_P02**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.97 (p45) | 0.47 (p16) | 2.11 (p80) | 1.17 (p27) | 0.34 (p7) | 0.16 (p32) |
| HepG2 | 0.34 (p6) | 0.18 (p3) | 0.90 (p61) | 0.22 (p4) | 0.27 (p8) | 0.16 (p29) |
| GM12878 | 0.78 (p31) | 0.32 (p40) | 3.69 (p92) | 0.53 (p22) | 0.26 (p6) | 0.10 (p17) |
| IMR-90 | 16.58 (p95) | 5.30 (p82) | 0.36 (p46) | 0.82 (p59) | 0.39 (p30) | 0.49 (p76) |
| HeLa-S3 | 0.47 (p12) | 0.40 (p24) | 0.44 (p26) | 0.49 (p17) | 0.49 (p29) | 0.01 (p6) |

Held-out ENCODE POLR2A (RNA Polymerase II) ChIP-seq measured promoter Pol II occupancy across these five cell lines at Locus_P02.
Which cell line has the **highest promoter POLR2A (RNA Pol II) occupancy** at Locus_P02?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
