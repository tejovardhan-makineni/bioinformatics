# Open Bioinformatics: Zero-to-Professional Curriculum

**Free, open-source, first-principles bioinformatics education for everyone.**

Welcome to **Open Bioinformatics**, a 20-module interactive curriculum and Python reference toolkit (`bioinfo-course`) created by **Tejovardhan Makineni**. Every lesson starts from biological intuition, derives the mathematics transparently, implements core algorithms in readable Python, visualizes real public datasets, and teaches rigorous scientific interpretation.

---

## Learn Your Way — 100% Free

| Mode | Best For | Setup Time |
|---|---|---|
| **1. Read Online (This Web Textbook / GitHub)** | Reading lessons, equations, code, and pre-rendered figures on any laptop, tablet, or phone | **0 seconds** |
| **2. Google Colab / Binder / GitHub Codespaces** | Running and modifying interactive Python cells in your browser with zero local installation | **15 seconds** |
| **3. Local / Air-Gapped Python (`jupyterlab`)** | Full local speed, offline study, and extending the `bioinfo-course` library & CLI | **2 minutes** |

---

## The 20-Module Curriculum

### Part I — Quantitative & Biological Foundations
- **[00 — Course Orientation](notebooks/00_course_orientation.ipynb)**: Scientific reasoning, data provenance, and the professional learning loop.
- **[01 — Python, Math, and Data Foundations](notebooks/01_python_math_and_data_foundations.ipynb)**: Vectorized arrays, rates, $\log_2$ fold changes, Poisson count models, and Bayes' theorem.
- **[02 — Molecular Biology from Zero](notebooks/02_molecular_biology_from_zero.ipynb)**: DNA, RNA, proteins, reading frames, GC architecture, and reference genomes (`NC_045512.2`).

### Part II — File Formats, Sequences, Alignment & Motifs
- **[03 — Sequence Formats and Biological Databases](notebooks/03_sequence_formats_and_databases.ipynb)**: `FASTA`, `FASTQ`, `GenBank/GFF3`, `VCF`, `PDB`, and 0-based vs 1-based coordinate traps.
- **[04 — DNA Sequence Analysis: k-mers, GC, and ORFs](notebooks/04_dna_sequence_analysis_kmers_orfs.ipynb)**: $k$-mer spectra, viral CpG suppression (`ZAP` innate immunity), Shannon entropy, and 6-frame ORF scanning.
- **[05 — Pairwise Alignment and Dynamic Programming](notebooks/05_pairwise_alignment_dynamic_programming.ipynb)**: Needleman-Wunsch global alignment, Smith-Waterman local alignment, affine gaps, and globin divergence.
- **[06 — Motifs, Probability, and Multiple Testing](notebooks/06_motifs_probability_multiple_testing.ipynb)**: Position Weight Matrices (PWMs), Shannon information content (bits), log-odds scanning, and Benjamini-Hochberg FDR.

### Part III — Sequencing Reads, Genome Annotation & Variants
- **[07 — Sequencing Reads, FASTQ QC, and Assembly Concepts](notebooks/07_ngs_fastq_qc_assembly_concepts.ipynb)**: Phred quality profiles, read trimming trade-offs, Lander-Waterman Poisson coverage, $k$-mer spectra, and contig `N50`.
- **[08 — Genome Annotation and Variant Analysis](notebooks/08_genome_annotation_variant_analysis.ipynb)**: VCF genotype/depth filtering, CDS coordinate overlap, and synonymous/missense/nonsense codon classification.

### Part IV — Bulk & Single-Cell Transcriptomics, Statistics & ML
- **[09 — RNA-seq Counts, Normalization, and Differential Expression](notebooks/09_rnaseq_counts_normalization_de.ipynb)**: Library depth, `CPM`, `TPM`, DESeq2-style median-of-ratios size factors, and volcano-plot differential expression (`GSE71176`).
- **[10 — Multivariate Statistics, PCA, and Clustering](notebooks/10_multivariate_statistics_pca_clustering.ipynb)**: SVD/PCA geometry, scree plots, gene loadings, hierarchical clustering, and batch confounding pitfalls.
- **[11 — Machine Learning for Bioinformatics](notebooks/11_machine_learning_for_bioinformatics.ipynb)**: Leakage-safe pipelines, stratified cross-validation, ROC/classification metrics, and multicollinearity (`WDBC`).
- **[19 — Single-Cell RNA-seq Foundations](notebooks/19_single_cell_rnaseq_foundations.ipynb)**: Droplet UMI sparsity, `%MT` dying-cell QC, `log1p(CP10K)` normalization, HVGs, PCA cell states, and canonical PBMC marker DotPlots.

### Part V — 3D Protein Structure, AlphaFold & Molecular Evolution
- **[12 — Protein Bioinformatics and Structure](notebooks/12_protein_bioinformatics_structure.ipynb)**: Amino acid chemistry, Kyte-Doolittle hydropathy, 3D PDB coordinates (`1CRN`), $C_\alpha$ geometry QC, and $8\text{ \AA}$ contact maps.
- **[15 — AlphaFold and AI in Biology](notebooks/15_alphafold_and_ai_in_biology.ipynb)**: MSA co-evolutionary mutual information, AlphaFold2 vs AlphaFold3 architectures, `pLDDT`/`PAE` confidence, and protein language models.
- **[18 — Phylogenetics and Molecular Evolution](notebooks/18_phylogenetics_and_molecular_evolution.ipynb)**: Orthologs vs paralogs, Jukes-Cantor & Kimura saturation models, UPGMA & Newick trees, and 500M years of vertebrate globin evolution.

### Part VI — Reproducible Workflows, Ecosystem & Human Genetics
- **[13 — Reproducible Research and Capstone Project](notebooks/13_reproducible_research_capstone.ipynb)**: Data/code provenance architecture and an integrated multi-omics capstone report.
- **[14 — DNA Analysis Workflows from Reads to Biological Evidence](notebooks/14_dna_analysis_workflows.ipynb)**: End-to-end reference QC, coverage binning, variant evidence, and SpCas9 `NGG` CRISPR guide scanning.
- **[16 — Open-Source Bioinformatics and AI Research Ecosystem](notebooks/16_open_source_bioinformatics_ai_ecosystem.ipynb)**: Decision guide mapping biological questions to industry-standard open-source toolkits (`SAMtools`, `DESeq2`, `Scanpy`, `Nextflow`, `ColabFold`).
- **[17 — Human Genetics, Traits, and Disease Risk from DNA](notebooks/17_human_genetics_traits_disease_risk.ipynb)**: Monogenic inheritance, carrier status, VUS uncertainty, Hardy-Weinberg Equilibrium QC, and non-diagnostic Polygenic Risk Scores (PRS).

---

## Companion Study Guides

- **[Self-Study Roadmaps](ROADMAP.md)** — Structured 4-, 6-, and 8-week schedules tailored to your background.
- **[Cheat Sheet: Formats, Coordinates & Equations](CHEATSHEET.md)** — Rapid desk reference for daily research.
- **[Bioinformatics Glossary (A–Z)](GLOSSARY.md)** — Plain-English definitions of 85+ biological, statistical, and computational terms.
- **[Capstone & Portfolio Rubric](CAPSTONE_RUBRIC.md)** — How to build and evaluate public bioinformatics portfolio projects.
