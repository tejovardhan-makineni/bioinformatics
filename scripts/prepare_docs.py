"""Stage executed notebooks into `docs/notebooks/` for MkDocs web textbook builds."""

from __future__ import annotations

import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    src_nb = ROOT / "notebooks"
    dst_nb = ROOT / "docs" / "notebooks"
    if dst_nb.exists():
        shutil.rmtree(dst_nb)
    dst_nb.mkdir(parents=True, exist_ok=True)

    copied = 0
    for path in sorted(src_nb.glob("*.ipynb")):
        shutil.copy2(path, dst_nb / path.name)
        copied += 1

    shutil.copy2(ROOT / "CONTRIBUTING.md", ROOT / "docs" / "CONTRIBUTING.md")
    print(f"Prepared docs/notebooks with {copied} executed notebooks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
