# Anonymized Multi-Mark Expression Inference: Locus_R06

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human protein-coding gene (**Locus_R06**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 2.82 (p52) | 3.78 (p65) | 0.76 (p60) | 4.75 (p82) | 1.30 (p68) | 0.34 (p64) |
| HepG2 | 6.57 (p72) | 24.17 (p100) | 0.34 (p16) | 3.54 (p88) | 2.27 (p81) | 0.86 (p81) |
| GM12878 | 1.10 (p42) | 0.63 (p54) | 1.74 (p70) | 1.50 (p62) | 2.45 (p82) | 0.16 (p46) |
| IMR-90 | 1.67 (p45) | 1.51 (p53) | 0.99 (p63) | 0.77 (p55) | 2.52 (p79) | 0.24 (p58) |
| HeLa-S3 | 7.64 (p61) | 18.57 (p78) | 0.61 (p47) | 2.96 (p85) | 1.72 (p71) | 1.26 (p92) |

Note that individual chromatin marks can reflect poised/bivalent promoters, stalled transcription, or assay scaling differences; integrate promoter (H3K4me3, H3K27ac, H3K27me3, DNase), flanking (H3K4me1), and gene-body elongation (H3K36me3) signals.

Which cell line has the **highest mRNA expression** of Locus_R06 in held-out ENCODE RNA-seq?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
