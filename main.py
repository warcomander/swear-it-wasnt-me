"""Swear It Wasn't Me — one square image entry.

Writes the bundled 1024x1024 JPEG to /output/entry.png.
A golden retriever sits proudly amid exploded sofa cushion fluff,
a halo of stuffing above its head, one paw raised in oath,
pretending nothing happened.
"""

import shutil
from pathlib import Path

SOURCE = Path(__file__).with_name("swear-it-wasnt-me.jpg")
DESTINATION = Path("/output/entry.png")


def main() -> None:
    if not SOURCE.is_file():
        raise FileNotFoundError(f"bundled image missing: {SOURCE}")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)
    written = DESTINATION.stat().st_size
    if written != SOURCE.stat().st_size:
        raise IOError(f"short write: {written} bytes")
    print(f"wrote {DESTINATION} ({written} bytes)")


if __name__ == "__main__":
    main()
