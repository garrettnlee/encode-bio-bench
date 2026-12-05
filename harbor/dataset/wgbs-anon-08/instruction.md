# Anonymized DNA Methylation Inference: Locus_M08

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human gene promoter (**Locus_M08**) across four cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 2.82 (p52) | 3.78 (p65) | 0.76 (p60) | 4.75 (p82) | 1.30 (p68) | 0.34 (p64) |
| HepG2 | 6.57 (p72) | 24.17 (p100) | 0.34 (p16) | 3.54 (p88) | 2.27 (p81) | 0.86 (p81) |
| GM12878 | 1.10 (p42) | 0.63 (p54) | 1.74 (p70) | 1.50 (p62) | 2.45 (p82) | 0.16 (p46) |
| HeLa-S3 | 7.64 (p61) | 18.57 (p78) | 0.61 (p47) | 2.96 (p85) | 1.72 (p71) | 1.26 (p92) |

Held-out ENCODE Whole-Genome Bisulfite Sequencing (WGBS) measured promoter CpG methylation across these four cell lines at Locus_M08.
Which cell line has the **lowest promoter CpG methylation (most hypomethylated)** at Locus_M08?

Choose exactly one cell line from: K562, HepG2, GM12878, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
