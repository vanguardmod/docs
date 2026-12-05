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

include:: lines that point into book/ (the German Appendix C pulls the
English tables in with tag=tables) are expanded before comparing, with tag
filtering, so shared content counts for the file that includes it. Pages
in cvar/ and cmd/ are included unchanged by both editions in phase 1; once
cvar-de/ or cmd-de/ exist (phase 2) they get the same file and id checks.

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

    for file, msg in errors:
        print(f"{file}: {msg}", file=sys.stderr)
        if args.github_annotations:
            print(f"::error file={file}::{msg}")
    if errors:
        print(f"editions out of sync: {len(errors)} problem(s)", file=sys.stderr)
        return 1
    print("editions in sync: book/ and book-de/ have the same files and ids", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
