# Anonymized Multi-Mark Expression Inference: Locus_R12

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human protein-coding gene (**Locus_R12**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.56 (p25) | 0.78 (p42) | 0.75 (p60) | 1.28 (p32) | 0.51 (p26) | 0.13 (p13) |
| HepG2 | 0.77 (p26) | 0.33 (p12) | 1.25 (p70) | 1.04 (p29) | 0.17 (p3) | 0.12 (p18) |
| GM12878 | 1.77 (p55) | 3.64 (p61) | 0.31 (p22) | 2.85 (p92) | 1.28 (p66) | 0.23 (p56) |
| IMR-90 | 0.64 (p37) | 0.30 (p38) | 6.23 (p91) | 0.69 (p45) | 0.55 (p43) | 0.03 (p25) |
| HeLa-S3 | 11.12 (p74) | 13.63 (p71) | 0.40 (p20) | 3.12 (p86) | 0.44 (p18) | 0.32 (p62) |

Note that individual chromatin marks can reflect poised/bivalent promoters, stalled transcription, or assay scaling differences; integrate promoter (H3K4me3, H3K27ac, H3K27me3, DNase), flanking (H3K4me1), and gene-body elongation (H3K36me3) signals.

Which cell line has the **highest mRNA expression** of Locus_R12 in held-out ENCODE RNA-seq?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
