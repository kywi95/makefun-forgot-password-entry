"""Forgot Your Password Again — one-line entry for make.fun."""

from pathlib import Path

LINE = "I changed it at 2:14am to Mochi's birthday, then forgot the birthday we invented for my cat."


def main() -> None:
    assert len(LINE) <= 140, "line must fit the 140-character limit"
    assert "\n" not in LINE, "entry must be exactly one line"
    primary = Path("/output/entry.txt")
    fallback = Path("output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(LINE + "\n", encoding="utf-8")
        written = primary.read_text(encoding="utf-8")
    except OSError:
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")
        written = fallback.read_text(encoding="utf-8")
    assert written == LINE + "\n", "output file does not match the entry line"
    print(written, end="")


if __name__ == "__main__":
    main()
