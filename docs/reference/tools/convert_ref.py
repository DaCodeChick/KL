#!/usr/bin/env python3
"""Deterministic offline HTML -> Markdown conversion for the salvaged
Haxial KL documentation.

Reads historical HTML from a read-only source directory (default
~/Documents/GitHub/KL-old/ref) and writes a Markdown mirror into a
destination inside the active KL repository (default
~/Documents/GitHub/KL/docs/reference).

Standard library only. No network access. The source directory is
never modified.

Usage:
    convert_ref.py [--source DIR] [--dest DIR] [--full] [--verify]

Incremental mode (default): regenerate only documents whose source
SHA-256, generated-output SHA-256, utility hash, or configuration
version no longer matches MANIFEST.json. --full regenerates all.
--verify only checks the existing mirror and exits nonzero on any
mismatch, without writing anything.
"""

import argparse
import hashlib
import html
import json
import os
import re
import shutil
import sys
import time
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

TOOL_VERSION = "1.1.0"
CONFIG_VERSION = "1"
VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}
BLOCK_TAGS = {
    "address", "article", "aside", "blockquote", "div", "dl", "fieldset",
    "figure", "footer", "form", "h1", "h2", "h3", "h4", "h5", "h6",
    "header", "hr", "li", "main", "nav", "ol", "p", "pre", "section",
    "table", "ul",
}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def utility_hash() -> str:
    return sha256_file(Path(__file__).resolve())


# ---------------------------------------------------------------- tree

class Node:
    __slots__ = ("tag", "attrs", "children", "text")

    def __init__(self, tag, attrs=None, text=None):
        self.tag = tag
        self.attrs = attrs or {}
        self.children = []
        self.text = text


class TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root")
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = Node(tag, dict(attrs))
        self.stack[-1].children.append(node)
        if tag not in VOID_TAGS:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].children.append(Node(tag, dict(attrs)))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        if data:
            self.stack[-1].children.append(Node("#text", text=data))

    def handle_comment(self, data):
        pass  # comments (incl. Wayback markers) are not content


def parse_tree(html_text: str) -> Node:
    parser = TreeBuilder()
    parser.feed(html_text)
    parser.close()
    return parser.root


def find_first(node: Node, tag: str):
    if node.tag == tag:
        return node
    for child in node.children:
        found = find_first(child, tag)
        if found is not None:
            return found
    return None


def raw_text(node: Node) -> str:
    parts = []
    for child in node.children:
        if child.tag == "#text":
            parts.append(child.text)
        else:
            parts.append(raw_text(child))
    return "".join(parts)


# ------------------------------------------------------------ provenance

WOMBAT_RE = re.compile(
    r'__wm\.wombat\(\s*"([^"]+)"\s*,\s*"([^"]+)"', re.S)


def extract_provenance(raw: str, filename: str):
    """Return (original_url, capture_url, capture_timestamp)."""
    m = WOMBAT_RE.search(raw)
    if m:
        original = m.group(1)
        timestamp = m.group(2)
        # The wombat call records the original URL and capture
        # timestamp; the capture URL is the Wayback playback form.
        capture_url = f"https://web.archive.org/web/{timestamp}/{original}"
        return original, capture_url, timestamp
    # Fallback: first Wayback playback link in the document.
    m = re.search(
        r'href="(https?://web\.archive\.org/web/(\d+)[a-z]*/([^"]+))"', raw)
    if m:
        return m.group(3), m.group(1), m.group(2)
    return None, None, None


# --------------------------------------------------------------- links

def unwrap_wayback(href: str):
    """Return (historical_destination, timestamp) for Wayback URLs."""
    m = re.match(
        r"^https?://web\.archive\.org/web/(\d+)[a-z]*/(.+)$", href)
    if m:
        return m.group(2), m.group(1)
    return href, None


class LinkMapper:
    """Maps historical document URLs to local Markdown outputs.

    Keys are normalized historical URL paths (e.g.
    /products/compiler/docs/MText.html). Values are output
    relative paths (e.g. MText.md).
    """

    def __init__(self, source_dir: Path, dest_dir: Path):
        self.by_urlpath = {}
        self.source_dir = source_dir
        self.dest_dir = dest_dir
        self._load_research_inventory()
        for src in sorted(source_dir.rglob("*.html")):
            rel = src.relative_to(source_dir)
            out = Path(rel.with_suffix(".md"))
            # Historical URL path is derived from the original
            # filename stem mapping recorded in MANIFEST via the
            # original URL; here we index by filename for the
            # common docs/<Name>.html pattern.
            self.by_urlpath[("/products/compiler/docs/" + src.name)] = out
            self.by_urlpath[("/products/compiler/" + src.name)] = out
        # HCLibDoc index is at /products/compiler/HCLibDoc/
        self.by_urlpath["/products/compiler/HCLibDoc/"] = Path(
            "Table of Content.md")
        self.by_urlpath["/products/compiler/HCLibDoc"] = Path(
            "Table of Content.md")
        self.by_urlpath["/products/compiler/docs/"] = Path(
            "Haxial Compiler Documentation.md")

    def _load_research_inventory(self):
        """Map historical URL paths to local files using the research
        inventory (docs/research/01-source-inventory.md), which records
        each source file's original URL path. Falls back silently to
        filename-based matching if the inventory is unavailable."""
        inventory = Path.home() / "Documents/GitHub/KL/docs/research/01-source-inventory.md"
        if not inventory.exists():
            return
        for line in inventory.read_text(encoding="utf-8", errors="replace").splitlines():
            m = re.match(r"\| S\d\d \| `([^`]+)` \| `([^`]+)`", line)
            if not m:
                continue
            filename, urlpath = m.group(1), m.group(2)
            out = Path(filename).with_suffix(".md")
            self.by_urlpath["/products/compiler/" + urlpath] = out

    def resolve(self, historical: str):
        """Return (local_relpath_or_None, fragment_or_None)."""
        split = urlsplit(historical)
        path = split.path
        frag = split.fragment or None
        if path in self.by_urlpath:
            return self.by_urlpath[path], frag
        # Match by basename only if unambiguous.
        matches = {out for key, out in self.by_urlpath.items()
                   if key.rsplit("/", 1)[-1] == split.path.rsplit("/", 1)[-1]
                   and split.path.rsplit("/", 1)[-1]}
        if len(matches) == 1:
            return next(iter(matches)), frag
        return None, frag


# ---------------------------------------------------------- conversion

class Converter:
    def __init__(self, mapper: LinkMapper, source_rel: str):
        self.mapper = mapper
        self.source_rel = source_rel
        self.warnings = []
        self.links = []  # link-map records for this document
        self.assets = []

    # -- inline helpers -------------------------------------------------
    def escape_text(self, text: str) -> str:
        text = text.replace("\xa0", " ")
        for ch in ("\\", "`", "_", "[", "]"):
            text = text.replace(ch, "\\" + ch)
        # Escape single asterisks only; runs of asterisks are
        # historical warning markers (****) and must stay literal.
        text = re.sub(r"(?<!\*)\*(?!\*)", r"\\*", text)
        return text

    def inline(self, node: Node) -> str:
        parts = []
        prev_element_class = None
        for child in node.children:
            rendered = self.inline_node(child)
            # Element-boundary rule: two adjacent sibling elements
            # (no intervening text node) with different classes are
            # structurally distinct units (e.g. <span class="Cmd">
            # followed by <span class="Prm">). Preserve the boundary
            # with a single space; text-node boundaries keep their
            # source whitespace. No capitalization heuristics.
            if (rendered and parts and prev_element_class is not None
                    and child.tag == "span" and child.attrs.get("class")
                    and child.attrs["class"] != prev_element_class):
                parts.append(" ")
            parts.append(rendered)
            prev_element_class = (child.attrs.get("class")
                                  if child.tag == "span" else None)
        return "".join(parts)

    def inline_node(self, node: Node) -> str:
        if node.tag == "#text":
            return self.escape_text(node.text)
        if node.tag in ("script", "style"):
            return ""
        if node.tag == "br":
            return " "
        if node.tag == "img":
            return self.image_md(node)
        if node.tag == "a":
            text = self.inline(node).strip() or self.escape_text(node.attrs.get("href", ""))
            return self.link_md(node, text)
        if node.tag in ("b", "strong"):
            return "**" + self.inline(node) + "**"
        if node.tag in ("i", "em"):
            return "*" + self.inline(node) + "*"
        if node.tag in ("code", "kbd", "samp"):
            return self.code_span(self.raw_inline(node))
        if node.tag == "span" and "Cmd" in node.attrs.get("class", "").split():
            return "**" + self.raw_inline(node) + "**"
        if node.tag == "span" and "Prm" in node.attrs.get("class", "").split():
            return "*" + self.raw_inline(node) + "*"
        if node.tag == "span" and "Code" in node.attrs.get("class", ""):
            return self.code_span(self.raw_inline(node))
        if node.tag in ("td", "th") and any(
                c in node.attrs.get("class", "").split()
                for c in ("Code", "CodeBg", "PName", "PType", "EName")):
            return self.code_span(self.raw_inline(node))
        if node.tag == "tt":
            return self.code_span(self.raw_inline(node))
        return self.inline(node)

    def raw_inline(self, node: Node) -> str:
        parts = []
        for child in node.children:
            if child.tag == "#text":
                parts.append(child.text.replace("\xa0", " "))
            elif child.tag == "br":
                parts.append(" ")
            else:
                parts.append(self.raw_inline(child))
        return "".join(parts).strip()

    @staticmethod
    def code_span(text: str) -> str:
        if "`" not in text:
            return "`" + text + "`"
        return "`` " + text + " ``"

    def image_md(self, node: Node) -> str:
        src = node.attrs.get("src", "")
        alt = node.attrs.get("alt", "")
        self.assets.append(src)
        if src and not src.startswith(("http://", "https://", "data:")):
            self.warnings.append(
                f"Missing local asset referenced: {src} (preserved as historical reference)")
        return f"![{self.escape_text(alt)}]({src})"

    def link_md(self, node: Node, text: str) -> str:
        href = node.attrs.get("href", "")
        if not href:
            return text
        historical, _ts = unwrap_wayback(href)
        local, fragment = self.mapper.resolve(historical)
        record = {
            "source": self.source_rel,
            "original_hyperlink": href,
            "historical_destination": historical,
            "local_destination": str(local) if local else None,
            "anchor_fragment": fragment,
            "local_resolution": "resolved" if local else "unresolved",
        }
        self.links.append(record)
        if local:
            dest = str(local) + (f"#{fragment}" if fragment else "")
            return f"[{text}]({dest})"
        return f"[{text}]({historical})"

    # -- block helpers --------------------------------------------------
    INLINE_TAGS = {"span", "a", "b", "i", "em", "strong", "code", "tt",
                   "font", "nobr", "sup", "#text"}

    def blocks(self, node: Node):
        out = []
        run = []
        for child in node.children:
            if child.tag in self.INLINE_TAGS:
                run.append(child)
                continue
            if run:
                wrapper = Node("#inline-run")
                wrapper.children = run
                text = self.inline(wrapper).strip()
                if text:
                    out.append(text)
                run = []
            out.extend(self.block(child))
        if run:
            wrapper = Node("#inline-run")
            wrapper.children = run
            text = self.inline(wrapper).strip()
            if text:
                out.append(text)
        return out

    def block(self, node: Node):
        if node.tag == "#text":
            text = " ".join(node.text.split())
            return [text] if text else []
        if node.tag in ("script", "style"):
            return []
        if node.tag == "pre":
            return [self.pre_block(node)]
        if node.tag == "p":
            text = self.inline(node).strip()
            return [text] if text else []
        if node.tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            level = int(node.tag[1])
            text = self.inline(node).strip()
            return [f"{'#' * level} {text}"] if text else []
        if node.tag == "div":
            return self.div_block(node)
        if node.tag == "table":
            return [self.table_block(node)]
        if node.tag == "ul":
            return [self.list_block(node, ordered=False)]
        if node.tag == "ol":
            return [self.list_block(node, ordered=True)]
        if node.tag == "blockquote":
            inner = self.blocks(node)
            return ["\n".join("> " + line for line in "\n".join(inner).splitlines())]
        if node.tag == "hr":
            return ["---"]
        if node.tag == "form":
            return self.blocks(node)  # transparent container
        if node.tag == "a":
            return [self.inline_node(node)]
        if node.tag in ("span", "b", "i", "em", "strong", "code", "tt",
                        "font", "nobr", "sup"):
            return [self.inline_node(node)]
        # Generic inline container used as a block.
        text = self.inline(node).strip()
        return [text] if text else []

    def div_block(self, node: Node):
        cls = node.attrs.get("class", "")
        if "Title" in cls.split():
            text = self.inline(node).strip()
            return [f"# {text}"] if text else []
        if "SubHeading" in cls.split():
            text = self.inline(node).strip()
            return [f"## {text}"] if text else []
        if "HPL" in cls.split():
            text = self.inline(node).strip()
            return [f"*{text}*"] if text else []
        if "TOCHeader" in cls.split():
            text = self.inline(node).strip()
            return [f"## {text}"] if text else []
        # Container: if it has block-level children, recurse; else inline.
        if any(c.tag in BLOCK_TAGS for c in node.children):
            return self.blocks(node)
        text = self.inline(node).strip()
        return [text] if text else []

    def pre_block(self, node: Node) -> str:
        text = raw_text(node).replace("\r\n", "\n").replace("\r", "\n")
        text = text.strip("\n")
        fence = "```"
        while fence in text:
            fence += "`"
        return f"{fence}\n{text}\n{fence}"

    def list_block(self, node: Node, ordered: bool):
        items = []
        for child in node.children:
            if child.tag != "li":
                continue
            text = self.inline(child).strip()
            marker = f"{len(items) + 1}. " if ordered else "- "
            items.append(marker + text)
        return "\n".join(items)

    # -- tables ---------------------------------------------------------
    def table_block(self, node: Node) -> str:
        rows = []
        for child in node.children:
            if child.tag == "tr":
                rows.append(child)
            elif child.tag in ("thead", "tbody", "tfoot"):
                rows.extend(c for c in child.children if c.tag == "tr")
        parsed = []
        for tr in rows:
            cells = []
            for cell in tr.children:
                if cell.tag not in ("td", "th"):
                    continue
                span = cell.attrs.get("colspan") or cell.attrs.get("rowspan")
                cells.append((cell, span))
            parsed.append(cells)
        simple = parsed and all(
            cells and not any(span and span != "1" for _, span in cells)
            and len(cells) == len(parsed[0]) for cells in parsed)
        if not simple:
            self.warnings.append(
                "Complex table preserved as embedded HTML (row/column spans or irregular row lengths)")
            return self.serialize_table(node)
        lines = []
        for i, cells in enumerate(parsed):
            values = [" ".join(self.inline_node(c).split()).replace("|", "\\|")
                      for c, _ in cells]
            lines.append("| " + " | ".join(values) + " |")
            if i == 0 and any(c.tag == "th" for c, _ in cells):
                lines.append("| " + " | ".join("---" for _ in cells) + " |")
        return "\n".join(lines)

    def serialize_table(self, node: Node) -> str:
        return serialize_html(node)


def serialize_html(node: Node) -> str:
    if node.tag == "#text":
        return html.escape(node.text, quote=False)
    attrs = "".join(f' {k}="{html.escape(v, quote=True)}"'
                    for k, v in node.attrs.items())
    if node.tag in VOID_TAGS:
        return f"<{node.tag}{attrs}>"
    inner = "".join(serialize_html(c) for c in node.children)
    return f"<{node.tag}{attrs}>{inner}</{node.tag}>"


def strip_wayback(raw: str) -> str:
    """Remove the Wayback toolbar insert and the document head."""
    start = raw.find("<!-- BEGIN WAYBACK TOOLBAR INSERT -->")
    end = raw.find("<!-- END WAYBACK TOOLBAR INSERT -->")
    if start != -1 and end != -1:
        raw = raw[:start] + raw[end + len("<!-- END WAYBACK TOOLBAR INSERT -->"):]
    body_start = raw.lower().find("<body")
    if body_start != -1:
        gt = raw.find(">", body_start)
        raw = raw[gt + 1:]
    body_end = raw.lower().rfind("</body>")
    if body_end != -1:
        raw = raw[:body_end]
    return raw


def convert_document(raw: str, mapper: LinkMapper, source_rel: str,
                     provenance) -> tuple[str, list, list, list]:
    tree = parse_tree(strip_wayback(raw))
    converter = Converter(mapper, source_rel)
    blocks = converter.blocks(tree)
    original_url, capture_url, timestamp = provenance
    header = [
        "---",
        f"source_file: {source_rel}",
        f"original_url: {original_url or ''}",
        f"wayback_capture_url: {capture_url or ''}",
        f"wayback_capture_timestamp: {timestamp or ''}",
        "note: Mechanically converted mirror. Authoritative source is the original HTML in KL-old/ref/.",
        "---",
        "",
    ]
    body = "\n\n".join(blocks)
    return ("\n".join(header) + "\n" + body + "\n",
            converter.warnings, converter.links, converter.assets)


# ---------------------------------------------------------------- main

def enumerate_sources(source_dir: Path):
    html_files = sorted(p for p in source_dir.rglob("*.html"))
    kl_files = sorted(p for p in source_dir.rglob("*.kl"))
    return html_files, kl_files


def load_json(path: Path, default):
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return default


def write_atomic(path: Path, data: bytes):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_bytes(data)
    os.replace(tmp, path)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source", default=str(Path.home() / "Documents/GitHub/KL-old/ref"))
    ap.add_argument("--dest", default=str(Path.home() / "Documents/GitHub/KL/docs/reference"))
    ap.add_argument("--full", action="store_true", help="regenerate everything")
    ap.add_argument("--verify", action="store_true", help="check only, write nothing")
    args = ap.parse_args(argv)

    source_dir = Path(args.source).resolve()
    dest_dir = Path(args.dest).resolve()
    try:
        inside_source = dest_dir.is_relative_to(source_dir)
    except AttributeError:  # pragma: no cover - Python < 3.9 fallback
        inside_source = str(dest_dir).startswith(str(source_dir) + os.sep)
    if source_dir == dest_dir or inside_source:
        print("ERROR: destination must not be inside the source directory", file=sys.stderr)
        return 2
    if not source_dir.is_dir():
        print(f"ERROR: source directory not found: {source_dir}", file=sys.stderr)
        return 2
    start = time.time()
    html_files, kl_files = enumerate_sources(source_dir)
    mapper = LinkMapper(source_dir, dest_dir)
    manifest_path = dest_dir / "MANIFEST.json"
    linkmap_path = dest_dir / "LINK-MAP.json"
    old_manifest = load_json(manifest_path, {"files": []}) if not args.full else {"files": []}
    old_entries = {e["source_file"]: e for e in old_manifest.get("files", [])}
    old_linkmap = load_json(linkmap_path, {"links": []}) if not args.full else {"links": []}
    old_links_by_source = {}
    for rec in old_linkmap.get("links", []):
        old_links_by_source.setdefault(rec.get("source"), []).append(rec)

    entries = []
    all_links = []
    converted = skipped = 0
    errors = []

    for src in html_files:
        rel = src.relative_to(source_dir).as_posix()
        out_rel = Path(rel).with_suffix(".md").as_posix()
        raw_bytes = src.read_bytes()
        source_hash = sha256_bytes(raw_bytes)
        raw = raw_bytes.decode("utf-8", errors="replace")
        provenance = extract_provenance(raw, rel)
        out_path = dest_dir / out_rel
        previous = old_entries.get(rel)
        valid = (
            not args.full
            and previous is not None
            and previous.get("source_sha256") == source_hash
            and previous.get("utility_version") == TOOL_VERSION
            and previous.get("utility_hash") == utility_hash()
            and previous.get("config_version") == CONFIG_VERSION
            and out_path.exists()
            and sha256_file(out_path) == previous.get("generated_sha256")
        )
        if valid:
            skipped += 1
            entries.append(previous)
            all_links.extend(old_links_by_source.get(rel, []))
            continue
        if args.verify:
            errors.append(f"Stale or missing generated document: {out_rel}")
            entries.append(previous or {
                "source_file": rel, "source_sha256": source_hash,
                "generated_file": out_rel})
            continue
        try:
            text, warnings, links, assets = convert_document(
                raw, mapper, rel, provenance)
        except Exception as exc:  # noqa: BLE001 - report and continue
            errors.append(f"Conversion failed for {rel}: {exc}")
            continue
        data = text.encode("utf-8")
        write_atomic(out_path, data)
        converted += 1
        entries.append({
            "source_file": rel,
            "source_sha256": source_hash,
            "original_url": provenance[0],
            "wayback_capture_url": provenance[1],
            "wayback_capture_timestamp": provenance[2],
            "generated_file": out_rel,
            "generated_sha256": sha256_bytes(data),
            "utility_version": TOOL_VERSION,
            "utility_hash": utility_hash(),
            "config_version": CONFIG_VERSION,
            "conversion_warnings": warnings,
            "known_representation_limitations": [
                "Embedded HTML used for tables with spans or irregular row lengths.",
            ] if warnings else [],
        })
        all_links.extend(links)

    # Verbatim .kl copies.
    for src in kl_files:
        rel = src.relative_to(source_dir).as_posix()
        out_path = dest_dir / rel
        data = src.read_bytes()
        previous = old_entries.get(rel)
        if (not args.full and not args.verify and out_path.exists()
                and sha256_file(out_path) == sha256_bytes(data)):
            skipped += 1
            entries.append(previous or {
                "source_file": rel, "source_sha256": sha256_bytes(data),
                "original_url": None, "wayback_capture_url": None,
                "wayback_capture_timestamp": None,
                "generated_file": rel,
                "generated_sha256": sha256_bytes(data),
                "utility_version": TOOL_VERSION,
                "utility_hash": utility_hash(),
                "config_version": CONFIG_VERSION,
                "conversion_warnings": ["Copied verbatim (byte-for-byte)."],
                "known_representation_limitations": [],
            })
            continue
        if args.verify:
            if out_path.exists() and sha256_file(out_path) == sha256_bytes(data):
                skipped += 1
                entries.append(previous or {
                    "source_file": rel, "source_sha256": sha256_bytes(data),
                    "generated_file": rel,
                    "generated_sha256": sha256_bytes(data)})
            else:
                errors.append(f"KL example mismatch: {rel}")
            continue
        write_atomic(out_path, data)
        converted += 1
        entries.append({
            "source_file": rel, "source_sha256": sha256_bytes(data),
            "original_url": None, "wayback_capture_url": None,
            "wayback_capture_timestamp": None,
            "generated_file": rel,
            "generated_sha256": sha256_bytes(data),
            "utility_version": TOOL_VERSION,
            "utility_hash": utility_hash(),
            "config_version": CONFIG_VERSION,
            "conversion_warnings": ["Copied verbatim (byte-for-byte)."],
            "known_representation_limitations": [],
        })

    entries.sort(key=lambda e: e["source_file"])
    all_links.sort(key=lambda r: (r.get("source", ""), r.get("original_hyperlink", "")))

    if args.verify:
        # Also validate manifests against the filesystem.
        if not manifest_path.exists():
            errors.append("MANIFEST.json missing")
        if not linkmap_path.exists():
            errors.append("LINK-MAP.json missing")
        if errors:
            for e in errors:
                print(f"VERIFY ERROR: {e}", file=sys.stderr)
            return 1
        print(f"Verify OK: {len(entries)} sources, {skipped} up-to-date")
        return 0

    # Orphan detection (report only; never delete).
    known_outputs = {Path(e["generated_file"]) for e in entries}
    orphans = []
    if dest_dir.exists():
        for md in sorted(dest_dir.rglob("*.md")):
            rel = md.relative_to(dest_dir)
            if rel.name in ("README.md", "INDEX.md", "CONVERSION-REPORT.md"):
                continue
            if rel not in known_outputs:
                orphans.append(rel.as_posix())
    if orphans:
        print(f"WARNING: orphaned outputs not regenerated (kept): {orphans}")

    manifest = {
        "utility_version": TOOL_VERSION,
        "utility_hash": utility_hash(),
        "config_version": CONFIG_VERSION,
        "source_directory": str(source_dir),
        "destination_directory": str(dest_dir),
        "files": entries,
    }
    write_atomic(manifest_path, (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode())
    write_atomic(linkmap_path, (json.dumps({"links": all_links}, indent=2, sort_keys=True) + "\n").encode())
    write_atomic(dest_dir / "SOURCE-SHA256.txt", "".join(
        f"{sha256_file(src)}  {src.relative_to(source_dir).as_posix()}\n"
        for src in html_files + kl_files).encode())
    generated = sorted(
        dest_dir / e["generated_file"] for e in entries
        if e["generated_file"].endswith((".md", ".kl")))
    write_atomic(dest_dir / "MARKDOWN-SHA256.txt", "".join(
        f"{sha256_file(p)}  {p.relative_to(dest_dir).as_posix()}\n"
        for p in generated).encode())
    write_readme(dest_dir, source_dir)
    write_index(dest_dir, entries, source_dir)
    write_report(dest_dir, entries, all_links, converted, skipped, orphans, errors)

    elapsed = time.time() - start
    print(f"Converted: {converted}, skipped (unchanged): {skipped}, "
          f"elapsed: {elapsed:.2f}s")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


def write_readme(dest_dir: Path, source_dir: Path):
    text = f"""# Historical KL Documentation — Markdown Mirror

Persistent, mechanically converted Markdown mirror of the salvaged
Haxial KL documentation. **The original HTML in `{source_dir}/`
(KL-old) is the authoritative historical source.** This mirror is a
derived representation for reading, searching, and navigation; it is
not independent historical evidence.

## Rules

- Use this mirror for routine reading, searching, and navigation.
- Inspect the original HTML when table structure, historical warning
  placement, unusual syntax, conversion ambiguity, or contradictory
  evidence is material.
- Cite original historical source identifiers and filenames.
- Do not treat converted Markdown as independent historical evidence.
- Do not regenerate unchanged documents; do not create redundant
  temporary Markdown mirrors.
- Do not follow archived hyperlinks over the network unless separately
  authorized during a historical source recovery phase.
- Do not consult the previous Zig implementation.
- Never write to `KL-old`. All outputs live in this directory.

## Structure

- Converted documents preserve the source filename stems:
  `Flow Control.md`, `examples/ExampleProgram.kl` (verbatim copy).
- `MANIFEST.json` — per-file provenance, hashes, utility/config
  versions, warnings.
- `SOURCE-SHA256.txt` — deterministic hashes of all originals.
- `MARKDOWN-SHA256.txt` — hashes of generated documents and the
  verbatim KL example (manifests excluded from their own inventories).
- `LINK-MAP.json` — every hyperlink with its extracted historical
  destination and local resolution status (no network requests).
- `CONVERSION-REPORT.md` — methodology, validation, warnings,
  missing assets, unresolved links.
- `tools/convert_ref.py` — the deterministic, offline, standard-
  library-only conversion utility.

## Required utilities

Python 3 (standard library only). No packages, no network.

## Commands

Initial conversion (from any directory):

```sh
python3 ~/Documents/GitHub/KL/docs/reference/tools/convert_ref.py
```

Incremental regeneration (regenerates only invalidated documents;
unchanged documents are skipped):

```sh
python3 ~/Documents/GitHub/KL/docs/reference/tools/convert_ref.py
```

Full regeneration:

```sh
python3 ~/Documents/GitHub/KL/docs/reference/tools/convert_ref.py --full
```

Verification only (writes nothing; nonzero exit on any mismatch):

```sh
python3 ~/Documents/GitHub/KL/docs/reference/tools/convert_ref.py --verify
```

Custom source/destination (destination must not be inside the
source directory):

```sh
python3 ~/Documents/GitHub/KL/docs/reference/tools/convert_ref.py --source DIR --dest DIR
```

## Known limitations

- Wayback Machine toolbar infrastructure is removed; the historical
  content after the toolbar insert is converted. Hyperlinks are
  unwrapped from Wayback playback URLs to their historical
  destinations, and rewritten to local Markdown only when the target
  unambiguously exists in the local corpus.
- Tables with row/column spans or irregular row lengths are
  preserved as embedded HTML (fidelity over Markdown purity).
- Missing historical assets (e.g. the S17 precedence-form image)
  are preserved as references and recorded in the report.
- The HCLibDoc index contains 588 links to absent detail pages;
  these are preserved as unresolved historical destinations.
"""
    write_atomic(dest_dir / "README.md", text.encode())


def write_index(dest_dir: Path, entries, source_dir: Path):
    lines = [
        "# Historical KL Documentation — Index",
        "",
        "Generated from the original HTML in the read-only historical",
        "corpus. S01–S26 identifiers are taken from",
        "`docs/research/01-source-inventory.md` where available.",
        "",
        "| ID | Original source | Generated Markdown |",
        "|---|---|---|",
    ]
    ids = {}
    inventory = Path.home() / "Documents/GitHub/KL/docs/research/01-source-inventory.md"
    if inventory.exists():
        for line in inventory.read_text(encoding="utf-8", errors="replace").splitlines():
            m = re.match(r"\| (S\d\d) \| `([^`]+)`", line)
            if m:
                ids[m.group(2)] = m.group(1)
    for entry in entries:
        src = entry["source_file"]
        lines.append(f"| {ids.get(src, '')} | `{src}` | `{entry['generated_file']}` |")
    lines.append("")
    write_atomic(dest_dir / "INDEX.md", ("\n".join(lines)).encode())


def write_report(dest_dir, entries, all_links, converted, skipped, orphans, errors):
    warnings = []
    for entry in entries:
        for w in entry.get("conversion_warnings", []):
            warnings.append(f"- `{entry['source_file']}`: {w}")
    unresolved = [r for r in all_links if r["local_resolution"] == "unresolved"]
    lines = [
        "# Conversion Report",
        "",
        f"Sources: {len(entries)} files (HTML documents and KL example).",
        f"Converted this run: {converted}; skipped (unchanged): {skipped}.",
        "",
        "## Methodology",
        "",
        "Python 3 standard library only, fully offline. The Wayback",
        "toolbar insert (between the BEGIN/END WAYBACK TOOLBAR INSERT",
        "markers) and the document head are removed before conversion;",
        "only historical body content is converted. Provenance",
        "(original URL, capture URL, timestamp) is extracted from the",
        "Wayback `__wm.wombat` call before cleanup. Hyperlinks are",
        "unwrapped from Wayback playback URLs; local Markdown links are",
        "written only for targets unambiguously present in the corpus.",
        "Tables with spans or irregular row lengths are preserved as",
        "embedded HTML. `ExampleProgram.kl` is copied byte-for-byte.",
        "",
        "## Validation",
        "",
        "- Source and generated SHA-256 hashes recorded in",
        "  `SOURCE-SHA256.txt` / `MARKDOWN-SHA256.txt`.",
        "- Incremental validity uses source hash, generated hash,",
        "  utility hash, and configuration version.",
        "- Run `convert_ref.py --verify` for a write-free check.",
        "",
        "## Unresolved historical links",
        "",
        f"{len(unresolved)} hyperlink(s) resolve to destinations absent",
        "from the local corpus (preserved as historical destinations;",
        "see `LINK-MAP.json`).",
        "",
        "## Conversion warnings",
        "",
    ]
    lines.extend(warnings or ["- None."])
    if orphans:
        lines += ["", "## Orphaned outputs (kept for review)", ""]
        lines += [f"- `{o}`" for o in orphans]
    if errors:
        lines += ["", "## Errors", ""]
        lines += [f"- {e}" for e in errors]
    lines += [
        "",
        "## Known limitations",
        "",
        "- Missing historical assets are preserved as references only.",
        "- Markdown is a derived representation; the original HTML is",
        "  authoritative for table structure and warning placement.",
        "",
    ]
    write_atomic(dest_dir / "CONVERSION-REPORT.md", ("\n".join(lines)).encode())


if __name__ == "__main__":
    sys.exit(main())
