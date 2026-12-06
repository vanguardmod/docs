#!/usr/bin/env python3
"""Check that the English and German editions of the manual are in sync.

The manual is written in English (book/, the source of truth) and
translated into German (book-de/). Both editions are published (PDF, HTML,
website bundle), and the website serves /{locale}/docs/<chapter-id>#<anchor>
for both languages from the same ids. So the editions must:

1. have the same chapter files: every book/X.adoc has a book-de/X.adoc and
   vice versa (a new English chapter without a translation, or a stray
   German file, fails);
2. define the same explicit ids per file pair ([[id]], [[id,label]],
   [#id], anchor:id[]). Ids are public URLs and xref targets; a translator
   must copy them unchanged;
3. give every section heading in book/, book-de/, cvar/, cmd/ (and
   cvar-de/, cmd-de/ once they exist) an explicit id.
   Without one, Asciidoctor derives the id from the title ("_about_this_
   manual"), and a translated title would silently produce a different
   URL in German. The English auto ids were frozen as explicit ids when
   the German edition was added, so no URL changed.

include:: lines that point into book/ from book-de/ are expanded before
comparing, with tag filtering, so shared content counts for the file that
includes it (phase 1 pulled the English Appendix C tables in this way).
The reference pages are paired the same way as the chapters: every
cvar/X.adoc needs a cvar-de/X.adoc and every cmd/X.adoc a cmd-de/X.adoc
with the same explicit ids (phase 2).

4. keep the German Appendix C tables (translated in book-de/ since
   phase 2) in sync with the English ones: every English row (cvar) must
   exist in German with the same default, and no German row without an
   English one;
5. give every reference anchor ([[cvar.NAME]], [[cmd.NAME]] on the
   reference pages, [[etl-cvar.NAME]] in the Appendix C rows) the reftext
   `NAME` (monospace name after the comma: [[cvar.NAME,`NAME`]]). The
   books set :xrefstyle: short, so a bare <<cvar.NAME>> to a numbered
   section would otherwise render as "Section 6.3.117" / "Abschnitt
   6.3.117", and to an inline table anchor as "[etl-cvar.NAME]". With the
   reftext every bare reference shows the name, in all outputs and both
   languages, and new references need no explicit link text.

Exit status 0 = in sync, 1 = differences (listed on stderr; with
--github-annotations also as ::error:: annotations). Stdlib only.

Usage: tools/check_editions.py [--docs DIR] [--github-annotations]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# (source folder, translated folder, translated folder required?)
# cvar-de/ and cmd-de/ are optional until phase 2 creates them; once a
# folder exists it must be complete, so a half-translated reference cannot
# be merged by accident.
PAIRS = [("book", "book-de", True), ("cvar", "cvar-de", False), ("cmd", "cmd-de", False)]

# [[id]] or [[id,reftext]]; [#id] / [#id.role%opt]; anchor:id[...]
RE_IDS = [
    re.compile(r"\[\[([A-Za-z_:][\w:.\-]*)(?:,[^\]]*)?\]\]"),
    re.compile(r"^\[#([A-Za-z_:][\w:\-]*(?:\.[\w\-]+)*?)(?=[\].%,])", re.M),
    re.compile(r"anchor:([A-Za-z_:][\w:.\-]*)\["),
]
RE_INCLUDE = re.compile(r"^include::([^\[]+)\[([^\]]*)\]\s*$")
RE_HEADING = re.compile(r"^(={1,6}) \S")
# Delimiters of blocks whose content is not AsciiDoc structure (code,
# literal, passthrough, comment): headings and ids inside them are text.
VERBATIM_DELIMS = re.compile(r"^(-{4,}|\.{4,}|\+{4,}|/{4,})\s*$")


def strip_verbatim(lines: list[str]) -> list[tuple[int, str]]:
    """(line number, text) of the lines outside verbatim/comment blocks,
    without single-line comments."""
    out: list[tuple[int, str]] = []
    delim = None
    for no, line in enumerate(lines, 1):
        m = VERBATIM_DELIMS.match(line)
        if delim is None and m:
            delim = m.group(1)
            continue
        if delim is not None:
            if line.rstrip() == delim:
                delim = None
            continue
        if line.startswith("//"):
            continue
        out.append((no, line))
    return out


def tagged(lines: list[str], tag: str) -> list[str]:
    """Lines between // tag::TAG[] and // end::TAG[] (Asciidoctor tag regions)."""
    keep, on = [], False
    for line in lines:
        if re.search(rf"\btag::{re.escape(tag)}\[\]", line):
            on = True
            continue
        if re.search(rf"\bend::{re.escape(tag)}\[\]", line):
            on = False
            continue
        if on:
            keep.append(line)
    return keep


def expanded(path: Path, docs: Path, seen: frozenset[Path] = frozenset()) -> list[str]:
    """File lines with cross-edition includes expanded (recursively).

    Includes of cvar/ and cmd/ pages are left alone: both editions include
    them, and they are compared as their own folder pair.
    """
    lines = path.read_text(encoding="utf-8").splitlines()
    result: list[str] = []
    for line in lines:
        m = RE_INCLUDE.match(line)
        if m and not m.group(1).startswith("{"):
            target = (path.parent / m.group(1)).resolve()
            top = target.relative_to(docs.resolve()).parts[0] if target.is_relative_to(docs.resolve()) else ""
            # Only includes that cross into the other edition's folder
            # (book-de -> book). Includes within one folder (master.adoc ->
            # chapters) are compared as their own file pair instead.
            if (top.startswith("book") and top != path.resolve().parent.name
                    and target.is_file() and target not in seen):
                inner = expanded(target, docs, seen | {path.resolve()})
                tag = re.search(r"\btags?=([\w\-]+)", m.group(2))
                result.extend(tagged(inner, tag.group(1)) if tag else inner)
                continue
        result.append(line)
    return result


def ids_of(lines: list[str]) -> set[str]:
    text = "\n".join(l for _, l in strip_verbatim(lines))
    return {m.group(1) for rx in RE_IDS for m in rx.finditer(text)}


def headings_without_id(path: Path) -> list[tuple[int, str]]:
    """Section headings that have no explicit id in the block attribute
    lines directly above them. The document title of master.adoc (the
    first level-0 heading, which never becomes a URL) is exempt."""
    raw = path.read_text(encoding="utf-8").splitlines()
    kept = strip_verbatim(raw)
    bad: list[tuple[int, str]] = []
    first = True
    for idx, (no, line) in enumerate(kept):
        if not RE_HEADING.match(line):
            continue
        if first and path.name == "master.adoc" and line.startswith("= "):
            first = False
            continue
        first = False
        has_id = False
        j = idx - 1
        while j >= 0 and kept[j][1].startswith("[") and kept[j][0] == kept[j + 1][0] - 1:
            if any(rx.search(kept[j][1]) for rx in RE_IDS):
                has_id = True
            j -= 1
        if not has_id:
            bad.append((no, line))
    return bad


# Appendix C: one table row per line, | [[etl-cvar.NAME,`NAME`]]`NAME` | DEFAULT | ...
# (same shape as RE_ETL_ROW in tools/gen_reference.py; the "cannot be set"
# table has no default column, so group 2 is then None). [ \t] instead of
# \s so a row never continues onto the next line. The reftext after the
# comma is optional here; check_ref_anchors (check 5) requires it.
APPENDIX_C = "appendix-c-etl-server-cvars.adoc"
RE_ETL_ROW = re.compile(
    r"^\|[ \t]*\[\[etl-cvar\.([^\],]+)(?:,[^\]]*)?\]\]`[^`]*`[ \t]*(?:\|[ \t]*(\S[^\n]*?)[ \t]*\|[ \t]*\S)?",
    re.M)
# The only default-column text the German table may word differently.
DEFAULT_DE = {"_(empty)_": "_(leer)_"}


def etl_rows(path: Path, docs: Path) -> list[tuple[str, str | None]]:
    """(cvar, default cell) of every Appendix C row, in file order.
    Cross-edition includes are expanded, so a German file that still pulls
    the English tables in (phase 1) passes trivially."""
    text = "\n".join(expanded(path, docs))
    return [(m.group(1), m.group(2)) for m in RE_ETL_ROW.finditer(text)]


def check_appendix_c(docs: Path, err) -> None:
    """The German Appendix C carries its own translated copy of the tables
    (phase 2). tools/gen_reference.py reads and checks only the English
    file against the mod source, so the German rows could silently go
    stale: every English row must exist in German with the same default
    (and no German row may lack an English one). The anchor ids are also
    compared by the generic id check; this one names the row and catches
    a changed default, which the ids cannot."""
    en, de = docs / "book" / APPENDIX_C, docs / "book-de" / APPENDIX_C
    if not (en.is_file() and de.is_file()):
        return
    en_rows, de_rows = etl_rows(en, docs), dict(etl_rows(de, docs))
    for name, default in en_rows:
        if name not in de_rows:
            err(de, f"Appendix C row for cvar {name} is missing (English row exists)")
            continue
        # Identical, or the German wording of the same default.
        if de_rows[name] not in (default, DEFAULT_DE.get(default, default)):
            err(de, f"Appendix C default of {name} is {de_rows[name]!r}, English has {default!r}")
    for name in sorted(set(de_rows) - {n for n, _ in en_rows}):
        err(de, f"Appendix C row for cvar {name} is not in the English table")


# Every [[cvar.*]] / [[cmd.*]] / [[etl-cvar.*]] anchor, with its optional
# reftext (group 2, None when there is none).
RE_REF_ANCHOR = re.compile(r"\[\[((?:cvar|cmd|etl-cvar)\.([^\],]+))(?:,([^\]]*))?\]\]")


def check_ref_anchors(docs: Path, err) -> None:
    """Reference anchors must carry the reftext `NAME` (check 5 above).
    Why the anchor and not every xref: there are ~2,300 bare <<cvar.*>>
    references in the pages, chapters and the generated Appendix B
    (tools/gen_reference.py writes <<cvar.NAME>> in its Manual column).
    Fixing the link text once at the target covers all of them, including
    the generated appendix and every reference written in the future,
    while chapter and section xrefs keep the numbered short style.
    Lines inside verbatim/comment blocks are ignored, comment lines too
    (the format comments quote the anchor shape)."""
    for folder in ("book", "book-de", "cvar", "cvar-de", "cmd", "cmd-de"):
        if not (docs / folder).is_dir():
            continue
        for f in sorted((docs / folder).glob("*.adoc")):
            lines = f.read_text(encoding="utf-8").split("\n")
            for no, line in strip_verbatim(lines):
                if line.startswith("//"):
                    continue
                for m in RE_REF_ANCHOR.finditer(line):
                    if m.group(3) != f"`{m.group(2)}`":
                        err(f, f"line {no}: anchor [[{m.group(1)}]] needs the reftext "
                               f"`{m.group(2)}`: write [[{m.group(1)},`{m.group(2)}`]] "
                               f"(otherwise a bare <<{m.group(1)}>> renders as a section "
                               f"number or as [{m.group(1)}])")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("--docs", type=Path, default=Path(__file__).resolve().parent.parent)
    ap.add_argument("--github-annotations", action="store_true")
    args = ap.parse_args(argv)
    docs = args.docs.resolve()

    errors: list[tuple[str, str]] = []  # (file, message)

    def err(file: Path | str, msg: str) -> None:
        errors.append((str(Path(file).relative_to(docs)) if isinstance(file, Path) else file, msg))

    for src, dst, required in PAIRS:
        sdir, ddir = docs / src, docs / dst
        if not ddir.is_dir():
            if required:
                err(dst, f"{dst}/ is missing")
            continue
        snames = {p.name for p in sdir.glob("*.adoc")}
        dnames = {p.name for p in ddir.glob("*.adoc")}
        for n in sorted(snames - dnames):
            err(sdir / n, f"no translation: {dst}/{n} is missing")
        for n in sorted(dnames - snames):
            err(ddir / n, f"no English source: {src}/{n} is missing")
        for n in sorted(snames & dnames):
            sids = ids_of(expanded(sdir / n, docs))
            dids = ids_of(expanded(ddir / n, docs))
            for i in sorted(sids - dids):
                err(ddir / n, f"id [[{i}]] from {src}/{n} is missing")
            for i in sorted(dids - sids):
                err(ddir / n, f"id [[{i}]] is not in {src}/{n}")

    # Every heading needs an explicit id, in the chapters and in the
    # cvar/cmd reference pages alike: the pages are included into both
    # books, and an auto id ("_see_also_7") depends on the title and on
    # how many same-titled headings came before it in the whole book, so
    # a translated title or a new page earlier in the alphabet would
    # silently change a public URL. The auto ids of the pages were frozen
    # as explicit ids with exactly their rendered values for phase 2.
    for folder in ("book", "book-de", "cvar", "cvar-de", "cmd", "cmd-de"):
        if not (docs / folder).is_dir():
            continue
        for f in sorted((docs / folder).glob("*.adoc")):
            for no, line in headings_without_id(f):
                err(f, f"line {no}: heading without explicit id: {line.strip()}")

    check_appendix_c(docs, err)
    check_ref_anchors(docs, err)

    for file, msg in errors:
        print(f"{file}: {msg}", file=sys.stderr)
        if args.github_annotations:
            print(f"::error file={file}::{msg}")
    if errors:
        print(f"editions out of sync: {len(errors)} problem(s)", file=sys.stderr)
        return 1
    print("editions in sync: book/, cvar/, cmd/ and their German counterparts "
          "have the same files and ids; Appendix C rows match; reference anchors "
          "carry their name as reftext", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
