# Anonymized DNA Methylation Inference: Locus_M05

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human gene promoter (**Locus_M05**) across four cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.38 (p7) | 0.38 (p10) | 2.22 (p80) | 0.70 (p17) | 0.36 (p10) | 0.14 (p21) |
| HepG2 | 0.72 (p23) | 0.47 (p32) | 1.62 (p76) | 0.25 (p7) | 0.35 (p16) | 0.16 (p31) |
| GM12878 | 0.52 (p8) | 0.34 (p42) | 2.08 (p74) | 0.46 (p19) | 0.62 (p38) | 0.09 (p5) |
| HeLa-S3 | 0.51 (p16) | 0.22 (p7) | 1.63 (p91) | 0.70 (p32) | 0.45 (p22) | 0.02 (p10) |

Held-out ENCODE Whole-Genome Bisulfite Sequencing (WGBS) measured promoter CpG methylation across these four cell lines at Locus_M05.
Which cell line has the **lowest promoter CpG methylation (most hypomethylated)** at Locus_M05?

Choose exactly one cell line from: K562, HepG2, GM12878, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
