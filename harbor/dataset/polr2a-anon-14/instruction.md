# Anonymized RNA Polymerase II Binding Inference: Locus_P14

You are given real ENCODE GRCh38 histone modification and DNase-seq measurements at an anonymized human gene promoter (**Locus_P14**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 17.50 (p87) | 8.44 (p88) | 0.18 (p10) | 1.11 (p24) | 0.61 (p40) | 0.28 (p57) |
| HepG2 | 12.04 (p98) | 15.30 (p94) | 0.28 (p8) | 1.36 (p39) | 0.83 (p52) | 0.59 (p69) |
| GM12878 | 4.50 (p76) | 11.18 (p78) | 0.23 (p11) | 1.24 (p47) | 0.97 (p58) | 0.48 (p89) |
| IMR-90 | 13.92 (p87) | 4.44 (p75) | 0.11 (p28) | 0.59 (p35) | 0.90 (p55) | 0.31 (p64) |
| HeLa-S3 | 13.43 (p81) | 36.47 (p91) | 0.36 (p11) | 1.38 (p50) | 1.17 (p62) | 0.55 (p74) |

Held-out ENCODE POLR2A (RNA Polymerase II) ChIP-seq measured promoter Pol II occupancy across these five cell lines at Locus_P14.
Which cell line has the **highest promoter POLR2A (RNA Pol II) occupancy** at Locus_P14?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
