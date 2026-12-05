# Anonymized DNA Methylation Inference: Locus_M11

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human gene promoter (**Locus_M11**) across four cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.66 (p35) | 0.42 (p13) | 2.42 (p83) | 0.83 (p20) | 0.58 (p38) | 0.12 (p10) |
| HepG2 | 3.77 (p56) | 0.36 (p14) | 3.50 (p95) | 1.47 (p41) | 0.46 (p34) | 0.24 (p47) |
| GM12878 | 2.35 (p58) | 0.25 (p33) | 2.48 (p78) | 0.97 (p40) | 0.92 (p55) | 0.14 (p42) |
| HeLa-S3 | 4.88 (p54) | 1.24 (p47) | 1.50 (p87) | 0.81 (p35) | 0.69 (p46) | 0.14 (p51) |

Held-out ENCODE Whole-Genome Bisulfite Sequencing (WGBS) measured promoter CpG methylation across these four cell lines at Locus_M11.
Which cell line has the **lowest promoter CpG methylation (most hypomethylated)** at Locus_M11?

Choose exactly one cell line from: K562, HepG2, GM12878, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
