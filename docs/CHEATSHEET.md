# Bioinformatics Cheat Sheet: Formats, Coordinates, Equations & CLI Tools

Keep this single-page technical reference open while working through modules or real datasets.

---

## 1. Genomic Coordinate Systems (Avoid Off-By-One Bugs!)

| System | First Base | Interval `[start, end]` | Length Formula | Python Slice `seq[...]` | Formats Using It |
|---|---:|---|---|---|---|
| **1-based closed** | `1` | Both endpoints included | `end - start + 1` | `seq[start - 1 : end]` | `GFF3`, `GTF`, `VCF`, `SAM`, `GenBank`, IGV/Ensembl UI |
| **0-based half-open** | `0` | `start` included, `end` excluded | `end - start` | `seq[start : end]` | `BED`, `BAM` (binary), UCSC internal tables, Python/Rust |

**Quick conversion for a single base at 1-based position `P`:**
- `1-based closed`: `[P, P]`
- `0-based half-open (BED)`: `[P - 1, P)`

---

## 2. Core Biological File Formats at a Glance

| Extension | Stores | Structure / Key Rules |
|---|---|---|
| `.fasta` / `.fa` / `.faa` | Nucleotide or protein sequences | `>header` line followed by wrapped sequence lines (`ACGTN` or 20 amino acids). |
| `.fastq` / `.fq` | Sequencing reads + base qualities | Strict **4 lines per read**: `@id`, `SEQUENCE`, `+`, `ASCII_PHRED33_QUALITY`. |
| `.gff3` / `.gtf` | Gene, exon, CDS annotations | 9 tab-separated columns (`seqid`, `source`, `type`, `start`, `end`, `score`, `strand`, `phase`, `attributes`). `1-based closed`. |
| `.bed` | Genomic intervals / peaks | Tab-separated: `chrom`, `chromStart`, `chromEnd` (+ optional name, score, strand). `0-based half-open`. |
| `.sam` / `.bam` / `.cram` | Aligned reads against a reference | Header (`@HD`, `@SQ`, `@RG`) + 11 mandatory alignment columns (`QNAME`, `FLAG`, `RNAME`, `POS`, `MAPQ`, `CIGAR`, ...). `.bam`/`.cram` are compressed/indexed. |
| `.vcf` / `.vcf.gz` | Genetic variants & sample genotypes | Meta lines (`##`), header (`#CHROM POS ID REF ALT QUAL FILTER INFO FORMAT samples...`), `1-based`. |
| `.pdb` / `.cif` (`.mmcif`) | 3D atomic coordinates of biomolecules | `ATOM`/`HETATM` records with $(x, y, z)$ in Ångströms ($\text{\AA}$), occupancy, and B-factor (or AlphaFold `pLDDT`). |
| `.h5ad` / `.mtx` | Single-cell count matrices | `AnnData` HDF5 container (`X`: cells $\times$ genes sparse matrix, `obs`: cell metadata, `var`: gene metadata, `obsm`: PCA/UMAP). |

---

## 3. FASTQ Phred+33 Quality Table

$$Q = -10 \log_{10}(P_{\text{error}}) \quad \Longleftrightarrow \quad P_{\text{error}} = 10^{-Q/10}, \qquad \text{ASCII} = \text{chr}(Q + 33)$$

| Phred `Q` | ASCII (`+33`) | Error Probability ($P_{\text{err}}$) | Base Call Accuracy | Typical Interpretation |
|---:|:---:|---:|---:|---|
| `10` | `+` | `1 in 10` (`0.10`) | `90.0%` | Low quality (trim or mask) |
| `20` | `5` | `1 in 100` (`0.01`) | `99.0%` | Acceptable trimming floor |
| `30` | `?` | `1 in 1,000` (`0.001`) | `99.9%` | Standard high-quality benchmark (`Q30`) |
| `40` | `I` | `1 in 10,000` (`0.0001`) | `99.99%` | Very high confidence |

---

## 4. Essential Mathematical Formulas

- **GC Fraction:** $\text{GC} = \frac{N_G + N_C}{N_A + N_C + N_G + N_T}$
- **CpG Observed / Expected:** $\text{CpG}_{O/E} = \frac{f(\text{CG})}{f(\text{C}) \cdot f(\text{G})}$
- **PWM Log-Odds Score:** $S(w_1 \dots w_L) = \sum_{j=1}^L \log_2 \frac{p_{w_j, j}}{q_{w_j}}$
- **Motif Shannon Information (DNA, max 2 bits):** $I_j = 2 + \sum_{b \in \{A,C,G,T\}} p_{b,j} \log_2 p_{b,j}$
- **Lander-Waterman Mean Coverage & Zero-Coverage Fraction:** $C = \frac{N_{\text{reads}} \cdot L_{\text{read}}}{G}, \quad P(\text{depth}=0) = e^{-C}$
- **Counts Per Million (CPM):** $\text{CPM}_{g,s} = \frac{x_{g,s}}{\sum_{g'} x_{g',s}} \times 10^6$
- **Transcripts Per Million (TPM):** $r_{g,s} = \frac{x_{g,s}}{L_g / 10^3}, \quad \text{TPM}_{g,s} = \frac{r_{g,s}}{\sum_{g'} r_{g',s}} \times 10^6$
- **Single-Cell `log1p(CP10K)`:** $y_{c,g} = \ln\left(1 + 10^4 \cdot \frac{x_{c,g}}{\sum_{g'} x_{c,g'}}\right)$
- **Benjamini-Hochberg FDR ($m$ tests, sorted $p_{(1)} \le \dots \le p_{(m)}$):** $q_{(i)} = \min_{k \ge i}\left(1,\; \frac{m}{k} p_{(k)}\right)$
- **Jukes-Cantor Nucleotide Evolutionary Distance:** $d_{\text{JC}} = -\frac{3}{4}\ln\left(1 - \frac{4}{3}p\right)$
- **Kimura Protein Evolutionary Distance:** $d_{\text{Kimura}} = -\ln\left(1 - p - 0.2 p^2\right)$
- **Hardy-Weinberg Equilibrium:** $p^2 + 2pq + q^2 = 1$
- **Polygenic Risk Score:** $\text{PRS}_i = \sum_{m=1}^M \beta_m G_{i,m}$

---

## 5. Mapping Course Algorithms to Production Open-Source Tools

| Task Taught in `bioinfo_course` | Industry-Standard Production Tools |
|---|---|
| `read_fastq`, `phred_scores`, end trimming | `FastQC`, `MultiQC`, `fastp`, `Cutadapt` |
| `needleman_wunsch`, `smith_waterman` | `minimap2`, `BWA-MEM2`, `Bowtie2`, `BLAST+`, `MMseqs2`, `DIAMOND` |
| `parse_vcf`, genotype/depth filtering, SNV impact | `BCFtools`, `GATK`, `DeepVariant`, `FreeBayes`, `Ensembl VEP`, `SnpEff` |
| `cpm`, `tpm`, `median_of_ratios_size_factors`, volcano DE | `Salmon`, `kallisto`, `STAR`, `DESeq2`, `edgeR`, `limma-voom`, `PyDESeq2` |
| `single_cell_qc_metrics`, `sc_normalize_log1p`, `rank_marker_genes` | `Scanpy`, `AnnData`, `Seurat`, `scvi-tools`, `Cell Ranger`, `STARsolo` |
| `pdb_atoms`, `pairwise_distances`, contact maps | `Biopython Bio.PDB`, `Gemmi`, `Mol*`, `PyMOL`, `ChimeraX`, `AlphaFold DB`, `ColabFold`, `Foldseek` |
| `evolutionary_distance_matrix`, `upgma_tree` | `MAFFT`, `MUSCLE`, `IQ-TREE 2`, `RAxML-ng`, `BEAST 2`, `Nextstrain` |
| `Makefile` + `scripts/` automation | `Nextflow` (`nf-core`), `Snakemake`, `Docker` / `Apptainer`, `Conda` / `Pixi` |
