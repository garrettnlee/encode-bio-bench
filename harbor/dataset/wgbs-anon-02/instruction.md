# Anonymized DNA Methylation Inference: Locus_M02

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human gene promoter (**Locus_M02**) across four cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 12.68 (p74) | 13.77 (p98) | 0.32 (p34) | 5.99 (p91) | 2.46 (p86) | 0.54 (p89) |
| HepG2 | 1.39 (p40) | 0.43 (p26) | 2.49 (p86) | 2.14 (p58) | 0.30 (p11) | 0.20 (p41) |
| GM12878 | 0.68 (p22) | 0.28 (p37) | 1.28 (p66) | 1.72 (p71) | 1.00 (p59) | 0.23 (p54) |
| HeLa-S3 | 0.72 (p37) | 0.53 (p36) | 0.93 (p74) | 1.79 (p63) | 0.35 (p12) | 0.05 (p40) |

Held-out ENCODE Whole-Genome Bisulfite Sequencing (WGBS) measured promoter CpG methylation across these four cell lines at Locus_M02.
Which cell line has the **lowest promoter CpG methylation (most hypomethylated)** at Locus_M02?

Choose exactly one cell line from: K562, HepG2, GM12878, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
