"""First-principles bioinformatics algorithms and file parsers for Open Bioinformatics.

Every function in this module prioritizes mathematical clarity, readability, and zero
opaque magic so learners can inspect how production C/Rust/R tools operate internally.
"""

from __future__ import annotations

from collections import Counter
from pathlib import Path
import math
import re

import numpy as np
import pandas as pd
from scipy import stats


DNA_COMPLEMENT = str.maketrans("ACGTNacgtn", "TGCANtgcan")
RNA_COMPLEMENT = str.maketrans("ACGUNacgun", "UGCANugcan")


CODON_TABLE: dict[str, str] = {
    "TTT": "F", "TTC": "F", "TTA": "L", "TTG": "L",
    "TCT": "S", "TCC": "S", "TCA": "S", "TCG": "S",
    "TAT": "Y", "TAC": "Y", "TAA": "*", "TAG": "*",
    "TGT": "C", "TGC": "C", "TGA": "*", "TGG": "W",
    "CTT": "L", "CTC": "L", "CTA": "L", "CTG": "L",
    "CCT": "P", "CCC": "P", "CCA": "P", "CCG": "P",
    "CAT": "H", "CAC": "H", "CAA": "Q", "CAG": "Q",
    "CGT": "R", "CGC": "R", "CGA": "R", "CGG": "R",
    "ATT": "I", "ATC": "I", "ATA": "I", "ATG": "M",
    "ACT": "T", "ACC": "T", "ACA": "T", "ACG": "T",
    "AAT": "N", "AAC": "N", "AAA": "K", "AAG": "K",
    "AGT": "S", "AGC": "S", "AGA": "R", "AGG": "R",
    "GTT": "V", "GTC": "V", "GTA": "V", "GTG": "V",
    "GCT": "A", "GCC": "A", "GCA": "A", "GCG": "A",
    "GAT": "D", "GAC": "D", "GAA": "E", "GAG": "E",
    "GGT": "G", "GGC": "G", "GGA": "G", "GGG": "G",
}

KYTE_DOOLITTLE_HYDROPATHY: dict[str, float] = {
    "I": 4.5, "V": 4.2, "L": 3.8, "F": 2.8, "C": 2.5,
    "M": 1.9, "A": 1.8, "G": -0.4, "T": -0.7, "S": -0.8,
    "W": -0.9, "Y": -1.3, "P": -1.6, "H": -3.2, "E": -3.5,
    "Q": -3.5, "D": -3.5, "N": -3.5, "K": -3.9, "R": -4.5,
}


# ---------------------------------------------------------------------------
# FASTA, sequence composition, central dogma, k-mers, and ORFs
# ---------------------------------------------------------------------------

def read_fasta(path: str | Path) -> dict[str, str]:
    """Read a multi-record FASTA file into a dict mapping header -> uppercase sequence."""
    records: dict[str, list[str]] = {}
    header: str | None = None
    with Path(path).open() as handle:
        for raw in handle:
            line = raw.strip()
            if not line:
                continue
            if line.startswith(">"):
                header = line[1:]
                records[header] = []
            elif header is None:
                raise ValueError(f"Sequence line before FASTA header in {path}")
            else:
                records[header].append(line)
    return {name: "".join(seq).upper() for name, seq in records.items()}


def first_fasta(path: str | Path) -> tuple[str, str]:
    """Return `(header, sequence)` for the first record in a FASTA file."""
    records = read_fasta(path)
    if not records:
        raise ValueError(f"No records found in {path}")
    return next(iter(records.items()))


def nucleotide_counts(seq: str) -> pd.Series:
    """Count A, C, G, T, and N bases in a DNA sequence."""
    seq = seq.upper()
    counts = Counter(seq)
    return pd.Series({base: counts.get(base, 0) for base in "ACGTN"}, name="count")


def gc_fraction(seq: str) -> float:
    """Compute GC fraction over unambiguous called bases (A, C, G, T)."""
    seq = seq.upper()
    called = sum(seq.count(base) for base in "ACGT")
    return 0.0 if called == 0 else (seq.count("G") + seq.count("C")) / called


def cpg_oe_ratio(seq: str) -> float:
    """Compute CpG observed-to-expected ratio: f(CG) / (f(C) * f(G))."""
    seq = "".join(ch for ch in seq.upper() if ch in "ACGT")
    n = len(seq)
    if n < 2:
        return 0.0
    p_c = seq.count("C") / n
    p_g = seq.count("G") / n
    if p_c == 0.0 or p_g == 0.0:
        return 0.0
    obs_cg = sum(1 for i in range(n - 1) if seq[i : i + 2] == "CG") / (n - 1)
    return obs_cg / (p_c * p_g)


def shannon_entropy(seq: str, alphabet: str = "ACGT") -> float:
    """Compute Shannon sequence complexity (in bits) over symbols in `alphabet`."""
    filtered = [ch for ch in seq.upper() if ch in alphabet]
    n = len(filtered)
    if n == 0:
        return 0.0
    counts = Counter(filtered)
    return -sum((c / n) * math.log2(c / n) for c in counts.values() if c > 0)


def reverse_complement(seq: str) -> str:
    """Return the reverse complement of a DNA sequence (`5'->3'`)."""
    return seq.translate(DNA_COMPLEMENT)[::-1].upper()


def transcribe(seq: str) -> str:
    """Transcribe coding-strand DNA into RNA (`T -> U`)."""
    return seq.upper().replace("T", "U")


def translate(seq: str, frame: int = 0, stop_at_stop: bool = False) -> str:
    """Translate a DNA or RNA sequence into single-letter amino acids."""
    seq = seq.upper().replace("U", "T")
    amino_acids = []
    for i in range(frame, len(seq) - 2, 3):
        aa = CODON_TABLE.get(seq[i : i + 3], "X")
        if aa == "*" and stop_at_stop:
            break
        amino_acids.append(aa)
    return "".join(amino_acids)


def kmer_counts(seq: str, k: int) -> Counter:
    """Count unambiguous k-mers (excluding windows containing 'N')."""
    seq = seq.upper()
    return Counter(seq[i : i + k] for i in range(0, len(seq) - k + 1) if "N" not in seq[i : i + k])


def gc_windows(seq: str, window: int, step: int | None = None) -> pd.DataFrame:
    """Compute sliding-window GC fraction across 1-based genomic coordinates."""
    if step is None:
        step = window
    rows = []
    for start in range(0, max(len(seq) - window + 1, 1), step):
        end = min(start + window, len(seq))
        subseq = seq[start:end]
        rows.append({"start": start + 1, "end": end, "gc": gc_fraction(subseq)})
    return pd.DataFrame(rows)


def find_orfs(seq: str, min_aa: int = 50) -> pd.DataFrame:
    """Scan all 6 reading frames (`+` and `-` strands) for start-to-stop ORFs >= `min_aa`."""
    rows = []
    for strand, strand_seq in [("+", seq.upper()), ("-", reverse_complement(seq))]:
        for frame in range(3):
            protein = translate(strand_seq, frame=frame, stop_at_stop=False)
            aa_start = None
            for i, aa in enumerate(protein + "*"):
                if aa == "M" and aa_start is None:
                    aa_start = i
                if aa == "*" and aa_start is not None:
                    aa_len = i - aa_start
                    if aa_len >= min_aa:
                        nt_start = frame + aa_start * 3
                        nt_end = frame + i * 3 + 2
                        if strand == "+":
                            start, end = nt_start + 1, min(nt_end + 1, len(seq))
                        else:
                            start, end = len(seq) - nt_end, len(seq) - nt_start
                        rows.append(
                            {
                                "strand": strand,
                                "frame": frame,
                                "start": start,
                                "end": end,
                                "aa_length": aa_len,
                                "protein_prefix": translate(strand_seq[nt_start : nt_start + 60]),
                            }
                        )
                    aa_start = None
    if not rows:
        return pd.DataFrame(columns=["strand", "frame", "start", "end", "aa_length", "protein_prefix"])
    return pd.DataFrame(rows).sort_values(["aa_length"], ascending=False).reset_index(drop=True)


# ---------------------------------------------------------------------------
# Motifs & Position Weight Matrices (PWMs)
# ---------------------------------------------------------------------------

def build_pwm(motifs: list[str], pseudocount: float = 0.25, alphabet: str = "ACGT") -> pd.DataFrame:
    """Construct a Position Weight Matrix (rows=alphabet, columns=0..L-1) with Laplace pseudocounts."""
    if not motifs:
        raise ValueError("motifs must be non-empty")
    length = len(motifs[0])
    if any(len(m) != length for m in motifs):
        raise ValueError("All motif instances must have identical length")
    counts = {b: [pseudocount] * length for b in alphabet}
    for motif in motifs:
        for pos, ch in enumerate(motif.upper()):
            if ch in counts:
                counts[ch][pos] += 1.0
    df = pd.DataFrame(counts, index=range(length)).T
    return df.div(df.sum(axis=0), axis=1)


def pwm_information_content(pwm: pd.DataFrame) -> pd.Series:
    """Compute position-wise Shannon information content (bits), max = log2(|alphabet|)."""
    max_bits = math.log2(len(pwm.index))
    ic = []
    for col in pwm.columns:
        probs = pwm[col].to_numpy(dtype=float)
        entropy = -sum(p * math.log2(p) for p in probs if p > 0)
        ic.append(max(0.0, max_bits - entropy))
    return pd.Series(ic, index=pwm.columns, name="bits")


def pwm_log_odds(pwm: pd.DataFrame, background: dict[str, float] | None = None) -> pd.DataFrame:
    """Convert a probability PWM into a log2-odds scoring matrix against background frequencies."""
    if background is None:
        uniform = 1.0 / len(pwm.index)
        background = {b: uniform for b in pwm.index}
    bg_series = pd.Series({b: background[b] for b in pwm.index}, dtype=float)
    return np.log2(pwm.div(bg_series, axis=0))


def scan_pwm(seq: str, log_odds: pd.DataFrame, threshold: float = 0.0, both_strands: bool = True) -> pd.DataFrame:
    """Scan a DNA sequence (and optionally its reverse complement) with a log-odds PWM."""
    seq_u = seq.upper()
    motif_len = log_odds.shape[1]
    lookup = log_odds.to_dict()
    hits = []
    strands = [("+", seq_u)]
    if both_strands:
        strands.append(("-", reverse_complement(seq_u)))
    for strand, s in strands:
        for i in range(0, len(s) - motif_len + 1):
            window = s[i : i + motif_len]
            if any(ch not in log_odds.index for ch in window):
                continue
            score = sum(lookup[pos][ch] for pos, ch in enumerate(window))
            if score >= threshold:
                start_1b = (i + 1) if strand == "+" else (len(seq_u) - i - motif_len + 1)
                end_1b = start_1b + motif_len - 1
                hits.append(
                    {
                        "start": start_1b,
                        "end": end_1b,
                        "strand": strand,
                        "sequence": window,
                        "score": float(score),
                    }
                )
    if not hits:
        return pd.DataFrame(columns=["start", "end", "strand", "sequence", "score"])
    return pd.DataFrame(hits).sort_values("score", ascending=False).reset_index(drop=True)


# ---------------------------------------------------------------------------
# FASTQ, Phred quality control, and assembly metrics
# ---------------------------------------------------------------------------

def read_fastq(path: str | Path, limit: int | None = None) -> pd.DataFrame:
    """Parse a FASTQ file into a DataFrame with columns `read_id`, `sequence`, `quality`."""
    rows = []
    with Path(path).open() as handle:
        while True:
            name = handle.readline().strip()
            if not name:
                break
            seq = handle.readline().strip()
            plus = handle.readline().strip()
            qual = handle.readline().strip()
            if not plus.startswith("+"):
                raise ValueError(f"Malformed FASTQ record after {name}")
            rows.append({"read_id": name[1:], "sequence": seq, "quality": qual})
            if limit is not None and len(rows) >= limit:
                break
    return pd.DataFrame(rows)


def phred_scores(quality: str) -> list[int]:
    """Decode Phred+33 ASCII quality string into integer Q scores."""
    return [ord(char) - 33 for char in quality]


def phred_to_error_prob(q: float | np.ndarray) -> float | np.ndarray:
    """Convert Phred quality score Q into base-call error probability P = 10^(-Q/10)."""
    return 10.0 ** (-np.asarray(q, dtype=float) / 10.0) if isinstance(q, np.ndarray) else 10.0 ** (-float(q) / 10.0)


def mean_read_quality(quality: str) -> float:
    """Compute arithmetic mean Phred+33 quality across a read."""
    scores = phred_scores(quality)
    return float(np.mean(scores)) if scores else float("nan")


def n50(lengths) -> int:
    """Compute assembly N50 contig/read length."""
    values = sorted([int(x) for x in lengths if int(x) > 0], reverse=True)
    half = sum(values) / 2
    running = 0
    for length in values:
        running += length
        if running >= half:
            return length
    return 0


# ---------------------------------------------------------------------------
# Dynamic Programming Sequence Alignment
# ---------------------------------------------------------------------------

def needleman_wunsch(seq1: str, seq2: str, match: int = 1, mismatch: int = -1, gap: int = -2) -> dict:
    """Global pairwise alignment via Needleman-Wunsch dynamic programming."""
    n, m = len(seq1), len(seq2)
    score = np.zeros((n + 1, m + 1), dtype=int)
    trace = np.empty((n + 1, m + 1), dtype=object)
    trace[0, 0] = ""
    for i in range(1, n + 1):
        score[i, 0] = score[i - 1, 0] + gap
        trace[i, 0] = "U"
    for j in range(1, m + 1):
        score[0, j] = score[0, j - 1] + gap
        trace[0, j] = "L"
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            diag = score[i - 1, j - 1] + (match if seq1[i - 1] == seq2[j - 1] else mismatch)
            up = score[i - 1, j] + gap
            left = score[i, j - 1] + gap
            best = max(diag, up, left)
            score[i, j] = best
            trace[i, j] = "D" if best == diag else ("U" if best == up else "L")
    aln1, aln2 = [], []
    i, j = n, m
    while i > 0 or j > 0:
        move = trace[i, j]
        if move == "D":
            aln1.append(seq1[i - 1])
            aln2.append(seq2[j - 1])
            i -= 1
            j -= 1
        elif move == "U":
            aln1.append(seq1[i - 1])
            aln2.append("-")
            i -= 1
        else:
            aln1.append("-")
            aln2.append(seq2[j - 1])
            j -= 1
    return {"score": int(score[n, m]), "matrix": score, "alignment": ("".join(reversed(aln1)), "".join(reversed(aln2)))}


def smith_waterman(seq1: str, seq2: str, match: int = 2, mismatch: int = -1, gap: int = -2) -> dict:
    """Local pairwise alignment via Smith-Waterman dynamic programming."""
    n, m = len(seq1), len(seq2)
    score = np.zeros((n + 1, m + 1), dtype=int)
    trace = np.empty((n + 1, m + 1), dtype=object)
    best_cell = (0, 0)
    best_score = 0
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            diag = score[i - 1, j - 1] + (match if seq1[i - 1] == seq2[j - 1] else mismatch)
            up = score[i - 1, j] + gap
            left = score[i, j - 1] + gap
            best = max(0, diag, up, left)
            score[i, j] = best
            trace[i, j] = "" if best == 0 else ("D" if best == diag else ("U" if best == up else "L"))
            if best > best_score:
                best_score = best
                best_cell = (i, j)
    aln1, aln2 = [], []
    i, j = best_cell
    while i > 0 and j > 0 and score[i, j] > 0:
        move = trace[i, j]
        if move == "D":
            aln1.append(seq1[i - 1])
            aln2.append(seq2[j - 1])
            i -= 1
            j -= 1
        elif move == "U":
            aln1.append(seq1[i - 1])
            aln2.append("-")
            i -= 1
        else:
            aln1.append("-")
            aln2.append(seq2[j - 1])
            j -= 1
    return {"score": int(best_score), "matrix": score, "alignment": ("".join(reversed(aln1)), "".join(reversed(aln2)))}


def percent_identity(aligned_a: str, aligned_b: str) -> float:
    """Fraction of identical residues across aligned non-gap columns."""
    pairs = [(a, b) for a, b in zip(aligned_a, aligned_b) if a != "-" and b != "-"]
    return 0.0 if not pairs else sum(a == b for a, b in pairs) / len(pairs)


# ---------------------------------------------------------------------------
# Molecular Evolution & Phylogenetics (Module 18)
# ---------------------------------------------------------------------------

def jukes_cantor_distance(p_diff: float) -> float:
    """Jukes-Cantor (1969) nucleotide substitution distance d = -3/4 * ln(1 - 4/3 * p)."""
    if p_diff < 0.0:
        raise ValueError("p_diff must be >= 0")
    if p_diff >= 0.75:
        return float("inf")
    return 0.0 if p_diff == 0.0 else -0.75 * math.log(1.0 - (4.0 / 3.0) * p_diff)


def protein_evolutionary_distance(p_diff: float, kimura: bool = True) -> float:
    """Protein evolutionary distance: Poisson (-ln(1-p)) or Kimura (-ln(1 - p - 0.2*p^2))."""
    if p_diff < 0.0:
        raise ValueError("p_diff must be >= 0")
    if p_diff == 0.0:
        return 0.0
    arg = (1.0 - p_diff - 0.2 * (p_diff ** 2)) if kimura else (1.0 - p_diff)
    if arg <= 0.0:
        return float("inf")
    return -math.log(arg)


def evolutionary_distance_matrix(
    sequences: dict[str, str],
    molecule: str = "protein",
    short_ids: bool = True,
) -> pd.DataFrame:
    """Compute an all-pairs evolutionary distance matrix via global alignment + substitution model."""
    raw_keys = list(sequences.keys())
    labels = [k.split()[0] if short_ids else k for k in raw_keys]
    n = len(raw_keys)
    mat = np.zeros((n, n), dtype=float)
    for i in range(n):
        for j in range(i + 1, n):
            aln_a, aln_b = needleman_wunsch(sequences[raw_keys[i]], sequences[raw_keys[j]])["alignment"]
            pid = percent_identity(aln_a, aln_b)
            p_diff = max(0.0, 1.0 - pid)
            if molecule.lower() == "dna":
                dist = jukes_cantor_distance(min(p_diff, 0.74))
            else:
                dist = protein_evolutionary_distance(min(p_diff, 0.84), kimura=True)
            mat[i, j] = mat[j, i] = dist
    return pd.DataFrame(mat, index=labels, columns=labels)


def upgma_tree(dist_df: pd.DataFrame) -> dict:
    """Build an ultrametric UPGMA phylogenetic tree from a symmetric distance DataFrame.

    Returns a nested dict node with keys:
      `name`, `height`, `size`, `left`, `right`, `branch_left`, `branch_right`.
    """
    clusters: dict[str, dict] = {
        name: {"name": str(name), "height": 0.0, "size": 1, "left": None, "right": None}
        for name in dist_df.index
    }
    dists: dict[tuple[str, str], float] = {}
    names = list(dist_df.index)
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a, b = names[i], names[j]
            key = (a, b) if a < b else (b, a)
            dists[key] = float(dist_df.loc[a, b])

    step = 1
    while len(clusters) > 1:
        active = sorted(clusters.keys())
        best_pair = None
        best_dist = float("inf")
        for i in range(len(active)):
            for j in range(i + 1, len(active)):
                pair = (active[i], active[j])
                d = dists[pair]
                if d < best_dist:
                    best_dist = d
                    best_pair = pair
        assert best_pair is not None
        a, b = best_pair
        node_a, node_b = clusters.pop(a), clusters.pop(b)
        new_height = best_dist / 2.0
        new_id = f"internal_{step}"
        step += 1
        merged = {
            "name": new_id,
            "height": new_height,
            "size": node_a["size"] + node_b["size"],
            "left": node_a,
            "right": node_b,
            "branch_left": max(0.0, new_height - node_a["height"]),
            "branch_right": max(0.0, new_height - node_b["height"]),
        }
        for other_id, other_node in clusters.items():
            key_a = (a, other_id) if a < other_id else (other_id, a)
            key_b = (b, other_id) if b < other_id else (other_id, b)
            weighted = (node_a["size"] * dists[key_a] + node_b["size"] * dists[key_b]) / merged["size"]
            new_key = (new_id, other_id) if new_id < other_id else (other_id, new_id)
            dists[new_key] = weighted
        clusters[new_id] = merged

    return next(iter(clusters.values()))


def tree_to_newick(tree: dict) -> str:
    """Serialize a UPGMA tree dict into standard Newick format ending with `;`."""
    def _fmt(node: dict) -> str:
        if node["left"] is None and node["right"] is None:
            return node["name"]
        left_str = f"{_fmt(node['left'])}:{node['branch_left']:.4f}"
        right_str = f"{_fmt(node['right'])}:{node['branch_right']:.4f}"
        return f"({left_str},{right_str})"

    return _fmt(tree) + ";"


def tree_plot_segments(tree: dict) -> tuple[list[tuple[tuple[float, float], tuple[float, float]]], list[tuple[str, float, float]]]:
    """Compute rectangular phylogram line segments and leaf labels `(name, x_age, y_pos)`."""
    segments: list[tuple[tuple[float, float], tuple[float, float]]] = []
    leaves: list[tuple[str, float, float]] = []
    root_height = float(tree["height"])
    cursor = [0.0]

    def _visit(node: dict) -> tuple[float, float]:
        x = root_height - float(node["height"])
        if node["left"] is None and node["right"] is None:
            y = cursor[0]
            cursor[0] += 1.0
            leaves.append((node["name"], x, y))
            return x, y
        xl, yl = _visit(node["left"])
        xr, yr = _visit(node["right"])
        y = 0.5 * (yl + yr)
        # Vertical connector at parent x, plus horizontal branches to children
        segments.append(((x, yl), (x, yr)))
        segments.append(((x, yl), (xl, yl)))
        segments.append(((x, yr), (xr, yr)))
        return x, y

    _visit(tree)
    return segments, leaves


# ---------------------------------------------------------------------------
# Hypothesis Testing, Bulk RNA-seq, and Single-Cell Transcriptomics
# ---------------------------------------------------------------------------

def bh_fdr(pvalues) -> np.ndarray:
    """Benjamini-Hochberg False Discovery Rate (FDR) adjusted p-values (q-values)."""
    p = np.asarray(pvalues, dtype=float)
    if len(p) == 0:
        return np.array([], dtype=float)
    order = np.argsort(p)
    ranked = p[order]
    n = len(p)
    adjusted = np.empty(n, dtype=float)
    running = 1.0
    for i in range(n - 1, -1, -1):
        running = min(running, ranked[i] * n / (i + 1))
        adjusted[order[i]] = running
    return np.minimum(adjusted, 1.0)


def cpm(counts: pd.DataFrame) -> pd.DataFrame:
    """Counts Per Million normalization across columns (samples)."""
    return counts.div(counts.sum(axis=0), axis=1) * 1_000_000


def log_cpm(counts: pd.DataFrame, prior_count: float = 1.0) -> pd.DataFrame:
    """Log2(CPM + prior_count) expression transformation."""
    return np.log2(cpm(counts) + prior_count)


def tpm(counts: pd.DataFrame, gene_lengths_bp: pd.Series) -> pd.DataFrame:
    """Transcripts Per Million normalization accounting for both gene length and library depth."""
    lengths_kb = gene_lengths_bp.reindex(counts.index).astype(float) / 1000
    rates = counts.div(lengths_kb, axis=0)
    return rates.div(rates.sum(axis=0), axis=1) * 1_000_000


def median_of_ratios_size_factors(counts: pd.DataFrame) -> pd.Series:
    """DESeq2-style median-of-ratios library size factors across genes with positive counts."""
    positive = counts.loc[(counts > 0).all(axis=1)]
    if positive.empty:
        # Fallback to total-count ratio relative to mean library size
        totals = counts.sum(axis=0).astype(float)
        return totals / totals.mean()
    log_geo_mean = np.log(positive).mean(axis=1)
    geo_mean = np.exp(log_geo_mean)
    ratios = positive.div(geo_mean, axis=0)
    sf = ratios.median(axis=0)
    sf.name = "size_factor"
    return sf


def single_cell_qc_metrics(counts_cells_by_genes: pd.DataFrame, mt_prefix: str = "MT-") -> pd.DataFrame:
    """Compute per-cell UMI depth, detected gene count, and mitochondrial transcript percentage."""
    total_counts = counts_cells_by_genes.sum(axis=1).astype(float)
    n_genes = (counts_cells_by_genes > 0).sum(axis=1).astype(int)
    mt_cols = [col for col in counts_cells_by_genes.columns if str(col).upper().startswith(mt_prefix.upper())]
    mt_counts = counts_cells_by_genes[mt_cols].sum(axis=1).astype(float) if mt_cols else pd.Series(0.0, index=counts_cells_by_genes.index)
    pct_mt = np.where(total_counts > 0, 100.0 * mt_counts / total_counts, 0.0)
    return pd.DataFrame(
        {
            "total_counts": total_counts,
            "n_genes_by_counts": n_genes,
            "pct_counts_mt": pct_mt,
        },
        index=counts_cells_by_genes.index,
    )


def sc_normalize_log1p(counts_cells_by_genes: pd.DataFrame, target_sum: float = 1e4) -> pd.DataFrame:
    """Library-size normalize each cell to `target_sum` (CP10K) and apply natural `log1p`."""
    totals = counts_cells_by_genes.sum(axis=1).replace(0, np.nan)
    scaled = counts_cells_by_genes.div(totals, axis=0).fillna(0.0) * target_sum
    return np.log1p(scaled)


def highly_variable_genes(norm_cells_by_genes: pd.DataFrame, n_top: int = 40) -> pd.DataFrame:
    """Rank genes by variance-to-mean dispersion across normalized single-cell profiles."""
    means = norm_cells_by_genes.mean(axis=0)
    variances = norm_cells_by_genes.var(axis=0, ddof=1)
    dispersion = variances / (means + 1e-6)
    df = pd.DataFrame(
        {
            "gene": norm_cells_by_genes.columns,
            "mean": means.to_numpy(),
            "variance": variances.to_numpy(),
            "dispersion": dispersion.to_numpy(),
        }
    ).sort_values("dispersion", ascending=False).reset_index(drop=True)
    df["highly_variable"] = df.index < min(n_top, len(df))
    return df


def rank_marker_genes(norm_cells_by_genes: pd.DataFrame, labels: pd.Series, top_n: int = 5) -> pd.DataFrame:
    """One-vs-rest Welch t-test + BH-FDR marker gene discovery across single-cell clusters."""
    aligned_labels = labels.reindex(norm_cells_by_genes.index)
    rows = []
    for group in sorted(aligned_labels.dropna().unique()):
        in_mask = aligned_labels == group
        inside = norm_cells_by_genes.loc[in_mask]
        outside = norm_cells_by_genes.loc[~in_mask]
        t_stat, p_vals = stats.ttest_ind(inside.to_numpy(), outside.to_numpy(), axis=0, equal_var=False)
        p_vals = np.nan_to_num(p_vals, nan=1.0)
        q_vals = bh_fdr(p_vals)
        mean_in = inside.mean(axis=0).to_numpy()
        mean_out = outside.mean(axis=0).to_numpy()
        log2fc = np.log2((np.expm1(mean_in) + 0.1) / (np.expm1(mean_out) + 0.1))
        group_df = pd.DataFrame(
            {
                "cluster": group,
                "gene": norm_cells_by_genes.columns,
                "mean_in_cluster": mean_in,
                "mean_out_cluster": mean_out,
                "log2fc": log2fc,
                "t_stat": np.nan_to_num(t_stat, nan=0.0),
                "pvalue": p_vals,
                "fdr": q_vals,
            }
        )
        group_df = group_df.sort_values(["t_stat", "log2fc"], ascending=False).head(top_n)
        rows.append(group_df)
    if not rows:
        return pd.DataFrame()
    return pd.concat(rows, ignore_index=True)


# ---------------------------------------------------------------------------
# Annotation, Variants, 3D Structure, and Statistical Genetics
# ---------------------------------------------------------------------------

def parse_gff3(path: str | Path) -> pd.DataFrame:
    """Parse a 9-column GFF3 genome annotation file into a tidy DataFrame."""
    rows = []
    with Path(path).open() as handle:
        for line in handle:
            if line.startswith("#") or not line.strip():
                continue
            parts = line.rstrip("\n").split("\t")
            if len(parts) != 9:
                continue
            seqid, source, feature, start, end, score, strand, phase, attrs = parts
            attr_dict = {}
            for item in attrs.split(";"):
                if "=" in item:
                    key, value = item.split("=", 1)
                    attr_dict[key] = value
            rows.append(
                {
                    "seqid": seqid,
                    "source": source,
                    "feature": feature,
                    "start": int(start),
                    "end": int(end),
                    "strand": strand,
                    "id": attr_dict.get("ID", ""),
                    "name": attr_dict.get("Name", attr_dict.get("gene", "")),
                    "product": attr_dict.get("product", ""),
                }
            )
    return pd.DataFrame(rows)


def parse_vcf(path: str | Path) -> pd.DataFrame:
    """Parse a VCF file (sites + optional sample genotype columns) into a DataFrame."""
    rows = []
    sample_names = []
    with Path(path).open() as handle:
        for line in handle:
            if line.startswith("##"):
                continue
            if line.startswith("#CHROM"):
                header = line.strip().split("\t")
                sample_names = header[9:]
                continue
            parts = line.strip().split("\t")
            if len(parts) < 8:
                continue
            row = dict(zip(["chrom", "pos", "id", "ref", "alt", "qual", "filter", "info"], parts[:8]))
            row["pos"] = int(row["pos"])
            row["qual"] = float(row["qual"]) if row["qual"] != "." else np.nan
            if sample_names:
                row["format"] = parts[8]
                for name, value in zip(sample_names, parts[9:]):
                    row[name] = value
            rows.append(row)
    return pd.DataFrame(rows)


def pdb_atoms(path: str | Path) -> pd.DataFrame:
    """Extract fixed-width `ATOM` and `HETATM` records from a legacy PDB coordinate file."""
    rows = []
    with Path(path).open(errors="ignore") as handle:
        for line in handle:
            if not line.startswith(("ATOM  ", "HETATM")):
                continue
            rows.append(
                {
                    "record": line[0:6].strip(),
                    "serial": int(line[6:11]),
                    "atom": line[12:16].strip(),
                    "residue": line[17:20].strip(),
                    "chain": line[21].strip(),
                    "residue_id": int(line[22:26]),
                    "x": float(line[30:38]),
                    "y": float(line[38:46]),
                    "z": float(line[46:54]),
                    "element": line[76:78].strip(),
                }
            )
    return pd.DataFrame(rows)


def pairwise_distances(coords: np.ndarray) -> np.ndarray:
    """Compute Euclidean pairwise distance matrix (in Angstroms) for an `(N, 3)` coordinate array."""
    coords = np.asarray(coords, dtype=float)
    diff = coords[:, None, :] - coords[None, :, :]
    return np.sqrt(np.sum(diff * diff, axis=2))


def hydropathy_profile(protein_seq: str, window: int = 9) -> pd.DataFrame:
    """Compute sliding-window Kyte-Doolittle hydropathy scores along a protein sequence."""
    seq = protein_seq.upper()
    scores = [KYTE_DOOLITTLE_HYDROPATHY.get(aa, 0.0) for aa in seq]
    rows = []
    for i in range(0, max(1, len(scores) - window + 1)):
        chunk = scores[i : i + window]
        center = i + len(chunk) // 2 + 1
        rows.append({"position": center, "hydropathy": float(np.mean(chunk))})
    return pd.DataFrame(rows)


def hardy_weinberg_test(n_hom_ref: int, n_het: int, n_hom_alt: int) -> dict[str, float]:
    """Test biallelic genotype counts against Hardy-Weinberg Equilibrium (1-df Pearson chi-square)."""
    total = n_hom_ref + n_het + n_hom_alt
    if total <= 0:
        raise ValueError("Total genotype count must be positive")
    p = (2 * n_hom_ref + n_het) / (2 * total)
    q = 1.0 - p
    exp_rr = total * (p ** 2)
    exp_ra = total * (2 * p * q)
    exp_aa = total * (q ** 2)
    obs = np.array([n_hom_ref, n_het, n_hom_alt], dtype=float)
    exp = np.array([exp_rr, exp_ra, exp_aa], dtype=float)
    valid = exp > 0
    chi2 = float(np.sum(((obs[valid] - exp[valid]) ** 2) / exp[valid])) if valid.sum() == 3 else 0.0
    pval = float(1.0 - stats.chi2.cdf(chi2, df=1)) if valid.sum() == 3 else 1.0
    return {
        "n": float(total),
        "p_ref": p,
        "q_alt": q,
        "exp_hom_ref": exp_rr,
        "exp_het": exp_ra,
        "exp_hom_alt": exp_aa,
        "chi2": chi2,
        "pvalue": pval,
    }


def compute_prs(dosages, weights, pop_mean: float = 0.0, pop_sd: float = 1.0) -> dict[str, float]:
    """Compute raw and population-standardized Polygenic Risk Score (PRS = sum_i beta_i * G_i)."""
    g = np.asarray(dosages, dtype=float)
    b = np.asarray(weights, dtype=float)
    if g.shape != b.shape:
        raise ValueError("dosages and weights must have matching shape")
    raw = float(np.dot(g, b))
    z = (raw - pop_mean) / pop_sd if pop_sd > 0 else 0.0
    percentile = float(stats.norm.cdf(z) * 100.0)
    return {"raw_prs": raw, "z_score": z, "percentile": percentile}


def parse_gene_id(attributes: str) -> str | None:
    """Extract `gene_id` attribute from a GTF field."""
    match = re.search(r'gene_id "([^"]+)"', attributes)
    return match.group(1) if match else None
