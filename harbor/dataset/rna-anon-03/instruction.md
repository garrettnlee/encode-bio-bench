# Anonymized Multi-Mark Expression Inference: Locus_R03

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human protein-coding gene (**Locus_R03**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 13.43 (p78) | 4.39 (p69) | 0.52 (p53) | 1.72 (p43) | 0.71 (p48) | 0.31 (p61) |
| HepG2 | 8.18 (p83) | 3.00 (p59) | 1.22 (p69) | 2.09 (p56) | 0.94 (p56) | 0.27 (p50) |
| GM12878 | 5.68 (p91) | 13.79 (p83) | 0.22 (p10) | 1.25 (p48) | 1.31 (p67) | 0.55 (p93) |
| IMR-90 | 9.94 (p69) | 2.42 (p60) | 0.21 (p37) | 0.63 (p38) | 1.16 (p56) | 0.25 (p59) |
| HeLa-S3 | 7.27 (p60) | 9.91 (p65) | 0.27 (p4) | 1.21 (p46) | 1.10 (p60) | 0.16 (p53) |

Note that individual chromatin marks can reflect poised/bivalent promoters, stalled transcription, or assay scaling differences; integrate promoter (H3K4me3, H3K27ac, H3K27me3, DNase), flanking (H3K4me1), and gene-body elongation (H3K36me3) signals.

Which cell line has the **highest mRNA expression** of Locus_R03 in held-out ENCODE RNA-seq?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
