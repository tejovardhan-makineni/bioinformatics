# Security and Genomic Data Privacy Policy

## Supported Versions

| Version | Supported |
| ------- | --------- |
| 1.0.x   | :white_check_mark: |

## Reporting a Security Vulnerability

If you discover a security vulnerability in the code, data download scripts, dependency configuration, or CI workflows:

1. **Do not open a public issue** if the vulnerability could put users at risk (e.g., arbitrary code execution in a file parser or supply-chain issue).
2. Report it privately via GitHub's **Report a vulnerability** advisories tab on `https://github.com/tejovardhan-makineni/bioinformatics/security/advisories` or contact the maintainer (`tejovardhan-makineni@users.noreply.github.com`).
3. We aim to acknowledge reports within 72 hours and ship a fix promptly.

## Strict Policy Against Personal Genomic / Health Data (PHI/PII)

This repository is an **open educational project**:

- **Never submit real personal DNA files** (e.g., 23andMe, AncestryDNA, clinical VCFs, BAMs, or patient metadata) in Issues, Pull Requests, or Discussions.
- All human genetics modules in this repository strictly use **synthetic teaching genotypes** generated deterministically by `scripts/download_course_data.py`.
- Any Pull Request or Issue containing identifiable human genetic or clinical data will be closed and purged immediately to protect privacy.

## Medical Disclaimer

All software, notebooks, and variant/polygenic risk score examples in this repository are strictly for **educational and computational research training**. Nothing in this repository constitutes medical, clinical, diagnostic, or genetic counseling advice.
