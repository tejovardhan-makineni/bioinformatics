"""Command-line interface for Open Bioinformatics (`bioinfo-course`)."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

from bioinfo_course import __version__, utils as bu


CURRICULUM_MODULES = [
    ("00", "Foundations", "00_course_orientation.ipynb", "Course orientation and professional learning loop"),
    ("01", "Foundations", "01_python_math_and_data_foundations.ipynb", "Python, math, probability, logs, Bayes, and plotting"),
    ("02", "Foundations", "02_molecular_biology_from_zero.ipynb", "Molecular biology from zero: DNA, RNA, proteins, central dogma"),
    ("03", "Formats & Sequences", "03_sequence_formats_and_databases.ipynb", "FASTA, FASTQ, GenBank/GFF3, VCF, PDB, and coordinate provenance"),
    ("04", "Formats & Sequences", "04_dna_sequence_analysis_kmers_orfs.ipynb", "DNA sequence analysis: GC skew, CpG ratios, k-mers, ORFs"),
    ("05", "Formats & Sequences", "05_pairwise_alignment_dynamic_programming.ipynb", "Needleman-Wunsch & Smith-Waterman dynamic programming alignment"),
    ("06", "Formats & Sequences", "06_motifs_probability_multiple_testing.ipynb", "Motifs, PWMs, Shannon information, log-odds, and BH-FDR"),
    ("07", "Genomics & Variants", "07_ngs_fastq_qc_assembly_concepts.ipynb", "NGS reads, Phred FASTQ QC, Lander-Waterman coverage, N50"),
    ("08", "Genomics & Variants", "08_genome_annotation_variant_analysis.ipynb", "Genome annotation, VCF genotypes, and coding impact"),
    ("09", "Transcriptomics & ML", "09_rnaseq_counts_normalization_de.ipynb", "Bulk RNA-seq normalization (CPM, TPM, size factors) & volcano DE"),
    ("10", "Transcriptomics & ML", "10_multivariate_statistics_pca_clustering.ipynb", "High-dimensional SVD/PCA, hierarchical clustering, batch pitfalls"),
    ("11", "Transcriptomics & ML", "11_machine_learning_for_bioinformatics.ipynb", "Leakage-safe ML pipelines, ROC/PR calibration, model interpretation"),
    ("12", "Structure & AI", "12_protein_bioinformatics_structure.ipynb", "Protein composition, hydropathy, 3D PDB coordinates & contact maps"),
    ("13", "Workflows & Practice", "13_reproducible_research_capstone.ipynb", "Reproducible research architecture & integrated multi-step capstone"),
    ("14", "Workflows & Practice", "14_dna_analysis_workflows.ipynb", "End-to-end DNA workflows from raw reads to biological evidence"),
    ("15", "Structure & AI", "15_alphafold_and_ai_in_biology.ipynb", "AlphaFold2/3, MSAs, pLDDT/PAE confidence, and protein language models"),
    ("16", "Workflows & Practice", "16_open_source_bioinformatics_ai_ecosystem.ipynb", "Navigating the open-source bioinformatics & AI-bio software ecosystem"),
    ("17", "Genetics & Evolution", "17_human_genetics_traits_disease_risk.ipynb", "Human genetics, Hardy-Weinberg, VUS, and safe PRS interpretation"),
    ("18", "Genetics & Evolution", "18_phylogenetics_and_molecular_evolution.ipynb", "Molecular evolution, substitution models, and UPGMA phylogenetics"),
    ("19", "Transcriptomics & ML", "19_single_cell_rnaseq_foundations.ipynb", "Single-cell RNA-seq QC, log1p normalization, HVGs, and cell markers"),
]


def cmd_list(_args: argparse.Namespace) -> int:
    print(f"Open Bioinformatics Curriculum (v{__version__}) — 20 Free Interactive Modules\n")
    print(f"{'ID':<4} {'Track':<22} {'Summary'}")
    print("-" * 86)
    for mod_id, track, _fname, summary in CURRICULUM_MODULES:
        print(f"{mod_id:<4} {track:<22} {summary}")
    return 0


def cmd_inspect(args: argparse.Namespace) -> int:
    path = Path(args.path)
    if not path.exists():
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 1

    suffix = path.suffix.lower()
    if suffix in {".fasta", ".fa", ".faa", ".fna"}:
        records = bu.read_fasta(path)
        lengths = [len(seq) for seq in records.values()]
        total_bp = sum(lengths)
        combined = "".join(records.values())
        is_dna = set(combined[:500]).issubset(set("ACGTN"))
        print(f"FASTA summary: {path.name}")
        print(f"  Records      : {len(records)}")
        print(f"  Total length : {total_bp:,} {'bp' if is_dna else 'aa'}")
        print(f"  N50 length   : {bu.n50(lengths):,}")
        if is_dna:
            print(f"  GC fraction  : {bu.gc_fraction(combined):.4f}")
            print(f"  CpG O/E      : {bu.cpg_oe_ratio(combined):.4f}")
        return 0

    if suffix in {".fastq", ".fq"}:
        df = bu.read_fastq(path)
        quals = [bu.mean_read_quality(q) for q in df["quality"]]
        lengths = [len(s) for s in df["sequence"]]
        print(f"FASTQ summary: {path.name}")
        print(f"  Reads            : {len(df):,}")
        print(f"  Mean read length : {sum(lengths) / max(len(lengths), 1):.1f} bp")
        print(f"  Mean Phred score : {sum(quals) / max(len(quals), 1):.2f}")
        return 0

    if suffix in {".vcf"}:
        df = bu.parse_vcf(path)
        print(f"VCF summary: {path.name}")
        print(f"  Variant sites : {len(df):,}")
        print(f"  Chromosomes   : {', '.join(sorted(df['chrom'].unique())) if not df.empty else 'none'}")
        print(f"  PASS variants : {int((df['filter'] == 'PASS').sum()) if not df.empty else 0}")
        return 0

    if suffix in {".gff", ".gff3"}:
        df = bu.parse_gff3(path)
        print(f"GFF3 summary: {path.name}")
        print(f"  Features      : {len(df):,}")
        if not df.empty:
            counts = df["feature"].value_counts().to_dict()
            print(f"  Feature types : {counts}")
        return 0

    if suffix in {".pdb"}:
        df = bu.pdb_atoms(path)
        ca = df[df["atom"] == "CA"]
        print(f"PDB summary: {path.name}")
        print(f"  Total atoms   : {len(df):,}")
        print(f"  C-alpha count : {len(ca):,}")
        print(f"  Chains        : {', '.join(sorted(df['chain'].unique())) if not df.empty else 'none'}")
        return 0

    print(f"Unsupported extension '{suffix}'. Supported: .fasta/.fa, .fastq/.fq, .vcf, .gff3, .pdb", file=sys.stderr)
    return 1


def cmd_doctor(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    notebooks = sorted((root / "notebooks").glob("*.ipynb"))
    manifest = root / "data" / "course_data_manifest.csv"
    print(f"Open Bioinformatics Doctor (v{__version__})")
    print(f"  Python        : {sys.version.split()[0]}")
    print(f"  Course root   : {root}")
    print(f"  Notebooks     : {len(notebooks)} found")
    print(f"  Data manifest : {'OK' if manifest.exists() else 'MISSING (run `make data`)'}")
    return 0 if manifest.exists() and len(notebooks) >= 18 else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="bioinfo-course",
        description="Open Bioinformatics CLI: inspect biological files and explore the 20-module curriculum.",
    )
    parser.add_argument("--version", action="version", version=f"bioinfo-course {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="List all 20 curriculum modules and tracks")
    p_list.set_defaults(func=cmd_list)

    p_inspect = sub.add_parser("inspect", help="Print a quick QC summary of a FASTA, FASTQ, VCF, GFF3, or PDB file")
    p_inspect.add_argument("path", help="Path to biological data file")
    p_inspect.set_defaults(func=cmd_inspect)

    p_doc = sub.add_parser("doctor", help="Check local course environment, notebooks, and data manifest")
    p_doc.add_argument("--root", default=".", help="Path to repository root (default: current directory)")
    p_doc.set_defaults(func=cmd_doctor)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
