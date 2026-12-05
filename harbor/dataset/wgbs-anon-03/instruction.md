# Anonymized DNA Methylation Inference: Locus_M03

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human gene promoter (**Locus_M03**) across four cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 12.89 (p74) | 10.93 (p93) | 0.30 (p32) | 3.27 (p67) | 3.35 (p94) | 0.75 (p98) |
| HepG2 | 0.65 (p20) | 0.44 (p28) | 3.97 (p98) | 1.03 (p28) | 0.48 (p36) | 0.12 (p19) |
| GM12878 | 0.96 (p41) | 0.07 (p8) | 4.67 (p98) | 0.97 (p39) | 0.74 (p50) | 0.15 (p45) |
| HeLa-S3 | 0.42 (p8) | 0.46 (p31) | 1.21 (p82) | 0.51 (p18) | 0.45 (p21) | 0.02 (p22) |

Held-out ENCODE Whole-Genome Bisulfite Sequencing (WGBS) measured promoter CpG methylation across these four cell lines at Locus_M03.
Which cell line has the **lowest promoter CpG methylation (most hypomethylated)** at Locus_M03?

Choose exactly one cell line from: K562, HepG2, GM12878, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
