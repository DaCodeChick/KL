#!/usr/bin/env python3
"""R2B correction for derived Markdown provenance metadata (R2A finding F013).

Front-matter only. For every derived Markdown mirror of an R2 raw HTML file,
the ``note:`` line incorrectly stated that the authoritative source is the
KL-old corpus (``KL-old/ref/``); the authoritative source is the R2 raw
artifact under ``docs/recovery/R2/raw/html/``. For R2-S025 (a live
third-party retrospective) the converter fallback had also written the
wrong ``original_url`` / Wayback capture fields.

This tool replaces only the front-matter block of the affected files and
asserts that the body after the closing ``---`` is byte-identical before
and after. It then updates the three integrity records that hash derived
files: ``derived/markdown/MANIFEST.json``, ``derived/markdown/MARKDOWN-SHA256.txt``
and ``manifests/DERIVED-SHA256.txt``. Raw artifacts are never touched.

Usage:
    python3 docs/recovery/R2/tools/r2b_fix_derived_metadata.py [--dry-run] [--root DIR]

Idempotent: files already corrected are verified and left unchanged.
"""
import argparse
import hashlib
import json
import pathlib
import sys

OLD_NOTE = "note: Mechanically converted mirror. Authoritative source is the original HTML in KL-old/ref/."
NEW_NOTE = "note: Mechanically converted mirror. Authoritative source is the original HTML in docs/recovery/R2/raw/html/ (R2 candidate; not the KL-old corpus)."

# R2-S025: converter fallback provenance (wrong) -> live retrospective (correct).
S025_FILE = "R2-secondary-technowiki-history.md"
S025_OLD = {
    "original_url": "http://www.haxial.com/products/kre/",
    "wayback_capture_url": "https://web.archive.org/web/20071216052145/http://www.haxial.com/products/kre/",
    "wayback_capture_timestamp": "20071216052145",
}
S025_NEW = {
    "original_url": "https://kdx.technowiki.info/history.php",
    "wayback_capture_url": "",
    "wayback_capture_timestamp": "",
}
S025_EXTRA_LINES = [
    "retrieval_source: live third-party retrospective (fetched 2026-12-25; not a Wayback capture)",
    "provenance_correction: R2B corrected converter fallback provenance (F013)",
]


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def split_frontmatter(text: str):
    """Return (frontmatter_lines, body) or raise if no front-matter block."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        raise ValueError("missing opening front-matter delimiter")
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return lines[: i + 1], "\n".join(lines[i + 1:])
    raise ValueError("missing closing front-matter delimiter")


def correct_file(path: pathlib.Path, dry_run: bool) -> str:
    """Correct one derived Markdown file. Returns 'corrected'|'already-correct'."""
    original = path.read_text(encoding="utf-8")
    fm_lines, body = split_frontmatter(original)
    changed = False
    out = []
    for line in fm_lines:
        if line == OLD_NOTE:
            out.append(NEW_NOTE)
            changed = True
        elif line == NEW_NOTE:
            pass
        elif line.startswith("original_url:") and path.name == S025_FILE:
            if line != f"original_url: {S025_NEW['original_url']}":
                out.append(f"original_url: {S025_NEW['original_url']}")
                changed = True
            else:
                out.append(line)
        elif line.startswith("wayback_capture_url:") and path.name == S025_FILE:
            if line != "wayback_capture_url:":
                out.append("wayback_capture_url:")
                changed = True
            else:
                out.append(line)
        elif line.startswith("wayback_capture_timestamp:") and path.name == S025_FILE:
            if line != "wayback_capture_timestamp:":
                out.append("wayback_capture_timestamp:")
                changed = True
            else:
                out.append(line)
        else:
            out.append(line)
    if path.name == S025_FILE and not any(
        l.startswith("retrieval_source:") for l in out
    ):
        # Insert the extra provenance lines before the closing delimiter.
        out = out[:-1] + S025_EXTRA_LINES + [out[-1]]
        changed = True
    if not changed:
        return "already-correct"
    corrected = "\n".join(out) + "\n" + body
    # Body-identity invariant: everything after the closing delimiter must
    # be byte-identical to the original.
    _, corrected_body = split_frontmatter(corrected)
    if corrected_body != body:
        raise AssertionError(f"body changed for {path}; refusing to write")
    if not dry_run:
        path.write_text(corrected, encoding="utf-8")
    return "corrected"


def update_integrity_records(root: pathlib.Path, dry_run: bool) -> None:
    """Re-hash every derived Markdown file into the three integrity records."""
    md_dir = root / "derived" / "markdown"
    raw_stems = {p.stem for p in (root / "raw" / "html").glob("*.html")}
    md_files = sorted(
        p for p in md_dir.glob("*.md") if p.is_file() and p.stem in raw_stems
    )
    hashes = {p.name: sha256_bytes(p.read_bytes()) for p in md_files}

    manifest_path = md_dir / "MANIFEST.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for entry in manifest.get("files", []):
        gf = entry.get("generated_file", "")
        if gf in hashes:
            entry["generated_sha256"] = hashes[gf]
        if gf == S025_FILE:
            entry["original_url"] = S025_NEW["original_url"]
            entry["wayback_capture_url"] = None
            entry["wayback_capture_timestamp"] = None
            entry["provenance_note"] = (
                "Live third-party retrospective; converter fallback provenance "
                "(www.haxial.com/products/kre/, 20071216052145) was incorrect "
                "and removed by R2B correction (F013)."
            )
    if not dry_run:
        manifest_path.write_text(
            json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )

    md_sha_path = md_dir / "MARKDOWN-SHA256.txt"
    if not dry_run:
        md_sha_path.write_text(
            "".join(f"{hashes[p.name]}  {p.name}\n" for p in md_files),
            encoding="utf-8",
        )

    derived_sha_path = root / "manifests" / "DERIVED-SHA256.txt"
    if derived_sha_path.exists():
        # MANIFEST.json and MARKDOWN-SHA256.txt were written above, so
        # re-hash every file in the markdown directory now (after all
        # writes) and refresh every entry for it.
        post_hashes = {
            p.name: sha256_bytes(p.read_bytes())
            for p in md_dir.iterdir() if p.is_file()
        }
        new_lines = []
        for line in derived_sha_path.read_text(encoding="utf-8").splitlines():
            parts = line.split("  ", 1)
            if len(parts) == 2 and parts[1].startswith("derived/markdown/"):
                name = pathlib.Path(parts[1]).name
                if name in post_hashes:
                    new_lines.append(f"{post_hashes[name]}  {parts[1]}")
                    continue
            new_lines.append(line)
        if not dry_run:
            derived_sha_path.write_text("\n".join(new_lines) + "\n", encoding="utf-8")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--root", default="docs/recovery/R2",
                        help="R2 tree root (default: docs/recovery/R2)")
    args = parser.parse_args(argv)
    root = pathlib.Path(args.root)
    md_dir = root / "derived" / "markdown"
    if not md_dir.is_dir():
        print(f"error: {md_dir} not found", file=sys.stderr)
        return 2
    # Only derived mirrors of raw HTML files have converter front-matter;
    # INDEX/README/CONVERSION-REPORT are hand-written mirror documents.
    raw_stems = {p.stem for p in (root / "raw" / "html").glob("*.html")}
    results = {}
    for p in sorted(md_dir.glob("*.md")):
        if p.stem in raw_stems:
            results[p.name] = correct_file(p, args.dry_run)
    update_integrity_records(root, args.dry_run)
    for name in sorted(results):
        print(f"{results[name]}: {name}")
    corrected = sum(1 for v in results.values() if v == "corrected")
    print(f"{corrected} corrected, {len(results) - corrected} already-correct")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
