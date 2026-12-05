# Anonymized Multi-Mark Expression Inference: Locus_R11

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human protein-coding gene (**Locus_R11**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 5.49 (p57) | 1.71 (p54) | 1.10 (p67) | 3.90 (p75) | 0.95 (p57) | 0.25 (p53) |
| HepG2 | 3.61 (p55) | 14.84 (p92) | 0.27 (p7) | 2.88 (p78) | 3.64 (p97) | 2.24 (p99) |
| GM12878 | 2.23 (p57) | 2.35 (p59) | 0.19 (p9) | 2.99 (p93) | 2.12 (p80) | 0.26 (p61) |
| IMR-90 | 6.14 (p59) | 1.35 (p50) | 0.30 (p44) | 1.03 (p79) | 1.53 (p64) | 0.28 (p63) |
| HeLa-S3 | 2.85 (p50) | 1.38 (p48) | 0.58 (p43) | 0.64 (p29) | 0.43 (p17) | 0.19 (p56) |

Note that individual chromatin marks can reflect poised/bivalent promoters, stalled transcription, or assay scaling differences; integrate promoter (H3K4me3, H3K27ac, H3K27me3, DNase), flanking (H3K4me1), and gene-body elongation (H3K36me3) signals.

Which cell line has the **highest mRNA expression** of Locus_R11 in held-out ENCODE RNA-seq?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
