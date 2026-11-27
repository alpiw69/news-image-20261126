"""make.fun bounty: Sum up 26 November's world news in one image.

Deterministic, no-network program. Copies the bundled image.png
(1024x1024 PNG, 126,432 bytes) to /output/entry.png.
Running twice writes identical bytes.
"""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "image.png"
OUT = Path("/output/entry.png")


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    print(f"Wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
