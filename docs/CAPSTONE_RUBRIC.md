# Capstone & Public Portfolio Rubric

Completing notebooks is how you learn; building a **reproducible, well-communicated mini-study** is how you prove mastery to research labs, biotech teams, and the open-source community.

---

## Four Public Portfolio Project Ideas (Zero Private Data Required)

1. **Viral Evolution & Structural Mutation Mapper**
   - Fetch 15–30 public viral genome or spike protein accessions from NCBI Virus / UniProt.
   - Compute pairwise alignments, Jukes-Cantor / Kimura distances, and a phylogeny (`Module 05, 18`).
   - Map top recurrent amino-acid substitutions onto an experimental PDB or AlphaFold structure (`Module 12, 15`) and test proximity to the host-receptor binding interface.

2. **ReproducibleGEO Bulk RNA-seq Re-Analysis**
   - Pick a compact published RNA-seq study from NCBI GEO (`N = 6–16` samples, two factors).
   - Compare naive `CPM` against `DESeq2`-style median-of-ratios normalization (`Module 09`), check PCA for batch effects (`Module 10`), produce a volcano plot + top-gene heatmap, and compare your findings honestly against the paper's claims.

3. **Single-Cell Immune Subpopulation Atlas**
   - Download the public 10x Genomics `PBMC 3k` dataset (`Scanpy` built-in dataset).
   - Document your exact `%MT` and UMI thresholds (`Module 19`), compare clustering stability across `20` vs `50` PCs, annotate immune lineages via canonical DotPlots, and write a clear caveat on post-clustering marker $p$-values.

4. **End-to-End Snakemake / Nextflow Micro-Pipeline**
   - Package a small microbial `FASTQ -> fastp QC -> minimap2 -> bcftools VCF -> GFF3 consequence report` workflow (`Module 07, 08, 13, 14, 16`) with a pinned environment file and automated smoke test.

---

## Self-Assessment Rubric (20 Points Total)

Score your capstone repository across five professional dimensions (`0–4` points each):

| Dimension | Needs Work (`0–1`) | Solid (`2–3`) | Professional (`4`) |
|---|---|---|---|
| **1. Biological Question & Design** | Vague "explore dataset X" goal; ignores confounders or sample size | Clear question and factor summary; notes replicate count | Precise falsifiable biological question; explicitly checks replicates, controls, and batch layout |
| **2. Data Provenance & Coordinates** | Manual unrecorded file edits; unlabeled genome build | Download URLs documented; raw vs processed folders separated | Scripted download + SHA-256 checksums + explicit genome build & 0/1-based coordinate checks |
| **3. Quantitative & Statistical Rigor** | Unnormalized counts; raw $p$-values without multiple testing; data leakage | Appropriate normalization and BH-FDR or stratified CV inside pipeline | Justifies statistical assumptions, compares sensitivity to thresholds, prevents leakage & pseudoreplication |
| **4. Diagnostic & Final Visualization** | Unlabeled axes; rainbow palettes; final plot without QC plots | Diagnostic QC plots precede final figures; clear legends and units | Publication-ready multi-panel figures with effect sizes, uncertainty, and Two-Sentence ("Shows / Does Not Prove") captions |
| **5. Reproducibility & Communication** | Hardcoded `/Users/...` paths; fails on a fresh machine | Relative paths + `requirements.txt` + clear `README.md` | 1-command `Makefile`/workflow rebuild, automated CI smoke test, honest limitations section, and open license |

> **Target:** Aim for **`17+ / 20`** before showcasing a project in applications, papers, or talks.
