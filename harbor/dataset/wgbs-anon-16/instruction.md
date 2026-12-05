# Anonymized DNA Methylation Inference: Locus_M16

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human gene promoter (**Locus_M16**) across four cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 1.97 (p50) | 1.30 (p50) | 0.55 (p55) | 7.29 (p96) | 0.69 (p47) | 0.51 (p87) |
| HepG2 | 3.24 (p53) | 1.33 (p52) | 0.46 (p39) | 2.29 (p65) | 0.17 (p3) | 0.71 (p76) |
| GM12878 | 2.49 (p59) | 7.10 (p71) | 0.55 (p41) | 2.56 (p90) | 1.45 (p69) | 0.27 (p64) |
| HeLa-S3 | 16.54 (p89) | 38.98 (p93) | 0.48 (p33) | 3.79 (p93) | 0.15 (p3) | 1.55 (p96) |

Held-out ENCODE Whole-Genome Bisulfite Sequencing (WGBS) measured promoter CpG methylation across these four cell lines at Locus_M16.
Which cell line has the **lowest promoter CpG methylation (most hypomethylated)** at Locus_M16?

Choose exactly one cell line from: K562, HepG2, GM12878, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
