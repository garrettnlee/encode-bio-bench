# Anonymized DNA Methylation Inference: Locus_M12

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human gene promoter (**Locus_M12**) across four cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 13.04 (p76) | 4.11 (p67) | 0.35 (p39) | 6.10 (p91) | 2.47 (p87) | 0.29 (p58) |
| HepG2 | 4.53 (p58) | 0.71 (p45) | 2.25 (p83) | 1.91 (p51) | 2.10 (p78) | 0.27 (p52) |
| GM12878 | 4.72 (p80) | 20.32 (p91) | 0.31 (p21) | 3.78 (p97) | 3.31 (p89) | 0.29 (p67) |
| HeLa-S3 | 9.00 (p65) | 5.60 (p58) | 0.48 (p34) | 0.96 (p41) | 2.19 (p84) | 0.17 (p55) |

Held-out ENCODE Whole-Genome Bisulfite Sequencing (WGBS) measured promoter CpG methylation across these four cell lines at Locus_M12.
Which cell line has the **lowest promoter CpG methylation (most hypomethylated)** at Locus_M12?

Choose exactly one cell line from: K562, HepG2, GM12878, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
