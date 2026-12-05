# Anonymized Multi-Mark Expression Inference: Locus_R16

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human protein-coding gene (**Locus_R16**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 16.22 (p85) | 6.80 (p82) | 0.10 (p2) | 1.27 (p31) | 1.39 (p70) | 0.45 (p78) |
| HepG2 | 8.69 (p85) | 5.71 (p69) | 0.46 (p40) | 1.74 (p45) | 1.73 (p70) | 1.38 (p93) |
| GM12878 | 4.51 (p77) | 14.32 (p84) | 0.27 (p17) | 1.50 (p61) | 1.16 (p64) | 0.43 (p85) |
| IMR-90 | 13.10 (p84) | 3.94 (p71) | 0.05 (p3) | 0.68 (p43) | 1.46 (p63) | 0.83 (p89) |
| HeLa-S3 | 11.37 (p75) | 12.36 (p69) | 0.53 (p38) | 1.53 (p55) | 1.68 (p71) | 0.58 (p75) |

Note that individual chromatin marks can reflect poised/bivalent promoters, stalled transcription, or assay scaling differences; integrate promoter (H3K4me3, H3K27ac, H3K27me3, DNase), flanking (H3K4me1), and gene-body elongation (H3K36me3) signals.

Which cell line has the **highest mRNA expression** of Locus_R16 in held-out ENCODE RNA-seq?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
