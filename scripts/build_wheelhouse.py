"""Build an optional platform-specific wheelhouse in `vendor/wheels` for air-gapped classrooms."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    wheels_dir = ROOT / "vendor" / "wheels"
    wheels_dir.mkdir(parents=True, exist_ok=True)
    req_file = ROOT / "requirements.txt"
    print(f"Downloading platform wheels for {sys.platform} into {wheels_dir.relative_to(ROOT)} ...")
    subprocess.run(
        [sys.executable, "-m", "pip", "download", "--dest", str(wheels_dir), "-r", str(req_file)],
        check=True,
    )
    subprocess.run([sys.executable, str(ROOT / "scripts" / "create_checksums.py")], check=True)
    count = len(list(wheels_dir.glob("*.whl")))
    print(f"Wheelhouse ready: {count} wheels saved in {wheels_dir.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
