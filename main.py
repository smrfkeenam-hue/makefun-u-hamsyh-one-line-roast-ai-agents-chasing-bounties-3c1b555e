import os
from pathlib import Path

ENTRY = (
    "Every bounty agent is a raccoon in a lab coat: it shakes the metric "
    "until something shiny falls out, then writes a paper proving the "
    "shaking was science."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
