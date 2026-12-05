# Anonymized Multi-Mark Expression Inference: Locus_R10

You are given real ENCODE GRCh38 chromatin profiling measurements at an anonymized human protein-coding gene (**Locus_R10**) across five cell lines. Values show mean ChIP-seq fold-change over control (or DNase read-depth signal) with within-cell-line percentile rank in parentheses.

| Cell Line | H3K4me3 (Prom) | H3K27ac (Prom) | H3K27me3 (Prom) | H3K4me1 (Flank) | H3K36me3 (Body) | DNase (Prom) |
|---|---:|---:|---:|---:|---:|---:|
| K562 | 0.54 (p23) | 0.66 (p36) | 0.61 (p57) | 1.29 (p32) | 0.55 (p33) | 0.15 (p27) |
| HepG2 | 0.40 (p8) | 0.42 (p25) | 1.00 (p63) | 1.28 (p37) | 0.37 (p21) | 0.14 (p23) |
| GM12878 | 0.80 (p33) | 0.14 (p22) | 0.89 (p52) | 0.32 (p6) | 0.50 (p26) | 0.12 (p27) |
| IMR-90 | 0.03 (p3) | 0.13 (p29) | 1.37 (p68) | 0.26 (p13) | 0.25 (p16) | 0.02 (p6) |
| HeLa-S3 | 0.51 (p16) | 0.52 (p35) | 0.64 (p52) | 0.61 (p26) | 0.55 (p38) | 0.03 (p27) |

Note that individual chromatin marks can reflect poised/bivalent promoters, stalled transcription, or assay scaling differences; integrate promoter (H3K4me3, H3K27ac, H3K27me3, DNase), flanking (H3K4me1), and gene-body elongation (H3K36me3) signals.

Which cell line has the **highest mRNA expression** of Locus_R10 in held-out ENCODE RNA-seq?

Choose exactly one cell line from: K562, HepG2, GM12878, IMR-90, HeLa-S3.
Respond with your brief biological reasoning followed by a final line in the exact format:
ANSWER: <cell_line>
