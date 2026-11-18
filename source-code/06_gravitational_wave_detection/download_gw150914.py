#!/usr/bin/env python3
"""Download and verify the small GWOSC files used by the optional notebook."""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import tempfile
import urllib.request
from pathlib import Path


MODULE_DIRECTORY = Path(__file__).resolve().parent
REPOSITORY_ROOT = MODULE_DIRECTORY.parents[1]
MANIFEST_PATH = MODULE_DIRECTORY / "data/gw150914_manifest.json"
DEFAULT_OUTPUT_DIRECTORY = REPOSITORY_ROOT / "downloads/gw150914"


def digest(path: Path, algorithm: str) -> str:
    checksum = hashlib.new(algorithm)
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            checksum.update(block)
    return checksum.hexdigest()


def verify(path: Path, entry: dict[str, object]) -> None:
    expected_size = int(entry["bytes"])
    if path.stat().st_size != expected_size:
        raise RuntimeError(
            f"{path.name}: expected {expected_size} bytes, got {path.stat().st_size}"
        )
    for algorithm, field in (("sha256", "sha256"), ("md5", "md5")):
        actual = digest(path, algorithm)
        expected = str(entry[field])
        if actual != expected:
            raise RuntimeError(
                f"{path.name}: {algorithm} mismatch; expected {expected}, got {actual}"
            )


def retrieve(entry: dict[str, object], output_directory: Path) -> str:
    target = output_directory / str(entry["file"])
    if target.exists():
        verify(target, entry)
        return "verified existing"

    output_directory.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        dir=output_directory, prefix=f".{target.name}.", delete=False
    ) as temporary:
        temporary_path = Path(temporary.name)
        try:
            with urllib.request.urlopen(str(entry["url"]), timeout=60) as response:
                shutil.copyfileobj(response, temporary)
        except Exception:
            temporary_path.unlink(missing_ok=True)
            raise
    try:
        verify(temporary_path, entry)
        temporary_path.replace(target)
    except Exception:
        temporary_path.unlink(missing_ok=True)
        raise
    return "downloaded and verified"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir", type=Path, default=DEFAULT_OUTPUT_DIRECTORY
    )
    parser.add_argument(
        "--verify-only",
        action="store_true",
        help="verify already downloaded files without network access",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    output_directory = args.output_dir.resolve()
    for entry in manifest["files"]:
        target = output_directory / entry["file"]
        if args.verify_only:
            if not target.is_file():
                raise FileNotFoundError(f"missing downloaded file: {target}")
            verify(target, entry)
            status = "verified existing"
        else:
            status = retrieve(entry, output_directory)
        print(f"{status}: {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
