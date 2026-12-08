"""Best AI Shorts Formula entry writer.

Writes one compact, repeatable formula for AI Shorts (hook lock, caption
system, retention beat map, tool chain, applied beat-by-beat to the example
Short "I Let My AI Farm a Testnet While I Slept", ending with how the three
locks carry across a series) to /output/entry.txt.
Deterministic: fixed string constant, stdlib only, no network, no file reads.
"""

import os
from pathlib import Path

ENTRY = (
    "H0-2:alarm 06:00;'AI farmed while I slept-'cut;loop:how much? "
    "CAPS:word-by-word,bold sans,low 3rd;$+verbs yel=money. "
    "MAP:0-2 hook,3-9 02:00/03:30/05:00 1ln ea,10-18 fail,19-27 balance,"
    "28-30 Q->tomorrow;re-hook 10s. "
    "TOOLS:GPT,11Labs,CapCut,9:16 30fps. "
    "SERIES:alarm+caps+Q repeat."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
