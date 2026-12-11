"""Write the Moon's one-line review of Earth for make.fun."""

import os
import sys
from pathlib import Path

TEXT = "You built a telescope to see me better. I let you look. Then you aimed it at Mars. I have ice too, and closer parking."


def output_directory() -> Path:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    if "OUTPUT_DIR" in os.environ:
        return Path(os.environ["OUTPUT_DIR"])
    return Path("/output")


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    directory = output_directory()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
