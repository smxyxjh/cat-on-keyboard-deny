"""Copy the cat-on-keyboard picture to /output/entry.png."""

import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")


def main() -> None:
    with open(SRC, "rb") as fh:
        data = fh.read()
    assert len(data) > 10000, "entry.jpg looks truncated"
    assert data[:2] == b"\xff\xd8" and data[-2:] == b"\xff\xd9", "entry.jpg is not a complete JPEG"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, "/output/entry.png")
    print(f"wrote /output/entry.png ({len(data)} bytes)")


if __name__ == "__main__":
    main()
