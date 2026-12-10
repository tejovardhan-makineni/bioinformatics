"""Comprehensive unit tests for first-principles bioinformatics algorithms in `bioinfo_course`."""

from __future__ import annotations

import math

import numpy as np
import pandas as pd
import pytest

from bioinfo_course import utils as bu


def test_sequence_composition_and_central_dogma() -> None:
    seq = "ATGCGCATTA"
    assert math.isclose(bu.gc_fraction(seq), 0.4)
    assert bu.reverse_complement("ATGC") == "GCAT"
    assert bu.transcribe("ATGGCC") == "AUGGCC"
    assert bu.translate("ATGGCCAAATAA", stop_at_stop=True) == "MAK"
    assert bu.translate("ATGGCCAAATAA", stop_at_stop=False) == "MAK*"
    counts = bu.nucleotide_counts("AACCGGTTN")
    assert counts.to_dict() == {"A": 2, "C": 2, "G": 2, "T": 2, "N": 1}


def test_cpg_ratio_and_shannon_entropy() -> None:
    # Uniform ACGT string has max 2.0 bits of entropy
    assert math.isclose(bu.shannon_entropy("ACGTACGT"), 2.0, rel_tol=1e-6)
    assert bu.shannon_entropy("AAAAAAAA") == 0.0
    # Sequence rich in CG dinucleotides has CpG O/E > 1
    assert bu.cpg_oe_ratio("CGCGCGCG") > 1.5
    # Sequence with C and G but zero CG dinucleotides has CpG O/E == 0
    assert bu.cpg_oe_ratio("GGGCCC") == 0.0


def test_kmers_gc_windows_and_orfs() -> None:
    kmers = bu.kmer_counts("ATATANAT", 2)
    assert kmers["AT"] == 3
    assert kmers["TA"] == 2
    assert "AN" not in kmers

    win = bu.gc_windows("GGGGAAAA", window=4, step=4)
    assert list(win["gc"]) == [1.0, 0.0]

    coding = "AAA" + "ATG" + ("GCT" * 55) + "TAA" + "CCC"
    orfs = bu.find_orfs(coding, min_aa=50)
    assert len(orfs) == 1
    assert orfs.loc[0, "strand"] == "+"
    assert orfs.loc[0, "aa_length"] == 56


def test_pwm_information_and_scanning() -> None:
    motifs = ["TATAAA", "TATAAA", "TATAAT", "TATAAA"]
    pwm = bu.build_pwm(motifs, pseudocount=0.05)
    assert pwm.shape == (4, 6)
    assert np.allclose(pwm.sum(axis=0), 1.0)

    ic = bu.pwm_information_content(pwm)
    assert (ic > 1.0).sum() >= 5  # Highly conserved TATA box positions

    lo = bu.pwm_log_odds(pwm)
    hits = bu.scan_pwm("GGGGGGTATAAAGGGGGG", lo, threshold=5.0, both_strands=True)
    assert not hits.empty
    assert hits.iloc[0]["sequence"] == "TATAAA"
    assert hits.iloc[0]["strand"] == "+"


def test_phred_and_n50() -> None:
    assert bu.phred_scores("!I") == [0, 40]
    assert math.isclose(bu.phred_to_error_prob(30), 0.001)
    assert math.isclose(bu.mean_read_quality("IIIII"), 40.0)
    assert bu.n50([100, 50, 30, 20]) == 100
    assert bu.n50([60, 50, 40, 30, 20]) == 50


def test_needleman_wunsch_and_smith_waterman() -> None:
    nw = bu.needleman_wunsch("GATTACA", "GCATGCU", match=1, mismatch=-1, gap=-1)
    assert nw["score"] == 0
    a1, a2 = nw["alignment"]
    assert len(a1) == len(a2)

    sw = bu.smith_waterman("XXXXACGTYYYY", "ZZZZACGTWWWW", match=3, mismatch=-3, gap=-2)
    assert sw["score"] == 12
    assert sw["alignment"] == ("ACGT", "ACGT")
    assert math.isclose(bu.percent_identity("AC-GT", "ACGGT"), 1.0)


def test_evolutionary_distances_and_upgma() -> None:
    assert bu.jukes_cantor_distance(0.0) == 0.0
    # Saturation correction always >= raw p-distance
    assert bu.jukes_cantor_distance(0.25) > 0.25
    assert bu.protein_evolutionary_distance(0.30, kimura=True) > 0.30

    # Ultrametric distance matrix: ((A, B):1, C:3)
    dist_df = pd.DataFrame(
        [[0.0, 2.0, 6.0], [2.0, 0.0, 6.0], [6.0, 6.0, 0.0]],
        index=["A", "B", "C"],
        columns=["A", "B", "C"],
    )
    tree = bu.upgma_tree(dist_df)
    newick = bu.tree_to_newick(tree)
    assert "(A:1.0000,B:1.0000):2.0000" in newick
    assert "C:3.0000" in newick
    segments, leaves = bu.tree_plot_segments(tree)
    assert len(leaves) == 3
    assert len(segments) == 6


def test_fdr_and_bulk_rnaseq_normalizations() -> None:
    q = bu.bh_fdr([0.001, 0.01, 0.20, 0.80])
    assert list(q) == sorted(q)
    assert q[0] < 0.01

    counts = pd.DataFrame(
        {"S1": [100, 200, 700], "S2": [200, 400, 1400]},
        index=["G1", "G2", "G3"],
    )
    lengths = pd.Series({"G1": 1000, "G2": 2000, "G3": 1000})
    assert np.allclose(bu.cpm(counts).sum(axis=0), 1_000_000.0)
    assert np.allclose(bu.tpm(counts, lengths).sum(axis=0), 1_000_000.0)

    sf = bu.median_of_ratios_size_factors(counts)
    # S2 has exactly 2x counts of S1 -> ratio S2/S1 must be 2.0
    assert math.isclose(sf["S2"] / sf["S1"], 2.0, rel_tol=1e-6)


def test_single_cell_workflow_helpers() -> None:
    sc_counts = pd.DataFrame(
        {
            "CD3D": [20, 18, 0, 0],
            "MS4A1": [0, 0, 25, 22],
            "ACTB": [10, 12, 11, 9],
            "MT-CO1": [2, 1, 3, 40],
        },
        index=["c1", "c2", "c3", "c4"],
    )
    qc = bu.single_cell_qc_metrics(sc_counts)
    assert qc.loc["c4", "pct_counts_mt"] > 50.0
    assert qc.loc["c1", "n_genes_by_counts"] == 3

    norm = bu.sc_normalize_log1p(sc_counts)
    assert (norm >= 0).all().all()

    hvg = bu.highly_variable_genes(norm, n_top=2)
    assert hvg["highly_variable"].sum() == 2

    labels = pd.Series(["T", "T", "B", "B"], index=sc_counts.index)
    markers = bu.rank_marker_genes(norm, labels, top_n=2)
    b_top = markers[markers["cluster"] == "B"].iloc[0]["gene"]
    t_top = markers[markers["cluster"] == "T"].iloc[0]["gene"]
    assert b_top == "MS4A1"
    assert t_top == "CD3D"


def test_structure_hydropathy_and_statistical_genetics() -> None:
    coords = np.array([[0.0, 0.0, 0.0], [3.0, 4.0, 0.0]])
    dmat = bu.pairwise_distances(coords)
    assert math.isclose(dmat[0, 1], 5.0)

    hp = bu.hydropathy_profile("IIIIVVVVLLLLRRRRKKKKDDDD", window=5)
    assert hp.iloc[0]["hydropathy"] > 3.0
    assert hp.iloc[-1]["hydropathy"] < -3.0

    # Exact HWE proportions (p=0.6, q=0.4, N=100 -> 36, 48, 16)
    hwe = bu.hardy_weinberg_test(36, 48, 16)
    assert math.isclose(hwe["chi2"], 0.0, abs_tol=1e-9)
    assert math.isclose(hwe["pvalue"], 1.0, abs_tol=1e-9)

    prs = bu.compute_prs([1, 2, 0], [0.3, 0.2, 0.5], pop_mean=0.7, pop_sd=0.2)
    assert math.isclose(prs["raw_prs"], 0.7)
    assert math.isclose(prs["z_score"], 0.0, abs_tol=1e-9)
    assert math.isclose(prs["percentile"], 50.0, abs_tol=1e-6)
