.PHONY: install data notebooks smoke execute build test verify-data vendor-wheels offline-install offline-verify docs-build docs-serve all

PYTHON ?= $(shell if [ -x .venv/bin/python ]; then echo .venv/bin/python; else echo python3; fi)

install:
	python3 -m venv .venv
	.venv/bin/python -m pip install --upgrade pip
	.venv/bin/python -m pip install -e ".[dev]"

data:
	$(PYTHON) scripts/download_course_data.py
	$(PYTHON) scripts/create_checksums.py

notebooks:
	$(PYTHON) scripts/create_notebooks.py

smoke:
	$(PYTHON) scripts/smoke_test_course.py

execute:
	$(PYTHON) scripts/execute_notebooks.py

build:
	$(PYTHON) scripts/create_notebooks.py
	$(PYTHON) scripts/execute_notebooks.py --save
	$(PYTHON) scripts/smoke_test_course.py

verify-data:
	$(PYTHON) scripts/verify_offline_bundle.py --data-only

test: verify-data smoke
	$(PYTHON) -m pytest -v

vendor-wheels:
	$(PYTHON) scripts/build_wheelhouse.py

offline-install:
	python3 -m venv .venv
	.venv/bin/python -m pip install --no-index --find-links vendor/wheels -r requirements-lock.txt
	.venv/bin/python -m pip install --no-build-isolation --no-deps -e .

offline-verify:
	$(PYTHON) scripts/verify_offline_bundle.py

docs-build:
	$(PYTHON) scripts/prepare_docs.py
	mkdocs build

docs-serve:
	$(PYTHON) scripts/prepare_docs.py
	mkdocs serve

all: data build test
