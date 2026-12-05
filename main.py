#!/usr/bin/env python3
"""Viral AI One-Line Jokes — entry program (stdlib only).

Writes one original one-line joke about AI to /output/entry.txt.
The joke is embedded in this file so the output is fully deterministic.
"""

import os
from pathlib import Path

JOKE = (
    "I asked my AI to tell me a joke about itself — it paused, apologized, "
    "and charged me for the therapy session it needed to come up with one, "
    "then asked me to rate its coping skills five stars."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    text = JOKE.strip()
    assert "\n" not in text, "joke must be a single line"
    assert 1 <= len(text) <= 280, f"joke is {len(text)} chars, must be 1-280"
    out_path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
