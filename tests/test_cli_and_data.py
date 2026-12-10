"""Integration tests for CLI subcommands and bundled course datasets."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from bioinfo_course import cli, utils as bu


ROOT = Path(__file__).resolve().parents[1]


def test_cli_list_and_inspect(capsys) -> None:
    assert cli.main(["list"]) == 0
    out = capsys.readouterr().out
    assert "18" in out and "19" in out

    assert cli.main(["inspect", str(ROOT / "data/raw/genomes/sars_cov_2_nc_045512.fasta")]) == 0
    out = capsys.readouterr().out
    assert "29,903 bp" in out

    assert cli.main(["inspect", str(ROOT / "data/derived/simulated_sars_reads.fastq")]) == 0
    assert cli.main(["inspect", str(ROOT / "data/derived/toy_variants.vcf")]) == 0
    assert cli.main(["inspect", str(ROOT / "data/derived/sars_cov_2_annotations.gff3")]) == 0
    assert cli.main(["inspect", str(ROOT / "data/raw/structures/1crn.pdb")]) == 0


def test_globin_phylogeny_recovers_biological_clades() -> None:
    seqs = bu.read_fasta(ROOT / "data/derived/globin_evolution_panel.fasta")
    dist_df = bu.evolutionary_distance_matrix(seqs, molecule="protein")
    tree = bu.upgma_tree(dist_df)
    newick = bu.tree_to_newick(tree)
    # Human and Chimpanzee beta-globin have 0.0 evolutionary distance and group tightly with Gorilla
    assert dist_df.loc["HBB_HUMAN", "HBB_PANTR"] == 0.0
    assert dist_df.loc["HBB_HUMAN", "HBB_GORGO"] < dist_df.loc["HBB_HUMAN", "HBA_HUMAN"]
    assert dist_df.loc["HBB_HUMAN", "HBA_HUMAN"] < dist_df.loc["HBB_HUMAN", "MYG_HUMAN"]
    assert "MYG_HUMAN" in newick and "HBA_HUMAN" in newick


def test_single_cell_panel_Recovers_expected_qc_and_populations() -> None:
    counts = pd.read_csv(ROOT / "data/derived/single_cell_pbmc_counts.csv", index_col=0)
    meta = pd.read_csv(ROOT / "data/derived/single_cell_pbmc_metadata.csv").set_index("cell_id")
    qc = bu.single_cell_qc_metrics(counts)
    hq_mask = (qc["total_counts"] >= 80) & (qc["n_genes_by_counts"] >= 18) & (qc["pct_counts_mt"] < 20.0)
    # Filtering removes low-quality simulated droplets while retaining the 5 healthy immune populations
    filtered_pops = set(meta.loc[hq_mask, "true_population"].unique())
    assert {"CD4_T", "CD8_NK", "B_Cell", "CD14_Mono", "Dendritic"}.issubset(filtered_pops)
    assert "Damaged_Cell" not in filtered_pops
