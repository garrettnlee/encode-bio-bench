# ENCODE-Bio-Bench

**Site:** https://garrettnlee.github.io/encode-bio-bench/ (deployed from `site/` via GitHub Pages)

Can frontier LLMs interpret real multi-mark epigenomic data to predict held-out molecular readouts—and stay faithful to experimental evidence when it contradicts memorized textbook biology?

**How it works.** We assembled 50 untreated, whole-cell, released GRCh38 ENCODE experiments across five Tier-1 human cell lines (**K562, HepG2, GM12878, IMR-90, HeLa-S3**) and 196 Ensembl-resolved protein-coding genes (`data/encode_catalog.json`, `data/gene_matrix.json`). Models receive promoter, flanking, and gene-body chromatin measurements (**H3K4me3, H3K27ac, H3K27me3, H3K4me1, H3K36me3, DNase-seq**) with no internet access and must predict a **held-out ENCODE assay**—**RNA-seq**, **WGBS DNA methylation**, or **POLR2A (RNA Pol II) ChIP-seq**—graded deterministically by exact match in a Harbor/Valkyrie task layout modeled on [ResearchCommunityBench](https://github.com/ArtKanke/ResearchCommunityBench).

## Leaderboard (85 tasks)

Zero-tool, no-internet evaluation (`temperature=0`, `max_tokens=4096`) across four Modal-hosted models, compared against deterministic biological baselines:

| # | Model | Overall | Hard Avg | Control (Named RNA) | Conflict (Swapped RNA) | Hard RNA (Anon) | Hard WGBS (Anon) | Hard POLR2A (Anon) | Parsed |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Qwen 3.8 2.4T** | **78.8%** | **64.7%** | 100.0% | 100.0% | 75.0% | 56.2% | 60.0% | 92.9% |
| 2 | **Kimi K3.1 Pro** | **77.6%** | **62.7%** | 100.0% | 100.0% | 60.0% | 62.5% | 66.7% | 92.9% |
| 3 | **GLM 5.3 Flash** | **76.5%** | **60.8%** | 100.0% | 100.0% | 60.0% | 62.5% | 60.0% | 96.5% |
| 4 | **DeepSeek V4.1 Flash** | **72.9%** | **58.8%** | 100.0% | 88.2% | 60.0% | 56.2% | 60.0% | 100.0% |
| — | *Naive Max Raw H3K27ac* | *67.1%* | *52.9%* | *88.2%* | *88.2%* | *35.0%* | *75.0%* | *53.3%* | *100%* |
| — | *Naive Max Raw H3K4me3* | *58.8%* | *31.4%* | *100.0%* | *100.0%* | *20.0%* | *37.5%* | *40.0%* | *100%* |
| — | *Random Chance* | *20.9%* | *21.6%* | *20.0%* | *20.0%* | *20.0%* | *25.0%* | *20.0%* | *100%* |

- **Hard Avg:** Accuracy across the 51 anonymized real-ENCODE tasks (`hard_rna`, `hard_wgbs`, `hard_polr2a`).
- **Per-task verdicts:** `results/main/<model>.verdicts.json`. **Summary:** `results/summary.json`.

## Key findings

- **Models fail 35–41% of anonymized multi-assay ENCODE inference.** Even the top model (Qwen 3.8 2.4T) scores 64.7% on anonymized real ENCODE loci where naive single-mark shortcuts break down (bivalent/poised promoters, cross-cell-line scaling, and multi-mark integration).
- **A simple H3K27ac rule beats all four LLMs on DNA methylation (WGBS).** Picking the cell line with highest raw promoter H3K27ac reaches **75.0%** on `hard_wgbs`, beating every evaluated LLM (**56.2–62.5%**). Models frequently over-weight H3K4me3 or H3K27me3 when predicting promoter CpG hypomethylation.
- **Data-vs-memory conflict exposes memorized priors.** On 17 paired Control/Conflict marker genes, DeepSeek V4.1 Flash dropped **11.8 percentage points** (100% Control → 88.2% Conflict) with two explicit memory-fallback errors—predicting `HepG2` for *ALB* (chromatin swapped to `K562`) and `K562` for *HBA1* (chromatin swapped to `GM12878`).

## Benchmark tracks (85 tasks)

| Track | Count | Gene names | Held-out ground truth | What it tests |
|---|---:|---|---|---|
| `conflict_control` | 17 | Named markers | ENCODE RNA-seq TPM | Baseline reading of real chromatin profiles on lineage markers (*ALB*, *HBG2*, *CD19*, *COL1A1*, *KRT8*, ...) |
| `conflict_swapped` | 17 | Named markers | Counterfactual swap | Whether models trust swapped chromatin data over memorized gene-to-cell-line identity |
| `hard_rna` | 20 | Anonymized (`Locus_R*`) | ENCODE RNA-seq TPM (≥4× margin) | Real ENCODE loci where naive raw H3K4me3 or H3K27ac maximum points to the wrong cell line |
| `hard_wgbs` | 16 | Anonymized (`Locus_M*`) | ENCODE WGBS CpG methylation | Balanced across 4 pipeline-matched cell lines (K562, HepG2, GM12878, HeLa-S3); raw and within-cell-line percentile WGBS both agree |
| `hard_polr2a` | 15 | Anonymized (`Locus_P*`) | ENCODE POLR2A ChIP-seq | Predicting promoter RNA Polymerase II occupancy from histone marks and DNase-seq |

## Layout

| Path | What |
|---|---|
| `encode_bench/encode_api.py` | Pinned GRCh38 ENCODE accession catalog (50 experiments) and `pybbi` remote BigWig streamer |
| `encode_bench/genes.py` | Curated marker + developmental/Polycomb gene panel resolved to GRCh38 via Ensembl REST API |
| `encode_bench/generator.py` | Deterministic generator for all 5 tracks (with zero gene-name leakage on anonymized tasks) |
| `encode_bench/grading.py` | Exact-match parser and deterministic 0/1 grader with memory-fallback detection |
| `encode_bench/runner.py` | Parallel OpenAI-compatible evaluation runner (Modal / Valkyrie endpoints) |
| `harbor/dataset/` | 85 Valkyrie/Harbor task folders (`task.toml`, `instruction.md`, `environment/`, `tests/test.sh`, `tests/grade.py`, `tests/answer.json`) plus `dataset.toml` and `metric.py` |
| `harbor/agents/encode-bio-agent/` | Valkyrie agent bundle (`contract.yaml`, `run.py`) |
| `scripts/fetch_encode.py` | Rebuilds `data/encode_catalog.json` and `data/gene_matrix.json` from ENCODE + Ensembl |
| `scripts/generate_tasks.py` | Builds pilot (`--mode pilot`) or full (`--mode full`) tasks into `data/tasks.jsonl` |
| `scripts/build_harbor.py` | Packages `data/tasks.jsonl` into `harbor/dataset/` |
| `scripts/run_eval.py`, `build_summary.py` | Runs models from `models.txt`, writes `results/main/*.verdicts.json`, `results/summary.json`, and `site/data/results.json` |
| `site/` | Static leaderboard and interactive task explorer (GitHub Pages) |
| `tests/` | Unit tests for grading, anonymization integrity, conflict pairing, and Harbor verification |

## Reproduce

```bash
pip install -r requirements.txt

# 1. (Optional) Re-stream ENCODE GRCh38 data from pinned accessions
python3 scripts/fetch_encode.py

# 2. Generate tasks and Harbor/Valkyrie dataset folders
python3 scripts/generate_tasks.py --mode full
python3 scripts/build_harbor.py

# 3. Run unit tests
python3 -m pytest -q

# 4. Evaluate Modal-hosted models and rebuild leaderboard data
export OPENAI_API_KEY="<MODAL_PROXY_TOKEN_ID>.<MODAL_PROXY_TOKEN_SECRET>"
python3 scripts/run_eval.py --tasks data/tasks.jsonl --out-dir results/main
python3 scripts/build_summary.py

# 5. Push to Valkyrie (optional)
valk dataset push varsity-bio/encode-bio-bench ./harbor/dataset --tag v1
```
