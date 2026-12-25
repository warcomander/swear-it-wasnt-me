"""Entry program: publish the bundled denial portrait.

The artwork beside this file is the whole submission. Running the
program places a byte-for-byte copy at the grader's output path.
"""

from pathlib import Path

ARTWORK_NAME = "swear-it-wasnt-me.jpg"
OUTPUT_PATH = Path("/output/entry.png")


def artwork_path() -> Path:
    return Path(__file__).resolve().parent / ARTWORK_NAME


def publish() -> int:
    source = artwork_path()
    payload = source.read_bytes()
    if len(payload) < 1024:
        raise ValueError("artwork payload is suspiciously small")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(payload)
    if OUTPUT_PATH.read_bytes() != payload:
        raise IOError("published bytes differ from the artwork")
    return len(payload)


if __name__ == "__main__":
    count = publish()
    print(f"entry image published: {count} bytes")
