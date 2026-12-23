import os
from pathlib import Path

LINE = (
    "I stopped between 8 and 9: he rehearsed resigning to my mirror, "
    "pointing on 'effective immediately,' and I wanted take three to "
    "land before his boss did."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
