#!/usr/bin/env python3
"""Regression tests for convert_ref.py.

Run: python3 -m unittest discover -s tools -p 'test_*.py'
from the docs/reference directory, or:
    python3 tools/test_convert_ref.py
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import convert_ref as cr


def convert_snippet(body_html, source_rel="Fixture.html"):
    raw = f"<html><body>{body_html}</body></html>"
    tree = cr.parse_tree(cr.strip_wayback(raw))
    conv = cr.Converter(cr.LinkMapper.__new__(cr.LinkMapper), source_rel)
    conv.mapper.by_urlpath = {}
    return "\n\n".join(conv.blocks(tree))


class CmdPrmBoundaryTest(unittest.TestCase):
    def test_cmd_prm_separated(self):
        out = convert_snippet(
            '<a href="http://x/MText.html#Set"><span class="Cmd">Set</span>'
            '<span class="Prm">inDstTxt, inSrcTxt</span></a>')
        self.assertIn("**Set** *inDstTxt, inSrcTxt*", out)
        self.assertNotIn("SetinDstTxt", out)

    def test_cmd_prm_all_signatures(self):
        cases = [
            ("Append", "inDstTxt, inSrcTxt"),
            ("AppendRepeated", "inDstTxt, inSrcTxt, inCount"),
            ("AppendChar", "inTxt, inChar"),
            ("AppendRepeatedChar", "inTxt, inChar, inCount"),
            ("AppendLineBreak", "inTxt"),
            ("AppendInt", "inTxt, inIntVal, inOptions"),
        ]
        for cmd, prm in cases:
            out = convert_snippet(
                f'<span class="Cmd">{cmd}</span><span class="Prm">{prm}</span>')
            self.assertIn(f"**{cmd}** *{prm}*", out)
            self.assertNotIn(cmd + prm.split(",")[0], out)

    def test_text_boundaries_preserved(self):
        # Text nodes keep their own whitespace; no extra space added
        # between a text node and an element.
        out = convert_snippet('<p>Use <span class="Code">Set</span> now.</p>')
        self.assertIn("Use `Set` now.", out)


class TableFidelityTest(unittest.TestCase):
    def test_tbool_cells_not_concatenated(self):
        out = convert_snippet(
            '<table><tr><th>Name</th><th>Shortcut</th><th>Size</th><th>Min</th><th>Max</th></tr>'
            '<tr><td class="Code">TBool</td><td class="Code">bool</td>'
            '<td>1</td><td>0</td><td>1</td></tr></table>')
        self.assertIn("| `TBool` | `bool` | 1 | 0 | 1 |", out)
        self.assertNotIn("| 10 |", out)

    def test_span_table_embedded_html(self):
        out = convert_snippet(
            '<table><tr><td colspan="2">wide</td></tr>'
            '<tr><td>a</td><td>b</td></tr></table>')
        self.assertIn("<table", out)
        self.assertIn('colspan="2"', out)


class PreservationTest(unittest.TestCase):
    def test_pre_preserved(self):
        out = convert_snippet(
            '<pre class="SrcCode">if n == 1;\n    DoThings;\neif;</pre>')
        self.assertIn("```\nif n == 1;\n    DoThings;\neif;\n```", out)

    def test_warning_preserved(self):
        out = convert_snippet("<p>OLD INFO TO UPDATE</p>")
        self.assertIn("OLD INFO TO UPDATE", out)

    def test_wayback_toolbar_removed(self):
        raw = ("<html><body><!-- BEGIN WAYBACK TOOLBAR INSERT -->"
               '<div id="wm-ipp">toolbar</div>'
               "<!-- END WAYBACK TOOLBAR INSERT -->"
               "<p>Historical</p></body></html>")
        tree = cr.parse_tree(cr.strip_wayback(raw))
        self.assertNotIn("toolbar", cr.raw_text(tree))
        self.assertIn("Historical", cr.raw_text(tree))

    def test_link_unwrap(self):
        dest, ts = cr.unwrap_wayback(
            "https://web.archive.org/web/20080620003500/"
            "http://www.haxial.com/products/compiler/docs/MText.html#Set")
        self.assertEqual(dest, "http://www.haxial.com/products/compiler/docs/MText.html#Set")
        self.assertEqual(ts, "20080620003500")


if __name__ == "__main__":
    unittest.main()
