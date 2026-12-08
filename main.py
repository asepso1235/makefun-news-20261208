"""make.fun news-image entry: Sum up 8 December 2026 world news in one image.

Deterministic: copies the pre-built 1024x1024 PNG in this repo to
/output/entry.png. No network access.
"""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
OUT = Path("/output/entry.png")

def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, OUT)

if __name__ == "__main__":
    main()
