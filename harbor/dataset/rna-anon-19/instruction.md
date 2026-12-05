# Anonymized Multi-Mark Expression Inference: Locus_R19

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human protein-coding gene (**Locus_R19**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 5.86 (p58) | 1.02 (p46) | 1.11 (p68) | 3.54 (p68) | 0.48 (p20) | 0.48 (p82) |
| HepG2 | 0.74 (p24) | 0.38 (p16) | 2.64 (p88) | 0.49 (p14) | 0.38 (p22) | 0.09 (p8) |
| GM12878 | 4.46 (p76) | 9.57 (p76) | 0.25 (p14) | 1.77 (p74) | 1.40 (p68) | 0.41 (p80) |
| IMR-90 | 8.04 (p62) | 1.41 (p50) | 1.43 (p69) | 0.74 (p52) | 0.19 (p11) | 0.42 (p72) |
| HeLa-S3 | 1.03 (p46) | 0.44 (p29) | 1.95 (p94) | 0.56 (p22) | 0.48 (p28) | 0.04 (p38) |

Note that individual chromatin marks can reflect poised/bivalent promoters, stalled transcription, or assay scaling differences; integrate promoter (H3K4me3, H3K27ac, H3K27me3, DNase), flanking (H3K4me1), and gene-body elongation (H3K36me3) signals.

Which cell line has the **highest mRNA expression** of Locus_R19 in held-out ENCODE RNA-seq?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
