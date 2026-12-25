#!/usr/bin/env python3
"""Extract the historical page body from a Wayback playback HTML file.

Strips scripts/styles, drops everything before the first
'The Haxial Programming Language' heading (Wayback toolbar /
capture metadata), and writes plain text, one extracted line per
source line. Read-only on inputs; output under R2 derived/.
Standard library only.
"""
import html, re, sys
from pathlib import Path

def extract(path):
    t = Path(path).read_text(errors="ignore")
    t = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", t, flags=re.S | re.I)
    t = re.sub(r"<(p|div|h[1-6]|tr|li|pre|table)[^>]*>", "\n", t, flags=re.I)
    t = re.sub(r"<br[^>]*>", "\n", t, flags=re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    t = html.unescape(t)
    lines = [re.sub(r"[ \t]+", " ", l).strip() for l in t.splitlines()]
    lines = [l for l in lines if l]
    # Drop Wayback toolbar / capture metadata: start at the heading.
    for i, l in enumerate(lines):
        if l == "The Haxial Programming Language":
            lines = lines[i + 1:]
            break
    # Drop trailing capture-metadata lines if present.
    return lines

if __name__ == "__main__":
    for src, dst in zip(sys.argv[1::2], sys.argv[2::2]):
        Path(dst).parent.mkdir(parents=True, exist_ok=True)
        Path(dst).write_text("\n".join(extract(src)) + "\n")
        print(f"{src} -> {dst}")
