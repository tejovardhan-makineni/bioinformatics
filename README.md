# Open Bioinformatics: Zero-to-Professional Curriculum & Python Toolkit

[![CI](https://github.com/tejovardhan-makineni/bioinformatics/actions/workflows/ci.yml/badge.svg)](https://github.com/tejovardhan-makineni/bioinformatics/actions/workflows/ci.yml)
[![Web Textbook](https://img.shields.io/badge/Read_Online-Free_Web_Textbook-0f766e)](https://tejovardhan-makineni.github.io/bioinformatics/)
[![Launch Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/tejovardhan-makineni/bioinformatics/HEAD)
[![Open in GitHub Codespaces](https://img.shields.io/badge/Codespaces-Open_1--Click-24292f?logo=github)](https://codespaces.new/tejovardhan-makineni/bioinformatics)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776ab?logo=python&logoColor=white)](pyproject.toml)
[![Code License: MIT](https://img.shields.io/badge/Code_License-MIT-blue.svg)](LICENSE)
[![Content License: CC BY 4.0](https://img.shields.io/badge/Content_License-CC_BY_4.0-lightgrey.svg)](LICENSE-CONTENT)

**A 100% free, open-source, hands-on 20-module curriculum and first-principles Python library (`bioinfo-course`) for learning modern bioinformatics from zero to professional practice.**

Created and maintained by **[Tejovardhan Makineni](https://github.com/tejovardhan-makineni)**.

---

## Why This Project Exists

Most people trying to learn bioinformatics hit one of two walls:
1. **Black-box CLI tutorials** that run twelve command-line flags without explaining the underlying biology, coordinate conventions, or statistical assumptions.
2. **Heavy textbook theory** disconnected from real genomic files, noisy sequencing reads, batch effects, and modern AI biology.

**Open Bioinformatics** bridges both worlds at **zero cost**:
- **Pre-rendered everywhere:** Every notebook (`00`–`19`) includes saved outputs and publication-style figures so you can read the entire course directly on GitHub or the [Free Web Textbook](https://tejovardhan-makineni.github.io/bioinformatics/) on any device—even without installing Python.
- **1-Click Interactive Execution:** Click **Open in Colab** on any module below; the notebook automatically bootstraps the lightweight (~15.5 MB) dataset and `bioinfo_course` library in seconds.
- **Transparent Algorithms First:** Core methods—Needleman-Wunsch, Smith-Waterman, PWMs & Shannon information, Phred QC, Lander-Waterman coverage, `CPM`/`TPM`/median-of-ratios, Benjamini-Hochberg FDR, UPGMA phylogenetics, single-cell `log1p(CP10K)` & marker discovery, 3D protein contact maps, Hardy-Weinberg Equilibrium, and Polygenic Risk Scores—are implemented in clean, unit-tested Python (`src/bioinfo_course/`) and mapped directly to production tools (`SAMtools`, `minimap2`, `DESeq2`, `Scanpy`, `IQ-TREE`, `AlphaFold`, `Nextflow`).
- **Offline-Capable:** Bundled checksummed datasets (`data/`) and one-command local wheelhouse builder (`make vendor-wheels`) support classrooms and learners with intermittent internet.

---

## Curriculum Architecture

```mermaid
flowchart LR
    F["Foundations (00-02)<br/>Python, Probability, Bayes,<br/>Molecular Biology"] --> S["Formats & Sequences (03-06)<br/>FASTA/FASTQ/GFF3/VCF/PDB,<br/>k-mers, NW/SW Alignment, PWMs"]
    S --> G["Genomics & Variants (07-08, 14)<br/>Phred QC, Coverage, N50,<br/>VCF Coding Impact, CRISPR"]
    S --> T["Bulk & Single-Cell Omics (09-11, 19)<br/>RNA-seq DE, SVD/PCA, Bio-ML,<br/>scRNA-seq QC & Marker DotPlots"]
    S --> P["3D Structure, AI & Evolution (12, 15, 18)<br/>PDB Contact Maps, AlphaFold2/3,<br/>UPGMA Phylogenetics"]
    G --> R["Professional Practice (13, 16, 17)<br/>Reproducible Capstone, OSS Ecosystem,<br/>Hardy-Weinberg & Safe PRS"]
    T --> R
    P --> R
```

---

## All 20 Interactive Modules

| # | Module | Core Concepts & Methods | Interactive Cloud |
|---:|---|---|---|
| **00** | [Course Orientation](notebooks/00_course_orientation.ipynb) | Scientific reasoning, data provenance, and the professional learning loop | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tejovardhan-makineni/bioinformatics/blob/main/notebooks/00_course_orientation.ipynb) |
| **01** | [Python, Math & Data Foundations](notebooks/01_python_math_and_data_foundations.ipynb) | Vectorized NumPy/Pandas, rates, $\log_2$ fold changes, Poisson counts, Bayes' rule | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tejovardhan-makineni/bioinformatics/blob/main/notebooks/01_python_math_and_data_foundations.ipynb) |
| **02** | [Molecular Biology from Zero](notebooks/02_molecular_biology_from_zero.ipynb) | DNA/RNA/protein polymers, central dogma, reading frames, sliding-window GC | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tejovardhan-makineni/bioinformatics/blob/main/notebooks/02_molecular_biology_from_zero.ipynb) |
| **03** | [Sequence Formats & Databases](notebooks/03_sequence_formats_and_databases.ipynb) | `FASTA`, `FASTQ`, `GFF3`, `VCF`, `PDB`, and 0-based BED vs 1-based VCF/GFF coordinates | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tejovardhan-makineni/bioinformatics/blob/main/notebooks/03_sequence_formats_and_databases.ipynb) |
| **04** | [DNA Sequence Analysis: k-mers, GC & ORFs](notebooks/04_dna_sequence_analysis_kmers_orfs.ipynb) | $k$-mer spectra, viral CpG suppression (`ZAP` defense), Shannon entropy, 6-frame ORFs | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tejovardhan-makineni/bioinformatics/blob/main/notebooks/04_dna_sequence_analysis_kmers_orfs.ipynb) |
| **05** | [Pairwise Alignment & Dynamic Programming](notebooks/05_pairwise_alignment_dynamic_programming.ipynb) | Needleman-Wunsch global & Smith-Waterman local DP matrices, affine gaps, globins | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tejovardhan-makineni/bioinformatics/blob/main/notebooks/05_pairwise_alignment_dynamic_programming.ipynb) |
| **06** | [Motifs, Probability & Multiple Testing](notebooks/06_motifs_probability_multiple_testing.ipynb) | Position Weight Matrices, Shannon information (bits), log-odds scanning, BH-FDR | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tejovardhan-makineni/bioinformatics/blob/main/notebooks/06_motifs_probability_multiple_testing.ipynb) |
| **07** | [Sequencing Reads, FASTQ QC & Assembly](notebooks/07_ngs_fastq_qc_assembly_concepts.ipynb) | Per-base Phred decay, Q20 trimming, Lander-Waterman Poisson coverage, contig `N50` | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tejovardhan-makineni/bioinformatics/blob/main/notebooks/07_ngs_fastq_qc_assembly_concepts.ipynb) |
| **08** | [Genome Annotation & Variant Analysis](notebooks/08_genome_annotation_variant_analysis.ipynb) | VCF `GT:DP` parsing, quality vs depth filtering, synonymous/missense/nonsense SNVs | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tejovardhan-makineni/bioinformatics/blob/main/notebooks/08_genome_annotation_variant_analysis.ipynb) |
| **09** | [RNA-seq Counts, Normalization & DE](notebooks/09_rnaseq_counts_normalization_de.ipynb) | Library size, `CPM`, `TPM`, DESeq2-style median-of-ratios, volcano differential expression | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tejovardhan-makineni/bioinformatics/blob/main/notebooks/09_rnaseq_counts_normalization_de.ipynb) |
| **10** | [Multivariate Statistics, PCA & Clustering](notebooks/10_multivariate_statistics_pca_clustering.ipynb) | SVD/PCA projection, scree variance, gene loadings, hierarchical clustering, batch traps | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tejovardhan-makineni/bioinformatics/blob/main/notebooks/10_multivariate_statistics_pca_clustering.ipynb) |
| **11** | [Machine Learning for Bioinformatics](notebooks/11_machine_learning_for_bioinformatics.ipynb) | Leakage-safe pipelines, stratified K-fold CV, ROC AUC, multicollinearity pitfalls | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tejovardhan-makineni/bioinformatics/blob/main/notebooks/11_machine_learning_for_bioinformatics.ipynb) |
| **12** | [Protein Bioinformatics & 3D Structure](notebooks/12_protein_bioinformatics_structure.ipynb) | Kyte-Doolittle hydropathy, PDB parsing (`1CRN`), $C_\alpha$ spacing QC, $8\text{ \AA}$ contact maps | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tejovardhan-makineni/bioinformatics/blob/main/notebooks/12_protein_bioinformatics_structure.ipynb) |
| **13** | [Reproducible Research & Capstone](notebooks/13_reproducible_research_capstone.ipynb) | Data/code provenance anatomy and integrated multi-modal research report | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tejovardhan-makineni/bioinformatics/blob/main/notebooks/13_reproducible_research_capstone.ipynb) |
| **14** | [DNA Analysis Workflows](notebooks/14_dna_analysis_workflows.ipynb) | End-to-end reference QC, coverage binning, variant evidence, SpCas9 `NGG` scanning | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tejovardhan-makineni/bioinformatics/blob/main/notebooks/14_dna_analysis_workflows.ipynb) |
| **15** | [AlphaFold & AI in Biology](notebooks/15_alphafold_and_ai_in_biology.ipynb) | MSA co-evolutionary mutual information, AlphaFold2 vs AlphaFold3, `pLDDT` & `PAE` | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tejovardhan-makineni/bioinformatics/blob/main/notebooks/15_alphafold_and_ai_in_biology.ipynb) |
| **16** | [Open-Source Bioinformatics & AI Ecosystem](notebooks/16_open_source_bioinformatics_ai_ecosystem.ipynb) | Searchable tool map across DNA, RNA, single-cell, metagenomics, workflows & AI | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tejovardhan-makineni/bioinformatics/blob/main/notebooks/16_open_source_bioinformatics_ai_ecosystem.ipynb) |
| **17** | [Human Genetics, Traits & Disease Risk](notebooks/17_human_genetics_traits_disease_risk.ipynb) | Carrier status, VUS boundaries, Hardy-Weinberg Equilibrium QC, non-diagnostic PRS | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tejovardhan-makineni/bioinformatics/blob/main/notebooks/17_human_genetics_traits_disease_risk.ipynb) |
| **18** | [Phylogenetics & Molecular Evolution](notebooks/18_phylogenetics_and_molecular_evolution.ipynb) | Orthologs vs paralogs, Jukes-Cantor & Kimura saturation, UPGMA & vertebrate globins | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tejovardhan-makineni/bioinformatics/blob/main/notebooks/18_phylogenetics_and_molecular_evolution.ipynb) |
| **19** | [Single-Cell RNA-seq Foundations](notebooks/19_single_cell_rnaseq_foundations.ipynb) | UMI sparsity, `%MT` cell QC, `log1p(CP10K)`, HVGs, PCA cell states & PBMC DotPlots | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tejovardhan-makineni/bioinformatics/blob/main/notebooks/19_single_cell_rnaseq_foundations.ipynb) |

---

## Companion Study Guides

- **[Self-Study Roadmaps (`docs/ROADMAP.md`)](docs/ROADMAP.md)** — Structured **8-week Beginner**, **4-week Software/ML Engineer**, and **6-week Biologist/Clinician** study tracks.
- **[Cheat Sheet (`docs/CHEATSHEET.md`)](docs/CHEATSHEET.md)** — Coordinate conventions (`0-based` vs `1-based`), file format schemas, Phred ASCII table, key equations, and production CLI mappings.
- **[Glossary A–Z (`docs/GLOSSARY.md`)](docs/GLOSSARY.md)** — Plain-English definitions of 85+ bioinformatics, genomics, statistics, structural biology, and AI terms.
- **[Capstone & Portfolio Rubric (`docs/CAPSTONE_RUBRIC.md`)](docs/CAPSTONE_RUBRIC.md)** — Project ideas and a 20-point self-evaluation rubric for building job- and research-ready portfolios.

---

## Quick Start (Local Installation & CLI)

```bash
git clone https://github.com/tejovardhan-makineni/bioinformatics.git
cd bioinformatics

python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"

# Launch JupyterLab and open notebooks/00_course_orientation.ipynb
jupyter lab
```

### Using the `bioinfo-course` CLI

Installing the package also provides the `bioinfo-course` command-line utility for inspecting biological files and checking your setup:

```bash
bioinfo-course list
bioinfo-course doctor
bioinfo-course inspect data/raw/genomes/sars_cov_2_nc_045512.fasta
bioinfo-course inspect data/derived/simulated_sars_reads.fastq
bioinfo-course inspect data/derived/toy_variants.vcf
bioinfo-course inspect data/raw/structures/1crn.pdb
```

---

## Repository Structure & Developer Commands

```text
bioinformatics/
├── notebooks/               # 20 pre-executed interactive Jupyter modules (00–19)
├── src/bioinfo_course/      # First-principles Python algorithms & CLI (bioinfo-course)
├── docs/                    # Roadmaps, Cheat Sheet, A-Z Glossary, Capstone Rubric
├── data/                    # Checksummed public raw, processed & derived teaching datasets
├── scripts/                 # Deterministic data downloader, notebook generator & verifier
├── tests/                   # Pytest unit & integration test suite
├── mkdocs.yml               # MkDocs Material + mkdocs-jupyter free web textbook config
├── CITATION.cff             # Scholarly citation metadata (APA / BibTeX / Zenodo)
├── LICENSE                  # MIT License (code & software)
└── LICENSE-CONTENT          # CC BY 4.0 License (educational prose & figures)
```

Common `Makefile` commands:

```bash
make test            # Verify dataset SHA-256 checksums, smoke-test notebooks, and run pytest
make build           # Regenerate all 20 notebooks and execute end-to-end with saved outputs
make data            # Rebuild processed/derived datasets and update checksums
make docs-serve      # Serve the MkDocs Material web textbook locally at http://127.0.0.1:8000
make vendor-wheels   # Build a local vendor/wheels bundle for 100% air-gapped classrooms
```

---

## Data Sources & Privacy Boundary

All datasets are compact (~15.5 MB total), SHA-256 checksummed (`data/checksums.sha256`), and documented in `data/course_data_manifest.csv`:

- **NCBI Nucleotide:** SARS-CoV-2 Wuhan-Hu-1 reference genome & annotations (`NC_045512.2`)
- **UniProtKB:** Vertebrate hemoglobin ($\alpha$, $\beta$) and myoglobin protein sequences (`P69905`, `P68871`, `P68873`, `P02024`, `P02144`, `P02185`)
- **RCSB PDB:** Crambin high-resolution 3D crystal structure (`1CRN`)
- **GEO / Galaxy Training Network:** Mouse B-cell p53 ionizing-radiation RNA-seq counts (`GSE71176`)
- **UCI Machine Learning Repository:** Wisconsin Diagnostic Breast Cancer morphological dataset (`WDBC`)
- **Deterministic Synthetic Teaching Panels:** Short-read FASTQ, VCF variants, Jukes-Cantor viral phylogeny benchmark, 240-droplet PBMC single-cell UMI panel, and synthetic non-clinical human genetics / PRS teaching panels (**zero real personal/patient human genomic PHI**).

---

## Contributing

Contributions from educators, students, biologists, statisticians, and software engineers are warmly welcome! Please read **[CONTRIBUTING.md](CONTRIBUTING.md)** and our **[Code of Conduct](CODE_OF_CONDUCT.md)** to get started.

---

## Citation

If this curriculum or the `bioinfo-course` Python toolkit helps your teaching, self-study, or research, please cite it (or click **"Cite this repository"** on GitHub):

```bibtex
@software{makineni2026openbioinformatics,
  author       = {Makineni, Tejovardhan},
  title        = {{Open Bioinformatics: Zero-to-Professional Interactive Curriculum \& Python Toolkit}},
  year         = {2026},
  version      = {1.0.0},
  url          = {https://github.com/tejovardhan-makineni/bioinformatics}
}
```

---

## License

- **Software & Code (`src/`, `scripts/`, `tests/`, and notebook code cells):** [MIT License](LICENSE) — Copyright (c) 2026 Tejovardhan Makineni.
- **Curriculum Text, Guides (`docs/`), and Educational Figures:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE-CONTENT) — Copyright (c) 2026 Tejovardhan Makineni.
