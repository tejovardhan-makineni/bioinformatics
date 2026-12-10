# Contributing to Open Bioinformatics

Thank you for helping make rigorous, hands-on bioinformatics education **100% free and accessible to learners worldwide**!

Whether you are a student fixing a typo, a wet-lab biologist clarifying an experimental nuance, a statistician sharpening an explanation, or a software engineer improving `bioinfo_course`, your contribution matters.

---

## Ways to Contribute

1. **Curriculum Clarity & Pedagogy**: Clarify explanations, add biological context, refine mathematical derivations, or suggest clearer plots.
2. **Exercises & Checkpoints**: Add self-check exercises, edge-case diagnostic questions, or worked reference solutions.
3. **New Modules & Case Studies**: Propose new modules (e.g., spatial transcriptomics, metagenomics, structural docking, epigenomics/ATAC-seq, GWAS summary statistics).
4. **Core Toolkit (`src/bioinfo_course`)**: Improve first-principles Python implementations, type annotations, docstrings, CLI commands, or unit tests (`tests/`).
5. **Accessibility & Translations**: Improve colorblind-friendly figure palettes, alt-text descriptions, offline usability, or language translations.

---

## Pedagogical Design Principles

Every lesson in this project follows six core rules:

1. **Biology First, Then Equations, Then Code**: Always explain *what biological molecule or process is being measured* before introducing mathematical notation or code.
2. **Transparent Algorithms Over Black Boxes**: In core lessons, implement key algorithms (Needleman-Wunsch, Smith-Waterman, PWMs, Benjamini-Hochberg FDR, TPM, UPGMA, single-cell log1p QC) in readable Python/NumPy so learners see how production C/Rust/R tools work under the hood—then map each concept to industry-standard tools (`samtools`, `minimap2`, `DESeq2`, `Scanpy`, `Nextflow`).
3. **Interpretation Discipline**: Every plot must teach two habits:
   - *One sentence stating what the plot shows.*
   - *One sentence stating what the plot does **not** prove (confounders, batch effects, technical artifacts).*
4. **Lightweight & Offline-First Data**: Keep bundled raw/derived datasets small (< 20 MB total), deterministic, checksummed, and sourced from public scientific archives or clearly labeled synthetic teaching panels.
5. **No Personal/Patient Genomic Data (PHI)**: Never commit real personal human genotypes or restricted clinical datasets. Human genetics exercises must strictly use synthetic educational panels.
6. **Reproducible Notebook Generation**: Notebooks in `notebooks/` are generated deterministically from `scripts/create_notebooks.py` and executed end-to-end via `scripts/execute_notebooks.py` so prose, code, and outputs never drift out of sync.

---

## Local Development Setup

Clone the repository and set up an editable development environment:

```bash
git clone https://github.com/tejovardhan-makineni/bioinformatics.git
cd bioinformatics

python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

### Key Workflows

```bash
# 1. Verify or rebuild course datasets (downloads missing raw files + builds derived tables)
make data

# 2. Regenerate all notebooks from scripts/create_notebooks.py and execute with saved outputs
make build

# 3. Run unit tests (pytest) and course smoke checks
make test
```

> **Important:** Because `notebooks/*.ipynb` are generated deterministically by `scripts/create_notebooks.py`, edit `scripts/create_notebooks.py` (not the `.ipynb` JSON directly) when modifying core modules `00`–`19`, then run `make build` so your changes and executed outputs are cleanly regenerated.

---

## Pull Request Checklist

Before opening a Pull Request:

- [ ] `pytest` passes with zero failures (`make test`).
- [ ] `python3 scripts/smoke_test_course.py` passes.
- [ ] All affected notebooks execute cleanly end-to-end (`python3 scripts/execute_notebooks.py --save`).
- [ ] Any new data file is documented in `data/course_data_manifest.csv` with a public open license or synthetic generation script, and `python3 scripts/create_checksums.py` has been run.
- [ ] Code follows clean Python typing and PEP 8 conventions.

---

## Licensing of Contributions

By submitting a contribution, you agree that:
- Your software/code contributions are licensed under the **MIT License** ([LICENSE](LICENSE)).
- Your educational text, documentation, and figure contributions are licensed under **CC BY 4.0** ([LICENSE-CONTENT](LICENSE-CONTENT)).
