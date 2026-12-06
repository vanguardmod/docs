#!/usr/bin/env python3
"""Unit tests for the reference-anchor check of tools/check_editions.py.

Why these tests exist: the books set :xrefstyle: short, so a bare
<<cvar.NAME>> rendered as "Section 6.3.117" / "Abschnitt 6.3.117" in every
cvar table until each [[cvar.*]], [[cmd.*]] and [[etl-cvar.*]] anchor got
its name as reftext ([[cvar.NAME,`NAME`]]). check_ref_anchors keeps it
that way; these tests make sure it still flags an anchor without (or with
a wrong) reftext and still accepts the correct form, also in an Appendix C
table row, and that it ignores the anchor shape quoted in comments.

Run: python3 -m unittest discover -s tools -p 'test_*.py'
(`make check` and the CI "Check editions" job run them.)
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_editions as c  # noqa: E402


def run(files: dict[str, str]) -> list[str]:
    """Write files into a temporary docs tree, return the error messages."""
    with tempfile.TemporaryDirectory() as tmp:
        docs = Path(tmp)
        for rel, text in files.items():
            (docs / rel).parent.mkdir(parents=True, exist_ok=True)
            (docs / rel).write_text(text, encoding="utf-8")
        errors: list[str] = []
        c.check_ref_anchors(docs, lambda f, msg: errors.append(msg))
        return errors


class RefAnchorTest(unittest.TestCase):
    def test_correct_reftext_passes(self):
        self.assertEqual(run({
            "cvar/vg_fun.adoc": "[[cvar.vg_fun,`vg_fun`]]\n=== vg_fun\n",
            "cmd-de/vg_drop.adoc": "[[cmd.vg_drop,`vg_drop`]]\n=== vg_drop\n",
            "book/appendix-c.adoc": "| [[etl-cvar.g_gravity,`g_gravity`]]`g_gravity` | `+800+` | x\n",
        }), [])

    def test_bare_anchor_fails(self):
        errs = run({"cvar-de/vg_fun.adoc": "[[cvar.vg_fun]]\n=== vg_fun\n"})
        self.assertEqual(len(errs), 1)
        self.assertIn("[[cvar.vg_fun,`vg_fun`]]", errs[0])

    def test_wrong_or_plain_reftext_fails(self):
        errs = run({
            "cmd/vg_drop.adoc": "[[cmd.vg_drop,vg_drop]]\n=== vg_drop\n",
            "book/appendix-c.adoc": "| [[etl-cvar.g_gravity,`g_speed`]]`g_gravity` | `+800+` | x\n",
        })
        self.assertEqual(len(errs), 2)

    def test_comments_and_other_anchors_ignored(self):
        self.assertEqual(run({
            "book/x.adoc": "// | [[etl-cvar.NAME]]`NAME` | DEFAULT\n"
                           "////\n[[cvar.inside_comment_block]]\n////\n"
                           "[[fun-mode]]\n== Fun mode\n",
        }), [])


if __name__ == "__main__":
    unittest.main()
