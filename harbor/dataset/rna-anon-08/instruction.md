# Anonymized Multi-Mark Expression Inference: Locus_R08

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human protein-coding gene (**Locus_R08**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 3.34 (p53) | 1.56 (p53) | 0.18 (p9) | 6.53 (p94) | 1.12 (p64) | 0.39 (p72) |
| HepG2 | 3.13 (p52) | 2.63 (p57) | 0.24 (p4) | 2.26 (p63) | 0.52 (p40) | 0.76 (p77) |
| GM12878 | 1.57 (p52) | 0.17 (p24) | 1.11 (p62) | 1.69 (p70) | 1.34 (p67) | 0.20 (p51) |
| IMR-90 | 3.46 (p54) | 3.19 (p66) | 0.09 (p19) | 0.62 (p36) | 0.68 (p50) | 0.25 (p60) |
| HeLa-S3 | 6.72 (p58) | 1.84 (p50) | 0.70 (p59) | 3.13 (p87) | 0.90 (p55) | 0.40 (p67) |

Note that individual chromatin marks can reflect poised/bivalent promoters, stalled transcription, or assay scaling differences; integrate promoter (H3K4me3, H3K27ac, H3K27me3, DNase), flanking (H3K4me1), and gene-body elongation (H3K36me3) signals.

Which cell line has the **highest mRNA expression** of Locus_R08 in held-out ENCODE RNA-seq?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
