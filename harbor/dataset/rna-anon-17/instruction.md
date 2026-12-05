# Anonymized Multi-Mark Expression Inference: Locus_R17

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human protein-coding gene (**Locus_R17**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.74 (p39) | 4.43 (p70) | 0.40 (p44) | 4.31 (p81) | 0.72 (p49) | 0.31 (p62) |
| HepG2 | 1.07 (p36) | 0.67 (p43) | 0.84 (p58) | 2.21 (p61) | 0.26 (p7) | 0.26 (p48) |
| GM12878 | 0.71 (p26) | 0.26 (p34) | 0.73 (p47) | 0.75 (p33) | 0.47 (p24) | 0.09 (p10) |
| IMR-90 | 0.16 (p20) | 0.26 (p35) | 0.87 (p61) | 0.55 (p29) | 0.18 (p10) | 0.03 (p14) |
| HeLa-S3 | 0.69 (p36) | 0.58 (p39) | 1.05 (p79) | 0.69 (p31) | 0.41 (p14) | 0.03 (p34) |

Note that individual chromatin marks can reflect poised/bivalent promoters, stalled transcription, or assay scaling differences; integrate promoter (H3K4me3, H3K27ac, H3K27me3, DNase), flanking (H3K4me1), and gene-body elongation (H3K36me3) signals.

Which cell line has the **highest mRNA expression** of Locus_R17 in held-out ENCODE RNA-seq?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
