# Anonymized Multi-Mark Expression Inference: Locus_R05

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human protein-coding gene (**Locus_R05**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 15.12 (p82) | 4.34 (p68) | 0.26 (p25) | 3.21 (p66) | 2.76 (p90) | 0.60 (p92) |
| HepG2 | 7.68 (p81) | 4.23 (p62) | 0.81 (p57) | 3.12 (p83) | 3.85 (p98) | 0.71 (p76) |
| GM12878 | 4.62 (p80) | 7.07 (p71) | 0.50 (p39) | 1.39 (p56) | 2.92 (p87) | 0.34 (p72) |
| IMR-90 | 13.23 (p85) | 3.78 (p70) | 0.13 (p30) | 1.08 (p81) | 2.32 (p76) | 0.31 (p64) |
| HeLa-S3 | 14.91 (p86) | 20.93 (p79) | 0.47 (p31) | 3.40 (p90) | 2.96 (p93) | 0.41 (p67) |

Note that individual chromatin marks can reflect poised/bivalent promoters, stalled transcription, or assay scaling differences; integrate promoter (H3K4me3, H3K27ac, H3K27me3, DNase), flanking (H3K4me1), and gene-body elongation (H3K36me3) signals.

Which cell line has the **highest mRNA expression** of Locus_R05 in held-out ENCODE RNA-seq?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
