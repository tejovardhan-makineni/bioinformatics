from __future__ import annotations

import argparse
from pathlib import Path

import nbformat
from nbclient import NotebookClient


ROOT = Path(__file__).resolve().parents[1]


def clean_outputs(notebook: nbformat.NotebookNode) -> None:
    """Normalize transient execution metadata for deterministic, path-clean commits."""
    for idx, cell in enumerate(notebook.cells):
        if cell.cell_type != "code":
            continue
        cell.metadata.pop("execution", None)
        for out in cell.get("outputs", []):
            if " transient" in out:
                out.pop("transient", None)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Execute all course notebooks end-to-end.")
    parser.add_argument(
        "--save",
        action="store_true",
        help="Write executed outputs and embedded figures back to notebooks/*.ipynb.",
    )
    args = parser.parse_args(argv)

    paths = sorted((ROOT / "notebooks").glob("*.ipynb"))
    for path in paths:
        print(f"execute {path.relative_to(ROOT)}", flush=True)
        notebook = nbformat.read(path, as_version=4)
        client = NotebookClient(
            notebook,
            timeout=240,
            kernel_name="python3",
            resources={"metadata": {"path": str(ROOT)}},
        )
        client.execute()
        if args.save:
            clean_outputs(notebook)
            nbformat.write(notebook, path)

    mode = "executed and saved" if args.save else "executed"
    print(f"all {len(paths)} notebooks {mode} successfully")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
