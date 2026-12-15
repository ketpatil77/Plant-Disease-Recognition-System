"""Check a local checkpoint before installing or running the application."""

import argparse
import os
from pathlib import Path
import sys

DEFAULT_PATH = (
    Path(__file__).resolve().parents[1] / "models" / "plant_disease_model_1_latest.pt"
)
LFS_HEADER = b"version https://git-lfs.github.com/spec/v1"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "path", nargs="?", type=Path,
        default=Path(os.environ.get("MODEL_PATH", DEFAULT_PATH)),
        help="checkpoint path (defaults to MODEL_PATH or the bundled filename)",
    )
    path = parser.parse_args().path
    try:
        with path.open("rb") as checkpoint:
            prefix = checkpoint.read(len(LFS_HEADER) + 2)
    except FileNotFoundError:
        print(f"Checkpoint not found: {path}", file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"Cannot read checkpoint {path}: {exc}", file=sys.stderr)
        return 1

    if not prefix:
        print(f"Checkpoint is empty: {path}", file=sys.stderr)
        return 1
    if prefix.splitlines()[0] == LFS_HEADER:
        print(
            f"Git LFS pointer, not model weights: {path}\n"
            "In a Git clone, install Git LFS and run git lfs pull. "
            "If using a downloaded ZIP, use a Git clone or set MODEL_PATH "
            "to a trusted local checkpoint.",
            file=sys.stderr,
        )
        return 1
    print(f"Checkpoint is readable and not an LFS pointer: {path}")
    print("Start the app and check /api/health to verify that it loads.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
