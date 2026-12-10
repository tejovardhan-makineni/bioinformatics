# Bioinformatics Glossary (A–Z)

Plain-English definitions of core molecular biology, genomics, statistics, structural biology, and AI terms used across the 20 modules.

---

### A
- **Affine Gap Penalty**: An alignment gap model $g(L) = g_{\text{open}} + (L - 1) g_{\text{ext}}$ that penalizes opening a new insertion/deletion more heavily than extending an existing one.
- **Allele**: One of two or more sequence versions (e.g., `A` vs `G`, or an indel) at a specific genomic locus.
- **AlphaFold**: Deep-learning systems (`AlphaFold2` for proteins, `AlphaFold3` for biomolecular complexes) that predict 3D atomic coordinates from primary sequences and evolutionary alignments.
- **Alternative Splicing**: Combining different subsets of exons from one pre-mRNA transcript to produce multiple distinct mRNA/protein isoforms.
- **Ambient RNA**: Cell-free RNA floating in droplet single-cell suspensions that contaminates empty or real droplets with background counts.
- **AnnData**: Standard Python data structure (`Scanpy`) storing a single-cell matrix (`X`) alongside cell metadata (`obs`), gene metadata (`var`), and embeddings (`obsm`).
- **Assembly**: Reconstructing longer contiguous sequences (**contigs** and **scaffolds**) from overlapping sequencing reads without relying on a reference genome.

### B
- **BAM / CRAM**: Compressed binary equivalents of `SAM` storing aligned sequencing reads; indexable (`.bai`/`.crai`) for instant coordinate lookup.
- **Batch Effect**: Non-biological variation introduced by processing day, technician, reagent lot, donor lane, or sequencing center.
- **BED Format**: Tab-delimited genomic interval format using **0-based half-open** coordinates `[chromStart, chromEnd)`.
- **Benjamini-Hochberg FDR**: Statistical procedure converting raw $p$-values into $q$-values to cap the expected proportion of false positives among all called discoveries.
- **BLOSUM62**: Empirical $20 \times 20$ amino-acid log-odds substitution matrix derived from conserved protein blocks sharing $\le 62\%$ identity.

### C
- **C-alpha ($C_\alpha$)**: The central backbone carbon atom of each amino acid residue to which the side chain (`R`-group) attaches; consecutive $C_\alpha$ atoms sit $\approx 3.8\text{ \AA}$ apart.
- **Carrier Status**: Carrying one pathogenic allele of an **autosomal recessive** gene (`REF/ALT`); carriers typically do not have the disease themselves.
- **CDS (Coding Sequence)**: The exact contiguous or spliced nucleotide bases translated from start codon to stop codon into protein.
- **Central Dogma**: Directional flow of sequence information: DNA replication, transcription (`DNA -> RNA`), and translation (`RNA -> Protein`).
- **Codon**: A triplet of nucleotides specifying one amino acid (61 sense codons) or translation termination (`TAA`, `TAG`, `TGA`).
- **Confounding**: Experimental design flaw where treatment/condition varies identically with a technical batch variable, making them statistically inseparable.
- **Contact Map**: Symmetric $N \times N$ binary or distance matrix recording which amino acid pairs sit within a 3D threshold (commonly $8\text{ \AA}$).
- **Contig**: A contiguous gap-free stretch of assembled DNA sequence.
- **Coverage (Read Depth)**: Number of aligned sequencing reads spanning a specific reference base (or genome-wide average $C = N \cdot L / G$).
- **CpG O/E Ratio**: Observed frequency of `5'-CG-3'` dinucleotides divided by $f(C)\cdot f(G)$; depleted in methylated vertebrate genomes and many vertebrate RNA viruses.
- **CPM / CP10K**: Counts Per Million (bulk RNA-seq) or Counts Per 10,000 UMIs (single-cell RNA-seq) library-depth scaling.

### D
- **Data Leakage**: Accidentally allowing test-set information (e.g., global feature scaling, feature selection, or duplicate patient samples) to influence model training.
- **De Bruijn Graph**: Directed graph whose nodes/edges are $k$-mers of overlapping reads, used by short-read genome assemblers (`SPAdes`).
- **Differential Expression (DE)**: Statistical testing to identify genes whose normalized abundance changes reproducibly across biological conditions beyond replicate noise.
- **Doublet**: Single-cell microfluidic artifact where two cells are co-encapsulated with one barcoded bead, producing a hybrid expression profile.
- **Dynamic Programming**: Algorithmic strategy breaking sequence alignment into optimal prefix/local subproblems stored in a 2D score matrix.

### E–G
- **E-value (Expect Value)**: Expected number of alignments achieving score $\ge S$ purely by chance in a database search of a given size (`BLAST`).
- **Exon / Intron**: Expressed RNA segments retained in mature spliced mRNA (**exons**) versus intervening segments spliced out (**introns**).
- **FASTA / FASTQ**: Standard plain-text formats for biological sequences (`FASTA`) and sequencing reads with Phred base qualities (`FASTQ`).
- **FDR (False Discovery Rate)**: Expected fraction of false positives among rejected null hypotheses: $E[V / \max(R, 1)]$.
- **GC Content**: Proportion of Guanine (`G`) and Cytosine (`C`) bases among called nucleotides; affects DNA melting temperature ($T_m$) and sequencing bias.
- **GFF3 / GTF**: 9-column, **1-based closed** tabular formats mapping genes, transcripts, exons, and CDS features onto reference coordinates.

### H–L
- **Hardy-Weinberg Equilibrium (HWE)**: Null population-genetics relationship ($p^2, 2pq, q^2$) between allele and genotype frequencies under random mating; strong deviations often flag genotyping/paralog errors.
- **Highly Variable Genes (HVGs)**: Subset of genes (typically 1,000–4,000 in scRNA-seq) showing high biological variance-to-mean dispersion across cells.
- **Homology**: Shared evolutionary ancestry between sequences or structures (**binary**: homologous or not homologous).
- **Hydropathy**: Measure of how hydrophobic (water-repelling, core/membrane-preferring) or hydrophilic (water-loving, surface-preferring) an amino acid is.
- **Indel**: Insertion or deletion mutation adding or removing one or more nucleotides; non-multiples of 3 inside a CDS cause a **frameshift**.
- **Jukes-Cantor Model**: Continuous-time Markov nucleotide substitution model correcting raw fractional divergence $p$ for multiple mutations at the same site.
- **k-mer**: Contiguous substring of length $k$ extracted by sliding a window of size $k$ across a biological sequence.
- **Log2 Fold Change ($\log_2\text{FC}$)**: Base-2 logarithm of the ratio between two group means; $+1$ means $2\times$ higher, $-1$ means $2\times$ lower, $0$ means unchanged.

### M–P
- **MAPQ (Mapping Quality)**: Phred-scaled probability that an aligned read was placed at the wrong genomic coordinate (`MAPQ 30` $= 0.1\%$ misplacement risk).
- **Median-of-Ratios**: `DESeq2` library normalization using geometric-mean reference ratios across genes so a few hyper-abundant transcripts do not skew scaling.
- **Missense / Nonsense / Synonymous**: Coding single-nucleotide variants that change an amino acid (**missense**), introduce a premature stop codon (**nonsense**), or leave the amino acid unchanged (**synonymous**).
- **Mitochondrial Percentage (`%MT`)**: Percentage of a single cell's UMIs mapping to mitochondrial genes (`MT-*`); elevated in broken/apoptotic cells whose cytoplasmic mRNA leaked out.
- **MSA (Multiple Sequence Alignment)**: Alignment of three or more homologous sequences revealing conserved columns and co-evolving residue pairs.
- **N50**: Contig length $L$ such that contigs of length $\ge L$ contain at least $50\%$ of the total assembly bases.
- **Needleman-Wunsch**: Exact dynamic programming algorithm for **global** end-to-end pairwise sequence alignment.
- **Newick Format**: Standard parenthesized text notation representing phylogenetic tree topologies and branch lengths, e.g. `((A:0.1,B:0.1):0.2,C:0.3);`.
- **ORF (Open Reading Frame)**: Stretch of codons in one of six reading frames running from a start codon (`ATG`) to a stop codon without internal stops.
- **Orthologs vs Paralogs**: Homologs separated by **speciation** (**orthologs**) versus homologs duplicated by **gene duplication** within a lineage (**paralogs**).
- **PAE (Predicted Aligned Error)**: AlphaFold $N \times N$ matrix estimating expected position error (in $\text{\AA}$) at residue $i$ if aligned on residue $j$; diagnoses inter-domain rigidity.
- **PAM Site**: Short DNA motif adjacent to a CRISPR target sequence (e.g., `5'-NGG-3'` for SpCas9) required for nuclease binding and cleavage.
- **PCA (Principal Component Analysis)**: Orthogonal linear projection (computed via SVD) ordering axes by decreasing variance explained across features.
- **Penetrance**: Probability that an individual carrying a disease-associated genotype actually develops the clinical phenotype.
- **Phred Score ($Q$)**: Logarithmic quality metric $Q = -10\log_{10} P_{\text{err}}$ (`Q20` $= 1\%$, `Q30` $= 0.1\%$ error).
- **pLDDT**: AlphaFold per-residue local structural confidence (`0–100`); `> 90` indicates high local accuracy, `< 50` often indicates intrinsic disorder.
- **Polygenic Risk Score (PRS)**: Weighted sum $\sum_i \beta_i G_i$ of many small-effect common variants estimating relative genetic predisposition—probabilistic, ancestry-sensitive, and non-diagnostic.
- **Pseudobulk**: Summing single-cell UMI counts within each cell type *per biological donor* before running `DESeq2`/`edgeR`, preventing cell-level pseudoreplication.
- **Pseudocount**: Small positive constant added to motif or expression counts to prevent $\log(0)$ singularities from finite sample sizes.
- **PWM (Position Weight Matrix)**: $4 \times L$ (or $20 \times L$) probability or log-odds matrix modeling position-specific sequence preferences of a binding motif.

### R–Z
- **Reading Frame**: One of three forward (`+0, +1, +2`) or three reverse-complement (`-0, -1, -2`) triplet partitions of a DNA molecule.
- **Reverse Complement**: Reversing a `5'->3'` DNA string and swapping complementary bases (`A<->T`, `C<->G`) to obtain the antiparallel partner strand in `5'->3'` orientation.
- **ROC AUC**: Area Under the Receiver Operating Characteristic curve; probability that a classifier ranks a random positive sample higher than a random negative sample.
- **Shannon Entropy / Information**: Measure of uncertainty ($H = -\sum p_b \log_2 p_b$) or conservation ($I = \log_2|\Sigma| - H$) in bits.
- **Smith-Waterman**: Exact dynamic programming algorithm for **local** pairwise alignment of conserved subsequences or domains.
- **SVD (Singular Value Decomposition)**: Matrix factorization $X = U \Sigma V^T$ underlying numerical PCA, yielding sample scores ($U\Sigma$) and feature loadings ($V$).
- **TPM (Transcripts Per Million)**: Gene-length-normalized expression metric whose values sum to $10^6$ within every sample.
- **UMI (Unique Molecular Identifier)**: Short random nucleotide barcode attached to individual mRNA molecules *before* PCR amplification so PCR duplicates can be collapsed into true molecule counts.
- **UPGMA**: Unweighted Pair Group Method with Arithmetic Mean—hierarchical clustering algorithm building ultrametric (molecular-clock) phylogenetic trees from pairwise distances.
- **VCF (Variant Call Format)**: Standard **1-based** tabular format describing SNPs, indels, structural variants, quality filters, and sample genotypes.
- **Volcano Plot**: Scatter plot of $-\log_{10}(\text{FDR})$ versus $\log_2(\text{fold change})$ separating statistically reliable and biologically large expression changes.
- **VUS (Variant of Uncertain Significance)**: Genetic variant lacking sufficient evidence to classify as pathogenic or benign; **must not** be used to guide clinical decisions.
