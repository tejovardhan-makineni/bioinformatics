from __future__ import annotations

import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_checksums(base: Path, output: Path, pattern: str = "*") -> None:
    paths = sorted(
        path
        for path in base.glob(f"**/{pattern}")
        if path.is_file() and path != output and path.name != ".DS_Store"
    )
    lines = [f"{sha256(path)}  {path.relative_to(ROOT)}" for path in paths]
    output.write_text("\n".join(lines) + "\n")


def main() -> int:
    write_checksums(ROOT / "data", ROOT / "data/checksums.sha256")
    wheels_dir = ROOT / "vendor/wheels"
    if wheels_dir.exists() and list(wheels_dir.glob("*.whl")):
        write_checksums(wheels_dir, wheels_dir / "checksums.sha256", "*.whl")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
