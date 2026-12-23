"""Emit the competition entry line.txt as entry.txt in the make.fun output directory."""

import os
from pathlib import Path


def get_output_dir() -> Path:
    """Return the target output directory, creating it if needed."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir


def main() -> None:
    """Copy line.txt verbatim to entry.txt with deterministic world-readable permissions."""
    # Resolve relative to this script because the runner may invoke main.py from another cwd.
    line_path = Path(__file__).resolve().parent / "line.txt"
    output_dir = get_output_dir()

    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(line_path.read_bytes())
    # Evaluator reads output artifacts across user boundaries, so enforce 0644.
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
