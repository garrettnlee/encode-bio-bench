# Anonymized Multi-Mark Expression Inference: Locus_R18

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human protein-coding gene (**Locus_R18**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.86 (p42) | 0.55 (p26) | 0.14 (p6) | 4.96 (p84) | 0.29 (p3) | 0.17 (p34) |
| HepG2 | 0.08 (p1) | 0.18 (p3) | 0.85 (p59) | 0.91 (p24) | 0.01 (p1) | 0.14 (p24) |
| GM12878 | 0.29 (p1) | 0.15 (p23) | 0.96 (p56) | 0.51 (p20) | 0.07 (p1) | 0.09 (p9) |
| IMR-90 | 0.11 (p15) | 0.00 (p4) | 2.46 (p78) | 0.55 (p30) | 0.16 (p9) | 0.01 (p2) |
| HeLa-S3 | 0.52 (p18) | 0.69 (p42) | 0.70 (p60) | 1.91 (p67) | 0.09 (p2) | 0.04 (p38) |

Note that individual chromatin marks can reflect poised/bivalent promoters, stalled transcription, or assay scaling differences; integrate promoter (H3K4me3, H3K27ac, H3K27me3, DNase), flanking (H3K4me1), and gene-body elongation (H3K36me3) signals.

Which cell line has the **highest mRNA expression** of Locus_R18 in held-out ENCODE RNA-seq?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
