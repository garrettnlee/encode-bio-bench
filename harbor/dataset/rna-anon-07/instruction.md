# Anonymized Multi-Mark Expression Inference: Locus_R07

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human protein-coding gene (**Locus_R07**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.52 (p20) | 0.61 (p31) | 4.55 (p93) | 1.20 (p28) | 0.49 (p24) | 0.13 (p14) |
| HepG2 | 1.00 (p34) | 0.51 (p35) | 3.42 (p94) | 1.06 (p30) | 1.52 (p64) | 0.13 (p20) |
| GM12878 | 0.70 (p24) | 0.21 (p29) | 2.93 (p82) | 0.35 (p8) | 0.61 (p36) | 0.11 (p23) |
| IMR-90 | 0.09 (p11) | 0.09 (p23) | 5.82 (p89) | 0.37 (p16) | 0.44 (p34) | 0.03 (p20) |
| HeLa-S3 | 0.55 (p20) | 0.46 (p31) | 2.73 (p100) | 0.44 (p13) | 0.42 (p15) | 0.03 (p31) |

Note that individual chromatin marks can reflect poised/bivalent promoters, stalled transcription, or assay scaling differences; integrate promoter (H3K4me3, H3K27ac, H3K27me3, DNase), flanking (H3K4me1), and gene-body elongation (H3K36me3) signals.

Which cell line has the **highest mRNA expression** of Locus_R07 in held-out ENCODE RNA-seq?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
