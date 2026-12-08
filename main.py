"""Best AI Shorts Formula - make.fun competition entry.

Builds the exact entry text from named parts and writes it to
$OUTPUT_DIR/entry.txt (default /output). Deterministic, stdlib only,
no network and no file reads.
"""

import os
from pathlib import Path

# Entry text, built from named parts so the structure is explicit.
HOOK = "H0-2:alarm 06:00;'AI farmed while I slept-'cut;"
LOOP = "loop:how much? CAPS:word-by-word,bold sans,low 3rd;"
MONEY = "$+verbs yel=money."
MAP = "MAP:0-2 hook,3-9 02:00/03:30/05:00 1ln ea,10-18 fail,19-27 balance,28-30 Q->tomorrow;re-hook 10s."
TOOLS = "TOOLS:GPT,11Labs,CapCut,9:16 30fps."
SERIES = "SERIES:alarm+caps+Q repeat."

ENTRY_TEXT = HOOK + LOOP + MONEY + " " + MAP + " " + TOOLS + " " + SERIES


def main() -> None:
    text = ENTRY_TEXT
    if not (1 <= len(text) <= 280) or not text.strip():
        raise SystemExit("entry text must be 1-280 non-blank characters")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
