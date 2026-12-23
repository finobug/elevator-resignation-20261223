import os
from pathlib import Path

LINE = (
    "I stopped between 11 and 12: he rehearsed resigning to my mirror, "
    "pointing on 'effective immediately,' and I wanted take three to "
    "land before his boss did."
)


MAX_LEN = 160
WRAPPING_QUOTES = "\"'“”‘’"


def validate(line: str) -> None:
    """Fail loudly if the entry breaks the one-liner rules."""
    if not isinstance(line, str) or not line:
        raise ValueError("entry must be a non-empty string")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be exactly one line")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if len(line) > MAX_LEN:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_LEN}")
    # The elevator speaks for itself: first person, opening with "I ".
    if not line.startswith("I "):
        raise ValueError("entry must be first-person, starting with 'I '")
    if line[0] in WRAPPING_QUOTES or line[-1] in WRAPPING_QUOTES:
        raise ValueError("entry must not be wrapped in quotes")
    if line[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")


def write_entry(line: str, out_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    return target


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
