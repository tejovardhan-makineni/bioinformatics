# Self-Study Learning Roadmaps

Bioinformatics sits at the intersection of **biology**, **statistics**, and **computer science**. Because almost every learner arrives strong in one area and brand-new to another, choose the track below that matches your starting point.

---

## Track A: Complete Beginner (Zero Biology & Beginner Python → 8 Weeks)

*Designed for undergraduate students, self-taught learners, and career explorers starting from first principles (~4–6 hours/week).*

| Week | Modules | Core Milestone |
|---:|---|---|
| **1** | `00`, `01`, `02` | Master the central dogma (`DNA -> RNA -> Protein`), $\log_2$ ratios, Poisson counts, and Bayes' theorem in Python. |
| **2** | `03`, `04` | Parse `FASTA`, `FASTQ`, `GFF3`, `VCF`, and `PDB` without off-by-one coordinate bugs; compute $k$-mer spectra, CpG ratios, and 6-frame ORFs. |
| **3** | `05`, `06` | Code Needleman-Wunsch and Smith-Waterman dynamic programming matrices; scan genomes with log-odds PWMs and control FDR. |
| **4** | `07`, `08` | Diagnose `FASTQ` Phred decay, model sequencing coverage, compute contig `N50`, and classify synonymous/missense/nonsense variants. |
| **5** | `09`, `10` | Normalize bulk RNA-seq (`CPM`, `TPM`, size factors), build differential expression volcano plots, and interpret SVD/PCA loadings. |
| **6** | `11`, `19` | Build leakage-safe ML classifiers and complete an end-to-end single-cell RNA-seq workflow (`%MT` QC $\rightarrow$ HVGs $\rightarrow$ PBMC marker DotPlot). |
| **7** | `12`, `15`, `18` | Compute 3D protein contact maps (`1CRN`), interpret AlphaFold `pLDDT`/`PAE`, and reconstruct vertebrate globin phylogeny with UPGMA. |
| **8** | `13`, `14`, `16`, `17` | Run end-to-end DNA workflows, learn Hardy-Weinberg & safe PRS boundaries, and publish your own reproducible capstone project! |

---

## Track B: Software Engineer / ML Scientist Entering Bio-AI (4 Weeks)

*Designed for programmers and ML researchers who already know Python, linear algebra, and supervised ML, and need deep biological mental models + domain pitfalls.*

- **Week 1 — Biological Molecules, Coordinates & Sequence Algorithms:** Modules `00`, `02`, `03`, `04`, `05`
  - *Focus:* Antiparallel strands, reading frames, 0-based BED vs 1-based VCF/GFF3 indexing, affine-gap sequence alignment.
- **Week 2 — Statistical Genomics, NGS Noise & Multiple Testing:** Modules `06`, `07`, `08`, `14`
  - *Focus:* PWMs & Shannon bits, Phred base-call error physics, coverage Poisson dropout, variant calling hypotheses.
- **Week 3 — Bulk & Single-Cell Omics + Leakage-Safe Bio-ML:** Modules `09`, `10`, `11`, `19`
  - *Focus:* Composition bias (median-of-ratios vs CPM), batch confounding in PCA, patient-level data leakage, single-cell sparsity & pseudoreplication.
- **Week 4 — Structural Biology AI, Evolution & Human Genetics:** Modules `12`, `15`, `18`, `17`, `16`
  - *Focus:* $C_\alpha$ contact maps, MSA co-evolutionary signal in AlphaFold2/3, orthologs vs paralogs, Hardy-Weinberg artifacts, and PRS calibration limits.

---

## Track C: Wet-Lab Biologist / Clinician Learning Computational Genomics (6 Weeks)

*Designed for bench scientists, graduate students, and clinicians transitioning from spreadsheets/GUI tools to reproducible Python workflows.*

- **Week 1 — Python & Quantitative Toolkit:** Modules `00`, `01`, `02`
- **Week 2 — Genomic Files & Sequence Inspection:** Modules `03`, `04`, `06`
- **Week 3 — Sequencing QC, Variants & DNA Workflows:** Modules `07`, `08`, `14`
- **Week 4 — Bulk RNA-seq & Multivariate Design Discipline:** Modules `09`, `10`
- **Week 5 — Single-Cell Transcriptomics & 3D Proteins/AlphaFold:** Modules `19`, `12`, `15`
- **Week 6 — Phylogenetics, Clinical Genetics Boundaries & Reproducibility:** Modules `18`, `17`, `13`, `16`

---

## Five Habits That Accelerate Learning

1. **Predict before executing:** Before pressing `Shift+Enter` on a plot cell, predict what the x-axis, y-axis, and shape should look like.
2. **Write the Two-Sentence Caption:** After every figure, write:
   - *Sentence 1:* What quantitative pattern the figure shows.
   - *Sentence 2:* What biological or technical caveat prevents over-interpreting it.
3. **Break one parameter intentionally:** Change `k = 4` to `k = 9`, gap penalty `-2` to `-10`, or `%MT < 20` to `%MT < 80`, and watch how downstream conclusions change.
4. **Attempt every Checkpoint before opening `<details>`:** Struggle for 3 minutes first—active retrieval cements concepts 3x faster than passive reading.
5. **Inspect real files with the CLI:** Run `bioinfo-course inspect <path>` on new FASTA, FASTQ, VCF, GFF3, and PDB files you download from public archives.
