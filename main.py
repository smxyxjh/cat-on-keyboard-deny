"""Image entry: a cat sprawled across a keyboard.

The picture is stored beside this script as ``entry.jpg``. Rather
than trusting the filename, the script inspects the actual bytes:
the file must be over 10,000 bytes and carry the JPEG start (FFD8)
and end (FFD9) markers before it is copied to the output path and
its size is printed.
"""

import shutil
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
SOURCE_PATH = SCRIPT_DIR / "entry.jpg"
OUTPUT_PATH = Path("/output/entry.png")

MIN_SIZE_BYTES = 10_000
JPEG_SOI = b"\xff\xd8"  # Start Of Image marker
JPEG_EOI = b"\xff\xd9"  # End Of Image marker


def validate_jpeg(source: Path) -> int:
    """Check that ``source`` is a complete JPEG and return its size.

    A missing file raises ``FileNotFoundError``. A file that is too
    small, lacks the opening FFD8 marker, or lacks the closing FFD9
    marker raises ``ValueError`` describing which check failed, so a
    corrupt or half-downloaded image never reaches the output.
    """
    if not source.is_file():
        raise FileNotFoundError(f"expected the cat image at {source}, found nothing")
    data = source.read_bytes()
    size = len(data)
    if size <= MIN_SIZE_BYTES:
        raise ValueError(f"image too small: {size} bytes (need > {MIN_SIZE_BYTES})")
    if data[:2] != JPEG_SOI:
        raise ValueError(f"missing JPEG start marker FFD8, got {data[:2].hex()}")
    if data[-2:] != JPEG_EOI:
        raise ValueError(f"missing JPEG end marker FFD9, got {data[-2:].hex()}")
    return size


def deliver(source: Path, destination: Path = OUTPUT_PATH) -> int:
    """Validate the image, copy it to the output path, return byte count."""
    size = validate_jpeg(source)
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    if destination.stat().st_size != size:
        raise OSError(f"copy incomplete: wrote {destination.stat().st_size} of {size} bytes")
    return size


def main() -> None:
    """Run validation and delivery, then print the delivered byte count."""
    delivered = deliver(SOURCE_PATH)
    print(f"Delivered {delivered} bytes to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
