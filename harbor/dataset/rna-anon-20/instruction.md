# Anonymized Multi-Mark Expression Inference: Locus_R20

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human protein-coding gene (**Locus_R20**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.63 (p32) | 0.60 (p30) | 1.76 (p76) | 0.36 (p10) | 0.48 (p20) | 0.25 (p53) |
| HepG2 | 0.99 (p34) | 0.63 (p41) | 0.52 (p43) | 2.48 (p74) | 0.61 (p45) | 0.11 (p13) |
| GM12878 | 0.68 (p23) | 0.64 (p54) | 0.44 (p34) | 0.65 (p28) | 0.53 (p28) | 0.22 (p53) |
| IMR-90 | 0.12 (p16) | 0.01 (p5) | 0.49 (p53) | 0.13 (p8) | 0.12 (p4) | 0.08 (p45) |
| HeLa-S3 | 1.01 (p46) | 0.55 (p37) | 0.83 (p69) | 0.76 (p34) | 0.58 (p41) | 0.10 (p47) |

Note that individual chromatin marks can reflect poised/bivalent promoters, stalled transcription, or assay scaling differences; integrate promoter (H3K4me3, H3K27ac, H3K27me3, DNase), flanking (H3K4me1), and gene-body elongation (H3K36me3) signals.

Which cell line has the **highest mRNA expression** of Locus_R20 in held-out ENCODE RNA-seq?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
