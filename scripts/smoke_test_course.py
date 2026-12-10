from __future__ import annotations

import sys
from pathlib import Path

import nbformat
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from bioinfo_course import utils as bu


REQUIRED_FILES = [
    "data/course_data_manifest.csv",
    "data/raw/genomes/sars_cov_2_nc_045512.fasta",
    "data/raw/genomes/sars_cov_2_nc_045512.gb",
    "data/derived/simulated_sars_reads.fastq",
    "data/derived/toy_variants.vcf",
    "data/derived/sars_cov_2_annotations.gff3",
    "data/derived/globin_evolution_panel.fasta",
    "data/derived/viral_phylogeny_benchmark.fasta",
    "data/derived/single_cell_pbmc_counts.csv",
    "data/derived/single_cell_pbmc_metadata.csv",
    "data/processed/rnaseq_counts_matrix.csv",
    "data/processed/rnaseq_sample_metadata.csv",
    "data/processed/rnaseq_gene_lengths.csv",
    "data/processed/wdbc_breast_cancer.csv",
]


def main() -> int:
    missing = [path for path in REQUIRED_FILES if not (ROOT / path).exists()]
    if missing:
        print("Missing required files:")
        for path in missing:
            print(f"  {path}")
        return 1

    notebooks = sorted((ROOT / "notebooks").glob("*.ipynb"))
    if len(notebooks) < 18:
        print(f"Expected at least 18 notebooks; found {len(notebooks)}.")
        return 1

    for notebook_path in notebooks:
        nb = nbformat.read(notebook_path, as_version=4)
        for index, cell in enumerate(nb.cells):
            if cell.cell_type == "code":
                compile(cell.source, f"{notebook_path.name}:cell{index}", "exec")

    name, seq = bu.first_fasta(ROOT / "data/raw/genomes/sars_cov_2_nc_045512.fasta")
    assert "NC_045512.2" in name
    assert len(seq) > 29000
    assert 0.35 < bu.gc_fraction(seq) < 0.45

    reads = bu.read_fastq(ROOT / "data/derived/simulated_sars_reads.fastq", limit=5)
    assert len(reads) == 5

    vcf = bu.parse_vcf(ROOT / "data/derived/toy_variants.vcf")
    assert len(vcf) >= 20

    counts = pd.read_csv(ROOT / "data/processed/rnaseq_counts_matrix.csv", index_col=0)
    assert counts.shape[1] == 12
    assert counts.shape[0] > 1000

    sc = pd.read_csv(ROOT / "data/derived/single_cell_pbmc_counts.csv", index_col=0)
    assert sc.shape == (240, 72)

    globins = bu.read_fasta(ROOT / "data/derived/globin_evolution_panel.fasta")
    assert len(globins) == 6

    print(
        f"smoke test passed: {len(notebooks)} notebooks, "
        f"{counts.shape[0]} bulk RNA-seq genes, {sc.shape[0]} single-cell droplets"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
