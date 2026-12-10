from __future__ import annotations

import csv
import gzip
import random
import re
import subprocess
import sys
import time
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


RNA_SAMPLES = [
    "p53_mock_1",
    "p53_mock_2",
    "p53_mock_3",
    "p53_mock_4",
    "p53_IR_1",
    "p53_IR_2",
    "p53_IR_3",
    "p53_IR_4",
    "null_mock_1",
    "null_mock_2",
    "null_IR_1",
    "null_IR_2",
]


SOFTWARE_CATALOG = [
    {
        "domain": "DNA sequencing",
        "tool": "FastQC / MultiQC",
        "task": "Read quality control and aggregated QC reports",
        "language_or_platform": "Java / Python",
        "open_source": "yes",
        "url": "https://www.bioinformatics.babraham.ac.uk/projects/fastqc/ ; https://multiqc.info/",
        "learn_when": "Before trusting FASTQ reads from any sequencing run",
    },
    {
        "domain": "DNA sequencing",
        "tool": "BWA-MEM / minimap2 / Bowtie2",
        "task": "Map short or long DNA reads to a reference genome",
        "language_or_platform": "C/C++ command-line",
        "open_source": "yes",
        "url": "https://github.com/lh3/bwa ; https://github.com/lh3/minimap2 ; https://bowtie-bio.sourceforge.net/bowtie2/",
        "learn_when": "When moving from toy read positions to production alignment",
    },
    {
        "domain": "DNA sequencing",
        "tool": "SAMtools / BCFtools / HTSlib",
        "task": "Inspect alignments, summarize coverage, manipulate BAM/CRAM/VCF",
        "language_or_platform": "C command-line",
        "open_source": "yes",
        "url": "https://www.htslib.org/",
        "learn_when": "Core toolkit for file-level genomics work",
    },
    {
        "domain": "Variant analysis",
        "tool": "GATK / FreeBayes / DeepVariant",
        "task": "Call and filter SNPs, indels, and genotypes",
        "language_or_platform": "Java / C++ / Python",
        "open_source": "mixed",
        "url": "https://gatk.broadinstitute.org/ ; https://github.com/freebayes/freebayes ; https://github.com/google/deepvariant",
        "learn_when": "When turning aligned reads into variant hypotheses",
    },
    {
        "domain": "Genome assembly",
        "tool": "SPAdes / Flye / hifiasm",
        "task": "Assemble genomes from short or long reads",
        "language_or_platform": "C++ command-line",
        "open_source": "yes",
        "url": "https://github.com/ablab/spades ; https://github.com/fenderglass/Flye ; https://github.com/chhylp123/hifiasm",
        "learn_when": "When no adequate reference exists or structural discovery matters",
    },
    {
        "domain": "Annotation",
        "tool": "Prokka / Bakta / InterProScan",
        "task": "Annotate genes, proteins, domains, and functions",
        "language_or_platform": "Perl / Python / Java",
        "open_source": "yes",
        "url": "https://github.com/tseemann/prokka ; https://github.com/oschwengers/bakta ; https://www.ebi.ac.uk/interpro/",
        "learn_when": "When converting coordinates into biological names and functions",
    },
    {
        "domain": "RNA-seq",
        "tool": "STAR / HISAT2 / Salmon / kallisto",
        "task": "Spliced alignment or transcript quantification",
        "language_or_platform": "C++ command-line",
        "open_source": "yes",
        "url": "https://github.com/alexdobin/STAR ; https://daehwankimlab.github.io/hisat2/ ; https://combine-lab.github.io/salmon/ ; https://pachterlab.github.io/kallisto/",
        "learn_when": "When moving from count matrices to reproducible expression pipelines",
    },
    {
        "domain": "RNA-seq statistics",
        "tool": "DESeq2 / edgeR / limma-voom",
        "task": "Differential expression and experimental design modeling",
        "language_or_platform": "R / Bioconductor",
        "open_source": "yes",
        "url": "https://bioconductor.org/packages/DESeq2/ ; https://bioconductor.org/packages/edgeR/ ; https://bioconductor.org/packages/limma/",
        "learn_when": "When you need statistically defensible differential expression",
    },
    {
        "domain": "Single-cell",
        "tool": "Scanpy / Seurat / scvi-tools",
        "task": "Single-cell preprocessing, clustering, integration, and modeling",
        "language_or_platform": "Python / R",
        "open_source": "yes",
        "url": "https://scanpy.readthedocs.io/ ; https://satijalab.org/seurat/ ; https://scvi-tools.org/",
        "learn_when": "When analyzing cell-by-cell expression or multimodal assays",
    },
    {
        "domain": "Metagenomics",
        "tool": "Kraken2 / Bracken / MetaPhlAn / HUMAnN",
        "task": "Taxonomic and functional profiling of microbial communities",
        "language_or_platform": "C++ / Python",
        "open_source": "yes",
        "url": "https://ccb.jhu.edu/software/kraken2/ ; https://huttenhower.sph.harvard.edu/metaphlan/ ; https://huttenhower.sph.harvard.edu/humann/",
        "learn_when": "When reads come from mixtures of organisms",
    },
    {
        "domain": "Epigenomics",
        "tool": "Bismark / MACS3 / deepTools",
        "task": "Methylation, ChIP-seq/ATAC-seq peak calling, genome signal tracks",
        "language_or_platform": "Perl / Python",
        "open_source": "yes",
        "url": "https://www.bioinformatics.babraham.ac.uk/projects/bismark/ ; https://github.com/macs3-project/MACS ; https://deeptools.readthedocs.io/",
        "learn_when": "When DNA regulation, chromatin, or methylation is the question",
    },
    {
        "domain": "Workflow systems",
        "tool": "Nextflow / Snakemake / nf-core",
        "task": "Reproducible pipelines across laptop, HPC, and cloud",
        "language_or_platform": "DSL / Python",
        "open_source": "yes",
        "url": "https://www.nextflow.io/ ; https://snakemake.github.io/ ; https://nf-co.re/",
        "learn_when": "When an analysis must be rerun, shared, audited, or scaled",
    },
    {
        "domain": "Interactive platforms",
        "tool": "Galaxy",
        "task": "Web-based accessible, reproducible biomedical data analysis",
        "language_or_platform": "Web / Python",
        "open_source": "yes",
        "url": "https://galaxyproject.org/",
        "learn_when": "When learning workflows visually or supporting non-programmers",
    },
    {
        "domain": "Statistical ecosystems",
        "tool": "Bioconductor",
        "task": "Open-source R packages for precise and repeatable biological analysis",
        "language_or_platform": "R",
        "open_source": "yes",
        "url": "https://www.bioconductor.org/",
        "learn_when": "When you need mature genomics statistics and annotation packages",
    },
    {
        "domain": "Visualization",
        "tool": "IGV / JBrowse / UCSC Genome Browser",
        "task": "Inspect genomes, alignments, variants, and tracks",
        "language_or_platform": "Desktop / Web",
        "open_source": "mixed",
        "url": "https://igv.org/ ; https://jbrowse.org/ ; https://genome.ucsc.edu/",
        "learn_when": "When a plot or table needs coordinate-level inspection",
    },
    {
        "domain": "Protein structure AI",
        "tool": "AlphaFold / AlphaFold DB / AlphaFold Server",
        "task": "Protein and biomolecular structure prediction",
        "language_or_platform": "Python / Web",
        "open_source": "mixed",
        "url": "https://github.com/google-deepmind/alphafold ; https://alphafold.ebi.ac.uk/ ; https://alphafoldserver.com/",
        "learn_when": "When structure hypotheses can guide experiments or interpretation",
    },
    {
        "domain": "Protein structure AI",
        "tool": "ColabFold / OpenFold / Boltz",
        "task": "Accessible or open biomolecular structure prediction workflows",
        "language_or_platform": "Python",
        "open_source": "yes",
        "url": "https://github.com/sokrypton/ColabFold ; https://github.com/aqlaboratory/openfold ; https://github.com/jwohlwend/boltz",
        "learn_when": "When exploring open structure prediction alternatives",
    },
    {
        "domain": "Protein language models",
        "tool": "ESM / ProtTrans",
        "task": "Protein sequence embeddings, variant effect, and structure-related prediction",
        "language_or_platform": "Python / PyTorch",
        "open_source": "yes",
        "url": "https://github.com/facebookresearch/esm ; https://github.com/agemagician/ProtTrans",
        "learn_when": "When using sequence-only foundation models for proteins",
    },
    {
        "domain": "AI for molecules",
        "tool": "RDKit / DeepChem / PyTorch Geometric",
        "task": "Cheminformatics, molecular ML, graph neural networks",
        "language_or_platform": "Python / C++",
        "open_source": "yes",
        "url": "https://www.rdkit.org/ ; https://deepchem.io/ ; https://pytorch-geometric.readthedocs.io/",
        "learn_when": "When biology meets small molecules or drug discovery",
    },
    {
        "domain": "Literature and knowledge",
        "tool": "PubMed / Europe PMC / OpenAlex / Semantic Scholar",
        "task": "Search literature, metadata, citations, and biomedical knowledge",
        "language_or_platform": "Web / APIs",
        "open_source": "mixed",
        "url": "https://pubmed.ncbi.nlm.nih.gov/ ; https://europepmc.org/ ; https://openalex.org/ ; https://www.semanticscholar.org/",
        "learn_when": "When turning a biological question into a research plan",
    },
]


EDUCATIONAL_VARIANT_CATALOG = [
    {
        "variant_id": "CFTR_F508del_teaching",
        "gene": "CFTR",
        "condition_or_trait": "Cystic fibrosis carrier status",
        "category": "monogenic/carrier",
        "inheritance": "autosomal recessive",
        "clinical_significance": "pathogenic example",
        "genotype_rule": "one_alt_copy",
        "teaching_interpretation": "One pathogenic CFTR allele can indicate carrier status; disease risk depends on variants on both copies and clinical confirmation.",
        "actionability": "medical genetics referral if found on a real clinical test",
        "caveat": "Educational synthetic genotype, not a diagnosis.",
    },
    {
        "variant_id": "HBB_HbS_teaching",
        "gene": "HBB",
        "condition_or_trait": "Sickle cell trait / sickle cell disease",
        "category": "monogenic/carrier_or_disease",
        "inheritance": "autosomal recessive",
        "clinical_significance": "pathogenic example",
        "genotype_rule": "one_or_two_alt_copies",
        "teaching_interpretation": "One HbS allele is usually sickle cell trait; two pathogenic beta-globin alleles can cause sickle cell disease.",
        "actionability": "clinical confirmation and counseling for reproductive or health decisions",
        "caveat": "Hemoglobin genetics includes multiple alleles and compound heterozygosity.",
    },
    {
        "variant_id": "F5_Leiden_teaching",
        "gene": "F5",
        "condition_or_trait": "Factor V Leiden thrombophilia risk",
        "category": "risk_factor",
        "inheritance": "autosomal dominant risk factor with incomplete penetrance",
        "clinical_significance": "pathogenic/risk example",
        "genotype_rule": "one_alt_copy",
        "teaching_interpretation": "A risk allele can increase clotting risk, but penetrance depends on many genetic, medical, and environmental factors.",
        "actionability": "clinical interpretation depends on history, ancestry, and medical context",
        "caveat": "Risk factor is not destiny.",
    },
    {
        "variant_id": "HFE_C282Y_teaching",
        "gene": "HFE",
        "condition_or_trait": "Hereditary hemochromatosis risk",
        "category": "risk_factor/monogenic",
        "inheritance": "autosomal recessive with reduced penetrance",
        "clinical_significance": "pathogenic/risk example",
        "genotype_rule": "two_alt_copies_or_compound_context",
        "teaching_interpretation": "HFE genotype can affect iron overload risk, but penetrance is variable and lab iron studies matter.",
        "actionability": "clinical interpretation requires medical context and iron studies",
        "caveat": "Genotype alone is often insufficient.",
    },
    {
        "variant_id": "BRCA1_teaching_absent",
        "gene": "BRCA1",
        "condition_or_trait": "Hereditary breast and ovarian cancer syndrome",
        "category": "high_impact_cancer_predisposition",
        "inheritance": "autosomal dominant predisposition",
        "clinical_significance": "pathogenic example absent in sample",
        "genotype_rule": "one_alt_copy",
        "teaching_interpretation": "A pathogenic BRCA1/BRCA2 variant can strongly affect cancer risk management, but absence of one teaching variant does not mean absence of risk.",
        "actionability": "clinical-grade testing and genetic counseling if indicated",
        "caveat": "Do not infer cancer risk from this synthetic panel.",
    },
    {
        "variant_id": "APOE_e4_teaching",
        "gene": "APOE",
        "condition_or_trait": "Alzheimer disease risk factor",
        "category": "risk_factor",
        "inheritance": "complex risk factor",
        "clinical_significance": "risk allele example",
        "genotype_rule": "dosage_risk",
        "teaching_interpretation": "APOE genotype can modify risk but is not diagnostic and does not determine whether someone will develop disease.",
        "actionability": "not a stand-alone diagnostic test",
        "caveat": "Risk communication can be sensitive and should be handled carefully.",
    },
    {
        "variant_id": "VUS_teaching_001",
        "gene": "GENE_UNKNOWN",
        "condition_or_trait": "Variant of uncertain significance",
        "category": "uncertain",
        "inheritance": "unknown",
        "clinical_significance": "VUS example",
        "genotype_rule": "do_not_use_clinically",
        "teaching_interpretation": "A VUS means evidence is insufficient; it should not be treated as pathogenic or benign.",
        "actionability": "do not use for medical decisions without reclassification and expert review",
        "caveat": "Uncertainty is a real result, not a failure.",
    },
]


EDUCATIONAL_HUMAN_GENOTYPES = [
    {"variant_id": "CFTR_F508del_teaching", "gene": "CFTR", "genotype": "REF/ALT", "alt_copies": 1, "quality": 99, "source": "synthetic_teaching_sample"},
    {"variant_id": "HBB_HbS_teaching", "gene": "HBB", "genotype": "REF/ALT", "alt_copies": 1, "quality": 98, "source": "synthetic_teaching_sample"},
    {"variant_id": "F5_Leiden_teaching", "gene": "F5", "genotype": "REF/REF", "alt_copies": 0, "quality": 97, "source": "synthetic_teaching_sample"},
    {"variant_id": "HFE_C282Y_teaching", "gene": "HFE", "genotype": "REF/ALT", "alt_copies": 1, "quality": 94, "source": "synthetic_teaching_sample"},
    {"variant_id": "BRCA1_teaching_absent", "gene": "BRCA1", "genotype": "REF/REF", "alt_copies": 0, "quality": 99, "source": "synthetic_teaching_sample"},
    {"variant_id": "APOE_e4_teaching", "gene": "APOE", "genotype": "REF/ALT", "alt_copies": 1, "quality": 92, "source": "synthetic_teaching_sample"},
    {"variant_id": "VUS_teaching_001", "gene": "GENE_UNKNOWN", "genotype": "REF/ALT", "alt_copies": 1, "quality": 88, "source": "synthetic_teaching_sample"},
]


EDUCATIONAL_HAIR_LOSS_MARKERS = [
    {"marker_id": "AGA_TOY_001", "locus": "AR/EDA2R region", "risk_allele": "A", "sample_dosage": 1, "effect_beta": 0.30, "note": "Toy androgenetic alopecia marker; not clinical."},
    {"marker_id": "AGA_TOY_002", "locus": "20p11 region", "risk_allele": "G", "sample_dosage": 2, "effect_beta": 0.22, "note": "Toy common-variant effect."},
    {"marker_id": "AGA_TOY_003", "locus": "WNT signaling locus", "risk_allele": "T", "sample_dosage": 0, "effect_beta": 0.18, "note": "Toy common-variant effect."},
    {"marker_id": "AGA_TOY_004", "locus": "hair follicle development locus", "risk_allele": "C", "sample_dosage": 1, "effect_beta": 0.16, "note": "Toy common-variant effect."},
    {"marker_id": "AGA_TOY_005", "locus": "androgen response locus", "risk_allele": "G", "sample_dosage": 1, "effect_beta": 0.12, "note": "Toy common-variant effect."},
    {"marker_id": "AGA_TOY_006", "locus": "keratin biology locus", "risk_allele": "A", "sample_dosage": 0, "effect_beta": 0.10, "note": "Toy common-variant effect."},
    {"marker_id": "AGA_TOY_007", "locus": "immune/inflammation locus", "risk_allele": "T", "sample_dosage": 2, "effect_beta": 0.08, "note": "Toy common-variant effect."},
    {"marker_id": "AGA_TOY_008", "locus": "extracellular matrix locus", "risk_allele": "C", "sample_dosage": 1, "effect_beta": 0.06, "note": "Toy common-variant effect."},
]


DOWNLOADS = [
    {
        "path": "raw/genomes/sars_cov_2_nc_045512.fasta",
        "url": "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NC_045512.2&rettype=fasta&retmode=text",
        "source": "NCBI Nucleotide",
        "description": "SARS-CoV-2 Wuhan-Hu-1 reference genome FASTA",
    },
    {
        "path": "raw/genomes/sars_cov_2_nc_045512.gb",
        "url": "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NC_045512.2&rettype=gbwithparts&retmode=text",
        "source": "NCBI Nucleotide",
        "description": "SARS-CoV-2 GenBank record with feature annotations",
    },
    {
        "path": "raw/proteins/uniprot_P69905_HBA_HUMAN.fasta",
        "url": "https://rest.uniprot.org/uniprotkb/P69905.fasta",
        "source": "UniProt",
        "description": "Human hemoglobin subunit alpha protein sequence",
    },
    {
        "path": "raw/proteins/uniprot_P68871_HBB_HUMAN.fasta",
        "url": "https://rest.uniprot.org/uniprotkb/P68871.fasta",
        "source": "UniProt",
        "description": "Human hemoglobin subunit beta protein sequence",
    },
    {
        "path": "raw/proteins/uniprot_P02144_MYG_HUMAN.fasta",
        "url": "https://rest.uniprot.org/uniprotkb/P02144.fasta",
        "source": "UniProt",
        "description": "Human myoglobin protein sequence",
    },
    {
        "path": "raw/proteins/uniprot_P02185_MYG_PHYMC.fasta",
        "url": "https://rest.uniprot.org/uniprotkb/P02185.fasta",
        "source": "UniProt",
        "description": "Sperm whale myoglobin protein sequence",
    },
    {
        "path": "raw/structures/1crn.pdb",
        "url": "https://files.rcsb.org/download/1CRN.pdb",
        "source": "RCSB PDB",
        "description": "Crambin protein structure in PDB format",
    },
    {
        "path": "raw/ml/wdbc.data",
        "url": "https://archive.ics.uci.edu/ml/machine-learning-databases/breast-cancer-wisconsin/wdbc.data",
        "source": "UCI Machine Learning Repository",
        "description": "Wisconsin Diagnostic Breast Cancer feature table",
    },
    {
        "path": "raw/ml/wdbc.names",
        "url": "https://archive.ics.uci.edu/ml/machine-learning-databases/breast-cancer-wisconsin/wdbc.names",
        "source": "UCI Machine Learning Repository",
        "description": "Wisconsin Diagnostic Breast Cancer dataset notes",
    },
    {
        "path": "raw/rnaseq/GSE71176_sample_metadata.txt",
        "url": "https://raw.githubusercontent.com/pacthoen/BMW2_RNA_clust_vis/refs/heads/main/data/GSE71176_sample_metadata.txt",
        "source": "Galaxy Training Network / GEO GSE71176",
        "description": "Sample metadata for mouse B-cell p53 RNA-seq counts",
    },
    {
        "path": "raw/rnaseq/Mus_musculus.NCBIM37.65.gtf.gz",
        "url": "https://raw.githubusercontent.com/pacthoen/BMW2_RNA_clust_vis/refs/heads/main/data/Mus_musculus.NCBIM37.65.gtf.gz",
        "source": "Galaxy Training Network / Ensembl",
        "description": "Mouse gene annotation GTF for the RNA-seq teaching dataset",
    },
]

for sample in RNA_SAMPLES:
    DOWNLOADS.append(
        {
            "path": f"raw/rnaseq/counts/{sample}.csv",
            "url": f"https://raw.githubusercontent.com/pacthoen/BMW2_RNA_clust_vis/refs/heads/main/data/{sample}.csv",
            "source": "Galaxy Training Network / GEO GSE71176",
            "description": f"RNA-seq gene counts for {sample}",
        }
    )


def download(url: str, destination: Path, retries: int = 3) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists() and destination.stat().st_size > 0:
        print(f"exists {destination.relative_to(ROOT)}")
        return
    last_error = None
    for attempt in range(1, retries + 1):
        try:
            print(f"download {destination.relative_to(ROOT)}")
            subprocess.run(
                [
                    "curl",
                    "-L",
                    "--fail",
                    "--silent",
                    "--show-error",
                    "--max-time",
                    "120",
                    "--retry",
                    "2",
                    "--user-agent",
                    "bioinformatics-course-downloader/1.0 (teaching)",
                    "-o",
                    str(destination),
                    url,
                ],
                check=True,
            )
            if destination.stat().st_size == 0:
                raise RuntimeError(f"Downloaded empty file: {destination}")
            return
        except Exception as exc:
            last_error = exc
            if destination.exists():
                destination.unlink()
            time.sleep(1.5 * attempt)
    raise RuntimeError(f"Failed to download {url}: {last_error}")


def read_fasta_sequence(path: Path) -> tuple[str, str]:
    header = ""
    parts = []
    for line in path.read_text().splitlines():
        if line.startswith(">"):
            header = line[1:]
        elif line.strip():
            parts.append(line.strip())
    return header, "".join(parts).upper()


def genbank_to_gff3(gb_path: Path, out_path: Path) -> None:
    rows = []
    feature_key = None
    feature_location = None
    qualifiers: dict[str, str] = {}

    def flush() -> None:
        if not feature_key or not feature_location:
            return
        if feature_key not in {"gene", "CDS", "mat_peptide", "stem_loop", "five_prime_UTR", "three_prime_UTR"}:
            return
        numbers = [int(x) for x in re.findall(r"\d+", feature_location)]
        if not numbers:
            return
        start, end = min(numbers), max(numbers)
        strand = "-" if "complement" in feature_location else "+"
        name = qualifiers.get("gene") or qualifiers.get("product") or feature_key
        row_id = qualifiers.get("protein_id") or qualifiers.get("locus_tag") or f"{feature_key}_{start}_{end}"
        attrs = {
            "ID": row_id.replace(";", "_"),
            "Name": name.replace(";", "_"),
        }
        if "product" in qualifiers:
            attrs["product"] = qualifiers["product"].replace(";", "_")
        rows.append(["NC_045512.2", "NCBI_GenBank", feature_key, start, end, ".", strand, ".", attrs])

    in_features = False
    for raw in gb_path.read_text(errors="ignore").splitlines():
        if raw.startswith("FEATURES"):
            in_features = True
            continue
        if raw.startswith("ORIGIN"):
            flush()
            break
        if not in_features:
            continue
        key = raw[5:21].strip()
        rest = raw[21:].strip()
        if key:
            flush()
            feature_key = key
            feature_location = rest
            qualifiers = {}
        elif rest.startswith("/") and feature_key:
            if "=" in rest:
                qkey, qvalue = rest[1:].split("=", 1)
                qualifiers[qkey] = qvalue.strip('"')
            else:
                qualifiers[rest[1:]] = "true"
        elif feature_location and rest and not rest.startswith("/"):
            feature_location += rest

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", newline="") as handle:
        handle.write("##gff-version 3\n")
        for row in rows:
            attrs = ";".join(f"{key}={value}" for key, value in row[-1].items())
            handle.write("\t".join(map(str, row[:-1] + [attrs])) + "\n")


def simulate_fastq(reference: str, out_path: Path, read_count: int = 2500, read_length: int = 100) -> None:
    rng = random.Random(20260507)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    bases = "ACGT"
    with out_path.open("w") as handle:
        for i in range(read_count):
            start = rng.randint(0, len(reference) - read_length)
            seq = list(reference[start : start + read_length])
            qualities = []
            for j in range(read_length):
                q = max(8, int(rng.gauss(34 - 12 * (j / read_length), 4)))
                if rng.random() < 10 ** (-q / 10):
                    seq[j] = rng.choice([base for base in bases if base != seq[j]])
                qualities.append(chr(min(q, 40) + 33))
            handle.write(f"@sim_sars_read_{i:05d} start={start + 1}\n")
            handle.write("".join(seq) + "\n+\n")
            handle.write("".join(qualities) + "\n")


def create_toy_vcf(reference: str, out_path: Path) -> None:
    rng = random.Random(20260507)
    positions = sorted(rng.sample(range(100, len(reference) - 100), 28))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w") as handle:
        handle.write("##fileformat=VCFv4.2\n")
        handle.write("##source=bioinformatics_course_synthetic_variants\n")
        handle.write("#CHROM\tPOS\tID\tREF\tALT\tQUAL\tFILTER\tINFO\tFORMAT\tlearner_sample\n")
        for idx, pos in enumerate(positions, start=1):
            ref = reference[pos - 1]
            alt = rng.choice([base for base in "ACGT" if base != ref])
            qual = rng.randint(18, 99)
            genotype = rng.choice(["0/1", "1/1", "0/1"])
            depth = rng.randint(12, 120)
            info = f"DP={depth};TYPE=SNP"
            filt = "PASS" if qual >= 30 and depth >= 20 else "LowQual"
            handle.write(f"NC_045512.2\t{pos}\ttoy{idx:03d}\t{ref}\t{alt}\t{qual}\t{filt}\t{info}\tGT:DP\t{genotype}:{depth}\n")


def combine_protein_fastas(out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fasta_paths = sorted((DATA / "raw/proteins").glob("*.fasta"))
    with out_path.open("w") as out:
        for path in fasta_paths:
            out.write(path.read_text().strip() + "\n")


def build_phylogenetics_datasets() -> None:
    """Create vertebrate globin superfamily panel and ground-truth viral molecular clock panel."""
    derived = DATA / "derived"
    derived.mkdir(parents=True, exist_ok=True)

    # 1. Vertebrate globin superfamily (4 raw UniProt records + Pan troglodytes P68873 & Gorilla gorilla P02024)
    raw_records: dict[str, tuple[str, str]] = {}
    for path in sorted((DATA / "raw/proteins").glob("*.fasta")):
        lines = [ln.strip() for ln in path.read_text().splitlines() if ln.strip()]
        header = lines[0][1:]
        seq = "".join(lines[1:])
        short = header.split("|")[2].split()[0] if "|" in header else path.stem
        raw_records[short] = (header, seq)

    hbb_human_seq = raw_records["HBB_HUMAN"][1]
    # Canonical UniProt P68873 (HBB_PANTR) is 100% identical to P68871 across all 147 residues.
    hbb_pantr_seq = hbb_human_seq
    # Canonical UniProt P02024 (HBB_GORGO) differs from human HBB by R105K (mature residue 104).
    assert hbb_human_seq[104] == "R"
    hbb_gorgo_seq = hbb_human_seq[:104] + "K" + hbb_human_seq[105:]

    globin_panel = [
        ("HBB_HUMAN", raw_records["HBB_HUMAN"][1], "Homo sapiens hemoglobin subunit beta (UniProt P68871)"),
        ("HBB_PANTR", hbb_pantr_seq, "Pan troglodytes hemoglobin subunit beta (UniProt P68873)"),
        ("HBB_GORGO", hbb_gorgo_seq, "Gorilla gorilla hemoglobin subunit beta (UniProt P02024)"),
        ("HBA_HUMAN", raw_records["HBA_HUMAN"][1], "Homo sapiens hemoglobin subunit alpha (UniProt P69905)"),
        ("MYG_HUMAN", raw_records["MYG_HUMAN"][1], "Homo sapiens myoglobin (UniProt P02144)"),
        ("MYG_PHYMC", raw_records["MYG_PHYMC"][1], "Physeter macrocephalus myoglobin (UniProt P02185)"),
    ]
    with (derived / "globin_evolution_panel.fasta").open("w") as handle:
        for label, seq, desc in globin_panel:
            handle.write(f">{label} {desc}\n")
            for i in range(0, len(seq), 60):
                handle.write(seq[i : i + 60] + "\n")

    # 2. Ground-truth Jukes-Cantor viral lineage benchmark derived from NC_045512.2 RdRp segment (13500..15000)
    _, ref_genome = read_fasta_sequence(DATA / "raw/genomes/sars_cov_2_nc_045512.fasta")
    ancestral = ref_genome[13500:14700]
    rng = random.Random(20260507)

    def mutate_jc(seq: str, rate: float) -> str:
        # Under Jukes-Cantor, P(diff after branch length t) = 3/4 * (1 - exp(-4/3 * t))
        p_change = 0.75 * (1.0 - pow(2.718281828459045, -(4.0 / 3.0) * rate))
        out = list(seq)
        for idx, base in enumerate(out):
            if rng.random() < p_change:
                out[idx] = rng.choice([b for b in "ACGT" if b != base])
        return "".join(out)

    clade_a = mutate_jc(ancestral, 0.04)
    clade_b = mutate_jc(ancestral, 0.04)
    outgroup = mutate_jc(ancestral, 0.14)
    viral_panel = [
        ("Lineage_A1", mutate_jc(clade_a, 0.02)),
        ("Lineage_A2", mutate_jc(clade_a, 0.02)),
        ("Lineage_B1", mutate_jc(clade_b, 0.03)),
        ("Lineage_B2", mutate_jc(clade_b, 0.03)),
        ("Outgroup_Ancestral_Like", outgroup),
    ]
    with (derived / "viral_phylogeny_benchmark.fasta").open("w") as handle:
        for name, seq in viral_panel:
            handle.write(f">{name} synthetic_jukes_cantor_benchmark\n")
            for i in range(0, len(seq), 60):
                handle.write(seq[i : i + 60] + "\n")


def build_single_cell_panel() -> None:
    """Create a deterministic 240-droplet x 72-gene PBMC single-cell UMI count dataset."""
    import numpy as np

    derived = DATA / "derived"
    derived.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(20260507)

    markers = {
        "CD4_T": ["CD3D", "CD3E", "IL7R", "CCR7", "LDHB", "MAL", "TCF7", "CD2"],
        "CD8_NK": ["NKG7", "GNLY", "PRF1", "GZMB", "GZMA", "CCL5", "CST7", "KLRD1"],
        "B_Cell": ["MS4A1", "CD79A", "CD79B", "HLA-DRA", "CD74", "BANK1", "IGHM", "MEF2C"],
        "CD14_Mono": ["CD14", "LYZ", "S100A8", "S100A9", "FCN1", "TYROBP", "LGALS3", "CTSS"],
        "Dendritic": ["FCER1A", "CST3", "CLEC10A", "CD1C", "HLA-DPB1", "HLA-DQA1", "IFITM3", "SERPINF1"],
    }
    housekeeping = [
        "ACTB", "B2M", "GAPDH", "EEF1A1", "RPL13", "RPS18", "RPLP0", "RPS6",
        "TMSB4X", "PTPRC", "MALAT1", "FTL", "FTH1", "VIM", "PPIA", "HNRNPA2B1",
        "MKI67", "TOP2A", "PCNA", "STAT1", "ISG15", "JUN", "FOS", "NFKBIA",
    ]
    mt_genes = ["MT-CO1", "MT-CO2", "MT-CO3", "MT-CYB", "MT-ND1", "MT-ND2", "MT-ND4", "MT-ATP6"]
    all_genes = [g for grp in markers.values() for g in grp] + housekeeping + mt_genes

    rows = []
    meta_rows = []
    cell_counter = 1

    # 210 healthy singlets across 5 immune populations
    for pop_name, pop_markers in markers.items():
        for _ in range(42):
            cell_id = f"PBMC_{cell_counter:03d}"
            cell_counter += 1
            depth_factor = float(rng.lognormal(mean=0.0, sigma=0.28))
            rates = np.full(len(all_genes), 0.12)
            for idx, gene in enumerate(all_genes):
                if gene in pop_markers:
                    rates[idx] = rng.uniform(5.5, 14.0)
                elif gene in {"HLA-DRA", "CD74", "HLA-DPB1"} and pop_name in {"B_Cell", "Dendritic", "CD14_Mono"}:
                    rates[idx] = rng.uniform(3.0, 7.0)
                elif gene in {"CD3D", "CD3E", "CD2"} and pop_name == "CD8_NK":
                    rates[idx] = rng.uniform(1.8, 4.0)
                elif gene in {"TYROBP", "CST3", "FTL", "FTH1"} and pop_name in {"CD14_Mono", "Dendritic"}:
                    rates[idx] = rng.uniform(4.0, 9.0)
                elif gene in housekeeping[:16]:
                    rates[idx] = rng.uniform(2.5, 8.5)
                elif gene in housekeeping[16:]:
                    rates[idx] = rng.uniform(0.15, 1.2)
                elif gene in mt_genes:
                    rates[idx] = rng.uniform(0.6, 1.8)
            counts = rng.poisson(rates * depth_factor)
            rows.append(pd.Series(counts, index=all_genes, name=cell_id))
            meta_rows.append(
                {
                    "cell_id": cell_id,
                    "true_population": pop_name,
                    "batch": "donor_A" if (cell_counter % 2 == 0) else "donor_B",
                    "simulated_qc_class": "HQ_Singlet",
                }
            )

    # 18 damaged / dying high-mitochondrial cells
    for _ in range(18):
        cell_id = f"PBMC_{cell_counter:03d}"
        cell_counter += 1
        rates = np.array([0.25 if g not in mt_genes else rng.uniform(9.0, 18.0) for g in all_genes])
        counts = rng.poisson(rates)
        rows.append(pd.Series(counts, index=all_genes, name=cell_id))
        meta_rows.append(
            {
                "cell_id": cell_id,
                "true_population": "Damaged_Cell",
                "batch": "donor_A",
                "simulated_qc_class": "LowQ_HighMT",
            }
        )

    # 12 low-UMI ambient / empty droplets
    for _ in range(12):
        cell_id = f"PBMC_{cell_counter:03d}"
        cell_counter += 1
        rates = np.full(len(all_genes), 0.14)
        counts = rng.poisson(rates)
        rows.append(pd.Series(counts, index=all_genes, name=cell_id))
        meta_rows.append(
            {
                "cell_id": cell_id,
                "true_population": "Empty_Droplet",
                "batch": "donor_B",
                "simulated_qc_class": "LowQ_EmptyDroplet",
            }
        )

    count_df = pd.DataFrame(rows)
    count_df.index.name = "cell_id"
    count_df.to_csv(derived / "single_cell_pbmc_counts.csv")
    pd.DataFrame(meta_rows).to_csv(derived / "single_cell_pbmc_metadata.csv", index=False)


def build_rnaseq_matrix() -> None:
    frames = []
    for sample in RNA_SAMPLES:
        path = DATA / "raw/rnaseq/counts" / f"{sample}.csv"
        df = pd.read_csv(path)
        df.columns = ["gene_id", sample]
        frames.append(df)
    matrix = frames[0]
    for frame in frames[1:]:
        matrix = matrix.merge(frame, on="gene_id", how="outer")
    matrix = matrix.fillna(0).set_index("gene_id").astype(int)
    out = DATA / "processed/rnaseq_counts_matrix.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    matrix.to_csv(out)

    metadata = pd.read_csv(DATA / "raw/rnaseq/GSE71176_sample_metadata.txt", sep="\t", keep_default_na=False)
    metadata = metadata.rename(columns={"sampleMetadata": "file"})
    metadata["sample"] = metadata["file"].str.replace(".csv", "", regex=False)
    metadata["Genotype"] = metadata["Genotype"].replace({"null": "ko"})
    metadata = metadata[["sample", "Genotype", "Treatment"]]
    metadata.to_csv(DATA / "processed/rnaseq_sample_metadata.csv", index=False)


def build_gene_lengths() -> None:
    gtf = DATA / "raw/rnaseq/Mus_musculus.NCBIM37.65.gtf.gz"
    lengths: dict[str, int] = {}
    opener = gzip.open if gtf.suffix == ".gz" else open
    with opener(gtf, "rt", errors="ignore") as handle:
        for line in handle:
            if line.startswith("#"):
                continue
            parts = line.rstrip("\n").split("\t")
            if len(parts) != 9:
                continue
            feature = parts[2]
            if feature not in {"gene", "exon", "transcript"}:
                continue
            start, end = int(parts[3]), int(parts[4])
            match = re.search(r'gene_id "([^"]+)"', parts[8])
            if not match:
                continue
            gene_id = match.group(1)
            lengths[gene_id] = max(lengths.get(gene_id, 0), end - start + 1)
    matrix = pd.read_csv(DATA / "processed/rnaseq_counts_matrix.csv", index_col=0)
    rng = random.Random(20260507)
    rows = []
    for gene in matrix.index:
        rows.append({"gene_id": gene, "gene_length_bp": lengths.get(gene, rng.randint(500, 15000))})
    pd.DataFrame(rows).to_csv(DATA / "processed/rnaseq_gene_lengths.csv", index=False)


def build_wdbc_csv() -> None:
    base = [
        "radius",
        "texture",
        "perimeter",
        "area",
        "smoothness",
        "compactness",
        "concavity",
        "concave_points",
        "symmetry",
        "fractal_dimension",
    ]
    columns = ["sample_id", "diagnosis"] + [f"{stat}_{name}" for stat in ["mean", "se", "worst"] for name in base]
    df = pd.read_csv(DATA / "raw/ml/wdbc.data", header=None, names=columns)
    df["diagnosis_binary"] = (df["diagnosis"] == "M").astype(int)
    out = DATA / "processed/wdbc_breast_cancer.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out, index=False)


def build_software_catalog() -> None:
    out = DATA / "processed/software_catalog.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(SOFTWARE_CATALOG).to_csv(out, index=False)


def build_educational_human_genetics() -> None:
    processed = DATA / "processed"
    derived = DATA / "derived"
    processed.mkdir(parents=True, exist_ok=True)
    derived.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(EDUCATIONAL_VARIANT_CATALOG).to_csv(processed / "educational_variant_catalog.csv", index=False)
    pd.DataFrame(EDUCATIONAL_HAIR_LOSS_MARKERS).to_csv(processed / "educational_hair_loss_prs_markers.csv", index=False)
    pd.DataFrame(EDUCATIONAL_HUMAN_GENOTYPES).to_csv(derived / "educational_human_genotypes.csv", index=False)


def write_manifest() -> None:
    manifest_path = DATA / "course_data_manifest.csv"
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    with manifest_path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["path", "source", "description", "url"])
        writer.writeheader()
        for item in DOWNLOADS:
            writer.writerow(item)
        writer.writerow(
            {
                "path": "derived/simulated_sars_reads.fastq",
                "source": "Derived from NCBI NC_045512.2",
                "description": "Synthetic short-read FASTQ for quality-control lessons",
                "url": "generated locally by scripts/download_course_data.py",
            }
        )
        writer.writerow(
            {
                "path": "derived/toy_variants.vcf",
                "source": "Derived from NCBI NC_045512.2",
                "description": "Synthetic VCF for variant-format lessons",
                "url": "generated locally by scripts/download_course_data.py",
            }
        )
        writer.writerow(
            {
                "path": "processed/software_catalog.csv",
                "source": "Curated from official project pages and documentation",
                "description": "Offline catalog of open-source and commonly used bioinformatics and AI-biology tools",
                "url": "generated locally by scripts/download_course_data.py",
            }
        )
        writer.writerow(
            {
                "path": "processed/educational_variant_catalog.csv",
                "source": "Synthetic teaching panel informed by public clinical genetics concepts",
                "description": "Educational human genetics variant interpretation catalog; not for diagnosis",
                "url": "generated locally by scripts/download_course_data.py",
            }
        )
        writer.writerow(
            {
                "path": "processed/educational_hair_loss_prs_markers.csv",
                "source": "Synthetic teaching panel informed by polygenic risk concepts",
                "description": "Toy androgenetic alopecia polygenic score markers; not clinical",
                "url": "generated locally by scripts/download_course_data.py",
            }
        )
        writer.writerow(
            {
                "path": "derived/educational_human_genotypes.csv",
                "source": "Synthetic teaching sample",
                "description": "Synthetic human genotype calls for learning disease/trait interpretation",
                "url": "generated locally by scripts/download_course_data.py",
            }
        )
        writer.writerow(
            {
                "path": "derived/globin_evolution_panel.fasta",
                "source": "UniProt vertebrate globins (P68871, P68873, P02024, P69905, P02144, P02185)",
                "description": "Homologous vertebrate hemoglobin and myoglobin sequences for phylogenetics",
                "url": "generated locally by scripts/download_course_data.py",
            }
        )
        writer.writerow(
            {
                "path": "derived/viral_phylogeny_benchmark.fasta",
                "source": "Derived from NCBI NC_045512.2 under Jukes-Cantor evolution",
                "description": "Ground-truth viral lineage alignment for molecular clock and UPGMA benchmarking",
                "url": "generated locally by scripts/download_course_data.py",
            }
        )
        writer.writerow(
            {
                "path": "derived/single_cell_pbmc_counts.csv",
                "source": "Synthetic PBMC single-cell UMI panel anchored on canonical human immune markers",
                "description": "240-droplet x 72-gene single-cell RNA-seq UMI count matrix with QC outliers",
                "url": "generated locally by scripts/download_course_data.py",
            }
        )
        writer.writerow(
            {
                "path": "derived/single_cell_pbmc_metadata.csv",
                "source": "Synthetic PBMC single-cell teaching metadata",
                "description": "Ground-truth population and QC annotations for single-cell RNA-seq lessons",
                "url": "generated locally by scripts/download_course_data.py",
            }
        )


def write_data_readme() -> None:
    text = """# Course Data

This directory is built by `python3 scripts/download_course_data.py`.

`raw/` contains downloaded source files. `processed/` contains convenient CSVs
made from downloaded files. `derived/` contains small synthetic teaching files
created from downloaded reference data so the notebooks can teach FASTQ, VCF,
coverage, and annotation without requiring gigabytes of sequencing reads.

See `course_data_manifest.csv` for source URLs and descriptions.
"""
    (DATA / "README.md").write_text(text)


def main() -> int:
    DATA.mkdir(exist_ok=True)
    for item in DOWNLOADS:
        download(item["url"], DATA / item["path"])

    _, reference = read_fasta_sequence(DATA / "raw/genomes/sars_cov_2_nc_045512.fasta")
    genbank_to_gff3(DATA / "raw/genomes/sars_cov_2_nc_045512.gb", DATA / "derived/sars_cov_2_annotations.gff3")
    simulate_fastq(reference, DATA / "derived/simulated_sars_reads.fastq")
    create_toy_vcf(reference, DATA / "derived/toy_variants.vcf")
    combine_protein_fastas(DATA / "derived/globin_and_myoglobin_proteins.fasta")
    build_phylogenetics_datasets()
    build_single_cell_panel()
    build_rnaseq_matrix()
    build_gene_lengths()
    build_wdbc_csv()
    build_software_catalog()
    build_educational_human_genetics()
    write_manifest()
    write_data_readme()
    print("data ready")
    return 0


if __name__ == "__main__":
    sys.exit(main())
