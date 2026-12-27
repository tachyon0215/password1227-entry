import os
from pathlib import Path

LINE = (
    "My bank won't let me reuse my last five passwords—good news, "
    "I remember all five. Bad news, never which one is current."
)


def main() -> None:
    # Gate: UTF-8 text, 1-140 characters, one line, not only whitespace.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(len(LINE), LINE)


if __name__ == "__main__":
    main()
