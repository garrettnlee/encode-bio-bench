# Anonymized DNA Methylation Inference: Locus_M13

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human gene promoter (**Locus_M13**) across four cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.33 (p5) | 0.38 (p11) | 4.59 (p94) | 0.72 (p18) | 0.51 (p28) | 0.13 (p14) |
| HepG2 | 0.26 (p3) | 0.17 (p1) | 2.60 (p87) | 0.41 (p12) | 0.42 (p26) | 0.16 (p30) |
| GM12878 | 0.57 (p12) | 0.20 (p27) | 3.74 (p94) | 0.45 (p18) | 0.67 (p42) | 0.12 (p32) |
| HeLa-S3 | 11.82 (p77) | 50.25 (p97) | 0.61 (p48) | 8.75 (p100) | 3.19 (p94) | 1.50 (p95) |

Held-out ENCODE Whole-Genome Bisulfite Sequencing (WGBS) measured promoter CpG methylation across these four cell lines at Locus_M13.
Which cell line has the **lowest promoter CpG methylation (most hypomethylated)** at Locus_M13?

Choose exactly one cell line from: K562, HepG2, GM12878, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
