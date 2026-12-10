from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REQUIRED_DATA = [
    "data/course_data_manifest.csv",
    "data/raw/genomes/sars_cov_2_nc_045512.fasta",
    "data/raw/genomes/sars_cov_2_nc_045512.gb",
    "data/raw/proteins/uniprot_P69905_HBA_HUMAN.fasta",
    "data/raw/proteins/uniprot_P68871_HBB_HUMAN.fasta",
    "data/raw/proteins/uniprot_P02144_MYG_HUMAN.fasta",
    "data/raw/proteins/uniprot_P02185_MYG_PHYMC.fasta",
    "data/raw/structures/1crn.pdb",
    "data/raw/ml/wdbc.data",
    "data/raw/ml/wdbc.names",
    "data/raw/rnaseq/GSE71176_sample_metadata.txt",
    "data/raw/rnaseq/Mus_musculus.NCBIM37.65.gtf.gz",
    "data/processed/rnaseq_counts_matrix.csv",
    "data/processed/rnaseq_sample_metadata.csv",
    "data/processed/rnaseq_gene_lengths.csv",
    "data/processed/wdbc_breast_cancer.csv",
    "data/processed/software_catalog.csv",
    "data/processed/educational_variant_catalog.csv",
    "data/processed/educational_hair_loss_prs_markers.csv",
    "data/derived/simulated_sars_reads.fastq",
    "data/derived/toy_variants.vcf",
    "data/derived/sars_cov_2_annotations.gff3",
    "data/derived/globin_and_myoglobin_proteins.fasta",
    "data/derived/globin_evolution_panel.fasta",
    "data/derived/viral_phylogeny_benchmark.fasta",
    "data/derived/single_cell_pbmc_counts.csv",
    "data/derived/single_cell_pbmc_metadata.csv",
    "data/derived/educational_human_genotypes.csv",
]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_checksum_file(path: Path) -> list[str]:
    failures = []
    if not path.exists():
        return [f"missing checksum file: {path.relative_to(ROOT)}"]
    for raw in path.read_text().splitlines():
        if not raw.strip():
            continue
        expected, rel = raw.split(maxsplit=1)
        rel = rel.lstrip("*")
        target = ROOT / rel
        if not target.exists():
            failures.append(f"missing file listed in {path.name}: {rel}")
            continue
        actual = sha256(target)
        if actual != expected:
            failures.append(f"checksum mismatch: {rel}")
    return failures


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify course datasets and optional offline wheelhouse.")
    parser.add_argument(
        "--data-only",
        action="store_true",
        help="Verify dataset files and SHA-256 checksums without requiring local vendor/wheels.",
    )
    args = parser.parse_args(argv)

    failures = []
    for rel in REQUIRED_DATA:
        path = ROOT / rel
        if not path.exists() or path.stat().st_size == 0:
            failures.append(f"missing or empty data file: {rel}")

    failures.extend(verify_checksum_file(ROOT / "data/checksums.sha256"))

    wheels_dir = ROOT / "vendor/wheels"
    wheels = sorted(wheels_dir.glob("*.whl")) if wheels_dir.exists() else []
    if not args.data_only:
        lock = ROOT / "requirements-lock.txt"
        if not lock.exists():
            failures.append("missing requirements-lock.txt")
        if len(wheels) < 10:
            failures.append(
                f"local wheelhouse not built (found {len(wheels)} wheels); run `make vendor-wheels` for air-gapped bundling"
            )
        else:
            failures.extend(verify_checksum_file(wheels_dir / "checksums.sha256"))

    if failures:
        print("Verification failed:")
        for item in failures:
            print(f"  - {item}")
        return 1

    data_size = sum(
        path.stat().st_size
        for path in (ROOT / "data").glob("**/*")
        if path.is_file() and path.name != ".DS_Store"
    )
    if args.data_only:
        print(f"data bundle ok: {len(REQUIRED_DATA)} required files, data={data_size / 1024 / 1024:.1f} MiB")
    else:
        wheel_size = sum(path.stat().st_size for path in wheels)
        print(
            f"offline bundle ok: {len(wheels)} wheels, "
            f"data={data_size / 1024 / 1024:.1f} MiB, wheels={wheel_size / 1024 / 1024:.1f} MiB"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
