# Anonymized Multi-Mark Expression Inference: Locus_R13

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human protein-coding gene (**Locus_R13**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 3.58 (p54) | 0.54 (p25) | 2.03 (p79) | 3.63 (p70) | 0.81 (p54) | 0.24 (p52) |
| HepG2 | 2.62 (p50) | 0.71 (p46) | 1.29 (p71) | 1.14 (p32) | 0.80 (p51) | 0.50 (p65) |
| GM12878 | 1.62 (p53) | 1.77 (p58) | 0.78 (p50) | 1.67 (p69) | 2.04 (p78) | 0.25 (p60) |
| IMR-90 | 8.16 (p63) | 0.99 (p48) | 0.57 (p57) | 0.84 (p61) | 2.16 (p72) | 0.19 (p53) |
| HeLa-S3 | 3.36 (p50) | 1.66 (p48) | 0.38 (p15) | 0.95 (p40) | 0.91 (p57) | 0.13 (p50) |

Note that individual chromatin marks can reflect poised/bivalent promoters, stalled transcription, or assay scaling differences; integrate promoter (H3K4me3, H3K27ac, H3K27me3, DNase), flanking (H3K4me1), and gene-body elongation (H3K36me3) signals.

Which cell line has the **highest mRNA expression** of Locus_R13 in held-out ENCODE RNA-seq?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
