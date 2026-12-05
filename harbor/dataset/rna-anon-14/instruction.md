# Anonymized Multi-Mark Expression Inference: Locus_R14

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human protein-coding gene (**Locus_R14**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 6.73 (p60) | 9.83 (p91) | 0.14 (p5) | 1.32 (p33) | 1.18 (p66) | 0.44 (p76) |
| HepG2 | 5.40 (p65) | 10.17 (p82) | 0.39 (p24) | 1.79 (p47) | 2.01 (p78) | 0.85 (p81) |
| GM12878 | 3.01 (p61) | 32.03 (p98) | 0.26 (p15) | 2.52 (p90) | 2.55 (p83) | 0.45 (p86) |
| IMR-90 | 3.85 (p55) | 5.08 (p82) | 0.04 (p1) | 0.81 (p57) | 2.58 (p80) | 0.76 (p86) |
| HeLa-S3 | 6.57 (p57) | 21.61 (p80) | 0.38 (p14) | 1.50 (p53) | 2.09 (p80) | 0.31 (p61) |

Note that individual chromatin marks can reflect poised/bivalent promoters, stalled transcription, or assay scaling differences; integrate promoter (H3K4me3, H3K27ac, H3K27me3, DNase), flanking (H3K4me1), and gene-body elongation (H3K36me3) signals.

Which cell line has the **highest mRNA expression** of Locus_R14 in held-out ENCODE RNA-seq?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
