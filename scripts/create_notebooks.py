from __future__ import annotations

from pathlib import Path

import nbformat as nbf


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = ROOT / "notebooks"


PREAMBLE = r"""
from pathlib import Path
import subprocess
import sys

ROOT = Path.cwd()
if not (ROOT / "data").exists() and (ROOT.parent / "data").exists():
    ROOT = ROOT.parent

# Zero-install Google Colab / cloud notebook bootstrap
if not (ROOT / "data").exists():
    repo_dir = Path("/tmp/open-bioinformatics")
    if not (repo_dir / "data").exists():
        print("Cloud environment detected — cloning Open Bioinformatics dataset & toolkit...")
        subprocess.run(
            [
                "git", "clone", "--depth", "1",
                "https://github.com/tejovardhan-makineni/bioinformatics.git",
                str(repo_dir),
            ],
            check=True,
        )
    ROOT = repo_dir

if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

DATA = ROOT / "data"
RAW = DATA / "raw"
DERIVED = DATA / "derived"
PROCESSED = DATA / "processed"
FIGURES = ROOT / "figures"
FIGURES.mkdir(exist_ok=True)

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from bioinfo_course import utils as bu

plt.rcParams["figure.figsize"] = (8, 4.8)
plt.rcParams["axes.grid"] = True
pd.set_option("display.max_columns", 40)

print(f"Toolkit ready | Data available: {DATA.exists()} | Modules found: {len(list((ROOT / 'notebooks').glob('*.ipynb')))}")
"""


def md(text: str):
    return nbf.v4.new_markdown_cell(text.strip())


def code(text: str):
    return nbf.v4.new_code_cell(text.strip())


def notebook(title: str, cells: list):
    nb = nbf.v4.new_notebook()
    nb["metadata"] = {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "pygments_lexer": "ipython3"},
    }
    nb.cells = [md(f"# {title}")] + cells
    return nb


def common_setup_cells():
    return [
        md(
            """
## Setup

Run this cell at the top of each notebook. It finds the course root, imports the
small helper library in `src/bioinfo_course`, and sets a consistent plotting style.
"""
        ),
        code(PREAMBLE),
    ]


def write(name: str, nb) -> None:
    NOTEBOOKS.mkdir(exist_ok=True)
    path = NOTEBOOKS / name
    nbf.write(nb, path)
    print(f"wrote {path.relative_to(ROOT)}")


def nb00():
    cells = [
        md(
            """
## What this course is

Bioinformatics is the craft of turning biological measurements into biological
evidence. You will use code, statistics, and domain knowledge together:

1. Biology tells you what the molecules mean.
2. Computing lets you inspect data at genome scale.
3. Statistics helps you decide what is signal, what is noise, and what would replicate.

This course is intentionally practical. Every module has concepts, math, code,
visualization, professional habits, and a checkpoint exercise.
"""
        ),
        *common_setup_cells(),
        md(
            """
## Course map

The notebooks are numbered so you can move from zero to a professional workflow:

| Stage | Notebooks | You learn |
|---|---:|---|
| Foundations | 00–02 | Scientific method, Python, probability, Bayes, molecular biology |
| Formats & Sequence Analysis | 03–06 | FASTA/FASTQ/VCF/PDB/GFF3, coordinates, k-mers, CpG, ORFs, NW/SW alignment, PWMs, FDR |
| Genomics & Variants | 07–08 | Sequencing reads, Phred QC, coverage models, assembly N50, VCF variant annotation |
| Transcriptomics & ML | 09–11, 19 | Bulk RNA-seq normalization & DE, SVD/PCA, clustering, leakage-safe ML, single-cell RNA-seq |
| Structure, AI & Evolution | 12, 15, 18 | 3D protein coordinates, contact maps, AlphaFold2/3, molecular evolution & UPGMA phylogenetics |
| Reproducibility, Workflows & Genetics | 13–14, 16–17 | Reproducible capstone, end-to-end DNA workflows, OSS ecosystem, Hardy-Weinberg & safe PRS |

### Choose a self-study track

- **Complete Beginner (8 weeks):** Work sequentially `00` → `19` (2–3 modules/week).
- **Software / ML Engineer entering Bio-AI (4 weeks):** `00`, `02`, `03`, `05`, `06`, `09`–`12`, `15`, `18`, `19`.
- **Biologist / Clinician learning Computational Genomics (6 weeks):** `00`, `01`, `03`, `04`, `07`–`10`, `13`, `14`, `17`, `19`.

You do not need to memorize everything. Professionals know how to ask a precise
question, inspect assumptions, run reproducible code, and communicate uncertainty.
"""
        ),
        code(
            """
manifest = pd.read_csv(DATA / "course_data_manifest.csv")
manifest.head(12)
"""
        ),
        code(
            """
print("Notebook count:", len(list((ROOT / "notebooks").glob("*.ipynb"))))
print("Data files:")
for path in sorted(DATA.glob("**/*")):
    if path.is_file():
        size_kb = path.stat().st_size / 1024
        print(f"{path.relative_to(ROOT)}  {size_kb:,.1f} KB")
"""
        ),
        md(
            """
## How to study each notebook

Use this loop:

1. Read the biological question first.
2. Predict what the data should look like.
3. Run the code.
4. Explain the plot in one sentence.
5. Change one parameter and observe what breaks or changes.
6. Write down a professional caveat.

That loop is more important than moving quickly. Bioinformatics rewards patient
inspection.
"""
        ),
        md(
            """
## What "professional" means here

A professional bioinformatician can:

1. Track data provenance.
2. Read common biological file formats.
3. Choose statistics that match the experimental design.
4. Make diagnostic plots before final plots.
5. Automate analyses without hiding assumptions.
6. Communicate methods, limitations, and next steps clearly.

By the end you will build a reproducible multi-modal portfolio analysis in module `13` and extend into phylogenetics (`18`) and single-cell transcriptomics (`19`).

## Checkpoint

Inspect the `manifest` table printed above and answer:

1. What is the difference between `data/raw`, `data/processed`, and `data/derived`?
2. Why should raw files downloaded from NCBI, UniProt, or GEO never be overwritten in place?

<details>
<summary><strong>Reference Solution</strong></summary>

1. `data/raw` holds unmodified upstream files from public archives (NCBI, UniProt, RCSB PDB, UCI, GEO); `data/processed` holds cleaned tabular summaries parsed from raw files; `data/derived` holds deterministic synthetic teaching datasets (e.g., simulated reads, toy VCFs, single-cell panels) generated by code.
2. Keeping `data/raw` immutable preserves **data provenance**: if a bug is discovered in filtering or normalization, you can rebuild `processed/` from the exact original archive files and verify their SHA-256 checksums.
</details>
"""
        ),
    ]
    return notebook("00 - Course Orientation", cells)


def nb01():
    cells = [
        md(
            """
## Learning goals

Bioinformatics code is often ordinary data science applied to unusual data.
This notebook builds the habits you will reuse constantly:

1. Represent biological records as strings, lists, dictionaries, arrays, and tables.
2. Use vectorized math for counts, rates, logs, and probabilities.
3. Make plots that reveal distributions, outliers, and scale.
4. Understand the math behind a few core ideas: mean, variance, probability,
   log transforms, Bayes' rule, and multiple comparisons.
"""
        ),
        *common_setup_cells(),
        md(
            """
## Python objects as biological objects

A DNA sequence can be a string. A FASTA file can become a dictionary. A count
matrix can become a `pandas.DataFrame`. A set of measurements can become a
`numpy` array.
"""
        ),
        code(
            """
dna = "ATGCGTAACGTTAG"
sample = {
    "sample_id": "learner_001",
    "organism": "synthetic example",
    "sequence": dna,
}

print("Sequence:", sample["sequence"])
print("Length:", len(sample["sequence"]))
print("First codon:", sample["sequence"][:3])
"""
        ),
        md(
            """
## Counting and rates

Raw counts are useful, but biology usually needs rates:

\\[
GC = \\frac{G + C}{A + C + G + T}
\\]

Rates let you compare sequences of different lengths.
"""
        ),
        code(
            """
counts = bu.nucleotide_counts(dna)
freq = counts / counts.loc[["A", "C", "G", "T"]].sum()
pd.DataFrame({"count": counts, "frequency": freq})
"""
        ),
        md(
            """
## Arrays and vectorized thinking

Sequencing and expression experiments produce thousands to millions of numbers.
Loops are fine for learning; vectorized arrays are how most numerical Python code
gets work done.
"""
        ),
        code(
            """
rng = np.random.default_rng(7)
gene_counts = rng.poisson(lam=[20, 50, 100, 500, 1000], size=(8, 5))
gene_counts = pd.DataFrame(
    gene_counts,
    columns=["gene_A", "gene_B", "gene_C", "gene_D", "gene_E"],
    index=[f"sample_{i+1}" for i in range(8)],
)
gene_counts
"""
        ),
        code(
            """
library_size = gene_counts.sum(axis=1)
cpm = gene_counts.div(library_size, axis=0) * 1_000_000
pd.DataFrame({"library_size": library_size, "gene_E_cpm": cpm["gene_E"].round(1)})
"""
        ),
        md(
            """
## Why logs appear everywhere

Biological abundance often spans orders of magnitude. A log transform makes
multiplicative differences easier to see:

\\[
\\log_2(8) - \\log_2(2) = 2
\\]

That difference means an expression value is four times larger.
"""
        ),
        code(
            """
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
gene_counts.sum().plot(kind="bar", ax=axes[0], title="Raw totals")
np.log2(gene_counts.sum() + 1).plot(kind="bar", ax=axes[1], title="log2(total + 1)")
axes[0].set_ylabel("counts")
axes[1].set_ylabel("log2 counts")
plt.tight_layout()
"""
        ),
        md(
            """
## Probability: binomial and Poisson intuition

If a read has probability `p` of containing an error at one base, the number of
errors in `n` bases is roughly binomial. When events are rare and opportunities
are many, the Poisson distribution is often a useful approximation.

The Poisson mean `lambda` is both the expected count and the variance:

\\[
P(X=k) = \\frac{e^{-\\lambda}\\lambda^k}{k!}
\\]
"""
        ),
        code(
            """
from scipy.stats import poisson

k = np.arange(0, 20)
for lam in [1, 3, 8]:
    plt.plot(k, poisson.pmf(k, lam), marker="o", label=f"lambda={lam}")
plt.xlabel("count")
plt.ylabel("probability")
plt.title("Poisson distributions")
plt.legend()
"""
        ),
        md(
            """
## Bayes' rule in diagnostic thinking

Many bioinformatics tasks combine evidence with a prior belief:

\\[
P(H \\mid D) = \\frac{P(D \\mid H)P(H)}{P(D)}
\\]

Example: a variant caller reports a likely mutation. The posterior probability
depends on the evidence and how plausible the mutation was before seeing the
reads.
"""
        ),
        code(
            """
prior_variant = 0.001
sensitivity = 0.99
false_positive_rate = 0.02

posterior = (sensitivity * prior_variant) / (
    sensitivity * prior_variant + false_positive_rate * (1 - prior_variant)
)
print(f"Posterior probability of a real variant: {posterior:.3f}")
"""
        ),
        md(
            """
## Checkpoint

Change the prior probability above from `0.001` to `0.01` and `0.1`.
Write one sentence explaining why rare-event analysis can be hard even with a
good test.

<details>
<summary><strong>Reference Solution</strong></summary>

- At prior `0.001`, posterior is only `~0.047` (4.7%) because the `2%` false-positive rate across `99.9%` non-variant sites produces ~20x more false alarms than true variants!
- At prior `0.01`, posterior rises to `~0.333` (33.3%); at prior `0.10`, posterior reaches `~0.846` (84.6%).
- **Takeaway:** In genome-wide variant calling ($3 \\times 10^9$ human bases, where true de novo mutations occur at $\\sim 10^{-8}$ per base), even a 99.9% accurate base caller requires high read depth, strand confirmation, and strict quality filtering to overcome the low prior probability.
</details>
"""
        ),
    ]
    return notebook("01 - Python, Math, and Data Foundations", cells)


def nb02():
    cells = [
        md(
            """
## Learning goals

This notebook starts from molecular biology basics:

1. DNA, RNA, and protein as information-bearing polymers.
2. The central dogma: DNA -> RNA -> protein.
3. Genes, genomes, coding sequence, codons, and reading frames.
4. How a reference genome becomes something you can compute over.
"""
        ),
        *common_setup_cells(),
        md(
            """
## DNA as a string with chemistry behind it

DNA has four common bases: A, C, G, and T. A pairs with T; C pairs with G. The
two strands are antiparallel, so the reverse complement matters whenever you are
thinking about the opposite strand.
"""
        ),
        code(
            """
seq = "ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG"
print("DNA:               ", seq)
print("Reverse complement:", bu.reverse_complement(seq))
print("RNA transcript:    ", bu.transcribe(seq))
print("Protein:           ", bu.translate(seq))
"""
        ),
        md(
            """
## Reading frames

Codons are read in groups of three. The same DNA can imply different amino acid
strings depending on where translation starts.
"""
        ),
        code(
            """
for frame in range(3):
    print(f"frame {frame}:", bu.translate(seq, frame=frame))
"""
        ),
        md(
            """
## Load a real reference genome

The course data includes the SARS-CoV-2 reference genome `NC_045512.2`, downloaded
from NCBI. It is small enough to inspect in a notebook but real enough to carry
annotations, genes, and sequence composition.
"""
        ),
        code(
            """
header, genome = bu.first_fasta(RAW / "genomes/sars_cov_2_nc_045512.fasta")
print(header)
print("Genome length:", len(genome))
print("First 80 bases:", genome[:80])
"""
        ),
        code(
            """
composition = bu.nucleotide_counts(genome)
composition.to_frame().assign(frequency=lambda d: d["count"] / d["count"].sum())
"""
        ),
        code(
            """
composition.loc[list("ACGT")].plot(kind="bar", title="SARS-CoV-2 nucleotide counts")
plt.ylabel("bases")
plt.xticks(rotation=0)
"""
        ),
        md(
            """
## GC content

GC content is not just trivia. It influences melting temperature, sequencing
bias, PCR behavior, genome evolution, and annotation features.
"""
        ),
        code(
            """
print(f"Genome-wide GC fraction: {bu.gc_fraction(genome):.3f}")
windows = bu.gc_windows(genome, window=1000, step=250)
windows.head()
"""
        ),
        code(
            """
plt.plot(windows["start"], windows["gc"], lw=1.5)
plt.axhline(bu.gc_fraction(genome), color="black", ls="--", label="genome mean")
plt.xlabel("Genome position")
plt.ylabel("GC fraction in 1 kb window")
plt.title("Local GC variation")
plt.legend()
"""
        ),
        md(
            """
## Professional caveat

A reference genome is not "the organism." It is a representative coordinate
system. Real samples have variants, missing regions, contaminants, sequencing
errors, and sometimes biology that the reference does not capture.
"""
        ),
        md(
            """
## Checkpoint

Use the GC plot to find one region that is above the genome average. In one
sentence, explain why local GC content might matter for sequencing or PCR.

<details>
<summary><strong>Reference Solution</strong></summary>

- Several 1 kb windows near the `5'` leader/ORF1a and `3'` structural-gene region (`26,000–29,500 bp`, encoding M and N proteins) climb above `0.42–0.45` compared with the `0.380` genome mean.
- **Why it matters:** G-C base pairs form **three** hydrogen bonds (versus **two** for A-T), raising DNA melting temperature ($T_m$); extreme GC-high or GC-low windows cause uneven PCR amplification and coverage dropouts during Illumina sequencing.
</details>
"""
        ),
    ]
    return notebook("02 - Molecular Biology from Zero", cells)


def nb03():
    cells = [
        md(
            """
## Learning goals

Professional bioinformatics starts with knowing what kind of file you have.
This notebook introduces common file formats:

1. FASTA for sequences.
2. FASTQ for reads plus quality scores.
3. GenBank/GFF/GTF for annotation.
4. VCF for variants.
5. PDB for structures.
"""
        ),
        *common_setup_cells(),
        md(
            """
## FASTA

FASTA is a header line beginning with `>` followed by sequence lines. It is
minimal, flexible, and common.
"""
        ),
        code(
            """
records = bu.read_fasta(RAW / "proteins/uniprot_P69905_HBA_HUMAN.fasta")
for header, sequence in records.items():
    print(header)
    print(sequence[:60], "...", len(sequence), "aa")
"""
        ),
        md(
            """
## FASTQ

FASTQ stores reads in four-line records:

1. read identifier
2. sequence
3. plus line
4. ASCII-encoded quality string

Phred quality is:

\\[
Q = -10\\log_{10}(P(error))
\\]
"""
        ),
        code(
            """
reads = bu.read_fastq(DERIVED / "simulated_sars_reads.fastq", limit=5)
reads.assign(mean_q=reads["quality"].map(bu.mean_read_quality))
"""
        ),
        code(
            """
example_q = reads.loc[0, "quality"]
scores = bu.phred_scores(example_q)
plt.plot(scores, marker="o", ms=3)
plt.ylim(0, 42)
plt.xlabel("Base position")
plt.ylabel("Phred quality")
plt.title("Quality profile for one read")
"""
        ),
        md(
            """
## Annotation: GenBank and GFF3

GenBank is rich and human-readable. GFF3 is tabular and easy to join with other
tables. The downloader created a small GFF3 from the SARS-CoV-2 GenBank record.
"""
        ),
        code(
            """
gff = bu.parse_gff3(DERIVED / "sars_cov_2_annotations.gff3")
gff.head(10)
"""
        ),
        code(
            """
features = gff["feature"].value_counts()
features.plot(kind="bar", title="Annotation feature types")
plt.ylabel("count")
plt.xticks(rotation=30, ha="right")
"""
        ),
        md(
            """
## Variants: VCF

VCF is a coordinate-based variant table. Even a tiny VCF contains several ideas:
chromosome, position, reference allele, alternate allele, quality, filters, and
sample genotype fields.
"""
        ),
        code(
            """
vcf = bu.parse_vcf(DERIVED / "toy_variants.vcf")
vcf.head()
"""
        ),
        md(
            """
## Structures: PDB

Protein structure files describe atoms in 3D space. Later we will use the PDB
coordinates to compute distances and a contact map.
"""
        ),
        code(
            """
atoms = bu.pdb_atoms(RAW / "structures/1crn.pdb")
atoms.head()
"""
        ),
        md(
            """
## Professional habit: inspect before analyzing

Before trusting an analysis, inspect:

1. File size and provenance.
2. Number of records.
3. Column names.
4. Missing values.
5. Coordinate conventions: 0-based or 1-based, inclusive or half-open.
6. Reference version.
"""
        ),
        code(
            """
summary = pd.DataFrame(
    [
        {"file": path.relative_to(ROOT), "size_kb": path.stat().st_size / 1024}
        for path in sorted(DATA.glob("**/*"))
        if path.is_file()
    ]
)
summary.head(20)
"""
        ),
        md(
            """
## Coordinate systems: the #1 source of off-by-one bugs

Bioinformatics formats divide into two indexing families:

| System | First base | Interval `[start, end]` meaning | Formats & tools |
|---|---:|---|---|
| **1-based closed** | `1` | Includes both `start` and `end` (`length = end - start + 1`) | GFF3, GTF, VCF, SAM, GenBank, Ensembl/IGV UI |
| **0-based half-open** | `0` | Includes `start`, excludes `end` (`length = end - start`) | Python slices, BED, BAM binary, UCSC tables |

To slice a 1-based closed `[start, end]` GFF3 feature out of a Python string `genome`, always use `genome[start - 1 : end]`.
"""
        ),
        code(
            """
_, genome = bu.first_fasta(RAW / "genomes/sars_cov_2_nc_045512.fasta")
spike = gff[(gff["feature"] == "CDS") & (gff["name"] == "S")].iloc[0]
spike_dna = genome[spike["start"] - 1 : spike["end"]]
print(f"GFF3 Spike CDS: {spike['start']}..{spike['end']} ({len(spike_dna)} bp)")
print("First 3 codons:", spike_dna[:9], "-> AA:", bu.translate(spike_dna[:9]))
print("Last  codon   :", spike_dna[-3:], "-> AA:", bu.translate(spike_dna[-3:]))
"""
        ),
        md(
            """
## Checkpoint

Convert the 1-based closed GFF3 interval `start = 21563, end = 25384` (SARS-CoV-2 Spike CDS) into a **0-based half-open BED interval**, and verify that both representations yield the exact same sequence length.

<details>
<summary><strong>Reference Solution</strong></summary>

- **1-based closed (GFF3/VCF):** `[21563, 25384]` $\\rightarrow$ length $= 25384 - 21563 + 1 = 3822\\text{ bp}$ ($1273\\text{ aa} + 1\\text{ stop codon}$).
- **0-based half-open (BED/Python):** `[21562, 25384)` (`bed_start = gff_start - 1`, `bed_end = gff_end`) $\\rightarrow$ length $= 25384 - 21562 = 3822\\text{ bp}$.
</details>
"""
        ),
    ]
    return notebook("03 - Sequence Formats and Biological Databases", cells)


def nb04():
    cells = [
        md(
            """
## Learning goals

This notebook turns a genome into numerical features:

1. GC windows and compositional bias.
2. k-mer counting.
3. CpG depletion.
4. Open reading frames.
5. Annotation-aware sequence questions.
"""
        ),
        *common_setup_cells(),
        code(
            """
header, genome = bu.first_fasta(RAW / "genomes/sars_cov_2_nc_045512.fasta")
gff = bu.parse_gff3(DERIVED / "sars_cov_2_annotations.gff3")
print(header)
print(len(genome), "bases")
"""
        ),
        md(
            """
## k-mers

A k-mer is a sequence word of length `k`. Many algorithms reduce sequences to
k-mer counts because exact words are fast to count and compare.
"""
        ),
        code(
            """
k = 4
counts = bu.kmer_counts(genome, k)
top = pd.Series(counts).sort_values(ascending=False).head(15)
top
"""
        ),
        code(
            """
top.sort_values().plot(kind="barh", title="Most common 4-mers")
plt.xlabel("count")
"""
        ),
        md(
            """
## Expected versus observed k-mers

One simple null model says bases are independent. Under that model:

\\[
E[CG] \\approx P(C)P(G)(L-1)
\\]

Real genomes are not independent strings, so deviations are biologically useful.
"""
        ),
        code(
            """
base_freq = bu.nucleotide_counts(genome).loc[list("ACGT")] / len(genome)
observed_cg = bu.kmer_counts(genome, 2)["CG"]
expected_cg = base_freq["C"] * base_freq["G"] * (len(genome) - 1)
print(f"Observed CG: {observed_cg:,.0f}")
print(f"Expected CG under independence: {expected_cg:,.1f}")
print(f"Observed / expected (helper bu.cpg_oe_ratio): {bu.cpg_oe_ratio(genome):.3f}")
print(f"Genome Shannon entropy (max 2.000 bits)    : {bu.shannon_entropy(genome):.3f} bits")
"""
        ),
        md(
            """
> **Biological insight — Why is CpG so depleted in SARS-CoV-2 (`O/E ≈ 0.41`)?**
> Vertebrate cells express **ZAP (Zinc-finger Antiviral Protein)**, an innate immune sensor that binds CpG-rich viral RNA and targets it for degradation. Many vertebrate RNA viruses evolve strong CpG suppression to mimic host mRNAs and evade ZAP!
"""
        ),
        md(
            """
## ORFs: open reading frames

An ORF is a stretch that can be translated without encountering a stop codon.
In real annotation, start context, evidence, conservation, and experiments also
matter. But ORF scanning is a useful first computational idea.
"""
        ),
        code(
            """
orfs = bu.find_orfs(genome, min_aa=80)
orfs.head(12)
"""
        ),
        code(
            """
orfs["aa_length"].head(20).sort_values().plot(kind="barh", title="Largest predicted ORFs")
plt.xlabel("amino acids")
"""
        ),
        md(
            """
## Connect sequence features to annotation

Annotation turns coordinates into named biology. Here we ask where annotated
coding sequences sit along the genome.
"""
        ),
        code(
            """
cds = gff[gff["feature"] == "CDS"].copy()
cds["length"] = cds["end"] - cds["start"] + 1
cds[["name", "product", "start", "end", "strand", "length"]].head(15)
"""
        ),
        code(
            """
fig, ax = plt.subplots(figsize=(10, 3))
for _, row in cds.iterrows():
    ax.plot([row["start"], row["end"]], [1, 1], lw=6)
    label = row["name"][:12]
    ax.text((row["start"] + row["end"]) / 2, 1.05, label, ha="center", va="bottom", fontsize=8, rotation=30)
ax.set_ylim(0.8, 1.5)
ax.set_yticks([])
ax.set_xlabel("Genome coordinate")
ax.set_title("Annotated coding features")
"""
        ),
        md(
            """
## Checkpoint

Change `k = 4` to `k = 5` or `k = 6`. What happens to the most common words?
Why do longer exact words usually have smaller counts?

<details>
<summary><strong>Reference Solution</strong></summary>

- There are $4^k$ possible DNA words of length $k$ ($256$ for $k=4$, $1{,}024$ for $k=5$, $4{,}096$ for $k=6$). Because the $29{,}903\\text{ bp}$ genome has roughly $L \\approx 29{,}900$ windows, the average expected count per $k$-mer drops by $\\sim 4\\times$ each time $k$ increases by 1 (from $\\sim 117$ at $k=4$ to $\\sim 7.3$ at $k=6$).
- A/T-rich words (`AAAA`, `TTTT`, `ATTA`) remain among the most frequent because SARS-CoV-2 is `~62%` A+T.
</details>
"""
        ),
    ]
    return notebook("04 - DNA Sequence Analysis: k-mers, GC, and ORFs", cells)


def nb05():
    cells = [
        md(
            """
## Learning goals

Alignment is one of the core algorithms of bioinformatics. You will learn:

1. Why alignment needs a scoring model.
2. Global alignment with Needleman-Wunsch.
3. Local alignment with Smith-Waterman.
4. How dynamic programming avoids brute force.
5. How alignment scores become biological evidence.
"""
        ),
        *common_setup_cells(),
        md(
            """
## The alignment problem

Given two sequences, we want to place gaps so related characters line up. The
score encodes our assumptions:

1. match reward
2. mismatch penalty
3. gap penalty

No scoring system is universally correct. A scoring system is a biological model.
"""
        ),
        code(
            """
seq_a = "GATTACA"
seq_b = "GCATGCU".replace("U", "T")
result = bu.needleman_wunsch(seq_a, seq_b, match=1, mismatch=-1, gap=-2)
print("Score:", result["score"])
print(result["alignment"][0])
print(result["alignment"][1])
"""
        ),
        md(
            """
## Dynamic programming recurrence

For global alignment, each matrix cell asks: what is the best score ending here?

\\[
S_{i,j} = \\max
\\begin{cases}
S_{i-1,j-1} + score(x_i, y_j) \\\\
S_{i-1,j} + gap \\\\
S_{i,j-1} + gap
\\end{cases}
\\]

The traceback recovers one optimal path.
"""
        ),
        code(
            """
matrix = result["matrix"]
plt.imshow(matrix, cmap="viridis")
plt.colorbar(label="score")
plt.xticks(range(len(seq_b) + 1), ["-"] + list(seq_b))
plt.yticks(range(len(seq_a) + 1), ["-"] + list(seq_a))
plt.title("Needleman-Wunsch score matrix")
"""
        ),
        md(
            """
## Global versus local alignment

Global alignment tries to align the whole sequence. Local alignment finds the
best matching region. Local alignment is useful when sequences share a domain
but not full-length homology.
"""
        ),
        code(
            """
local = bu.smith_waterman("TTTACCGTAAACCC", "GGACCGTGG", match=2, mismatch=-1, gap=-2)
print("Score:", local["score"])
print(local["alignment"][0])
print(local["alignment"][1])
"""
        ),
        md(
            """
## Align real proteins

We will compare globin-family protein sequences downloaded from UniProt. These
proteins bind oxygen-related molecules and share evolutionary history.
"""
        ),
        code(
            """
proteins = bu.read_fasta(DERIVED / "globin_and_myoglobin_proteins.fasta")
for header, sequence in proteins.items():
    print(header.split()[0], len(sequence))
"""
        ),
        code(
            """
items = list(proteins.items())
names = [header.split("|")[2] if "|" in header else header[:12] for header, _ in items]
dist = pd.DataFrame(index=names, columns=names, dtype=float)
for i, (_, seq1) in enumerate(items):
    for j, (_, seq2) in enumerate(items):
        aln = bu.needleman_wunsch(seq1, seq2, match=1, mismatch=-1, gap=-2)["alignment"]
        dist.iloc[i, j] = 1 - bu.percent_identity(*aln)
dist
"""
        ),
        code(
            """
plt.imshow(dist.astype(float), cmap="magma_r")
plt.colorbar(label="1 - percent identity")
plt.xticks(range(len(names)), names, rotation=35, ha="right")
plt.yticks(range(len(names)), names)
plt.title("Protein distance matrix from global alignments")
"""
        ),
        md(
            """
## Professional caveats

Pairwise alignment is not the same as proving homology. Real analyses use:

1. **Substitution matrices (BLOSUM62, PAM250):** Conservative biochemical replacements (`L <-> I`) are penalized far less than disruptive ones (`L <-> D`), and rare conserved residues (`W <-> W`, `C <-> C`) earn higher match rewards.
2. **Affine gap penalties ($g(L) = g_{\\text{open}} + (L - 1) g_{\\text{ext}}$):** A single 9-base insertion/deletion mutational event is biologically much more plausible than nine independent 1-base indels.
3. **Database search statistics (BLAST E-values):** Expected number of alignments reaching score $S$ purely by chance in a database of size $M \\times N$.

## Checkpoint

Run `bu.smith_waterman` vs `bu.needleman_wunsch` when aligning a short conserved 15-aa motif against a full 154-aa myoglobin sequence (`MYG_HUMAN`). Which algorithm recovers the conserved motif cleanly without penalizing the unaligned flanks, and why?

<details>
<summary><strong>Reference Solution</strong></summary>

- **Smith-Waterman (local alignment)** recovers the 15-aa motif directly with high positive score because its recurrence floors negative cells at `0` ($S_{i,j} = \\max(0, \\dots)$) and starts/ends traceback anywhere in the matrix.
- **Needleman-Wunsch (global alignment)** forces end-to-end alignment across all 154 residues, accumulating `139 x (-2) = -278` in terminal gap penalties that overwhelm the short local match.
</details>
"""
        ),
    ]
    return notebook("05 - Pairwise Alignment and Dynamic Programming", cells)


def nb06():
    cells = [
        md(
            """
## Learning goals

Motifs are recurring sequence patterns with biological meaning. You will learn:

1. Exact motif search.
2. Position weight matrices.
3. Log-odds scoring.
4. Background models.
5. Multiple testing and false discovery rate.
"""
        ),
        *common_setup_cells(),
        code(
            """
_, genome = bu.first_fasta(RAW / "genomes/sars_cov_2_nc_045512.fasta")
"""
        ),
        md(
            """
## Exact motifs

Exact string matching is the simplest motif search. It is useful for restriction
sites, adapters, primer sequences, and known short patterns.
"""
        ),
        code(
            """
motif = "ACGT"
positions = [i + 1 for i in range(len(genome) - len(motif) + 1) if genome[i:i+len(motif)] == motif]
print(f"{motif} occurs {len(positions)} times")
print("First positions:", positions[:10])
"""
        ),
        md(
            """
## Position weight matrices

A motif is often fuzzy: each position has probabilities over A/C/G/T.
We use pseudocounts to avoid zero probabilities.
"""
        ),
        code(
            """
sites = ["ATGCAA", "ATGCTA", "ATGAAA", "ATGCCA", "ATGCGT", "ATGCAA"]
bases = list("ACGT")
pseudocount = 1
counts = pd.DataFrame(pseudocount, index=bases, columns=range(len(sites[0])), dtype=float)
for site in sites:
    for j, base in enumerate(site):
        counts.loc[base, j] += 1
pwm = counts / counts.sum(axis=0)
pwm
"""
        ),
        code(
            """
plt.imshow(pwm, aspect="auto", cmap="Blues")
plt.colorbar(label="probability")
plt.yticks(range(4), bases)
plt.xticks(range(pwm.shape[1]))
plt.xlabel("motif position")
plt.title("Position weight matrix")
"""
        ),
        md(
            """
### Information content and sequence logos

At each motif column $j$, Shannon information content measures how strongly evolution constrains base choice (up to $\\log_2 4 = 2.0\\text{ bits}$ for DNA):

\\[
I_j = 2 + \\sum_{b \\in \\{A,C,G,T\\}} p_{b,j} \\log_2 p_{b,j}
\\]
"""
        ),
        code(
            """
pwm_helper = bu.build_pwm(sites, pseudocount=0.25)
ic_bits = bu.pwm_information_content(pwm_helper)
ic_bits.plot(kind="bar", color="teal", title="Motif conservation (Shannon information per position)")
plt.axhline(2.0, color="black", ls="--", lw=1, label="max = 2.0 bits")
plt.xlabel("motif position")
plt.ylabel("information (bits)")
plt.xticks(rotation=0)
plt.legend()
"""
        ),
        md(
            """
## Log-odds scores

The score compares motif probability to background probability:

\\[
score(s) = \\sum_i \\log_2 \\frac{P(s_i \\mid motif, i)}{P(s_i \\mid background)}
\\]

Positive means "more motif-like than background."
"""
        ),
        code(
            """
background = bu.nucleotide_counts(genome).loc[bases] / len(genome)

def pwm_score(sequence, pwm, background):
    total = 0
    for j, base in enumerate(sequence):
        total += np.log2(pwm.loc[base, j] / background.loc[base])
    return total

example_scores = pd.Series({site: pwm_score(site, pwm, background) for site in sites + ["CCCCCC", "ATGCGG"]})
example_scores.sort_values(ascending=False)
"""
        ),
        code(
            """
motif_len = pwm.shape[1]
scan = []
for i in range(0, len(genome) - motif_len + 1):
    word = genome[i:i+motif_len]
    if set(word) <= set(bases):
        scan.append((i + 1, word, pwm_score(word, pwm, background)))
scan_df = pd.DataFrame(scan, columns=["position", "word", "score"])
scan_df.sort_values("score", ascending=False).head(10)
"""
        ),
        md(
            """
## Multiple testing

If you score thousands of windows, some look good by chance. The
Benjamini-Hochberg procedure controls expected false discovery rate. Here we use
simulated p-values to understand the mechanics before applying real tools.
"""
        ),
        code(
            """
rng = np.random.default_rng(42)
null_p = rng.uniform(size=1000)
signal_p = rng.beta(a=0.3, b=8, size=40)
pvalues = np.concatenate([null_p, signal_p])
qvalues = bu.bh_fdr(pvalues)
print("Discoveries at FDR 0.05:", np.sum(qvalues < 0.05))

plt.hist(pvalues, bins=40)
plt.xlabel("p-value")
plt.ylabel("tests")
plt.title("Mixture of null and signal p-values")
"""
        ),
        md(
            """
## Checkpoint

Change the motif training sites and rerun the scan. Which top genomic words are
stable and which depend on your motif model?

<details>
<summary><strong>Reference Solution</strong></summary>

- Positions with **high information content** (`A-T-G` at positions `0..2`, ~1.7 bits each) strongly penalize mismatches, so top genome hits consistently start with `ATG`.
- Degenerate positions (`position 3–5`, lower bits) tolerate multiple bases (`CAA`, `CTA`, `AAA`), showing how PWMs capture flexible transcription-factor binding specificity that exact regex matching misses.
</details>
"""
        ),
    ]
    return notebook("06 - Motifs, Probability, and Multiple Testing", cells)


def nb07():
    cells = [
        md(
            """
## Learning goals

Next-generation sequencing creates reads, not finished genomes. You will learn:

1. FASTQ quality scores.
2. Per-base and per-read quality control.
3. Trimming logic.
4. Coverage intuition.
5. Assembly vocabulary: k-mers, contigs, and N50.
"""
        ),
        *common_setup_cells(),
        md(
            """
## Load simulated reads

These reads were generated from the downloaded SARS-CoV-2 reference. They are
synthetic so they are small and safe for quick experiments, but the quality
encoding and read structure are standard FASTQ.
"""
        ),
        code(
            """
reads = bu.read_fastq(DERIVED / "simulated_sars_reads.fastq")
reads["length"] = reads["sequence"].str.len()
reads["mean_q"] = reads["quality"].map(bu.mean_read_quality)
reads.head()
"""
        ),
        code(
            """
reads[["length", "mean_q"]].describe()
"""
        ),
        md(
            """
## Per-read quality

Reads with very low mean quality can mislead alignment, assembly, and variant
calling.
"""
        ),
        code(
            """
plt.hist(reads["mean_q"], bins=30)
plt.xlabel("mean Phred quality")
plt.ylabel("reads")
plt.title("Per-read quality distribution")
"""
        ),
        md(
            """
## Per-base quality

Illumina-style reads often decline in quality toward the end. Always inspect
position-specific quality, not just whole-read averages.
"""
        ),
        code(
            """
quality_matrix = np.array([bu.phred_scores(q) for q in reads["quality"]])
mean_by_position = quality_matrix.mean(axis=0)
p10 = np.percentile(quality_matrix, 10, axis=0)
p90 = np.percentile(quality_matrix, 90, axis=0)

plt.plot(mean_by_position, label="mean")
plt.fill_between(np.arange(len(mean_by_position)), p10, p90, alpha=0.25, label="10th-90th percentile")
plt.xlabel("base position")
plt.ylabel("Phred quality")
plt.title("Per-base quality profile")
plt.legend()
"""
        ),
        md(
            """
## Trimming

One simple trimming rule keeps bases until quality falls below a threshold.
Production tools use more careful windowed strategies, adapter detection, and
paired-end logic.
"""
        ),
        code(
            """
def trim_read(seq, qual, threshold=20):
    scores = bu.phred_scores(qual)
    keep = len(scores)
    while keep > 0 and scores[keep - 1] < threshold:
        keep -= 1
    return seq[:keep], qual[:keep]

trimmed = reads.apply(lambda row: trim_read(row["sequence"], row["quality"], threshold=20), axis=1)
reads["trimmed_length"] = [len(x[0]) for x in trimmed]
reads[["length", "trimmed_length"]].describe()
"""
        ),
        code(
            """
plt.hist(reads["trimmed_length"], bins=30)
plt.xlabel("trimmed length")
plt.ylabel("reads")
plt.title("Read lengths after Q20 end trimming")
"""
        ),
        md(
            """
## Coverage

Coverage is the number of reads that include a position. A rough expectation is:

\\[
coverage \\approx \\frac{N_{reads} \\times read\\ length}{genome\\ length}
\\]
"""
        ),
        code(
            """
_, genome = bu.first_fasta(RAW / "genomes/sars_cov_2_nc_045512.fasta")
expected_coverage = len(reads) * reads["length"].mean() / len(genome)
poisson_uncovered_pct = 100.0 * np.exp(-expected_coverage)
print(f"Expected average coverage (Lander-Waterman C): {expected_coverage:.1f}x")
print(f"Theoretical uncovered bases under Poisson e^(-C): {poisson_uncovered_pct:.4f}%")
"""
        ),
        md(
            """
## k-mer spectrum

The read k-mer count distribution helps diagnose coverage, errors, repeats, and
contamination.
"""
        ),
        code(
            """
all_counts = {}
for sequence in reads["sequence"]:
    for kmer, count in bu.kmer_counts(sequence, 21).items():
        all_counts[kmer] = all_counts.get(kmer, 0) + count
kmer_depths = pd.Series(all_counts)
kmer_depths.describe()
"""
        ),
        code(
            """
plt.hist(kmer_depths, bins=60, range=(1, 60))
plt.xlabel("21-mer count")
plt.ylabel("number of distinct 21-mers")
plt.title("Read k-mer spectrum")
"""
        ),
        md(
            """
## Assembly vocabulary

An assembler connects overlapping reads into contigs. N50 is a contiguity summary:
sort contigs longest to shortest, walk down the list until you cover half the
assembly length, and report that contig length.
"""
        ),
        code(
            """
toy_contigs = [1200, 900, 850, 600, 300, 200, 100]
print("Toy contig lengths:", toy_contigs)
print("N50:", bu.n50(toy_contigs))
"""
        ),
        md(
            """
## Checkpoint

Lower the trimming threshold from Q20 to Q10. How does the length distribution
change? What risk do you take by keeping lower-quality bases?

<details>
<summary><strong>Reference Solution</strong></summary>

- Lowering the threshold from `Q20` ($P_{\\text{err}} = 1\\%$) to `Q10` ($P_{\\text{err}} = 10\\%$) retains longer read tails, shifting the trimmed-length histogram toward full read length.
- **Trade-off:** Keeping `Q10` bases injects $10\\times$ more base-call errors into the `21`-mer spectrum (creating a huge singleton `count=1` error spike that bloats de Bruijn assembly graphs) and inflates false-positive low-allele-fraction SNV calls.
</details>
"""
        ),
    ]
    return notebook("07 - Sequencing Reads, FASTQ QC, and Assembly Concepts", cells)


def nb08():
    cells = [
        md(
            """
## Learning goals

Variant analysis connects reads to genome differences. This notebook covers:

1. Reference coordinates.
2. VCF fields.
3. Variant quality filters.
4. Overlap with gene annotations.
5. Interpreting genotype and depth.
"""
        ),
        *common_setup_cells(),
        code(
            """
vcf = bu.parse_vcf(DERIVED / "toy_variants.vcf")
gff = bu.parse_gff3(DERIVED / "sars_cov_2_annotations.gff3")
vcf.head()
"""
        ),
        md(
            """
## VCF fields

Important columns:

1. `chrom`, `pos`: coordinate in the reference.
2. `ref`, `alt`: reference and alternate allele.
3. `qual`: caller confidence summary.
4. `filter`: whether the variant passed caller filters.
5. sample fields: genotype, depth, allele depths, or likelihoods depending on caller.
"""
        ),
        code(
            """
vcf["filter"].value_counts()
"""
        ),
        code(
            """
plt.hist(vcf["qual"], bins=12)
plt.axvline(30, color="black", ls="--", label="common rough threshold")
plt.xlabel("QUAL")
plt.ylabel("variants")
plt.title("Variant quality scores")
plt.legend()
"""
        ),
        md(
            """
## Parse sample genotype fields

VCF sample fields are compact. Here the format is `GT:DP`, meaning genotype and
read depth.
"""
        ),
        code(
            """
sample = vcf["learner_sample"].str.split(":", expand=True)
vcf["genotype"] = sample[0]
vcf["depth"] = sample[1].astype(int)
vcf[["pos", "ref", "alt", "qual", "filter", "genotype", "depth"]].head()
"""
        ),
        code(
            """
fig, ax = plt.subplots()
for filt, group in vcf.groupby("filter"):
    ax.scatter(group["depth"], group["qual"], label=filt, s=60)
ax.axhline(30, color="black", ls="--", lw=1)
ax.axvline(20, color="gray", ls="--", lw=1)
ax.set_xlabel("depth")
ax.set_ylabel("QUAL")
ax.set_title("Variant depth versus quality")
ax.legend()
"""
        ),
        md(
            """
## Annotate by overlap

A first annotation step asks which feature contains each variant. This is
coordinate overlap, but biological interpretation requires more: codon position,
transcript model, strand, amino acid consequence, and population/context.
"""
        ),
        code(
            """
cds = gff[gff["feature"] == "CDS"].copy()

def overlapping_feature(pos):
    hits = cds[(cds["start"] <= pos) & (cds["end"] >= pos)]
    if hits.empty:
        return "intergenic_or_unannotated"
    return ";".join(hits["name"].fillna(hits["product"]).astype(str).unique()[:3])

vcf["overlap"] = vcf["pos"].map(overlapping_feature)
vcf[["pos", "ref", "alt", "filter", "genotype", "depth", "overlap"]].head(12)
"""
        ),
        code(
            """
vcf["overlap"].value_counts().head(10).sort_values().plot(kind="barh")
plt.xlabel("variants")
plt.title("Toy variants by overlapping feature")
"""
        ),
        md(
            """
## Professional caveats

Variant calls are hypotheses. They depend on sample prep, read quality,
alignment, duplicate handling, reference choice, ploidy, contamination, caller
model, and filtering. For clinical or public-health use, validation standards
are much stricter than this teaching notebook.

### Coding consequence check: Synonymous vs Missense vs Nonsense

Overlapping a `CDS` is only step one—next we translate the affected codon before and after the nucleotide substitution!
"""
        ),
        code(
            """
_, genome = bu.first_fasta(RAW / "genomes/sars_cov_2_nc_045512.fasta")

def classify_coding_snv(pos: int, ref: str, alt: str) -> str:
    hits = cds[(cds["start"] <= pos) & (cds["end"] >= pos)]
    if hits.empty or len(ref) != 1 or len(alt) != 1:
        return "non_coding"
    feat = hits.iloc[0]
    offset = pos - int(feat["start"])
    codon_start = int(feat["start"]) - 1 + (offset // 3) * 3
    codon_idx = offset % 3
    ref_codon = genome[codon_start : codon_start + 3]
    if len(ref_codon) < 3:
        return "boundary"
    mut_codon = ref_codon[:codon_idx] + alt + ref_codon[codon_idx + 1 :]
    aa_ref = bu.translate(ref_codon)
    aa_alt = bu.translate(mut_codon)
    if aa_ref == aa_alt:
        return f"synonymous ({aa_ref})"
    if aa_alt == "*":
        return f"nonsense ({aa_ref}->STOP)"
    return f"missense ({aa_ref}->{aa_alt})"

vcf["consequence"] = [classify_coding_snv(r.pos, r.ref, r.alt) for r in vcf.itertuples()]
vcf[["pos", "ref", "alt", "filter", "overlap", "consequence"]].head(12)
"""
        ),
        md(
            """
## Checkpoint

Look at the `consequence` column above. Why do roughly `~20–30%` of random single-base changes in coding DNA result in **synonymous** variants, and why are **nonsense** variants usually far more disruptive than synonymous ones?

<details>
<summary><strong>Reference Solution</strong></summary>

- **Genetic code degeneracy ("wobble" at the 3rd codon base):** 61 sense codons encode only 20 amino acids, and many 3rd-position changes (e.g., `GCT -> GCC`, both Alanine) leave the translated protein sequence unchanged.
- **Nonsense variants** introduce a premature stop codon (`TAA`, `TAG`, `TGA`), truncating the polypeptide chain and often triggering **nonsense-mediated mRNA decay (NMD)**, causing loss of protein function.
</details>
"""
        ),
    ]
    return notebook("08 - Genome Annotation and Variant Analysis", cells)


def nb09():
    cells = [
        md(
            """
## Learning goals

RNA-seq turns biological state into gene-level counts. You will learn:

1. Count matrices and sample metadata.
2. Library size normalization.
3. CPM, logCPM, and TPM.
4. Experimental design and replicates.
5. A simple differential expression analysis with FDR.
"""
        ),
        *common_setup_cells(),
        md(
            """
## Load the p53 RNA-seq teaching dataset

The count files come from a Galaxy Training Network tutorial based on GEO
GSE71176: mouse B-cells with genotype and ionizing-radiation treatment factors.
"""
        ),
        code(
            """
counts = pd.read_csv(PROCESSED / "rnaseq_counts_matrix.csv", index_col=0)
metadata = pd.read_csv(PROCESSED / "rnaseq_sample_metadata.csv")
lengths = pd.read_csv(PROCESSED / "rnaseq_gene_lengths.csv").set_index("gene_id")["gene_length_bp"]
counts.shape, metadata.head()
"""
        ),
        code(
            """
metadata.groupby(["Genotype", "Treatment"]).size()
"""
        ),
        md(
            """
## Library sizes

The total number of assigned reads differs by sample. Normalization is needed
before comparing expression levels across samples.
"""
        ),
        code(
            """
lib_sizes = counts.sum(axis=0)
lib_sizes.sort_values().plot(kind="bar")
plt.ylabel("assigned reads")
plt.title("RNA-seq library sizes")
plt.xticks(rotation=45, ha="right")
"""
        ),
        md(
            """
## CPM and logCPM

Counts per million:

\\[
CPM_{g,s} = \\frac{count_{g,s}}{\\sum_g count_{g,s}} \\times 10^6
\\]

The log transform stabilizes the visual scale and reduces dominance by the most
abundant genes.
"""
        ),
        code(
            """
log_cpm = bu.log_cpm(counts)
log_cpm.iloc[:5, :5]
"""
        ),
        code(
            """
sample = metadata.loc[0, "sample"]
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
counts[sample].plot(kind="hist", bins=60, ax=axes[0], title=f"Raw counts: {sample}")
log_cpm[sample].plot(kind="hist", bins=60, ax=axes[1], title=f"logCPM: {sample}")
axes[0].set_xlabel("count")
axes[1].set_xlabel("log2(CPM + 1)")
plt.tight_layout()
"""
        ),
        md(
            """
## TPM and gene length

TPM corrects for gene length before scaling to one million:

1. Divide counts by gene length in kilobases.
2. Scale so each sample sums to one million.

TPM is often useful for within-sample abundance comparisons, while raw counts
with statistical models are preferred for differential expression.
"""
        ),
        code(
            """
tpm = bu.tpm(counts, lengths)
size_factors = bu.median_of_ratios_size_factors(counts)
print("DESeq2-style median-of-ratios size factors (first 6 samples):")
print(size_factors.head(6).round(3))
pd.DataFrame({
    "raw_count": counts.iloc[:, 0],
    "gene_length_bp": lengths,
    "TPM": tpm.iloc[:, 0],
}).sort_values("TPM", ascending=False).head()
"""
        ),
        md(
            """
## Simple differential expression

Professional RNA-seq differential expression usually uses negative-binomial
models such as DESeq2 or edgeR. Here we build intuition with a simple Welch
t-test on logCPM values, then correct p-values with Benjamini-Hochberg FDR.
"""
        ),
        code(
            """
from scipy.stats import ttest_ind

wt_ir = metadata.query("Genotype == 'wt' and Treatment == 'IR'")["sample"].tolist()
wt_mock = metadata.query("Genotype == 'wt' and Treatment == 'mock'")["sample"].tolist()

mean_ir = log_cpm[wt_ir].mean(axis=1)
mean_mock = log_cpm[wt_mock].mean(axis=1)
log2_fc = mean_ir - mean_mock

pvals = []
for gene in log_cpm.index:
    stat = ttest_ind(log_cpm.loc[gene, wt_ir], log_cpm.loc[gene, wt_mock], equal_var=False)
    pvals.append(stat.pvalue)

de = pd.DataFrame({"log2_fc": log2_fc, "p_value": pvals}, index=log_cpm.index)
de["q_value"] = bu.bh_fdr(de["p_value"].fillna(1.0))
de.sort_values("q_value").head(10)
"""
        ),
        code(
            """
de["neg_log10_q"] = -np.log10(de["q_value"].clip(lower=1e-300))
de["significant"] = (de["q_value"] < 0.05) & (de["log2_fc"].abs() > 1)

plt.scatter(de["log2_fc"], de["neg_log10_q"], c=de["significant"].map({True: "tab:red", False: "tab:gray"}), s=12, alpha=0.7)
plt.axvline(-1, color="black", ls="--", lw=1)
plt.axvline(1, color="black", ls="--", lw=1)
plt.axhline(-np.log10(0.05), color="black", ls="--", lw=1)
plt.xlabel("log2 fold change: WT IR - WT mock")
plt.ylabel("-log10 q-value")
plt.title("Teaching volcano plot")
"""
        ),
        md(
            """
## Checkpoint

Repeat the comparison for knockout IR versus knockout mock. How does the number
of significant genes change? Why might genotype affect the treatment response?

<details>
<summary><strong>Reference Solution</strong></summary>

- In **p53 wild-type (`wt`)** B-cells, ionizing radiation (`IR`) activates the transcription factor **p53 (`Trp53`)**, inducing dozens of DNA-damage response and apoptosis genes (`Cdkn1a/p21`, `Bax`, `Mdm2`).
- In **p53 knockout (`ko`)** B-cells (`Genotype == 'ko'`), that central DNA-damage transcriptional program fails to activate, dramatically reducing the number of differentially expressed genes at `FDR < 0.05` and `|log2FC| > 1`!
</details>
"""
        ),
    ]
    return notebook("09 - RNA-seq Counts, Normalization, and Differential Expression", cells)


def nb10():
    cells = [
        md(
            """
## Learning goals

High-dimensional omics data needs multivariate thinking. You will learn:

1. Why scaling matters.
2. PCA as variance-maximizing projection.
3. SVD intuition.
4. Sample clustering and heatmaps.
5. How to interpret axes without overclaiming.
"""
        ),
        *common_setup_cells(),
        code(
            """
counts = pd.read_csv(PROCESSED / "rnaseq_counts_matrix.csv", index_col=0)
metadata = pd.read_csv(PROCESSED / "rnaseq_sample_metadata.csv").set_index("sample")
log_cpm = bu.log_cpm(counts)
"""
        ),
        md(
            """
## Select variable genes

Genes with nearly constant expression do not help separate samples. A common
exploratory step is to keep the most variable genes after normalization.
"""
        ),
        code(
            """
variable_genes = log_cpm.var(axis=1).sort_values(ascending=False).head(1000).index
X = log_cpm.loc[variable_genes].T
X_centered = X - X.mean(axis=0)
X_scaled = X_centered / X_centered.std(axis=0).replace(0, 1)
X_scaled.shape
"""
        ),
        md(
            """
## PCA with SVD

PCA finds orthogonal axes that explain variance. With centered data matrix `X`,
singular value decomposition is:

\\[
X = U \\Sigma V^T
\\]

The sample scores are columns of `U Sigma`.
"""
        ),
        code(
            """
U, S, Vt = np.linalg.svd(X_scaled.to_numpy(), full_matrices=False)
scores = pd.DataFrame(U[:, :4] * S[:4], index=X_scaled.index, columns=["PC1", "PC2", "PC3", "PC4"])
explained = S**2 / np.sum(S**2)
scores = scores.join(metadata)
scores.head()
"""
        ),
        code(
            """
colors = scores["Treatment"].map({"mock": "tab:blue", "IR": "tab:red"})
markers = scores["Genotype"].map({"wt": "o", "ko": "s"})

fig, ax = plt.subplots()
for genotype in scores["Genotype"].unique():
    subset = scores[scores["Genotype"] == genotype]
    ax.scatter(subset["PC1"], subset["PC2"], c=subset["Treatment"].map({"mock": "tab:blue", "IR": "tab:red"}), label=genotype, s=80, marker=markers.loc[subset.index].iloc[0])
for sample, row in scores.iterrows():
    ax.text(row["PC1"], row["PC2"], sample, fontsize=8)
ax.set_xlabel(f"PC1 ({explained[0]*100:.1f}% variance)")
ax.set_ylabel(f"PC2 ({explained[1]*100:.1f}% variance)")
ax.set_title("PCA of RNA-seq samples")
ax.legend(title="Genotype")
"""
        ),
        code(
            """
pd.Series(explained[:8] * 100, index=[f"PC{i}" for i in range(1, 9)]).plot(kind="bar")
plt.ylabel("variance explained (%)")
plt.title("PCA scree plot")
plt.xticks(rotation=0)
"""
        ),
        md(
            """
## Clustering

Clustering groups samples by a distance measure. The distance measure and linkage
method are part of the model, not neutral defaults.
"""
        ),
        code(
            """
from scipy.cluster.hierarchy import linkage, dendrogram
from scipy.spatial.distance import pdist, squareform

distances = pdist(X_scaled, metric="euclidean")
link = linkage(distances, method="average")
dendrogram(link, labels=X_scaled.index.tolist(), leaf_rotation=45)
plt.ylabel("distance")
plt.title("Hierarchical clustering of RNA-seq samples")
"""
        ),
        code(
            """
sample_dist = pd.DataFrame(squareform(distances), index=X_scaled.index, columns=X_scaled.index)
plt.imshow(sample_dist, cmap="viridis")
plt.colorbar(label="Euclidean distance")
plt.xticks(range(len(sample_dist)), sample_dist.columns, rotation=45, ha="right")
plt.yticks(range(len(sample_dist)), sample_dist.index)
plt.title("Sample distance heatmap")
"""
        ),
        md(
            """
## Interpretation discipline

PCA shows major axes of variation. It does not prove causality. Interpret a PC
by checking metadata, loadings, known batch variables, QC metrics, and whether
the same pattern appears under reasonable preprocessing choices.
"""
        ),
        code(
            """
loadings = pd.DataFrame(Vt[:2, :].T, index=X_scaled.columns, columns=["PC1_loading", "PC2_loading"])
print("Top genes driving PC1 (+ / -):")
display_pc1 = pd.concat([loadings["PC1_loading"].nsmallest(5), loadings["PC1_loading"].nlargest(5)])
display_pc1
"""
        ),
        md(
            """
## Checkpoint

Suppose `PC1` (`40%` variance explained) separates samples collected on **Monday** from samples collected on **Friday**, and all treated samples were processed on Friday. What statistical flaw occurred, and can normalization fix it?

<details>
<summary><strong>Reference Solution</strong></summary>

- **Complete confounding between biological condition and technical batch!**
- **No statistical method or batch-correction tool (`ComBat`, `limma::removeBatchEffect`) can separate treatment from batch** when they are 100% collinear. The only remedy is balanced experimental design upfront (randomizing both control and treated replicates across every processing batch).
</details>
"""
        ),
    ]
    return notebook("10 - Multivariate Statistics, PCA, and Clustering", cells)


def nb11():
    cells = [
        md(
            """
## Learning goals

Machine learning is useful in bioinformatics, but it is easy to fool yourself.
You will learn:

1. Train/test splits and cross-validation.
2. Feature scaling.
3. Logistic regression as a classifier.
4. Accuracy, sensitivity, specificity, ROC AUC.
5. Data leakage and evaluation caveats.
"""
        ),
        *common_setup_cells(),
        code(
            """
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay, RocCurveDisplay, classification_report

wdbc = pd.read_csv(PROCESSED / "wdbc_breast_cancer.csv")
wdbc.head()
"""
        ),
        md(
            """
## The dataset

The Wisconsin Diagnostic Breast Cancer dataset contains measurements computed
from cell nuclei images. We use it to learn supervised modeling patterns. It is
not a substitute for a clinically validated diagnostic pipeline.
"""
        ),
        code(
            """
feature_cols = [col for col in wdbc.columns if col.startswith(("mean_", "se_", "worst_"))]
X = wdbc[feature_cols]
y = wdbc["diagnosis_binary"]
print(X.shape)
print(y.value_counts().rename({0: "benign", 1: "malignant"}))
"""
        ),
        code(
            """
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

model = make_pipeline(
    StandardScaler(),
    LogisticRegression(max_iter=2000)
)
model.fit(X_train, y_train)
pred = model.predict(X_test)
print(classification_report(y_test, pred, target_names=["benign", "malignant"]))
"""
        ),
        code(
            """
ConfusionMatrixDisplay.from_predictions(y_test, pred, display_labels=["benign", "malignant"])
plt.title("Held-out confusion matrix")
"""
        ),
        code(
            """
RocCurveDisplay.from_estimator(model, X_test, y_test)
plt.title("ROC curve on held-out test set")
"""
        ),
        md(
            """
## Cross-validation

Cross-validation estimates performance more stably than a single train/test
split. The preprocessing must happen inside the pipeline so the scaler is fit
only on training folds.
"""
        ),
        code(
            """
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
auc_scores = cross_val_score(model, X, y, scoring="roc_auc", cv=cv)
print("AUC scores:", np.round(auc_scores, 3))
print(f"Mean AUC: {auc_scores.mean():.3f} +/- {auc_scores.std():.3f}")
"""
        ),
        md(
            """
## Model coefficients

Logistic regression learns one weight per feature after scaling. Large absolute
weights suggest influential features, but correlated features complicate simple
interpretation.
"""
        ),
        code(
            """
fitted_lr = model.named_steps["logisticregression"]
coef = pd.Series(fitted_lr.coef_[0], index=feature_cols).sort_values()
pd.concat([coef.head(8), coef.tail(8)]).plot(kind="barh")
plt.xlabel("standardized coefficient")
plt.title("Most negative and positive model weights")
"""
        ),
        md(
            """
## Leakage checklist

Ask these questions before trusting a model:

1. Did any preprocessing use the test labels?
2. Are repeated measurements from the same patient split across train and test?
3. Does the feature directly encode the answer?
4. Is the test set from the same distribution as future data?
5. Are class imbalance and calibration handled?
"""
        ),
        md(
            """
## Checkpoint

Train the model using only `mean_` features. Does AUC change much? What might
that say about redundant measurements?

<details>
<summary><strong>Reference Solution</strong></summary>

- Training with only the 10 `mean_` features yields nearly the same 5-fold cross-validated ROC AUC (`~0.985–0.99+`) as using all 30 (`mean_`, `se_`, `worst_`) features!
- **Why:** `radius`, `perimeter`, and `area` (and their `mean_` vs `worst_` summaries) are strongly collinear ($P \\approx 2\\pi r, A \\approx \\pi r^2$). Multicollinearity splits `L2`-regularized weights across redundant features, which is why large single coefficients must never be over-interpreted as isolated causal drivers.
</details>
"""
        ),
    ]
    return notebook("11 - Machine Learning for Bioinformatics", cells)


def nb12():
    cells = [
        md(
            """
## Learning goals

Protein bioinformatics connects sequence, chemistry, evolution, and structure.
You will learn:

1. Amino acid composition.
2. Hydropathy profiles.
3. Protein sequence comparison.
4. PDB coordinate parsing.
5. Contact maps as structural summaries.
"""
        ),
        *common_setup_cells(),
        md(
            """
## Protein sequences

Proteins are polymers of amino acids. Sequence determines possible structure and
function, but context, modification, partners, and environment matter.
"""
        ),
        code(
            """
proteins = bu.read_fasta(DERIVED / "globin_and_myoglobin_proteins.fasta")
protein_table = pd.DataFrame(
    [{"name": header.split()[0], "length": len(seq), "sequence": seq} for header, seq in proteins.items()]
)
protein_table[["name", "length"]]
"""
        ),
        code(
            """
aa_counts = pd.Series(dict.fromkeys(list("ACDEFGHIKLMNPQRSTVWY"), 0), dtype=int)
example_seq = protein_table.loc[0, "sequence"]
aa_counts = aa_counts.add(pd.Series(list(example_seq)).value_counts(), fill_value=0).astype(int)
aa_counts.sort_values().plot(kind="barh")
plt.xlabel("count")
plt.title(f"Amino acid composition: {protein_table.loc[0, 'name']}")
"""
        ),
        md(
            """
## Hydropathy

Hydrophobic residues often prefer protein interiors or membranes. Hydropathy
scales assign each amino acid a number. Sliding-window averages reveal regions.
"""
        ),
        code(
            """
kyte_doolittle = {
    "I": 4.5, "V": 4.2, "L": 3.8, "F": 2.8, "C": 2.5,
    "M": 1.9, "A": 1.8, "G": -0.4, "T": -0.7, "S": -0.8,
    "W": -0.9, "Y": -1.3, "P": -1.6, "H": -3.2, "E": -3.5,
    "Q": -3.5, "D": -3.5, "N": -3.5, "K": -3.9, "R": -4.5,
}

def hydropathy_profile(seq, window=9):
    values = np.array([kyte_doolittle.get(aa, 0) for aa in seq])
    kernel = np.ones(window) / window
    return np.convolve(values, kernel, mode="valid")

for _, row in protein_table.iterrows():
    profile = hydropathy_profile(row["sequence"], window=11)
    plt.plot(profile, label=row["name"].split("|")[-1])
plt.axhline(0, color="black", lw=1)
plt.xlabel("window start")
plt.ylabel("mean hydropathy")
plt.title("Hydropathy profiles")
plt.legend(fontsize=8)
"""
        ),
        md(
            """
## Protein structure as coordinates

The PDB file `1CRN` contains crambin, a small protein often used for structural
examples. We can parse atom records into a table.
"""
        ),
        code(
            """
atoms = bu.pdb_atoms(RAW / "structures/1crn.pdb")
atoms.head()
"""
        ),
        code(
            """
ca = atoms[atoms["atom"] == "CA"].copy()
plt.scatter(ca["x"], ca["y"], c=ca["residue_id"], cmap="viridis", s=50)
for _, row in ca.iloc[::5].iterrows():
    plt.text(row["x"], row["y"], str(row["residue_id"]), fontsize=8)
plt.colorbar(label="residue id")
plt.xlabel("x")
plt.ylabel("y")
plt.title("C-alpha coordinates projected into x-y")
"""
        ),
        md(
            """
## Contact map

A contact map marks residue pairs whose atoms are close in 3D. It converts
structure into a matrix that is easy to visualize and compare.
"""
        ),
        code(
            """
coords = ca[["x", "y", "z"]].to_numpy()
dist = bu.pairwise_distances(coords)
contacts = dist < 8.0

plt.imshow(contacts, cmap="Greys")
plt.xlabel("residue index")
plt.ylabel("residue index")
plt.title("C-alpha contact map, threshold 8 Angstrom")
"""
        ),
        code(
            """
plt.imshow(dist, cmap="magma_r")
plt.colorbar(label="Angstrom")
plt.xlabel("residue index")
plt.ylabel("residue index")
plt.title("C-alpha distance matrix")
"""
        ),
        md(
            """
## Professional caveats

Structures have resolution, missing residues, alternate conformations, ligands,
crystal contacts, biological assemblies, and experimental context. Always read
the metadata before making a functional claim.

### Structural geometry QC: consecutive $C_\\alpha$–$C_\\alpha$ spacing

In folded proteins with standard *trans* peptide bonds, adjacent $C_\\alpha$ atoms sit almost universally at **$3.8 \\pm 0.1\\text{ \\AA}$** (*cis*-proline bonds sit near $\\sim 2.9\\text{ \\AA}$). Huge jumps ($> 4.5\\text{ \\AA}$) immediately reveal missing/unmodeled loop residues!
"""
        ),
        code(
            """
consecutive_ca = np.diag(dist, k=1)
print(f"Adjacent C-alpha distance mean: {consecutive_ca.mean():.2f} A (min={consecutive_ca.min():.2f} A, max={consecutive_ca.max():.2f} A)")
"""
        ),
        md(
            """
## Checkpoint

Look at the off-diagonal bands in crambin's (`1CRN`) $8\\text{ \\AA}$ contact map above:

1. What secondary structure produces a **thick band hugging the main diagonal** ($|i - j| \\le 4$)?
2. What produces **streaks perpendicular or parallel to the main diagonal far from $i = j$**?

<details>
<summary><strong>Reference Solution</strong></summary>

1. **$\\alpha$-helices** have 3.6 residues per turn, bringing $(i, i+3)$ and $(i, i+4)$ within `< 6–7 Å`, which thickens the main diagonal band.
2. **Antiparallel $\\beta$-sheets** create sharp cross-diagonal streaks **perpendicular** to the main diagonal, while **parallel $\\beta$-sheets** and **disulfide bridges** (crambin has 3 disulfide bonds!) create off-diagonal contacts **parallel** to the main diagonal or at isolated $(i, j)$ patches.
</details>
"""
        ),
    ]
    return notebook("12 - Protein Bioinformatics and Structure", cells)


def nb13():
    cells = [
        md(
            """
## Learning goals

This final notebook turns the course into a professional workflow:

1. Define a biological question.
2. Track inputs and outputs.
3. Run a reproducible mini-analysis.
4. Communicate results and caveats.
5. Build a portfolio-quality next step.
"""
        ),
        *common_setup_cells(),
        md(
            """
## Reproducible project anatomy

This workspace uses a simple structure:

| Path | Purpose |
|---|---|
| `data/raw` | downloaded source data |
| `data/processed` | cleaned tables made from raw data |
| `data/derived` | teaching files generated from source data |
| `notebooks` | ordered course notebooks |
| `src/bioinfo_course` | reusable helper functions |
| `scripts` | repeatable data/notebook checks |

The rule is simple: a future reader should be able to rebuild your work.
"""
        ),
        code(
            """
manifest = pd.read_csv(DATA / "course_data_manifest.csv")
manifest[["path", "source", "description"]].head(20)
"""
        ),
        md(
            """
## Capstone question

Question: In the p53 RNA-seq dataset, is treatment or genotype the dominant
source of expression variation among the most variable genes?

We will answer with normalization, PCA, clustering, and a short written result.
"""
        ),
        code(
            """
counts = pd.read_csv(PROCESSED / "rnaseq_counts_matrix.csv", index_col=0)
metadata = pd.read_csv(PROCESSED / "rnaseq_sample_metadata.csv").set_index("sample")
log_cpm = bu.log_cpm(counts)
variable = log_cpm.var(axis=1).sort_values(ascending=False).head(1000).index
X = log_cpm.loc[variable].T
X = (X - X.mean(axis=0)) / X.std(axis=0).replace(0, 1)

U, S, Vt = np.linalg.svd(X.to_numpy(), full_matrices=False)
scores = pd.DataFrame(U[:, :2] * S[:2], index=X.index, columns=["PC1", "PC2"]).join(metadata)
explained = S**2 / np.sum(S**2)
scores
"""
        ),
        code(
            """
fig, ax = plt.subplots(figsize=(7, 5))
for (genotype, treatment), group in scores.groupby(["Genotype", "Treatment"]):
    ax.scatter(group["PC1"], group["PC2"], s=90, label=f"{genotype}/{treatment}")
    for sample, row in group.iterrows():
        ax.text(row["PC1"], row["PC2"], sample.replace("_", "\\n"), fontsize=7, ha="center", va="bottom")
ax.set_xlabel(f"PC1 ({explained[0]*100:.1f}% variance)")
ax.set_ylabel(f"PC2 ({explained[1]*100:.1f}% variance)")
ax.set_title("Capstone PCA: p53 RNA-seq expression")
ax.legend(fontsize=8)
plt.tight_layout()
plt.savefig(FIGURES / "capstone_p53_pca.png", dpi=160)
"""
        ),
        md(
            """
## Add one sequence-analysis artifact

Professional portfolios benefit from showing more than one data type. Here we
create a compact summary of the SARS-CoV-2 reference genome.
"""
        ),
        code(
            """
_, genome = bu.first_fasta(RAW / "genomes/sars_cov_2_nc_045512.fasta")
summary = {
    "genome_length": len(genome),
    "gc_fraction": bu.gc_fraction(genome),
    "top_6mer": pd.Series(bu.kmer_counts(genome, 6)).idxmax(),
    "top_6mer_count": pd.Series(bu.kmer_counts(genome, 6)).max(),
    "predicted_orfs_80aa": len(bu.find_orfs(genome, min_aa=80)),
}
summary
"""
        ),
        md(
            """
## Write a results paragraph

Use this template, then revise it in your own words:

1. Data: what dataset and preprocessing did you use?
2. Method: what transformation/model/plot did you use?
3. Result: what pattern was visible?
4. Caveat: what this analysis cannot prove.
5. Next step: what you would do with more time.
"""
        ),
        code(
            """
pc1_label = "treatment" if scores.groupby("Treatment")["PC1"].mean().diff().abs().iloc[-1] > scores.groupby("Genotype")["PC1"].mean().diff().abs().iloc[-1] else "genotype"
print(
    "Draft result: After logCPM normalization and PCA on the 1000 most variable genes, "
    f"PC1 explained {explained[0]*100:.1f}% of variance. Visual separation suggests that "
    f"{pc1_label} is a major source of variation in this compact teaching analysis. "
    "This is exploratory: a formal study would check batch variables, model the full design, "
    "and validate conclusions with differential expression and pathway analysis."
)
"""
        ),
        md(
            """
## Professional next steps

To keep growing, build these portfolio projects:

1. Reproduce a public RNA-seq differential expression paper from GEO.
2. Build a bacterial genome assembly and annotation report from small reads.
3. Compare protein orthologs across species and map conserved sites to structure.
4. Create a Snakemake or Nextflow workflow for one analysis.
5. Write a one-page methods section that another person could run.

The goal is not to know every tool. The goal is to become reliable with data,
assumptions, evidence, and communication.

## Checkpoint

Before publishing an open bioinformatics repository, verify these three reproducibility pillars:

1. Can a stranger run one command (`make test` or `make build`) and get identical results?
2. Are raw archive inputs checksummed (`data/checksums.sha256`) and separated from derived outputs?
3. Does every figure state both **what it shows** and **what confounders or limitations remain**?

<details>
<summary><strong>Reference Solution</strong></summary>

A reproducible computational biology project locks **three layers simultaneously**:
1. **Data provenance** (manifest URLs + SHA-256 checksums),
2. **Software environment** (`pyproject.toml` + `requirements-lock.txt` / container), and
3. **Deterministic execution** (seeded random generators + automated CI executing notebooks end-to-end).
</details>
"""
        ),
    ]
    return notebook("13 - Reproducible Research and Capstone Project", cells)


def nb14():
    cells = [
        md(
            """
## Learning goals

This notebook makes the DNA part of the course explicit as a workflow. You will
learn how a DNA analysis usually moves from molecules to files to evidence:

1. Define the biological DNA question.
2. Inspect the reference genome and annotations.
3. Inspect reads and coverage.
4. Connect variants to genomic features.
5. Scan DNA for motifs, primers, and CRISPR-style PAM sites.
6. Know which production tools replace the teaching code.
"""
        ),
        *common_setup_cells(),
        md(
            """
## What kinds of DNA analysis exist?

DNA is not one workflow. Common professional analysis types include:

| Question | Typical data | Output |
|---|---|---|
| What variants does this sample carry? | WGS/WES/targeted sequencing | VCF, annotated variants |
| What organism or strain is this? | Genome sequencing | assembly, lineage, phylogeny |
| What microbes are present? | metagenomic reads | taxa and pathways |
| How is DNA regulated? | ATAC-seq, ChIP-seq, methylation | peaks, tracks, methylation calls |
| Is a region editable or assayable? | reference sequence | primers, probes, guide RNAs |

The teaching code below is intentionally small. In production, you would use
tools such as FastQC, BWA/minimap2, SAMtools, BCFtools, GATK, DeepVariant,
SPAdes, Prokka/Bakta, IGV, and workflow managers.
"""
        ),
        code(
            """
header, genome = bu.first_fasta(RAW / "genomes/sars_cov_2_nc_045512.fasta")
gff = bu.parse_gff3(DERIVED / "sars_cov_2_annotations.gff3")
reads = bu.read_fastq(DERIVED / "simulated_sars_reads.fastq")
variants = bu.parse_vcf(DERIVED / "toy_variants.vcf")

print(header)
print(f"Genome length: {len(genome):,} bp")
print(f"Reads: {len(reads):,}")
print(f"Variants: {len(variants):,}")
"""
        ),
        md(
            """
## 1. Reference genome QC

Before comparing anything to a reference, ask basic questions:

1. What reference accession/version is this?
2. How long is it?
3. Does it contain ambiguous bases?
4. What is the GC composition?
5. Do annotations use the same coordinate system?
"""
        ),
        code(
            """
reference_qc = pd.Series({
    "length_bp": len(genome),
    "gc_fraction": bu.gc_fraction(genome),
    "n_bases": genome.count("N"),
    "a_bases": genome.count("A"),
    "c_bases": genome.count("C"),
    "g_bases": genome.count("G"),
    "t_bases": genome.count("T"),
})
reference_qc
"""
        ),
        code(
            """
windows = bu.gc_windows(genome, window=800, step=200)
plt.plot(windows["start"], windows["gc"], lw=1.5)
plt.axhline(reference_qc["gc_fraction"], color="black", ls="--", label="whole-genome GC")
plt.xlabel("position")
plt.ylabel("GC fraction")
plt.title("DNA composition varies across the genome")
plt.legend()
"""
        ),
        md(
            """
## 2. Annotation turns coordinates into biology

Coordinates alone are not enough. Annotation lets you ask whether a base lies in
a gene, coding sequence, regulatory region, repeat, exon, intron, or other
feature.
"""
        ),
        code(
            """
cds = gff[gff["feature"] == "CDS"].copy()
cds["length_bp"] = cds["end"] - cds["start"] + 1
cds[["name", "product", "start", "end", "strand", "length_bp"]].head(12)
"""
        ),
        code(
            """
fig, ax = plt.subplots(figsize=(10, 3))
for _, row in cds.iterrows():
    ax.plot([row["start"], row["end"]], [0, 0], lw=7)
    ax.text((row["start"] + row["end"]) / 2, 0.08, row["name"][:10], ha="center", fontsize=8, rotation=30)
ax.set_ylim(-0.2, 0.6)
ax.set_yticks([])
ax.set_xlabel("genome coordinate")
ax.set_title("DNA annotation map")
"""
        ),
        md(
            """
## 3. Reads and coverage

Real reads are aligned with algorithms that tolerate errors and indels. Our
simulated FASTQ stores the true start coordinate in the read name so we can learn
coverage without installing a full aligner.

Coverage at a position means how many reads overlap that base. Low coverage
means less confidence; unusually high coverage can indicate repeats, bias, or
contamination.
"""
        ),
        code(
            """
reads["start"] = reads["read_id"].str.extract(r"start=(\\d+)").astype(int)
reads["end"] = reads["start"] + reads["sequence"].str.len() - 1
reads["mean_q"] = reads["quality"].map(bu.mean_read_quality)
reads[["read_id", "start", "end", "mean_q"]].head()
"""
        ),
        code(
            """
coverage = np.zeros(len(genome), dtype=int)
for _, row in reads.iterrows():
    coverage[row["start"] - 1 : row["end"]] += 1

print(f"Mean coverage: {coverage.mean():.2f}x")
print(f"Median coverage: {np.median(coverage):.2f}x")
print(f"Fraction covered at least 1x: {(coverage > 0).mean():.3f}")
"""
        ),
        code(
            """
bin_size = 250
binned = pd.DataFrame({
    "start": np.arange(1, len(genome) + 1, bin_size),
})
binned["mean_coverage"] = [
    coverage[i : min(i + bin_size, len(genome))].mean()
    for i in range(0, len(genome), bin_size)
]

plt.plot(binned["start"], binned["mean_coverage"], lw=1.5)
plt.xlabel("genome coordinate")
plt.ylabel("mean coverage per 250 bp bin")
plt.title("Coverage across a DNA reference")
"""
        ),
        md(
            """
## 4. Variants need evidence and annotation

A VCF row is a hypothesis that the sample differs from the reference. Good DNA
variant analysis checks read depth, base quality, mapping quality, strand bias,
genotype likelihood, contamination, and whether the variant is in a region where
the technology performs well.
"""
        ),
        code(
            """
sample_fields = variants["learner_sample"].str.split(":", expand=True)
variants["genotype"] = sample_fields[0]
variants["depth"] = sample_fields[1].astype(int)
variants["coverage_at_site"] = variants["pos"].map(lambda p: coverage[p - 1])

def overlap_feature(pos):
    hits = cds[(cds["start"] <= pos) & (cds["end"] >= pos)]
    if hits.empty:
        return "non-CDS / unannotated"
    return ";".join(hits["name"].astype(str).unique()[:3])

variants["feature"] = variants["pos"].map(overlap_feature)
variants[["pos", "ref", "alt", "qual", "filter", "genotype", "depth", "coverage_at_site", "feature"]].head(15)
"""
        ),
        code(
            """
fig, ax = plt.subplots(figsize=(9, 4))
ax.scatter(variants["pos"], variants["qual"], c=variants["filter"].map({"PASS": "tab:green", "LowQual": "tab:red"}), s=80)
for _, row in variants.iterrows():
    ax.text(row["pos"], row["qual"] + 1, row["feature"][:8], fontsize=7, rotation=45)
ax.set_xlabel("genome coordinate")
ax.set_ylabel("VCF QUAL")
ax.set_title("Toy DNA variants along the genome")
"""
        ),
        md(
            """
## 5. Motifs, primers, and CRISPR-style scanning

Many DNA tasks are pattern searches. Here we scan for simple SpCas9-style `NGG`
PAM sites and extract the 20-base upstream protospacer on the plus strand.
This is not a full guide-design tool; real guide design also checks off-targets,
specificity, edits, chromatin, delivery, and experimental constraints.
"""
        ),
        code(
            """
guides = []
for i in range(20, len(genome) - 2):
    pam = genome[i : i + 3]
    if pam[1:] == "GG":
        guide = genome[i - 20 : i]
        gc = bu.gc_fraction(guide)
        guides.append({
            "start": i - 19,
            "end": i,
            "guide_20mer": guide,
            "pam": pam,
            "gc_fraction": gc,
        })

guide_df = pd.DataFrame(guides)
guide_df.query("0.40 <= gc_fraction <= 0.60").head(10)
"""
        ),
        code(
            """
plt.hist(guide_df["gc_fraction"], bins=25)
plt.axvspan(0.40, 0.60, color="tab:green", alpha=0.2, label="common rough GC range")
plt.xlabel("guide GC fraction")
plt.ylabel("candidate guides")
plt.title("GC distribution of NGG-adjacent guide candidates")
plt.legend()
"""
        ),
        md(
            """
## 6. Tool translation table

This table maps the teaching steps above to real open-source tools.
"""
        ),
        code(
            """
catalog = pd.read_csv(PROCESSED / "software_catalog.csv")
catalog[catalog["domain"].isin(["DNA sequencing", "Variant analysis", "Genome assembly", "Annotation", "Visualization", "Workflow systems"])][
    ["domain", "tool", "task", "learn_when"]
]
"""
        ),
        md(
            """
## Checkpoint

Pick one variant from the table. Write a short interpretation:

1. Is it PASS or LowQual?
2. What is the depth?
3. What feature does it overlap?
4. What would you inspect in IGV before believing it?

<details>
<summary><strong>Reference Solution</strong></summary>

Before trusting any variant in IGV (`Integrative Genomics Viewer`), always check:
1. **Bidirectional strand support:** Do both forward (`+`) and reverse (`-`) reads carry the alternate allele, or is it a strand-specific sequencing artifact?
2. **Mapping quality (`MAPQ`) & paralogous repeats:** Are reads uniquely mapped (`MAPQ >= 30`), or multi-mapping across repetitive sequence?
3. **Read-end clustering & indel alignment artifacts:** Does the mismatch appear only at the noisy `3'` ends of reads or adjacent to an unaligned homopolymer indel?
</details>
"""
        ),
    ]
    return notebook("14 - DNA Analysis Workflows from Reads to Biological Evidence", cells)


def nb15():
    cells = [
        md(
            """
## Learning goals

This notebook explains AlphaFold and the broader role of AI in biology:

1. What AlphaFold predicts and why it matters.
2. How AlphaFold-like systems use sequence, evolution, geometry, and deep learning.
3. What changed from AlphaFold2 to AlphaFold3.
4. How to inspect predicted structures without overclaiming.
5. Where AI is used across biology beyond protein folding.

This notebook does not run AlphaFold locally. Full AlphaFold databases and models
are large, GPU-oriented, and outside this offline teaching bundle. Instead, we
use small protein/PDB data to learn the ideas you need to interpret such systems.
"""
        ),
        *common_setup_cells(),
        md(
            """
## What AlphaFold is

AlphaFold is a family of AI systems for predicting 3D molecular structure from
biological inputs. AlphaFold2 transformed protein structure prediction by using
multiple sequence alignments, templates, attention-based neural networks, and a
geometry-aware structure module. AlphaFold3 extends the idea toward biomolecular
complexes, including proteins, nucleic acids, small molecules, ions, and modified
residues, using a diffusion-based architecture.

The important professional stance: a prediction is a hypothesis. It can guide
experiments, interpretation, and design, but it is not the same thing as an
experiment.
"""
        ),
        md(
            """
## Why structure matters

Protein structure helps answer questions like:

1. Where might a mutation disrupt folding or binding?
2. Which residues are near an active site?
3. Could a protein bind DNA, RNA, another protein, or a small molecule?
4. Is a region likely ordered or disordered?
5. Which experiment should we try next?

DNA and RNA matter here too: AlphaFold3-style biomolecular modeling can represent
protein-DNA and protein-RNA interactions, not just isolated proteins.
"""
        ),
        code(
            """
proteins = bu.read_fasta(DERIVED / "globin_and_myoglobin_proteins.fasta")
protein_table = pd.DataFrame(
    [{"name": header.split()[0], "length": len(seq), "sequence": seq} for header, seq in proteins.items()]
)
protein_table[["name", "length"]]
"""
        ),
        md(
            """
## Evolutionary signal: why MSAs help

If two residues are close in 3D, evolution may change them together to preserve
structure or function. AlphaFold2 uses multiple sequence alignments to detect
patterns like conservation and co-variation.

Below we simulate a tiny alignment where two positions co-vary. This is not
AlphaFold, but it shows the kind of statistical clue that sequence families can
contain.
"""
        ),
        code(
            """
rng = np.random.default_rng(42)
bases = np.array(list("ACGT"))
n_sequences = 250
length = 40
alignment = rng.choice(bases, size=(n_sequences, length))

# Force positions 10 and 25 to co-vary in a toy way.
alignment[:, 25] = np.where(alignment[:, 10] == "A", "T", np.where(alignment[:, 10] == "C", "G", "A"))
alignment_df = pd.DataFrame(alignment)

def mutual_information(col_a, col_b):
    joint = pd.crosstab(col_a, col_b, normalize=True)
    pa = joint.sum(axis=1)
    pb = joint.sum(axis=0)
    total = 0.0
    for a in joint.index:
        for b in joint.columns:
            p = joint.loc[a, b]
            if p > 0:
                total += p * np.log2(p / (pa.loc[a] * pb.loc[b]))
    return total

mi = np.zeros((length, length))
for i in range(length):
    for j in range(length):
        mi[i, j] = mutual_information(alignment_df[i], alignment_df[j])

plt.imshow(mi, cmap="magma")
plt.colorbar(label="mutual information")
plt.title("Toy co-variation signal in a sequence alignment")
plt.xlabel("position")
plt.ylabel("position")
"""
        ),
        md(
            """
## Geometry signal: contact maps

A structure can be summarized by which residues are near each other. Modern
models learn distributions over molecular geometry, not just a list of contacts.
Still, contact maps are a useful bridge from sequence to structure.
"""
        ),
        code(
            """
atoms = bu.pdb_atoms(RAW / "structures/1crn.pdb")
ca = atoms[atoms["atom"] == "CA"].copy()
dist = bu.pairwise_distances(ca[["x", "y", "z"]].to_numpy())
contacts = dist < 8.0

fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].imshow(dist, cmap="magma_r")
axes[0].set_title("C-alpha distances")
axes[1].imshow(contacts, cmap="Greys")
axes[1].set_title("Contacts under 8 Angstrom")
for ax in axes:
    ax.set_xlabel("residue")
    ax.set_ylabel("residue")
plt.tight_layout()
"""
        ),
        md(
            """
## Confidence: pLDDT and PAE intuition

AlphaFold predictions usually come with confidence metrics:

1. `pLDDT`: local per-residue confidence. High values suggest locally reliable
   structure; low values often indicate disorder or uncertainty.
2. `PAE`: predicted aligned error between residue pairs. It helps judge domain
   placement and relative orientation.

Here we create a toy confidence track to practice interpretation.
"""
        ),
        code(
            """
residue_ids = ca["residue_id"].to_numpy()
toy_plddt = 92 - 40 * np.exp(-((residue_ids - residue_ids.mean()) ** 2) / (2 * 8**2))
toy_plddt += rng.normal(0, 2, size=len(residue_ids))
toy_plddt = np.clip(toy_plddt, 30, 98)

plt.plot(residue_ids, toy_plddt, marker="o")
plt.axhline(90, color="tab:green", ls="--", label="very high")
plt.axhline(70, color="tab:orange", ls="--", label="medium")
plt.axhline(50, color="tab:red", ls="--", label="low")
plt.xlabel("residue id")
plt.ylabel("toy pLDDT")
plt.title("How to read a per-residue confidence track")
plt.legend()
"""
        ),
        md(
            """
## AlphaFold2, in one conceptual pipeline

1. Input amino acid sequence.
2. Search databases for related sequences and build an MSA.
3. Optionally use structural templates.
4. Pass pair and sequence representations through attention-heavy neural blocks.
5. Predict 3D coordinates with geometry constraints.
6. Recycle predictions to refine them.
7. Report coordinates and confidence.

The model works well when evolutionary and structural patterns match its training
distribution. It can struggle with disorder, conformational switching, rare
states, missing cofactors, unusual chemistry, and context-dependent assemblies.
"""
        ),
        md(
            """
## AlphaFold3, in one conceptual pipeline

AlphaFold3 broadens the target from protein-only structure to molecular
interactions. It represents atoms and tokens for proteins, DNA, RNA, ligands,
ions, and modifications, then uses a diffusion-style generative process to
produce coordinates. That matters because many biological functions are
interactions, not isolated folded proteins.
"""
        ),
        md(
            """
## How AI is used in biology

AI matters in biology because modern biology is too large, high-dimensional, and
noisy for manual reasoning alone. Important uses include:

1. Sequence models for DNA, RNA, and protein function.
2. Protein structure and protein design.
3. Variant effect prediction.
4. Single-cell embeddings and cell-state models.
5. Medical imaging and microscopy.
6. Drug discovery and molecular property prediction.
7. Literature mining and knowledge graphs.
8. Lab automation and active learning for experiment design.

The pattern is usually the same: AI proposes structure in messy data, then
scientists validate, interpret, and decide what experiment comes next.
"""
        ),
        code(
            """
catalog = pd.read_csv(PROCESSED / "software_catalog.csv")
catalog[catalog["domain"].str.contains("AI|Protein", regex=True)][["domain", "tool", "task", "learn_when"]]
"""
        ),
        md(
            """
## Responsible interpretation

Before acting on an AI prediction, ask:

1. What was the model trained on?
2. Is the query in or out of distribution?
3. What confidence metrics are available?
4. Is this a static prediction for a dynamic molecule?
5. What experimental validation would change my mind?
6. Could misuse, privacy, or dual-use concerns apply?

Professional AI-biology work is not "trust the model." It is model-guided
experimental reasoning.
"""
        ),
        md(
            """
## Checkpoint

Choose a protein from UniProt, find whether AlphaFold DB has a prediction for it,
and write down:

1. Which regions would you trust most?
2. Which regions look uncertain or disordered?
3. What biological experiment would validate your interpretation?

You can do this later online; the notebook itself stays runnable offline.

<details>
<summary><strong>Reference Solution</strong></summary>

- **High confidence (`pLDDT > 90` and low off-diagonal `PAE < 5 Å`):** Well-packed globular core domains with deep MSA homolog coverage—suitable for reasoning about active-site geometry and buried hydrophobic core mutations.
- **Low confidence (`pLDDT < 50` and high inter-domain `PAE > 20 Å`):** Often represents **intrinsically disordered regions (IDRs)** or flexible inter-domain linkers ("spaghetti ribbons" in 3D viewers)—never treat their static coordinates as rigid physical distances.
- **Experimental validation:** Site-directed mutagenesis + binding/activity assay, X-ray crystallography, cryo-EM, or crosslinking mass spectrometry (XL-MS).
</details>
"""
        ),
    ]
    return notebook("15 - AlphaFold and AI in Biology", cells)


def nb16():
    cells = [
        md(
            """
## Learning goals

Bioinformatics is too broad for one person to memorize every tool. A professional
learns how to map questions to tool families. This notebook gives you a
searchable offline map of open-source bioinformatics and AI-biology software.

You will learn:

1. Which domains exist.
2. Which tools are common entry points.
3. How to choose a next learning path.
4. How to think about open research, reproducibility, and software quality.
"""
        ),
        *common_setup_cells(),
        code(
            """
catalog = pd.read_csv(PROCESSED / "software_catalog.csv")
catalog.head()
"""
        ),
        md(
            """
## Ecosystem overview

Each row is not a prescription; it is a map. Tools change, but the domains are
stable: reads, references, variants, expression, single-cell, metagenomics,
structure, workflows, visualization, statistics, and AI.
"""
        ),
        code(
            """
domain_counts = catalog["domain"].value_counts().sort_values()
domain_counts.plot(kind="barh")
plt.xlabel("tools in catalog")
plt.title("Open-source bioinformatics and AI-biology domains")
"""
        ),
        md(
            """
## Search the catalog

Use simple keyword search to connect a question to tool families.
"""
        ),
        code(
            """
def search_catalog(keyword):
    text = catalog.astype(str).agg(" ".join, axis=1).str.lower()
    return catalog[text.str.contains(keyword.lower(), regex=False)][
        ["domain", "tool", "task", "learn_when", "url"]
    ]

search_catalog("variant")
"""
        ),
        code(
            """
search_catalog("AI")
"""
        ),
        md(
            """
## Tool choice by biological question

| Question | First domain to learn | Typical next tool family |
|---|---|---|
| What variants are in this sample? | DNA sequencing + variant analysis | FastQC, BWA/minimap2, SAMtools, GATK/DeepVariant |
| Which genes changed expression? | RNA-seq statistics | Salmon/kallisto, DESeq2/edgeR/limma |
| What cell types are present? | Single-cell | Scanpy, Seurat, scvi-tools |
| What microbes are in the sample? | Metagenomics | Kraken2, MetaPhlAn, HUMAnN |
| What does this mutation do to a protein? | Protein structure AI | AlphaFold DB, ColabFold, ESM |
| How do I make this reproducible? | Workflow systems | Nextflow, Snakemake, nf-core |
"""
        ),
        md(
            """
## What "open-source bio research" means in practice

Open science in bioinformatics is a stack:

1. Open data where ethics and privacy allow it.
2. Open file formats such as FASTA, FASTQ, BAM/CRAM, VCF, GFF/GTF, PDB/mmCIF.
3. Open-source analysis tools.
4. Reproducible workflows with pinned versions.
5. Transparent notebooks, reports, and methods.
6. Public benchmarks and realistic validation.

The hard part is not only releasing code. It is making the result inspectable,
repeatable, and biologically honest.
"""
        ),
        code(
            """
open_summary = catalog.groupby(["domain", "open_source"]).size().unstack(fill_value=0)
open_summary
"""
        ),
        md(
            """
## AI-biology learning paths

Choose one path depending on your goal:

1. Protein structure path: sequence alignment -> PDB/mmCIF -> AlphaFold/ColabFold -> confidence metrics -> mutational interpretation.
2. Genomics AI path: k-mers -> embeddings -> CNN/transformer sequence models -> variant effect prediction.
3. Single-cell AI path: normalization -> PCA/UMAP/clustering -> batch correction -> variational models.
4. Drug discovery path: chemistry basics -> RDKit -> graph neural networks -> docking/structure -> experimental validation.
5. Workflow path: command line -> containers -> Nextflow/Snakemake -> nf-core -> cloud/HPC.
"""
        ),
        md(
            """
## Quality checklist for a bioinformatics tool

Before using a tool in real research, inspect:

1. Does it solve the actual biological problem?
2. Is it maintained?
3. Is the license compatible with your use?
4. Does it have tests, documentation, and examples?
5. What assumptions does it make about organism, technology, and data type?
6. Does it report uncertainty?
7. Can you cite it?
8. Can you reproduce the result with pinned versions?
"""
        ),
        code(
            """
priority = catalog.assign(
    priority=np.where(
        catalog["domain"].isin(["DNA sequencing", "Variant analysis", "RNA-seq statistics", "Workflow systems", "Protein structure AI"]),
        "learn soon",
        "learn when needed",
    )
)
priority[["priority", "domain", "tool", "learn_when"]].sort_values(["priority", "domain"]).head(20)
"""
        ),
        md(
            """
## Capstone extension ideas

Now that the course includes DNA, RNA, proteins, structure, and AI, you can make
a stronger portfolio project:

1. Take a public sequencing dataset.
2. Build a small reproducible workflow.
3. Produce QC, alignment/quantification, and statistical outputs.
4. Connect one variant or gene to protein structure or literature.
5. Write a short report with limitations and next experiments.

## Checkpoint

Match each biological scenario below to the most appropriate open-source tool family from `software_catalog.csv`:

1. Quantifying isoform-level bulk RNA-seq counts in 5 minutes on a laptop without genome-wide BAM files.
2. Scaling a 200-sample FASTQ $\\rightarrow$ BAM $\\rightarrow$ VCF pipeline reproducibly across Slurm HPC and AWS Batch.
3. Predicting whether a missense mutation destabilizes a folded monomeric enzyme domain.

<details>
<summary><strong>Reference Solution</strong></summary>

1. **Lightweight pseudoalignment / quasi-mapping:** `Salmon` or `kallisto` (followed by `tximport` + `DESeq2`/`edgeR`).
2. **Declarative workflow managers with containers:** `Nextflow` (`nf-core/sarek`) or `Snakemake` with Docker/Singularity/Apptainer.
3. **Structure & evolutionary sequence models:** `AlphaFold DB` / `ColabFold` (for 3D pocket/core context and `pLDDT`/`PAE`) paired with `ESM` variant log-likelihoods and experimental stability validation.
</details>
"""
        ),
    ]
    return notebook("16 - Open-Source Bioinformatics and AI Research Ecosystem", cells)


def nb17():
    cells = [
        md(
            """
## Learning goals

This notebook teaches how DNA can be used to reason about traits and genetic
disease. It is educational only and does not diagnose anyone.

You will learn:

1. The difference between monogenic disease, carrier status, risk factors, and
   polygenic traits.
2. Why hair loss genetics is usually probabilistic, not deterministic.
3. How variant catalogs are joined to genotype calls.
4. How variants of uncertain significance should be treated.
5. Why clinical genetic testing requires validated labs, medical context, and
   often genetic counseling.
"""
        ),
        *common_setup_cells(),
        md(
            """
## Medical boundary

This notebook uses a synthetic teaching sample. Do not use it, or any notebook
in this course, to make medical decisions.

Real clinical interpretation depends on sample identity, laboratory validation,
genome build, ancestry, family history, phenotype, penetrance, variant quality,
and expert curation. For real health decisions, work with qualified clinicians
and genetic counselors.
"""
        ),
        md(
            """
## What DNA can and cannot tell you

Some conditions are strongly affected by variants in one gene. Others are
affected by hundreds or thousands of small effects plus environment.

| Type | Example question | Interpretation style |
|---|---|---|
| Monogenic disease | Is there a pathogenic variant in a disease gene? | variant-level evidence, inheritance, phenotype |
| Carrier status | Could someone pass a recessive disease allele to children? | reproductive risk depends on both biological parents |
| Risk factor | Does this allele change probability? | risk is modified, not determined |
| Polygenic trait | Is risk higher than average? | many small weighted effects |
| VUS | Is this variant meaningful? | uncertain; do not use for decisions |

Hair loss, especially androgenetic alopecia, often has genetic contribution, but
it is also influenced by age, hormones, medications, nutrition, stress, immune
conditions, and other medical factors.
"""
        ),
        code(
            """
catalog = pd.read_csv(PROCESSED / "educational_variant_catalog.csv")
genotypes = pd.read_csv(DERIVED / "educational_human_genotypes.csv")
hair_markers = pd.read_csv(PROCESSED / "educational_hair_loss_prs_markers.csv")

catalog
"""
        ),
        md(
            """
## Join genotype calls to a variant catalog

Clinical and research workflows both do some version of this:

1. Call variants from DNA data.
2. Normalize variant representation.
3. Match variants to a curated knowledge base.
4. Interpret each call in context.
5. Report only what the test is validated to report.
"""
        ),
        code(
            """
joined = genotypes.merge(catalog, on=["variant_id", "gene"], how="left")
joined[[
    "variant_id", "gene", "genotype", "alt_copies", "condition_or_trait",
    "category", "clinical_significance", "teaching_interpretation"
]]
"""
        ),
        md(
            """
## A tiny interpretation engine

This is deliberately simple. Real variant interpretation uses evidence codes,
population frequency, segregation, functional evidence, computational prediction,
phenotype match, literature, expert panels, and laboratory validation.
"""
        ),
        code(
            """
def teaching_call(row):
    copies = row["alt_copies"]
    rule = row["genotype_rule"]
    significance = row["clinical_significance"]
    if rule == "do_not_use_clinically":
        return "Uncertain: do not use for decisions"
    if copies == 0:
        return "No teaching alternate allele detected"
    if rule == "one_alt_copy":
        return "Teaching flag: one alternate allele detected"
    if rule == "one_or_two_alt_copies":
        return "Teaching flag: carrier/affected status depends on allele combination"
    if rule == "two_alt_copies_or_compound_context":
        return "Teaching flag: one allele alone may be insufficient; context matters"
    if rule == "dosage_risk":
        return "Teaching flag: probabilistic risk modifier"
    return f"Review evidence: {significance}"

joined["teaching_call"] = joined.apply(teaching_call, axis=1)
joined[["gene", "condition_or_trait", "genotype", "alt_copies", "teaching_call", "caveat"]]
"""
        ),
        code(
            """
call_counts = joined["teaching_call"].value_counts()
call_counts.plot(kind="barh")
plt.xlabel("count")
plt.title("Synthetic teaching sample: interpretation categories")
"""
        ),
        md(
            """
## Variants of uncertain significance

A VUS is not a diagnosis. It also is not proof that the variant is harmless.
It means evidence is insufficient right now. VUS interpretation can change as
more population, family, functional, and clinical evidence appears.
"""
        ),
        code(
            """
joined[joined["category"] == "uncertain"][[
    "variant_id", "gene", "genotype", "clinical_significance",
    "teaching_interpretation", "actionability"
]]
"""
        ),
        md(
            """
## Hair loss as a polygenic trait

A simple DNA test usually cannot say "you will have hair loss" or "you will not."
For common androgenetic alopecia, many loci can each move risk a little, while
age, hormones, family history, medications, nutrition, immune disease, and other
health factors also matter.

Below is a toy polygenic score. The marker names and effects are synthetic for
learning. They are not a clinical hair-loss test.
"""
        ),
        code(
            """
hair_markers["contribution"] = hair_markers["sample_dosage"] * hair_markers["effect_beta"]
hair_markers[["marker_id", "locus", "sample_dosage", "effect_beta", "contribution", "note"]]
"""
        ),
        code(
            """
sample_score = hair_markers["contribution"].sum()

rng = np.random.default_rng(123)
population_scores = rng.normal(loc=0.65, scale=0.35, size=10000)
percentile = (population_scores < sample_score).mean() * 100

plt.hist(population_scores, bins=50, alpha=0.75, label="simulated population")
plt.axvline(sample_score, color="tab:red", lw=3, label=f"sample score percentile {percentile:.1f}")
plt.xlabel("toy polygenic score")
plt.ylabel("people")
plt.title("Toy hair-loss polygenic risk score")
plt.legend()

print(f"Toy sample score: {sample_score:.2f}")
print(f"Toy percentile: {percentile:.1f}")
"""
        ),
        md(
            """
## Why polygenic risk is not diagnosis

A polygenic score shifts probability. It usually does not separate people into
clean yes/no groups. Two people with the same score can have different outcomes
because of environment, ancestry calibration, age, hormones, health conditions,
and chance.
"""
        ),
        code(
            """
low = rng.normal(loc=0.35, scale=0.35, size=4000)
high = rng.normal(loc=0.95, scale=0.35, size=4000)
plt.hist(low, bins=50, alpha=0.55, label="lower observed trait group")
plt.hist(high, bins=50, alpha=0.55, label="higher observed trait group")
plt.axvline(sample_score, color="black", lw=2, label="sample")
plt.xlabel("toy polygenic score")
plt.ylabel("people")
plt.title("Overlapping score distributions")
plt.legend()
"""
        ),
        md(
            """
## What a real clinical genetics workflow adds

A real workflow may include:

1. Clinical indication and informed consent.
2. Validated sample handling and sequencing/genotyping.
3. QC and confirmation of reportable variants.
4. Correct genome build and transcript.
5. ClinVar/ClinGen/literature and ACMG/AMP-style evidence review.
6. Family history and phenotype matching.
7. Clear report language with limitations.
8. Genetic counseling and clinical follow-up when appropriate.
"""
        ),
        md(
            """
## Safe interpretation template

Use language like this:

1. "This educational sample contains a teaching variant in..."
2. "The result would require clinical confirmation before any medical use."
3. "This variant is associated with risk/carrier status, not a certain outcome."
4. "A negative result in this small panel does not rule out disease risk."
5. "A VUS should not guide medical decisions."
"""
        ),
        code(
            """
for _, row in joined.iterrows():
    print(f"{row['gene']}: {row['teaching_call']}")
    print(f"  Meaning: {row['teaching_interpretation']}")
    print(f"  Caveat: {row['caveat']}\\n")
"""
        ),
        md(
            r"""
## Population genetics QC: Hardy-Weinberg Equilibrium (HWE)

Before trusting genotype calls in any cohort study or GWAS/PRS pipeline, geneticists check **Hardy-Weinberg Equilibrium**. For a biallelic locus with allele frequencies $p$ (`REF`) and $q = 1 - p$ (`ALT`) under random mating and no genotyping artifacts, expected genotype frequencies are:

\\[
P(\\text{REF/REF}) = p^2, \\qquad P(\\text{REF/ALT}) = 2pq, \\qquad P(\\text{ALT/ALT}) = q^2
\\]

Severe excess heterozygosity ($P < 10^{-6}$ in controls) often reveals **paralogous sequence mismapping** (two duplicated genes collapsed onto one reference locus!), whereas excess homozygosity can reflect population substructure (Wahlund effect) or inbreeding.
"""
        ),
        code(
            """
clean_locus = bu.hardy_weinberg_test(n_hom_ref=360, n_het=480, n_hom_alt=160)
artifact_locus = bu.hardy_weinberg_test(n_hom_ref=150, n_het=780, n_hom_alt=70)
pd.DataFrame([clean_locus, artifact_locus], index=["Clean_Cohort_SNP", "Paralog_Artifact_SNP"]).round(4)
"""
        ),
        md(
            """
## Checkpoint

Answer these in your own words:

1. Why is a CFTR carrier result different from a diagnosis of cystic fibrosis?
2. Why should a VUS not be treated as pathogenic?
3. Why is hair loss better modeled as risk than as a yes/no DNA result?
4. What would need to happen before a real DNA result could be used medically?

<details>
<summary><strong>Reference Solution</strong></summary>

1. **Autosomal recessive inheritance:** Cystic fibrosis requires **two** pathogenic *CFTR* copies (one on each chromosome 7). A person with one pathogenic allele (`REF/ALT`) is typically an asymptomatic **carrier**.
2. **Insufficient evidence:** Many rare missense variants classified as `VUS` are eventually reclassified as **benign** once larger diverse population cohorts (like `gnomAD`) are sequenced. Acting medically on a VUS risks unnecessary procedures or anxiety.
3. **Polygenic + environmental architecture:** Hundreds of common variants each shift odds slightly, while age, androgen signaling, health, and environment strongly shape phenotype—producing wide overlapping PRS distributions.
4. **Clinical translation requirements:** CLIA/CAP-accredited clinical laboratory testing, orthogonal confirmation, ACMG/AMP variant curation matched to patient phenotype & family history, and consultation with a licensed clinician or genetic counselor.
</details>
"""
        ),
    ]
    return notebook("17 - Human Genetics, Traits, and Disease Risk from DNA", cells)


def nb18():
    cells = [
        md(
            """
## Learning goals

Every biological sequence is an evolutionary document. Phylogenetics reconstructs how genes, viruses, and species diverged from common ancestors. In this module you will learn:

1. **Homology subtypes:** Orthologs (speciation) versus Paralogs (gene duplication).
2. **Multiple hits & substitution saturation:** Why raw percent difference underestimates deep evolutionary time, and how **Jukes-Cantor** (DNA) and **Kimura** (protein) models correct it.
3. **Tree reconstruction from scratch:** Implementing **UPGMA** hierarchical clustering and **Newick** tree serialization (`bu.upgma_tree`, `bu.tree_to_newick`).
4. **Benchmarking on a known molecular clock:** Verifying clade recovery on simulated viral lineages.
5. **Reconstructing 500 million years of vertebrate globin evolution:** Discovering from real UniProt sequences why human $\\alpha$-globin and $\\beta$-globin are ancient paralogs while human and chimpanzee $\\beta$-globin are recent orthologs!
"""
        ),
        *common_setup_cells(),
        md(
            """
## 1. Orthologs versus Paralogs

When two sequences share statistically significant similarity from common ancestry, they are **homologs** (note: homology is binary—sequences are either homologous or not; never say "75% homologous", say "75% identical").

| Term | Evolutionary event | Functional expectation | Globin superfamily example |
|---|---|---|---|
| **Orthologs** | **Speciation** split a single ancestral gene across two species | Often retain the **same physiological role** | Human `HBB_HUMAN` vs Chimpanzee `HBB_PANTR` vs Gorilla `HBB_GORGO` |
| **Paralogs** | **Gene duplication** created two copies inside one genome | Free to specialize (**sub-/neofunctionalization**) | Human `HBA_HUMAN` ($\\alpha$-globin) vs `HBB_HUMAN` ($\\beta$-globin) vs `MYG_HUMAN` (muscle myoglobin) |
"""
        ),
        md(
            """
## 2. Why raw percent difference saturates (and how substitution models fix it)

Suppose two DNA sequences diverge for millions of years. Early mutations hit distinct sites, so observed fraction of differing sites $p$ grows linearly with true substitutions per site $d$. Later, new mutations hit **already-mutated sites** ("multiple hits") or even revert (`A -> G -> A`), causing $p$ to plateau near $0.75$ for random 4-base DNA!

The **Jukes-Cantor (1969)** model assumes equal substitution rates among `A, C, G, T` and inverts that saturation curve analytically:

\\[
d_{\\text{JC}} = -\\frac{3}{4} \\ln\\left(1 - \\frac{4}{3} p\\right)
\\]

For proteins (20 amino acids), **Kimura's empirical protein correction** accounts for multiple amino acid replacements:

\\[
d_{\\text{Kimura}} = -\\ln\\left(1 - p - 0.2 p^2\\right)
\\]
"""
        ),
        code(
            """
p_grid = np.linspace(0.0, 0.70, 140)
jc_vals = [bu.jukes_cantor_distance(float(p)) for p in p_grid]
prot_vals = [bu.protein_evolutionary_distance(float(p), kimura=True) for p in p_grid]

plt.plot(p_grid, p_grid, "k--", label="Uncorrected p-distance (d = p)")
plt.plot(p_grid, jc_vals, lw=2.2, label="DNA Jukes-Cantor correction")
plt.plot(p_grid, prot_vals, lw=2.2, label="Protein Kimura correction")
plt.xlabel("Observed fraction of differing sites (p)")
plt.ylabel("Estimated substitutions per site (d)")
plt.title("Multiple-hit saturation correction in molecular evolution")
plt.ylim(0, 2.2)
plt.legend()
"""
        ),
        md(
            """
## 3. Benchmark UPGMA on a known viral molecular-clock phylogeny

Before trusting any phylogenetic algorithm on real species, test it where we know ground truth. `viral_phylogeny_benchmark.fasta` evolved two sister clades (`Lineage_A1/A2` and `Lineage_B1/B2`) plus an `Outgroup_Ancestral_Like` branch under Jukes-Cantor DNA evolution.
"""
        ),
        code(
            """
viral_seqs = bu.read_fasta(DERIVED / "viral_phylogeny_benchmark.fasta")
viral_dist = bu.evolutionary_distance_matrix(viral_seqs, molecule="dna")
viral_tree = bu.upgma_tree(viral_dist)
print("Newick tree:", bu.tree_to_newick(viral_tree))
viral_dist.round(4)
"""
        ),
        md(
            """
## 4. Reconstruct the Vertebrate Globin Superfamily Tree from UniProt Proteins

Now let's align and reconstruct the evolutionary history of six real vertebrate oxygen-binding proteins (`globin_evolution_panel.fasta`):

- `HBB_HUMAN` (*Homo sapiens* hemoglobin $\\beta$, UniProt `P68871`)
- `HBB_PANTR` (*Pan troglodytes* chimpanzee hemoglobin $\\beta$, UniProt `P68873`)
- `HBB_GORGO` (*Gorilla gorilla* hemoglobin $\\beta$, UniProt `P02024`)
- `HBA_HUMAN` (*Homo sapiens* hemoglobin $\\alpha$, UniProt `P69905`)
- `MYG_HUMAN` (*Homo sapiens* muscle myoglobin, UniProt `P02144`)
- `MYG_PHYMC` (*Physeter macrocephalus* sperm whale myoglobin, UniProt `P02185` — the very first protein crystal structure ever solved by Kendrew in 1958!)
"""
        ),
        code(
            """
globins = bu.read_fasta(DERIVED / "globin_evolution_panel.fasta")
globin_dist = bu.evolutionary_distance_matrix(globins, molecule="protein")
globin_tree = bu.upgma_tree(globin_dist)
print("Globin Newick phylogeny:")
print(bu.tree_to_newick(globin_tree))
globin_dist.round(4)
"""
        ),
        code(
            """
segments, leaves = bu.tree_plot_segments(globin_tree)

fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.8))

# Left: Rectangular phylogram
ax = axes[0]
for (x1, y1), (x2, y2) in segments:
    ax.plot([x1, x2], [y1, y2], color="darkslategray", lw=2.2)
for label, x_tip, y_tip in leaves:
    color = "tab:red" if label.startswith("HBB") else ("tab:blue" if label.startswith("HBA") else "tab:green")
    ax.scatter([x_tip], [y_tip], color=color, s=55, zorder=3)
    ax.text(x_tip + 0.02, y_tip, label, va="center", fontsize=9.5, fontweight="bold", color=color)
ax.set_xlim(-0.05, globin_tree["height"] * 1.42)
ax.set_yticks([])
ax.set_xlabel("Evolutionary distance from root (substitutions / site)")
ax.set_title("UPGMA Phylogram: Globin Gene Duplications & Speciation")

# Right: Evolutionary distance matrix
im = axes[1].imshow(globin_dist.to_numpy(), cmap="YlGnBu")
plt.colorbar(im, ax=axes[1], label="Kimura distance (subst./site)")
axes[1].set_xticks(range(len(globin_dist)), globin_dist.columns, rotation=35, ha="right")
axes[1].set_yticks(range(len(globin_dist)), globin_dist.index)
axes[1].set_title("Pairwise Protein Evolutionary Distances")

plt.tight_layout()
"""
        ),
        md(
            """
### Reading the biological story in the tree

1. **Hominid $\\beta$-globin orthologs (`HBB_HUMAN`, `HBB_PANTR`, `HBB_GORGO`):** Human and chimpanzee $\\beta$-globin are **100% identical** (`d = 0.0000`) across all 147 amino acids (~6–7 Mya divergence), and gorilla differs by **just 1 conservative substitution** (`Arg104 -> Lys104`, `d = 0.0068`)!
2. **The $\\alpha$/$\\beta$ hemoglobin gene duplication (`HBA_HUMAN` vs `HBB_*`):** Even though `HBA_HUMAN` and `HBB_HUMAN` reside inside the **same human red blood cell** forming the $\\alpha_2\\beta_2$ tetramer, they sit at `d ≈ 0.90` substitutions/site—reflecting a **paralogous gene duplication ~450 million years ago** in early jawed vertebrates!
3. **The deeper Myoglobin split (`MYG_HUMAN`, `MYG_PHYMC`):** Monomeric muscle oxygen-storage myoglobin duplicated from circulatory hemoglobin ancestors >500 Mya, while human and sperm-whale myoglobin (`d ≈ 0.17`) diverged ~85 Mya during placental mammal radiation.
"""
        ),
        md(
            """
## Professional caveats

1. **UPGMA assumes a strict molecular clock** (equal evolutionary rates on every lineage). When one viral or bacterial lineage evolves 3x faster than another, UPGMA can group slow lineages artificially—production phylogenetics uses **Neighbor-Joining (NJ)** for fast distance trees without a clock assumption, and **Maximum Likelihood (`IQ-TREE 2`, `RAxML-ng`)** or **Bayesian (`BEAST 2`, `MrBayes`)** inference with site-rate heterogeneity (`+G4`) and bootstrap support!
2. **Gene tree $\\neq$ Species tree:** Horizontal gene transfer, incomplete lineage sorting, and hidden paralogy can make a single gene's phylogeny differ from the organismal species tree.

## Checkpoint

1. Why is `HBB_HUMAN` ~130x closer in sequence to `HBB_GORGO` (another species) than to `HBA_HUMAN` (inside the same human genome)?
2. When building a pandemic viral outbreak tree where one immunocompromised lineage accumulated 25 extra mutations rapidly, why should you prefer `IQ-TREE` / Neighbor-Joining over `UPGMA`?

<details>
<summary><strong>Reference Solution</strong></summary>

1. `HBB_HUMAN` and `HBB_GORGO` are **orthologs** that diverged at the human–gorilla speciation event (~9–10 Mya), whereas `HBB_HUMAN` and `HBA_HUMAN` are **paralogs** created by an ancient jawed-vertebrate globin gene duplication (~450 Mya)—giving them ~45x more evolutionary time (on both branches) to accumulate substitutions and specialize into $\\alpha_2\\beta_2$ cooperativity!
2. **Rate heterogeneity breaks UPGMA's ultrametric clock assumption:** UPGMA forces all tips collected today to sit equidistant from the root, distorting topology when one branch accelerates. Neighbor-Joining and Maximum Likelihood (`IQ-TREE`) allow arbitrary branch-specific evolutionary rates.
</details>
"""
        ),
    ]
    return notebook("18 - Phylogenetics and Molecular Evolution", cells)


def nb19():
    cells = [
        md(
            """
## Learning goals

Bulk RNA-seq (Module `09`) measures the **average** expression across hundreds of thousands of cells—like blending a fruit salad into a smoothie and measuring average sugar. **Single-cell RNA-seq (scRNA-seq)** profiles individual cells (`cells × genes` UMI counts), revealing rare immune populations, developmental trajectories, and tumor microenvironments.

In this module you will build a complete, transparent scRNA-seq pipeline from scratch:

1. **Droplet UMI matrices & sparsity:** Why 60%–95% of entries in scRNA-seq matrices are zeros.
2. **3-metric Cell Quality Control:** Filtering empty droplets (`total_counts`, `n_genes_by_counts`) and broken/dying cells leaking cytoplasmic mRNA while retaining mitochondrial transcripts (`pct_counts_mt`).
3. **Library-size `log1p(CP10K)` normalization & Highly Variable Gene (HVG) selection.**
4. **PCA cell-state embedding & unsupervised clustering** of Peripheral Blood Mononuclear Cells (PBMCs).
5. **Statistical marker discovery (`Welch t-test + BH-FDR`) & canonical immune DotPlot annotation.**
"""
        ),
        *common_setup_cells(),
        md(
            """
## 1. Load the PBMC single-cell UMI count matrix

Our derived PBMC teaching panel (`single_cell_pbmc_counts.csv`) profiles `240` droplets across `72` immune marker, housekeeping, and mitochondrial (`MT-*`) genes. Notice the orientation convention in Python/Scanpy (`AnnData`): **rows are cells (`obs`), columns are genes (`var`)**.
"""
        ),
        code(
            """
sc_counts = pd.read_csv(DERIVED / "single_cell_pbmc_counts.csv", index_col=0)
sc_meta = pd.read_csv(DERIVED / "single_cell_pbmc_metadata.csv").set_index("cell_id")

zero_fraction = (sc_counts == 0).to_numpy().mean()
print(f"Matrix shape (cells x genes): {sc_counts.shape}")
print(f"Zero-entry sparsity         : {zero_fraction * 100:.1f}%")
sc_counts.iloc[:5, :8]
"""
        ),
        md(
            """
## 2. Single-cell Quality Control: Empty droplets & dying cells

In droplet microfluidics (e.g., 10x Genomics Chromium), three physical failure modes occur:

1. **Empty / ambient-RNA droplets:** Very low total UMIs (`total_counts`) and very few detected genes (`n_genes_by_counts`).
2. **Broken or apoptotic cells:** Cytoplasmic mRNAs leak out through torn plasma membranes while mitochondria remain trapped inside the droplet—driving **mitochondrial UMI percentage (`pct_counts_mt`)** above `15%–20%`!
3. **Doublets / multiplets:** Two cells encapsulated in one droplet (abnormally high UMI/gene counts or mixed lineage markers like `CD3D` + `MS4A1`).
"""
        ),
        code(
            """
qc = bu.single_cell_qc_metrics(sc_counts, mt_prefix="MT-")
qc_joined = qc.join(sc_meta)
qc_joined.groupby("simulated_qc_class")[["total_counts", "n_genes_by_counts", "pct_counts_mt"]].median().round(1)
"""
        ),
        code(
            """
fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.5))

for cls, grp in qc_joined.groupby("simulated_qc_class"):
    axes[0].scatter(grp["total_counts"], grp["n_genes_by_counts"], s=28, alpha=0.8, label=cls)
axes[0].axvline(80, color="black", ls="--", lw=1)
axes[0].axhline(18, color="black", ls="--", lw=1)
axes[0].set_xlabel("Total UMI counts per droplet")
axes[0].set_ylabel("Detected genes")
axes[0].set_title("QC 1: Empty droplet filtering")
axes[0].legend(fontsize=8)

for cls, grp in qc_joined.groupby("simulated_qc_class"):
    axes[1].scatter(grp["total_counts"], grp["pct_counts_mt"], s=28, alpha=0.8, label=cls)
axes[1].axhline(20.0, color="tab:red", ls="--", lw=1.5, label="max 20% MT cutoff")
axes[1].set_xlabel("Total UMI counts per droplet")
axes[1].set_ylabel("Mitochondrial UMIs (%)")
axes[1].set_title("QC 2: Dying / broken cell filtering (%MT)")
axes[1].legend(fontsize=8)

plt.tight_layout()
"""
        ),
        code(
            """
keep_cells = (qc["total_counts"] >= 80) & (qc["n_genes_by_counts"] >= 18) & (qc["pct_counts_mt"] < 20.0)
clean_counts = sc_counts.loc[keep_cells].copy()
clean_meta = sc_meta.loc[keep_cells].copy()
print(f"Retained high-quality singlets: {len(clean_counts)} / {len(sc_counts)} droplets ({len(sc_counts) - len(clean_counts)} removed)")
"""
        ),
        md(
            """
## 3. `log1p(CP10K)` Normalization & Highly Variable Gene (HVG) Selection

Capture efficiency varies 3x–10x across droplets. Standard baseline scRNA-seq preprocessing (`Scanpy` / `Seurat`) scales each cell's counts to `10,000` UMIs (**CP10K**) and applies $\\ln(x + 1)$ (`log1p`):

\\[
y_{c,g} = \\ln\\left(1 + 10{,}000 \\times \\frac{x_{c,g}}{\\sum_{g'} x_{c,g'}}\\right)
\\]

Next, we exclude mitochondrial genes from clustering features and select **Highly Variable Genes (HVGs)** whose cell-to-cell dispersion ($\\text{Var}/\\text{Mean}$) reflects biological cell-type programs rather than flat housekeeping noise.
"""
        ),
        code(
            """
norm_expr = bu.sc_normalize_log1p(clean_counts, target_sum=1e4)
non_mt_cols = [g for g in norm_expr.columns if not g.startswith("MT-")]
hvg_table = bu.highly_variable_genes(norm_expr[non_mt_cols], n_top=40)

plt.scatter(
    hvg_table["mean"],
    hvg_table["dispersion"],
    c=hvg_table["highly_variable"].map({True: "tab:orange", False: "tab:gray"}),
    s=38,
    alpha=0.85,
)
for _, r in hvg_table.head(10).iterrows():
    plt.text(r["mean"] + 0.03, r["dispersion"], r["gene"], fontsize=8)
plt.xlabel("Mean log1p(CP10K) expression")
plt.ylabel("Normalized dispersion (Var / Mean)")
plt.title("Feature selection: Top 40 Highly Variable Genes (HVGs)")
"""
        ),
        md(
            """
## 4. PCA Cell-State Embedding & Unsupervised K-Means Clustering

Projecting the standardized HVG matrix onto its top principal components compresses 40 dimensions of immune gene covariation into low-dimensional cell-state coordinates. (In large 50,000-cell atlases, researchers build a $k$-nearest-neighbor graph on the top 20–30 PCs, run **Leiden community detection**, and visualize local neighborhoods with **UMAP**.)
"""
        ),
        code(
            """
from sklearn.cluster import KMeans

hvg_genes = hvg_table.loc[hvg_table["highly_variable"], "gene"].tolist()
X_hvg = norm_expr[hvg_genes]
X_z = (X_hvg - X_hvg.mean(axis=0)) / X_hvg.std(axis=0).replace(0, 1)

U, S, Vt = np.linalg.svd(X_z.to_numpy(), full_matrices=False)
pcs = pd.DataFrame(U[:, :5] * S[:5], index=X_z.index, columns=[f"PC{i}" for i in range(1, 6)])
var_exp = (S ** 2) / np.sum(S ** 2)

km = KMeans(n_clusters=5, random_state=42, n_init=20)
pcs["cluster"] = [f"Cluster_{c}" for c in km.fit_predict(pcs[["PC1", "PC2", "PC3", "PC4"]])]
pcs = pcs.join(clean_meta)

fig, axes = plt.subplots(1, 2, figsize=(12, 4.6))
for cl, grp in pcs.groupby("cluster"):
    axes[0].scatter(grp["PC1"], grp["PC2"], s=34, alpha=0.85, label=cl)
axes[0].set_xlabel(f"PC1 ({var_exp[0]*100:.1f}% var)")
axes[0].set_ylabel(f"PC2 ({var_exp[1]*100:.1f}% var)")
axes[0].set_title("Unsupervised Single-Cell Clusters")
axes[0].legend(fontsize=8)

for pop, grp in pcs.groupby("true_population"):
    axes[1].scatter(grp["PC1"], grp["PC2"], s=34, alpha=0.85, label=pop)
axes[1].set_xlabel(f"PC1 ({var_exp[0]*100:.1f}% var)")
axes[1].set_ylabel(f"PC2 ({var_exp[1]*100:.1f}% var)")
axes[1].set_title("Biological Immune Lineage Ground Truth")
axes[1].legend(fontsize=8)

plt.tight_layout()
"""
        ),
        md(
            """
## 5. Marker Gene Discovery & Canonical PBMC DotPlot Annotation

In real experiments, cells do not arrive with `"B_Cell"` or `"CD14_Mono"` labels—you discover each cluster's biological identity by testing one-vs-rest differential expression (`bu.rank_marker_genes`) and matching top markers against canonical immunology knowledge:

- **CD4 T cells:** `CD3D`, `CD3E`, `IL7R`, `CCR7`
- **Cytotoxic CD8 T / NK cells:** `NKG7`, `GNLY`, `PRF1`, `GZMB`
- **B cells:** `MS4A1` (CD20), `CD79A`, `CD79B`
- **CD14+ Monocytes:** `CD14`, `LYZ`, `S100A8`, `S100A9`
- **Dendritic cells:** `FCER1A`, `CST3`, `CLEC10A`, `CD1C`
"""
        ),
        code(
            """
markers_df = bu.rank_marker_genes(norm_expr[non_mt_cols], pcs["cluster"], top_n=3)
markers_df[["cluster", "gene", "log2fc", "t_stat", "fdr"]]
"""
        ),
        code(
            """
canonical_panel = ["CD3D", "IL7R", "NKG7", "GNLY", "MS4A1", "CD79A", "CD14", "LYZ", "FCER1A", "CST3"]
clusters_sorted = sorted(pcs["cluster"].unique())

fig, ax = plt.subplots(figsize=(9.5, 4.4))
xs, ys, sizes, colors = [], [], [], []
for y_idx, cl in enumerate(clusters_sorted):
    sub = norm_expr.loc[pcs["cluster"] == cl, canonical_panel]
    pct_expr = (sub > 0).mean(axis=0) * 100.0
    mean_expr = sub.mean(axis=0)
    for x_idx, gene in enumerate(canonical_panel):
        xs.append(x_idx)
        ys.append(y_idx)
        sizes.append(max(8.0, pct_expr[gene] * 2.2))
        colors.append(mean_expr[gene])

sc_plot = ax.scatter(xs, ys, s=sizes, c=colors, cmap="Reds", edgecolors="black", linewidths=0.5)
plt.colorbar(sc_plot, ax=ax, label="Mean log1p(CP10K)")
ax.set_xticks(range(len(canonical_panel)), canonical_panel, rotation=30, ha="right")
ax.set_yticks(range(len(clusters_sorted)), clusters_sorted)
ax.set_title("Single-Cell Canonical Marker DotPlot (size = % cells expressing, color = mean expression)")
plt.tight_layout()
"""
        ),
        md(
            """
## Professional caveats

1. **Statistical "double-dipping" (post-selection inference):** When you cluster cells using gene expression and then run t-tests on the **exact same genes** between those clusters, p-values are artificially inflated because the clusters were *defined* to maximize separation! Treat cluster marker p-values as **exploratory ranking scores**, and validate biological condition differences (e.g., drug vs vehicle) using **pseudobulk aggregation across biological donors/replicates** with `DESeq2`/`edgeR`.
2. **UMAP/t-SNE distortion:** Nonlinear 2D embeddings preserve local neighborhoods, **not** global distances or cluster density—never measure Euclidean distances on a UMAP plot as quantitative evidence.
3. **Production ecosystem:** Move next to `Scanpy` / `AnnData` (Python), `Seurat` (R), `Scrublet`/`Solo` (doublet detection), and `scvi-tools` / `Harmony` (multi-donor batch integration).

## Checkpoint

1. Why did we exclude `MT-*` genes before selecting Highly Variable Genes (`HVGs`) for clustering?
2. Suppose you profile 20,000 single cells from **1 treated mouse** and **1 control mouse**, and run a cell-level Wilcoxon test (`n = 10,000` vs `10,000` cells) yielding $p = 10^{-200}$. Why will a reviewer reject that statistical test, and what is the true biological sample size?

<details>
<summary><strong>Reference Solution</strong></summary>

1. If `MT-*` genes remain in HVG selection, residual technical differences in cell viability/stress drive a spurious "stress cluster" instead of true immune lineage identity.
2. **Pseudoreplication!** Cells inside the same mouse are correlated technical/sub-observations, not independent biological replicates—the true biological sample size is **$N = 1$ vs $N = 1$ mouse** (zero degrees of freedom for animal-to-animal variance!). Proper multi-sample scRNA-seq requires multiple independent biological donors per condition (`N >= 3–6+` per group), summing raw UMIs per donor-celltype (**pseudobulk**), and testing across donors.
</details>
"""
        ),
    ]
    return notebook("19 - Single-Cell RNA-seq Foundations", cells)


NOTEBOOK_BUILDERS = [
    ("00_course_orientation.ipynb", nb00, "Foundations", "25 min", "None"),
    ("01_python_math_and_data_foundations.ipynb", nb01, "Foundations", "45 min", "Module 00"),
    ("02_molecular_biology_from_zero.ipynb", nb02, "Foundations", "45 min", "Module 01"),
    ("03_sequence_formats_and_databases.ipynb", nb03, "Formats & Sequences", "50 min", "Module 02"),
    ("04_dna_sequence_analysis_kmers_orfs.ipynb", nb04, "Formats & Sequences", "50 min", "Modules 02–03"),
    ("05_pairwise_alignment_dynamic_programming.ipynb", nb05, "Formats & Sequences", "60 min", "Modules 01–04"),
    ("06_motifs_probability_multiple_testing.ipynb", nb06, "Formats & Sequences", "55 min", "Modules 01, 04"),
    ("07_ngs_fastq_qc_assembly_concepts.ipynb", nb07, "Genomics & Variants", "55 min", "Modules 03–04"),
    ("08_genome_annotation_variant_analysis.ipynb", nb08, "Genomics & Variants", "50 min", "Modules 03, 07"),
    ("09_rnaseq_counts_normalization_de.ipynb", nb09, "Transcriptomics & ML", "60 min", "Modules 01, 06"),
    ("10_multivariate_statistics_pca_clustering.ipynb", nb10, "Transcriptomics & ML", "55 min", "Module 09"),
    ("11_machine_learning_for_bioinformatics.ipynb", nb11, "Transcriptomics & ML", "60 min", "Modules 01, 10"),
    ("12_protein_bioinformatics_structure.ipynb", nb12, "Structure, AI & Evolution", "55 min", "Modules 02, 03, 05"),
    ("13_reproducible_research_capstone.ipynb", nb13, "Workflows & Practice", "60 min", "Modules 00–12"),
    ("14_dna_analysis_workflows.ipynb", nb14, "Workflows & Practice", "60 min", "Modules 03–08"),
    ("15_alphafold_and_ai_in_biology.ipynb", nb15, "Structure, AI & Evolution", "55 min", "Modules 05, 11, 12"),
    ("16_open_source_bioinformatics_ai_ecosystem.ipynb", nb16, "Workflows & Practice", "40 min", "Module 00"),
    ("17_human_genetics_traits_disease_risk.ipynb", nb17, "Genetics & Evolution", "55 min", "Modules 01, 08"),
    ("18_phylogenetics_and_molecular_evolution.ipynb", nb18, "Structure, AI & Evolution", "60 min", "Modules 02, 05, 12"),
    ("19_single_cell_rnaseq_foundations.ipynb", nb19, "Transcriptomics & ML", "65 min", "Modules 09, 10"),
]


REPO_SLUG = "tejovardhan-makineni/bioinformatics"


def decorate_notebook(nb, index: int) -> None:
    """Inject 1-click Colab/Binder badges, module metadata banner, and Prev/Next navigation."""
    filename, _builder, track, duration, prereqs = NOTEBOOK_BUILDERS[index]
    colab_url = f"https://colab.research.google.com/github/{REPO_SLUG}/blob/main/notebooks/{filename}"
    binder_url = f"https://mybinder.org/v2/gh/{REPO_SLUG}/HEAD?labpath=notebooks%2F{filename}"
    docs_url = "https://tejovardhan-makineni.github.io/bioinformatics/"

    nav_parts = []
    if index > 0:
        prev_file = NOTEBOOK_BUILDERS[index - 1][0]
        nav_parts.append(f"[← Previous ({prev_file[:2]})]({prev_file})")
    nav_parts.append("[Course Home](../README.md)")
    if index + 1 < len(NOTEBOOK_BUILDERS):
        next_file = NOTEBOOK_BUILDERS[index + 1][0]
        nav_parts.append(f"[Next ({next_file[:2]}) →]({next_file})")
    nav_bar = " · ".join(nav_parts)

    badges = (
        f"[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)]({colab_url}) "
        f"[![Launch Binder](https://mybinder.org/badge_logo.svg)]({binder_url}) "
        f"[![Web Textbook](https://img.shields.io/badge/Read_Online-Free_Textbook-0f766e)]({docs_url})"
    )
    meta_banner = (
        f"> **Track:** {track} · **Estimated Time:** {duration} · **Prerequisites:** {prereqs}  \n"
        f"> **Navigation:** {nav_bar}"
    )

    title_line = nb.cells[0].source.strip()
    nb.cells[0].source = f"{title_line}\n\n{badges}\n\n{meta_banner}"
    nb.cells.append(
        md(
            f"---\n\n**Module Navigation:** {nav_bar}  \n"
            "*Open Bioinformatics — Free Zero-to-Professional Curriculum (MIT Code / CC BY 4.0 Content)*"
        )
    )


def main() -> int:
    for idx, (filename, builder, *_meta) in enumerate(NOTEBOOK_BUILDERS):
        nb = builder()
        decorate_notebook(nb, idx)
        write(filename, nb)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
