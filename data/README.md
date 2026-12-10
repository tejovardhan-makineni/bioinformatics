# Course Data

This directory is built by `python3 scripts/download_course_data.py`.

`raw/` contains downloaded source files. `processed/` contains convenient CSVs
made from downloaded files. `derived/` contains small synthetic teaching files
created from downloaded reference data so the notebooks can teach FASTQ, VCF,
coverage, and annotation without requiring gigabytes of sequencing reads.

See `course_data_manifest.csv` for source URLs and descriptions.
