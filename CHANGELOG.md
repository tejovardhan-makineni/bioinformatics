# Changelog

All notable changes to **Open Bioinformatics** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-10

### Added
- **20-Module Zero-to-Professional Curriculum (`notebooks/00`–`19`)**:
  - Modules `00`–`02`: Orientation, Python/math/probability foundations, molecular biology from zero.
  - Modules `03`–`06`: Biological file formats (`FASTA`, `FASTQ`, `GFF3`, `VCF`, `PDB`), k-mers/GC/ORFs, Needleman-Wunsch & Smith-Waterman dynamic programming alignment, PWMs/motifs & Benjamini-Hochberg FDR.
  - Modules `07`–`08`: NGS FASTQ quality control, coverage & assembly metrics (`N50`), genome annotation & VCF variant analysis.
  - Modules `09`–`11`: Bulk RNA-seq normalization (`CPM`, `TPM`, median-of-ratios) & differential expression, multivariate statistics (`PCA`, hierarchical clustering), and machine learning with leakage-safe cross-validation.
  - Modules `12`–`17`: Protein sequence/3D structure (`1CRN` contact maps & hydropathy), reproducible research capstone, end-to-end DNA workflows, AlphaFold & AI in biology, open-source bioinformatics ecosystem, and safe human genetics / polygenic risk score interpretation.
  - **New Module `18`**: *Phylogenetics and Molecular Evolution* (orthologs vs paralogs, Jukes-Cantor & Poisson substitution corrections, UPGMA tree reconstruction & Newick trees on vertebrate globins).
  - **New Module `19`**: *Single-Cell RNA-seq Foundations* (sparsity, UMI/gene/`%MT` cell QC, `log1p(CP10K)` normalization, highly variable genes, PCA cell-state embedding, and canonical PBMC marker discovery).
- **1-Click Zero-Install Cloud Learning**:
  - Google Colab, Binder, and GitHub Codespaces (`.devcontainer/`) support with automatic cloud data bootstrap in every notebook.
  - Saved deterministic cell outputs and embedded figures across all 20 notebooks for instant browser viewing on GitHub and GitHub Pages.
- **Installable Python Package & CLI (`bioinfo-course`)**:
  - `pyproject.toml` packaging `src/bioinfo_course` with first-principles sequence, alignment, motif, transcriptomics, single-cell, phylogenetics, structure, and statistical genetics utilities.
  - `bioinfo-course` CLI (`list-modules`, `inspect`, `doctor`).
  - Comprehensive `pytest` test suite (`tests/`).
- **Learner Companion Documentation & Web Textbook (`docs/` + `mkdocs.yml`)**:
  - Tailored self-study tracks (`docs/ROADMAP.md`), 80+ term glossary (`docs/GLOSSARY.md`), file-format & coordinate system cheat sheet (`docs/CHEATSHEET.md`), and portfolio capstone rubric (`docs/CAPSTONE_RUBRIC.md`).
  - Automated GitHub Actions CI (`.github/workflows/ci.yml`) and GitHub Pages web textbook deployment (`.github/workflows/docs.yml`).
- **Open-Source Governance & Scholarly Metadata**:
  - Dual licensing: `MIT` (`LICENSE`) for code and `CC BY 4.0` (`LICENSE-CONTENT`) for educational content.
  - `CITATION.cff`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, and GitHub Issue/PR templates.
