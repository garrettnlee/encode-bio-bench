# Anonymized DNA Methylation Inference: Locus_M10

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human gene promoter (**Locus_M10**) across four cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 3.92 (p54) | 0.91 (p45) | 2.25 (p81) | 4.82 (p83) | 0.55 (p35) | 0.22 (p48) |
| HepG2 | 0.65 (p20) | 0.29 (p8) | 3.08 (p90) | 0.32 (p10) | 0.74 (p50) | 0.18 (p32) |
| GM12878 | 0.52 (p9) | 0.12 (p18) | 2.45 (p77) | 0.36 (p10) | 0.78 (p51) | 0.10 (p17) |
| HeLa-S3 | 0.32 (p3) | 0.27 (p12) | 0.50 (p36) | 0.27 (p3) | 0.28 (p8) | 0.01 (p5) |

Held-out ENCODE Whole-Genome Bisulfite Sequencing (WGBS) measured promoter CpG methylation across these four cell lines at Locus_M10.
Which cell line has the **lowest promoter CpG methylation (most hypomethylated)** at Locus_M10?

Choose exactly one cell line from: K562, HepG2, GM12878, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
