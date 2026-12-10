## Summary

Briefly describe what this Pull Request adds, fixes, or improves, and how it helps learners.

## Type of Change

- [ ] Curriculum explanation / math / biological context improvement
- [ ] New or updated notebook module (`scripts/create_notebooks.py` + regenerated `notebooks/`)
- [ ] Core library or CLI update (`src/bioinfo_course/`)
- [ ] Documentation / Roadmap / Glossary / Cheat Sheet (`docs/`, `README.md`)
- [ ] CI / Tooling / Bug fix

## Verification Checklist

- [ ] `pytest` passes locally (`make test`)
- [ ] `python3 scripts/smoke_test_course.py` passes
- [ ] Modified notebooks were regenerated and executed cleanly (`make build`)
- [ ] No real personal/patient human genomic data (PHI/PII) is included
