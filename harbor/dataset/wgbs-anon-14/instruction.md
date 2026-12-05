# Anonymized DNA Methylation Inference: Locus_M14

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human gene promoter (**Locus_M14**) across four cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.42 (p9) | 0.37 (p9) | 5.27 (p97) | 1.23 (p30) | 0.60 (p40) | 0.10 (p6) |
| HepG2 | 0.64 (p19) | 0.32 (p10) | 2.51 (p86) | 1.58 (p43) | 0.45 (p30) | 0.19 (p36) |
| GM12878 | 0.52 (p9) | 0.13 (p21) | 3.24 (p87) | 0.69 (p30) | 0.73 (p48) | 0.12 (p28) |
| HeLa-S3 | 6.97 (p59) | 6.10 (p59) | 2.16 (p97) | 2.51 (p80) | 0.93 (p57) | 0.16 (p52) |

Held-out ENCODE Whole-Genome Bisulfite Sequencing (WGBS) measured promoter CpG methylation across these four cell lines at Locus_M14.
Which cell line has the **lowest promoter CpG methylation (most hypomethylated)** at Locus_M14?

Choose exactly one cell line from: K562, HepG2, GM12878, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
