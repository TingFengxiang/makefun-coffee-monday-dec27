"""Submit the coffee machine's one-line Monday excuse.

The judge reads /output/entry.txt as one UTF-8 line ending in LF.
"""

from pathlib import Path


ENTRY_PATH = Path("/output/entry.txt")
EXCUSE = "I am not slow, I am brewing at Monday speed: even my steam needs coffee before it can face your 8 a.m. personality."


def encode_entry(line: str) -> bytes:
    """Keep the line ending identical across platforms."""
    encoded_line = line.encode("utf-8")
    return encoded_line + b"\n"


def write_entry(destination: Path, content: bytes) -> None:
    """Create any missing parent directories and replace the entry."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(content)


def main() -> None:
    """Write the fixed excuse without reading input or printing it."""
    content = encode_entry(EXCUSE)
    write_entry(ENTRY_PATH, content)


if __name__ == "__main__":
    main()
