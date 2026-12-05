# Anonymized Multi-Mark Expression Inference: Locus_R09

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human protein-coding gene (**Locus_R09**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 5.16 (p57) | 1.22 (p49) | 2.34 (p82) | 1.76 (p44) | 0.37 (p11) | 0.16 (p33) |
| HepG2 | 10.26 (p92) | 5.50 (p67) | 0.32 (p14) | 2.32 (p66) | 0.94 (p56) | 0.23 (p45) |
| GM12878 | 5.99 (p93) | 24.97 (p95) | 0.28 (p17) | 2.07 (p81) | 0.74 (p48) | 0.39 (p78) |
| IMR-90 | 15.60 (p92) | 6.28 (p89) | 0.10 (p23) | 1.21 (p89) | 1.33 (p59) | 0.35 (p69) |
| HeLa-S3 | 18.40 (p93) | 25.97 (p84) | 0.35 (p10) | 2.22 (p74) | 0.86 (p52) | 0.67 (p79) |

Note that individual chromatin marks can reflect poised/bivalent promoters, stalled transcription, or assay scaling differences; integrate promoter (H3K4me3, H3K27ac, H3K27me3, DNase), flanking (H3K4me1), and gene-body elongation (H3K36me3) signals.

Which cell line has the **highest mRNA expression** of Locus_R09 in held-out ENCODE RNA-seq?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
