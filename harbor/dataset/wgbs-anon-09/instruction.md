# Anonymized DNA Methylation Inference: Locus_M09

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human gene promoter (**Locus_M09**) across four cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 13.22 (p76) | 6.75 (p81) | 0.42 (p48) | 13.15 (p99) | 3.48 (p95) | 0.16 (p29) |
| HepG2 | 2.01 (p46) | 0.60 (p41) | 0.18 (p2) | 2.23 (p62) | 1.75 (p71) | 0.36 (p59) |
| GM12878 | 0.81 (p34) | 0.23 (p30) | 5.23 (p100) | 1.12 (p45) | 0.92 (p57) | 0.12 (p31) |
| HeLa-S3 | 1.65 (p47) | 1.33 (p47) | 0.47 (p32) | 2.36 (p76) | 2.13 (p82) | 0.04 (p36) |

Held-out ENCODE Whole-Genome Bisulfite Sequencing (WGBS) measured promoter CpG methylation across these four cell lines at Locus_M09.
Which cell line has the **lowest promoter CpG methylation (most hypomethylated)** at Locus_M09?

Choose exactly one cell line from: K562, HepG2, GM12878, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
