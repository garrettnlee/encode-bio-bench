# Anonymized DNA Methylation Inference: Locus_M15

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human gene promoter (**Locus_M15**) across four cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 20.14 (p91) | 11.91 (p95) | 0.41 (p46) | 4.05 (p76) | 1.25 (p66) | 0.44 (p76) |
| HepG2 | 9.33 (p87) | 15.32 (p95) | 0.58 (p50) | 4.74 (p96) | 0.66 (p48) | 0.81 (p78) |
| GM12878 | 1.25 (p46) | 0.19 (p26) | 2.08 (p74) | 0.77 (p33) | 0.52 (p27) | 0.13 (p37) |
| HeLa-S3 | 17.05 (p90) | 43.38 (p95) | 0.70 (p59) | 7.02 (p98) | 1.12 (p61) | 1.17 (p91) |

Held-out ENCODE Whole-Genome Bisulfite Sequencing (WGBS) measured promoter CpG methylation across these four cell lines at Locus_M15.
Which cell line has the **lowest promoter CpG methylation (most hypomethylated)** at Locus_M15?

Choose exactly one cell line from: K562, HepG2, GM12878, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
