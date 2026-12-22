"""Write the make.fun excuse entry."""

import os
import sys
from pathlib import Path

EXCUSE = "I saw your text while holding a sleeping cat, and by the time my arm went numb I had decided the cat had seniority."


def output_dir() -> str:
    return os.getenv("MAKEFUN_OUTPUT_DIR", os.getenv("OUTPUT_DIR", "/output"))


def main() -> None:
    assert 1 <= len(EXCUSE) <= 280
    destination = Path(output_dir())
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(EXCUSE.encode("utf-8"))
    print(len(EXCUSE), file=sys.stderr)


if __name__ == "__main__":
    main()
