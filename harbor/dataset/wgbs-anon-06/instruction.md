# Anonymized DNA Methylation Inference: Locus_M06

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human gene promoter (**Locus_M06**) across four cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.46 (p13) | 0.39 (p11) | 1.67 (p74) | 0.64 (p14) | 0.48 (p20) | 0.16 (p30) |
| HepG2 | 6.89 (p76) | 5.98 (p70) | 1.08 (p66) | 1.57 (p42) | 1.19 (p59) | 0.21 (p44) |
| GM12878 | 0.65 (p19) | 0.21 (p29) | 3.10 (p84) | 0.42 (p17) | 0.39 (p14) | 0.09 (p6) |
| HeLa-S3 | 8.91 (p63) | 11.70 (p67) | 0.61 (p48) | 1.67 (p60) | 1.38 (p64) | 0.34 (p63) |

Held-out ENCODE Whole-Genome Bisulfite Sequencing (WGBS) measured promoter CpG methylation across these four cell lines at Locus_M06.
Which cell line has the **lowest promoter CpG methylation (most hypomethylated)** at Locus_M06?

Choose exactly one cell line from: K562, HepG2, GM12878, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
