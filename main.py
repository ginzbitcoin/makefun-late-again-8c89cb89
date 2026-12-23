"""Write the one-line entry after validating it."""

from pathlib import Path
import shutil

SOURCE = Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    text = SOURCE.read_text(encoding="utf-8")
    if not text.strip() or "\n" in text.strip():
        raise ValueError("entry must be one non-empty line")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, out)
    print(out.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
