#!/usr/bin/env python3
"""Generate the "Generated reference" appendix from the VanguardMod source.

What it does
------------
1. Gets the mod source at one git ref (normally the latest *release* tag
   of vanguardmod/vanguard), either from a local checkout (--src) or by
   streaming the GitHub source tarball (--tag / --latest).
2. Extracts every cvar VanguardMod itself registers and every console
   command it adds:
     * trap_Cvar_Register(&x, "name", "default", FLAGS)   (g_vanguard.c, ...)
     * vg_Fun_RegisterCvar("name", "default", FLAGS)      (Fun Mode sub-cvars)
     * cvar table rows { &x, "name", "default", FLAGS, ... }
       (g_cvars.c, cg_cvars.c, ui_cvars.c)
     * command table rows { "name", Handler } (g_svcmds.c, g_cmds.c,
       cg_consolecmds.c) plus trap_AddCommand("name")
   together with the source comment right above each one.
3. Writes an AsciiDoc appendix (tables + collapsible source notes) that
   book/master.adoc includes as Appendix B.
4. Compares the result with the hand-written pages in cvar/ and cmd/ and
   reports the differences ("coverage"). With --github-annotations the
   differences become ::warning:: annotations in GitHub Actions. Coverage
   gaps never fail the run: the manual is allowed to lag behind the code,
   it just must be visible.

Why only "Vanguard" names
-------------------------
The game code also registers the ~600 cvars inherited from ETLegacy. They
are not ours to document (the manual links the ETLegacy docs for them),
and there is no reliable marker in the source for "default changed by
VanguardMod". So the generator keeps names that are VanguardMod's by
naming convention: vanguard_*, vg_*, wg_* and anything containing
"vanguard" (e.g. cg_vanguardDevAlpha). See is_vanguard_name().

ETLegacy server cvars (Appendix C)
----------------------------------
Since manual 0.6 the inherited ETLegacy server cvars have their own
hand-written appendix, book/appendix-c-etl-server-cvars.adoc (grouped like
the Config Builder's tabs). The generator does not write it - the
explanations are human work - but it checks it against the source:
  * it also extracts the server-side registrations of ETLegacy cvars
    (game cvar table, Cvar_Get/Cvar_GetAndDescribe in the engine's server,
    qcommon, IRC and database code), with the "first registration wins"
    rule of the engine (Cvar_Get keeps the default of the first call);
  * Appendix B gets a table of them (default and flags as registered),
    linked to the Appendix C rows;
  * coverage reports server cvars without an Appendix C row, rows without
    a registration in the source, and rows whose default differs from the
    source.
If a docs tree has no Appendix C (older docs releases rebuilt by the
web-bundle workflow), all of this is skipped and Appendix B looks as before.

Only the Python standard library is used, so CI needs no pip install.

Usage
-----
    tools/gen_reference.py --latest                 # newest mod release
    tools/gen_reference.py --tag v0.7.4             # a given tag
    tools/gen_reference.py --src ../vanguard        # a local checkout
    options: --docs DIR (docs repo root, default: this repo)
             --out FILE (default build/generated/reference.adoc)
             --json FILE (machine-readable cvars/commands/coverage, used by
                          tools/web_bundle.rb for the bundle manifest),
             --github-annotations, --repo OWNER/NAME
             --out-de FILE (also write the appendix for the German
                          edition, book-de/; same data, German headings)
"""

from __future__ import annotations

import argparse
import dataclasses
import datetime as _dt
import io
import json
import os
import re
import sys
import tarfile
import urllib.error
import urllib.request
from pathlib import Path

# Default upstream; overridable with --repo so a fork can build its own docs.
DEFAULT_REPO = "vanguardmod/vanguard"

# Only these top-level folders of the mod hold code we parse. Everything
# else in the tarball (etmain assets, docs, cmake, ...) is skipped while
# streaming, which keeps memory and time small (the repo is ~20 MB packed).
SOURCE_ROOTS = ("src", "wolfguard")
SOURCE_SUFFIXES = (".c", ".h")

# Upstream ETLegacy's tvgame module is a copy of game; it contains no
# VanguardMod code and would only produce duplicate rows.
SKIP_PREFIXES = ("src/tvgame/",)


# --------------------------------------------------------------------------
# Appendix text per edition
# --------------------------------------------------------------------------
# The manual has an English (book/) and a German (book-de/) edition. The
# generated appendix is the same data in both; only the prose around the
# tables differs. Every human-readable string write_adoc() emits lives in
# this table so a new edition is one more dict, not a second writer. Ids
# ([[generated-reference*]]) and xrefs stay identical in all editions: they
# are public URLs and the books cross-reference them.
# Keys ending in "_fmt" are str.format templates; {ref}, {n}, {commit} are
# filled in by write_adoc(). AsciiDoc attribute references such as
# {{vg-name}} are written with doubled braces so format() leaves them alone.
TEXT: dict[str, dict[str, str]] = {
    "en": {
        "title": "Generated reference",
        "intro_fmt": ("This appendix is generated automatically from the {{vg-name}} source code "
                      "at link:{{vg-repo}}/releases/tag/{ref}[mod release `{ref}`]{commit}. "
                      "It lists every cvar and console command that {{vg-name}} itself adds, with the "
                      "default value and flags exactly as the code registers them. Cvars and commands "
                      "inherited unchanged from {{etl-name}} are not listed here."),
        "commit_fmt": " (commit `{short}`)",
        "manual_note": ("The detailed, hand-written description of each entry is in <<cvars>> and "
                        "<<commands>>; the *Manual* column links to it. Entries marked "
                        "_not documented yet_ exist in the code but have no page in this manual yet."),
        "cvars": "Cvars",
        "cvars_count_fmt": "{n} cvars registered by {{vg-name}} at `{ref}`.",
        "cvars_fun": (" Fun Mode sub-cvars only take effect while <<cvar.vg_fun>> is `1`; "
                      "in Cup Mode the game uses the cup default instead."),
        "cvar_head": "| Cvar | Default | Flags | Module | Manual",
        "fun_sub": "Fun Mode sub-cvar",
        "none": "none",
        "undocumented": "_not documented yet_",
        "commands": "Commands",
        "cmd_head": "| Command | Typed at | Handler | Manual",
        "by_name": "(by name)",
        "no_commands": "{vg-name} adds no console commands at this release.",
        "etl": "ETLegacy server cvars",
        "etl_intro_fmt": ("{n} server-side cvars inherited from {{etl-name}}, as registered in the "
                          "{{vg-name}} source at `{ref}` (game cvar table and the engine's server, IRC and "
                          "database code). When the engine and the game register the same cvar, the "
                          "engine's default is shown, because the engine registers first and its default "
                          "wins. The explanations are in <<etl-server-cvars>>."),
        "etl_head": "| Cvar | Default | Flags | Registered in | Manual",
        "expression": "(expression)",
        "notes": "Source notes",
        "notes_intro": ("The developer comments next to each registration, as written in the code. "
                        "They explain _why_ a default or flag was chosen and are quoted verbatim, "
                        "so they may use internal phase names."),
        "label_cvar": "cvar",
        "label_command": "command",
        "no_comment": "_No comment in the source._",
    },
    "de": {
        "title": "Generierte Referenz",
        "intro_fmt": ("Dieser Anhang wird automatisch aus dem Quellcode von {{vg-name}} "
                      "erzeugt, und zwar aus dem link:{{vg-repo}}/releases/tag/{ref}[Mod-Release `{ref}`]{commit}. "
                      "Er listet jede Cvar und jeden Konsolenbefehl, die {{vg-name}} selbst hinzufügt, "
                      "mit Standardwert und Flags genau so, wie der Code sie registriert. Cvars und Befehle, "
                      "die unverändert von {{etl-name}} übernommen sind, stehen hier nicht."),
        "commit_fmt": " (Commit `{short}`)",
        "manual_note": ("Die ausführliche, von Hand geschriebene Beschreibung jedes Eintrags steht in "
                        "<<cvars>> und <<commands>>; die Spalte *Handbuch* verlinkt dorthin. Einträge mit "
                        "_noch nicht dokumentiert_ gibt es im Code, aber noch ohne eigene Seite in diesem Handbuch."),
        "cvars": "Cvars",
        "cvars_count_fmt": "{n} Cvars, die {{vg-name}} in `{ref}` registriert.",
        "cvars_fun": (" Fun-Mode-Unter-Cvars wirken nur, solange <<cvar.vg_fun>> auf `1` steht; "
                      "im Cup-Mode nimmt das Spiel stattdessen den Cup-Standardwert."),
        "cvar_head": "| Cvar | Standard | Flags | Modul | Handbuch",
        "fun_sub": "Fun-Mode-Unter-Cvar",
        "none": "keine",
        "undocumented": "_noch nicht dokumentiert_",
        "commands": "Befehle",
        "cmd_head": "| Befehl | Eingabe in | Handler | Handbuch",
        "by_name": "(per Name)",
        "no_commands": "{vg-name} fügt in diesem Release keine Konsolenbefehle hinzu.",
        "etl": "ETLegacy-Server-Cvars",
        "etl_intro_fmt": ("{n} serverseitige Cvars, die von {{etl-name}} übernommen sind, so wie sie im "
                          "Quellcode von {{vg-name}} in `{ref}` registriert werden (Cvar-Tabelle des Spiels sowie "
                          "Server-, IRC- und Datenbank-Code der Engine). Registrieren Engine und Spiel dieselbe "
                          "Cvar, steht hier der Standardwert der Engine, weil sie zuerst registriert und ihr "
                          "Wert gewinnt. Die Erklärungen stehen in <<etl-server-cvars>>."),
        "etl_head": "| Cvar | Standard | Flags | Registriert in | Handbuch",
        "expression": "(Ausdruck)",
        "notes": "Anmerkungen im Quellcode",
        "notes_intro": ("Die Entwicklerkommentare an jeder Registrierung, so wie sie im Code stehen. "
                        "Sie erklären, _warum_ ein Standardwert oder Flag gewählt wurde, und werden "
                        "wörtlich (englisch) zitiert; sie können interne Phasennamen enthalten."),
        "label_cvar": "Cvar",
        "label_command": "Befehl",
        "no_comment": "_Kein Kommentar im Quellcode._",
    },
}

# Table cell values computed by module_of()/command_kind() are English
# labels (they are also stored in reference.json, which stays English for
# tools). The German appendix shows them through this map; unknown values
# (e.g. a new module folder) fall through unchanged.
CELL_DE: dict[str, str] = {
    "cgame (client)": "cgame (Client)",
    "ui (client menus)": "ui (Client-Menüs)",
    "qagame (server)": "qagame (Server)",
    "server console / rcon": "Serverkonsole / rcon",
    "client console": "Client-Konsole",
    "client to server": "Client an Server",
    "other": "sonstige",
}


# --------------------------------------------------------------------------
# Data model
# --------------------------------------------------------------------------

@dataclasses.dataclass
class Location:
    """One place in the source where something is registered."""
    path: str          # repo-relative, forward slashes
    line: int          # 1-based
    comment: str       # cleaned comment text right above (may be "")


@dataclasses.dataclass
class Cvar:
    name: str
    default: str
    flags: list[str]
    kind: str                  # "cvar" or "fun" (vg_Fun_RegisterCvar)
    locations: list[Location]


@dataclasses.dataclass
class Command:
    name: str
    handler: str               # C function, "" if registered by name only
    kind: str                  # human label, see command_kind()
    locations: list[Location]


# --------------------------------------------------------------------------
# Getting the source
# --------------------------------------------------------------------------

def _http_get(url: str, accept: str | None = None) -> bytes:
    """GET with an optional GitHub token.

    A token is not required (the mod repo is public); it only raises the
    API rate limit from 60/h to 1000/h. In Actions GITHUB_TOKEN is used.
    """
    req = urllib.request.Request(url, headers={"User-Agent": "vanguardmod-docs-generator"})
    if accept:
        req.add_header("Accept", accept)
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=120) as resp:
        return resp.read()


def latest_release_tag(repo: str) -> str:
    """Tag of the newest *published* release (drafts/pre-releases skipped).

    That is what GitHub calls "latest": the docs site must describe what
    players can actually download, not an unreleased main branch.
    """
    data = json.loads(_http_get(f"https://api.github.com/repos/{repo}/releases/latest",
                                "application/vnd.github+json"))
    return data["tag_name"]


def fetch_tarball(repo: str, ref: str) -> tuple[dict[str, str], str]:
    """Stream the source tarball of `ref` and keep only C sources.

    Returns ({path: text}, commit_sha). GitHub writes the commit id into the
    tarball's pax global header ("comment"), so we get the exact commit
    without a second API call. Streaming mode ("r|gz") never holds the
    whole archive in memory.
    """
    url = f"https://codeload.github.com/{repo}/tar.gz/{ref}"
    raw = _http_get(url)
    files: dict[str, str] = {}
    sha = ""
    with tarfile.open(fileobj=io.BytesIO(raw), mode="r|gz") as tf:
        for member in tf:
            if not sha:
                sha = tf.pax_headers.get("comment", "")
            if not member.isfile():
                continue
            # Strip the "<repo>-<ref>/" prefix GitHub puts on every entry.
            parts = member.name.split("/", 1)
            if len(parts) != 2:
                continue
            rel = parts[1]
            if not _wanted(rel):
                continue
            fh = tf.extractfile(member)
            if fh is not None:
                files[rel] = fh.read().decode("utf-8", errors="replace")
    return files, sha


def read_checkout(src: Path) -> dict[str, str]:
    """Same as fetch_tarball() but from a local checkout/worktree."""
    files: dict[str, str] = {}
    for root in SOURCE_ROOTS:
        base = src / root
        if not base.is_dir():
            continue
        for p in sorted(base.rglob("*")):
            rel = p.relative_to(src).as_posix()
            if p.is_file() and _wanted(rel):
                files[rel] = p.read_text(encoding="utf-8", errors="replace")
    return files


def _wanted(rel: str) -> bool:
    return (rel.split("/", 1)[0] in SOURCE_ROOTS
            and rel.endswith(SOURCE_SUFFIXES)
            and not rel.startswith(SKIP_PREFIXES))


# --------------------------------------------------------------------------
# Parsing helpers
# --------------------------------------------------------------------------

VANGUARD_NAME = re.compile(r"^(vanguard_|vg_|wg_)|vanguard", re.IGNORECASE)


def is_vanguard_name(name: str) -> bool:
    """VanguardMod's naming convention, see module docstring."""
    return bool(VANGUARD_NAME.search(name))


# A C string literal (handles escaped quotes inside).
_STR = r'"((?:[^"\\]|\\.)*)"'

# trap_Cvar_Register(&s.x, "name", "default", FLAGS) — may span lines.
# The default is either a string literal (group 2) or an upper-case macro
# name (group 3). Mod v0.9.0 registers wg_appeal_url with the macro
# WG_MSG_APPEAL_DEFAULT (the same constant the ban messages fall back to),
# which a literal-only pattern skipped silently: the cvar then showed up
# neither in Appendix B nor in the coverage report. The macro is resolved
# through RE_STR_DEFINE in extract(). Flags are group 4.
RE_TRAP_REG = re.compile(
    r"\btrap_Cvar_Register\s*\(\s*(?:&\s*[\w.\[\]>-]+|NULL)\s*,\s*" + _STR +
    r"\s*,\s*(?:" + _STR + r"|([A-Z_][A-Z0-9_]*))\s*,\s*([^)]*?)\s*\)")

# #define NAME "value" — string macros a cvar default may refer to.
RE_STR_DEFINE = re.compile(r"^\s*#\s*define\s+([A-Z_][A-Z0-9_]*)\s+" + _STR, re.M)

# vg_Fun_RegisterCvar("name", "default", FLAGS)
RE_FUN_REG = re.compile(
    r"\bvg_Fun_RegisterCvar\s*\(\s*" + _STR + r"\s*,\s*" + _STR +
    r"\s*,\s*([^)]*?)\s*\)")

# Cvar table row: { &var, "name", "default", FLAGS, ... }  (or NULL)
RE_TABLE_ROW = re.compile(
    r"\{\s*(?:&\s*(\w+)|NULL)\s*,\s*" + _STR + r"\s*,\s*" + _STR +
    r"\s*,\s*([^,}]*)")

# Command table row: { "name", Handler ... }
RE_CMD_ROW = re.compile(r'\{\s*"([A-Za-z_][\w]*)"\s*,\s*(\w+)')

# Client-side command registration by name only.
RE_ADDCMD = re.compile(r'\btrap_AddCommand\s*\(\s*"([A-Za-z_]\w*)"\s*\)')

# Server console commands handled inside the WolfGuard bridge provider
# (mod v0.9.0, src/game/wolfguard/wg_bridge.c, wgb_ConsoleCommand). They
# are not in any command table: the game passes unknown "wg_*" console
# commands to the provider, which compares the part after "wg_" and
# calls its handler, e.g.
#     if (!strcmp(cmd + 3, "denycache")) { ...; wgb_DenyCacheCmd(line); }
# Group 1 is the name without the "wg_" prefix. The handler is the first
# wgb_* call after the match (see extract()). Such a command exists only
# while the bridge is on (wg_bridge set); with the bridge off the engine
# answers "unknown command".
RE_BRIDGE_CMD = re.compile(r'!\s*strcmp\s*\(\s*cmd\s*\+\s*3\s*,\s*"([a-z_]\w*)"\s*\)')
RE_BRIDGE_HANDLER = re.compile(r"\b(wgb_\w+)\s*\(")
BRIDGE_FILE = "src/game/wolfguard/wg_bridge.c"
BRIDGE_CMD_KIND = "server console / rcon (only with `wg_bridge` set)"

RE_COMMENT = re.compile(r"/\*.*?\*/|//[^\n]*", re.DOTALL)

# --------------------------------------------------------------------------
# ETLegacy server cvars (Appendix C check)
# --------------------------------------------------------------------------

# Engine-side registrations: Cvar_Get("name", default, flags) and
# Cvar_GetAndDescribe("name", default, flags, "description"). The default
# and flags are parsed with split_args() because defaults are often
# expressions (va("%i", PORT_SERVER), DEFAULT_SV_FPS_STR, ...).
RE_CVAR_GET = re.compile(r'\bCvar_Get(?:AndDescribe)?\s*\(\s*"([A-Za-z_]\w*)"\s*,')
# Game cvar table row start: { &var, "name",   (or NULL instead of &var).
RE_TABLE_START = re.compile(r'\{\s*(?:&\s*\w+|NULL)\s*,\s*"([A-Za-z_]\w*)"\s*,')

# Where server-side ETLegacy registrations live. Engine files come first:
# the engine registers its cvars at startup, before the game module loads,
# and Cvar_Get keeps the default of the first registration (that is why
# g_complaintlimit defaults to the engine's 6, not the game table's 0).
ETL_ENGINE_PREFIXES = ("src/server/", "src/qcommon/", "src/irc/", "src/db/")
ETL_GAME_FILES = ("src/game/g_cvars.c",)
# Registrations in these files count for "server cvar missing in Appendix C".
# qcommon is left out on purpose: it registers client and engine-internal
# cvars too (com_maxfps, com_introplayed, ...), which would only be noise;
# its entries are still used to check the defaults Appendix C lists.
ETL_COVERAGE_PREFIXES = ("src/server/", "src/irc/", "src/db/", "src/game/g_cvars.c")
# Client-side names never belong in a server appendix.
CLIENT_PREFIXES = ("cg_", "ui_", "r_", "s_", "in_", "cl_", "con_", "vid_")

APPENDIX_C = "book/appendix-c-etl-server-cvars.adoc"
# One row per line: | [[etl-cvar.NAME]]`NAME` | DEFAULT | explanation
# (the "cannot be set" table has no default column: group 2 is then None).
# [ \t] instead of \s: a row must never continue onto the next line.
RE_ETL_ROW = re.compile(
    r"^\|[ \t]*\[\[etl-cvar\.([^\]]+)\]\]`[^`]*`[ \t]*(?:\|[ \t]*(\S[^\n]*?)[ \t]*\|[ \t]*\S)?",
    re.M)


@dataclasses.dataclass
class EtlCvar:
    """A server-side ETLegacy cvar as the source registers it."""
    name: str
    default: str        # resolved value, or the raw C expression
    resolved: bool      # False when `default` is an unresolved expression
    flags: list[str]
    location: Location  # the registration that set the default


def split_args(text: str, pos: int) -> list[str]:
    """Top-level comma-separated arguments from `pos` up to the closing paren.

    `pos` is just after the opening "(" (or after a consumed argument).
    Nested parens and string literals are skipped, so va("%i", X) stays one
    argument. Stops at the first unbalanced ")" or "}".
    """
    args: list[str] = []
    depth, start, i, n = 0, pos, pos, len(text)
    while i < n:
        ch = text[i]
        if ch == '"':
            i += 1
            while i < n and text[i] != '"':
                i += 2 if text[i] == "\\" else 1
        elif ch in "([{":
            depth += 1
        elif ch in ")]}":
            if depth == 0:
                args.append(text[start:i].strip())
                return args
            depth -= 1
        elif ch == "," and depth == 0:
            args.append(text[start:i].strip())
            start = i + 1
        i += 1
    args.append(text[start:].strip())
    return args


def resolve_default(expr: str, defines: dict[str, str]) -> tuple[str, bool]:
    """Evaluate a default made of string literals and string macros.

    Handles "20", DEFAULT_SV_FPS_STR and MODNAME "/omni-bot" (C string
    concatenation). Anything else (va(...), XSTRING(...)) comes back raw
    with resolved=False, so the default check skips it instead of guessing.
    """
    out: list[str] = []
    for tok in re.findall(r'"(?:[^"\\]|\\.)*"|[A-Za-z_]\w*|\S', expr):
        if tok.startswith('"'):
            out.append(tok[1:-1])
        elif tok in defines:
            out.append(defines[tok])
        else:
            return expr, False
    return "".join(out), True


def extract_etl(files: dict[str, str]) -> dict[str, EtlCvar]:
    """Server-side ETLegacy cvar registrations, first registration wins."""
    defines: dict[str, str] = {}
    for text in files.values():
        for m in RE_STR_DEFINE.finditer(text):
            defines.setdefault(m.group(1), m.group(2))
    engine = sorted(p for p in files if p.startswith(ETL_ENGINE_PREFIXES))
    game = [p for p in ETL_GAME_FILES if p in files]
    found: dict[str, EtlCvar] = {}
    for path in engine + game:
        text = files[path]
        spans = comment_spans(text)
        rx = RE_TABLE_START if path in ETL_GAME_FILES else RE_CVAR_GET
        for m in rx.finditer(text):
            name = m.group(1)
            if in_spans(m.start(), spans) or is_vanguard_name(name):
                continue
            args = split_args(text, m.end())
            if len(args) < 2:
                continue
            default, ok = resolve_default(args[0], defines)
            flags = split_flags(args[1])
            if name in found:
                # Later registrations add flags (Cvar_Get ORs them in) but
                # never change the default.
                found[name].flags = sorted(set(found[name].flags) | set(flags))
                continue
            found[name] = EtlCvar(name, default, ok, flags,
                                  Location(path, line_of(text, m.start()) + 1, ""))
    return found


def etl_in_scope(c: EtlCvar) -> bool:
    """Should Appendix C have a row for this cvar?"""
    return (c.location.path.startswith(ETL_COVERAGE_PREFIXES)
            and not c.name.lower().startswith(CLIENT_PREFIXES))


def appendix_c_rows(docs: Path) -> dict[str, str | None] | None:
    """{name: default-cell or None} from Appendix C; None if there is none."""
    f = docs / APPENDIX_C
    if not f.is_file():
        return None
    return {m.group(1): m.group(2) for m in RE_ETL_ROW.finditer(f.read_text(encoding="utf-8"))}


def doc_default(cell: str) -> str:
    """The value an Appendix C default cell shows (inverse of the row format)."""
    cell = cell.strip()
    if cell == "_(empty)_":
        return ""
    m = re.fullmatch(r"`\+(.*)\+`", cell)
    value = m.group(1).replace("\\|", "|") if m else cell.strip("`")
    # Values with leading/trailing blanks are written in quotes.
    if len(value) >= 2 and value[0] == value[-1] == '"':
        value = value[1:-1]
    return value


def same_default(doc: str, src: str) -> bool:
    """Equal as text, or as numbers ("0" vs "0.0")."""
    if doc == src:
        return True
    try:
        return float(doc) == float(src)
    except ValueError:
        return False


def comment_spans(text: str) -> list[tuple[int, int]]:
    """Character ranges covered by comments.

    Used to ignore registrations that only appear inside comments (code
    that was commented out, or examples in prose), which would otherwise
    show up as phantom cvars. String literals containing "//" are rare in
    this code base and would at worst hide a match, never invent one.
    """
    return [(m.start(), m.end()) for m in RE_COMMENT.finditer(text)]


def in_spans(pos: int, spans: list[tuple[int, int]]) -> bool:
    return any(a <= pos < b for a, b in spans)


def clean_comment(lines: list[str]) -> str:
    """Turn raw C comment lines into plain text.

    Strips comment markers, the leading "*" of block comments and doxygen
    "@brief", keeps blank lines as paragraph breaks.
    """
    out: list[str] = []
    for ln in lines:
        s = ln.strip()
        if s.startswith("//"):
            s = s[2:]
        s = re.sub(r"^/\*+!?", "", s)
        s = re.sub(r"\*+/$", "", s)
        s = re.sub(r"^\*+(?!/)", "", s)
        s = s.strip()
        s = re.sub(r"^@brief\s*", "", s)
        out.append(s)
    # trim blank lines at both ends, collapse runs of blanks
    text = "\n".join(out).strip("\n")
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def comment_above(lines: list[str], idx: int, skip: set[int]) -> str:
    """Comment block that ends right above line index `idx` (0-based).

    Lines in `skip` (other registrations of the same group) are stepped
    over, so a group like the ten vanguard_dmg_* lines below one shared
    comment all get that comment. Section separators such as "// Debug"
    directly above a table row are kept: they are short and harmless.
    """
    i = idx - 1
    while i >= 0 and i in skip:
        i -= 1
    if i < 0:
        return ""
    s = lines[i].strip()
    block: list[str] = []
    if s.startswith("//"):
        while i >= 0 and lines[i].strip().startswith("//"):
            block.insert(0, lines[i])
            i -= 1
    elif s.endswith("*/"):
        while i >= 0:
            block.insert(0, lines[i])
            if "/*" in lines[i]:
                break
            i -= 1
    return clean_comment(block)


def split_flags(raw: str) -> list[str]:
    flags = [f.strip() for f in raw.split("|")]
    return [f for f in flags if f and f != "0"]


def line_of(text: str, pos: int) -> int:
    return text.count("\n", 0, pos)  # 0-based


def module_of(path: str) -> str:
    """Which game module (= which .so/.dll) a file belongs to."""
    if path.startswith("src/cgame/"):
        return "cgame (client)"
    if path.startswith("src/ui/"):
        return "ui (client menus)"
    if path.startswith(("src/game/wolfguard/", "wolfguard/")):
        return "WolfGuard"
    if path.startswith("src/game/"):
        return "qagame (server)"
    return path.split("/")[1] if "/" in path else path


def command_kind(path: str) -> str:
    """Where a command is typed, derived from the file that registers it."""
    name = path.rsplit("/", 1)[-1]
    if "svcmds" in name:
        return "server console / rcon"
    if path.startswith("src/cgame/") or path.startswith("src/ui/"):
        return "client console"
    if path.startswith("src/game/"):
        return "client to server"
    return "other"


# --------------------------------------------------------------------------
# Extraction
# --------------------------------------------------------------------------

def extract(files: dict[str, str]) -> tuple[list[Cvar], list[Command]]:
    cvars: dict[str, Cvar] = {}
    cmds: dict[str, Command] = {}

    # String macros from every parsed file, for cvar defaults written as a
    # macro name (see RE_TRAP_REG). Names are unique enough in the mod
    # that one global table is fine; an unknown macro is shown by name.
    defines: dict[str, str] = {}
    for text in files.values():
        for m in RE_STR_DEFINE.finditer(text):
            defines.setdefault(m.group(1), m.group(2))

    for path in sorted(files):
        text = files[path]
        lines = text.split("\n")
        spans = comment_spans(text)

        # ---- cvars ------------------------------------------------------
        hits: list[tuple[int, str, str, str, str, str]] = []  # (line, name, def, flags, kind, var)
        for m in RE_TRAP_REG.finditer(text):
            if not in_spans(m.start(), spans):
                default = m.group(2) if m.group(2) is not None else defines.get(m.group(3), m.group(3))
                hits.append((line_of(text, m.start()), m.group(1), default, m.group(4), "cvar", ""))
        for m in RE_FUN_REG.finditer(text):
            if not in_spans(m.start(), spans):
                hits.append((line_of(text, m.start()), m.group(1), m.group(2), m.group(3), "fun", ""))
        for m in RE_TABLE_ROW.finditer(text):
            if not in_spans(m.start(), spans):
                hits.append((line_of(text, m.start()), m.group(2), m.group(3), m.group(4), "cvar", m.group(1) or ""))

        # Every line that is part of *any* registration (also the
        # continuation lines of multi-line calls) is skippable when
        # looking for the comment above a registration.
        reg_lines: set[int] = set()
        for rx in (RE_TRAP_REG, RE_FUN_REG, RE_TABLE_ROW):
            for m in rx.finditer(text):
                a, b = line_of(text, m.start()), line_of(text, m.end())
                reg_lines.update(range(a, b + 1))

        for ln, name, default, flags, kind, var in hits:
            if not is_vanguard_name(name):
                continue
            comment = comment_above(lines, ln, reg_lines)
            if var:
                # Table rows usually carry a one-line pointer; the real
                # explanation sits on the vmCvar_t declaration. Add it.
                decl = re.search(r"^\s*vmCvar_t\s+" + re.escape(var) + r"\s*;", text, re.M)
                if decl:
                    dcom = comment_above(lines, line_of(text, decl.start()), set())
                    if dcom and dcom not in comment:
                        comment = (dcom + "\n\n" + comment).strip() if comment else dcom
            loc = Location(path, ln + 1, comment)
            if name in cvars:
                cvars[name].locations.append(loc)
            else:
                cvars[name] = Cvar(name, default, split_flags(flags), kind, [loc])

        # ---- commands ---------------------------------------------------
        for m in RE_CMD_ROW.finditer(text):
            name, handler = m.group(1), m.group(2)
            if in_spans(m.start(), spans) or not is_vanguard_name(name):
                continue
            # Ignore cvar tables misread as command tables: their second
            # field is a string, which RE_CMD_ROW's \w+ cannot match, but
            # NULL/qtrue-style constants could. Handlers are functions.
            if handler in ("NULL", "qtrue", "qfalse", "0"):
                continue
            _add_cmd(cmds, files, name, handler, path, line_of(text, m.start()))
        for m in RE_ADDCMD.finditer(text):
            name = m.group(1)
            if in_spans(m.start(), spans) or not is_vanguard_name(name):
                continue
            _add_cmd(cmds, files, name, "", path, line_of(text, m.start()))
        if path == BRIDGE_FILE:
            for m in RE_BRIDGE_CMD.finditer(text):
                if in_spans(m.start(), spans):
                    continue
                # Look only a few lines ahead for the handler, so a
                # missing call cannot pick up an unrelated function.
                h = RE_BRIDGE_HANDLER.search(text, m.end(), m.end() + 300)
                _add_cmd(cmds, files, "wg_" + m.group(1), h.group(1) if h else "", path,
                         line_of(text, m.start()), kind=BRIDGE_CMD_KIND)

    return (sorted(cvars.values(), key=lambda c: c.name.lower()),
            sorted(cmds.values(), key=lambda c: c.name.lower()))


def _add_cmd(cmds: dict[str, Command], files: dict[str, str], name: str,
             handler: str, path: str, ln: int, kind: str | None = None) -> None:
    """Record a command; its doc comment is the one above the handler.

    `kind` overrides the "typed at" label derived from the file, for
    commands whose file does not say where they are typed (bridge).
    """
    comment = ""
    if handler:
        hpath, hline, comment = find_function_comment(files, handler, prefer=path)
    loc = Location(path, ln + 1, comment)
    if name in cmds:
        cmds[name].locations.append(loc)
    else:
        cmds[name] = Command(name, handler, kind or command_kind(path), [loc])


def find_function_comment(files: dict[str, str], func: str, prefer: str) -> tuple[str, int, str]:
    """Locate the *definition* of `func` (not a prototype) and its comment.

    The registering file is searched first because handlers are usually
    static functions in the same file.
    """
    rx = re.compile(r"^[^\n;{}()]*\b" + re.escape(func) + r"\s*\([^;{)]*\)\s*\{", re.M)
    order = [prefer] + [p for p in files if p != prefer]
    for p in order:
        text = files[p]
        m = rx.search(text)
        if m:
            lines = text.split("\n")
            ln = line_of(text, m.start())
            return p, ln + 1, comment_above(lines, ln, set())
    return "", 0, ""


# --------------------------------------------------------------------------
# Docs side: which pages exist
# --------------------------------------------------------------------------

RE_ANCHOR = re.compile(r"^\[\[(cvar|cmd)\.([^\],\]]+)", re.M)


def doc_pages(docs: Path) -> dict[str, dict[str, Path]]:
    """{"cvar": {name: file}, "cmd": {name: file}} from the anchors.

    Anchors, not file names, are the contract (the book cross-references
    <<cvar.NAME>>), so a page is "present" when its anchor exists.
    """
    found: dict[str, dict[str, Path]] = {"cvar": {}, "cmd": {}}
    for sub in ("cvar", "cmd"):
        for f in sorted((docs / sub).glob("*.adoc")):
            for m in RE_ANCHOR.finditer(f.read_text(encoding="utf-8")):
                found[m.group(1)][m.group(2)] = f
    return found


def included_pages(docs: Path) -> set[str]:
    """Page files (e.g. "cvar/vg_fun.adoc") that some book chapter includes."""
    inc: set[str] = set()
    for f in (docs / "book").glob("*.adoc"):
        for m in re.finditer(r"^include::\.\./((?:cvar|cmd)/[^\[]+)\[", f.read_text(encoding="utf-8"), re.M):
            inc.add(m.group(1))
    return inc


# --------------------------------------------------------------------------
# Coverage
# --------------------------------------------------------------------------

def coverage(cvars: list[Cvar], cmds: list[Command], docs: Path,
             etl: dict[str, EtlCvar] | None = None,
             files: dict[str, str] | None = None) -> dict:
    pages = doc_pages(docs)
    etl = etl or {}
    rows = appendix_c_rows(docs)
    etl_cov: dict = {"etl_cvars_without_entry": [], "etl_entries_without_code": [],
                     "etl_default_mismatch": [], "appendix_c": rows is not None,
                     "etl_rows": sorted(rows) if rows else []}
    if rows is not None:
        rows_lc = {n.lower(): n for n in rows}
        etl_lc = {n.lower(): c for n, c in etl.items()}
        etl_cov["etl_cvars_without_entry"] = sorted(
            (c.name for c in etl.values() if etl_in_scope(c) and c.name.lower() not in rows_lc),
            key=str.lower)
        # "Without code": not registered anywhere we parse and not even
        # mentioned as a string literal in the source. Numbered cvars such
        # as sv_master3 are only read through va("sv_master%i", i), so
        # "sv_master%i" in the source counts for them too.
        blob = "\n".join((files or {}).values()).lower()

        def mentioned(n: str) -> bool:
            lc = n.lower()
            return f'"{lc}"' in blob or f'"{re.sub(r"[0-9]+$", "%i", lc)}"' in blob

        etl_cov["etl_entries_without_code"] = sorted(
            (n for n in rows if n.lower() not in etl_lc and not mentioned(n)
             and not is_vanguard_name(n)), key=str.lower)
        for lc, name in rows_lc.items():
            c = etl_lc.get(lc)
            cell = rows[name]
            if c is None or cell is None or not c.resolved:
                continue
            if not same_default(doc_default(cell), c.default):
                etl_cov["etl_default_mismatch"].append(
                    f"{name}: appendix {doc_default(cell)!r}, source {c.default!r} "
                    f"({c.location.path}:{c.location.line})")
    inc = included_pages(docs)
    code_cvars = {c.name for c in cvars}
    code_cmds = {c.name for c in cmds}
    doc_cvars = {n for n in pages["cvar"] if is_vanguard_name(n)}
    doc_cmds = {n for n in pages["cmd"] if is_vanguard_name(n)}
    rel = lambda p: p.relative_to(docs).as_posix()  # noqa: E731
    return {
        "cvars_without_page": sorted(code_cvars - doc_cvars, key=str.lower),
        "cvar_pages_without_code": sorted(doc_cvars - code_cvars, key=str.lower),
        "cmds_without_page": sorted(code_cmds - doc_cmds, key=str.lower),
        "cmd_pages_without_code": sorted(doc_cmds - code_cmds, key=str.lower),
        # A page that exists but no chapter includes never reaches readers.
        "pages_not_included": sorted(
            rel(f) for kind in ("cvar", "cmd") for f in set(pages[kind].values())
            if rel(f) not in inc),
        "page_files": {k: {n: rel(f) for n, f in v.items()} for k, v in pages.items()},
        **etl_cov,
    }


def annotate(cov: dict, cvars: list[Cvar], cmds: list[Command], ref: str) -> None:
    """Emit GitHub Actions ::warning:: lines (never errors, by design)."""
    where = {c.name: c.locations[0] for c in cvars}
    where.update({c.name: c.locations[0] for c in cmds})

    def w(msg: str, file: str | None = None) -> None:
        loc = f" file={file}," if file else " "
        print(f"::warning{loc}title=Docs coverage::{msg}")

    for n in cov["cvars_without_page"]:
        l = where[n]
        w(f"cvar {n} is registered in {l.path}:{l.line} (mod {ref}) but has no page in cvar/")
    for n in cov["cmds_without_page"]:
        l = where[n]
        w(f"command {n} is registered in {l.path}:{l.line} (mod {ref}) but has no page in cmd/")
    for n in cov["cvar_pages_without_code"]:
        w(f"cvar page {n} has no registration in the mod source at {ref}",
          cov["page_files"]["cvar"][n])
    for n in cov["cmd_pages_without_code"]:
        w(f"command page {n} has no registration in the mod source at {ref}",
          cov["page_files"]["cmd"][n])
    for f in cov["pages_not_included"]:
        w(f"{f} is not included from any chapter in book/", f)
    for n in cov.get("etl_cvars_without_entry", []):
        w(f"ETLegacy server cvar {n} (mod {ref}) has no row in {APPENDIX_C}", APPENDIX_C)
    for n in cov.get("etl_entries_without_code", []):
        w(f"{APPENDIX_C} lists {n}, which the mod source at {ref} does not register", APPENDIX_C)
    for d in cov.get("etl_default_mismatch", []):
        w(f"default differs from the mod source at {ref}: {d}", APPENDIX_C)


# --------------------------------------------------------------------------
# AsciiDoc output
# --------------------------------------------------------------------------

def mono(value: str) -> str:
    """Inline literal that survives any characters a cvar default holds.

    `+...+` is AsciiDoc's literal monospace: no further substitutions, so
    ^-colour codes, asterisks etc. stay as typed. "|" still has to be
    escaped because it would end the table cell.
    """
    if value == "":
        return "_(empty)_"
    return "`+" + value.replace("|", "\\|") + "+`"


def write_adoc(cvars: list[Cvar], cmds: list[Command], cov: dict, repo: str,
               ref: str, sha: str, etl: dict[str, EtlCvar] | None = None,
               lang: str = "en") -> str:
    """The appendix as AsciiDoc; lang selects the prose (see TEXT)."""
    t = TEXT[lang]
    # Translate a computed English cell label for non-English editions.
    cell = (lambda v: v) if lang == "en" else (lambda v: CELL_DE.get(v, v))
    pages = cov["page_files"]
    blob = f"https://github.com/{repo}/blob/{ref}"
    short = sha[:7] if sha else ""
    today = _dt.date.today().isoformat()
    o: list[str] = []
    a = o.append

    a("// GENERATED FILE, DO NOT EDIT.")
    a(f"// Written by tools/gen_reference.py from {repo} at {ref} ({sha or 'unknown commit'}) on {today}.")
    a("// The hand-written explanations live in cvar/ and cmd/; this file only")
    a("// mirrors what the code registers. Regenerate with `make reference`.")
    a("[appendix]")
    a("[[generated-reference]]")
    a(f"= {t['title']}")
    a("")
    a(f":vg-ref-mod-tag: {ref}")
    a("")
    commit = t["commit_fmt"].format(short=short) if short else ""
    a(t["intro_fmt"].format(ref=ref, commit=commit))
    a("")
    a(t["manual_note"])
    a("")
    a("[[generated-reference-cvars]]")
    a(f"== {t['cvars']}")
    a("")
    a(t["cvars_count_fmt"].format(n=len(cvars), ref=ref)
      + (t["cvars_fun"] if "vg_fun" in pages["cvar"] else ""))
    a("")
    a('[cols="5,2,4,3,3",options="header",frame=all,grid=all]')
    a("|===")
    a(t["cvar_head"])
    for c in cvars:
        flags = " ".join(f"`{f}`" for f in c.flags) or t["none"]
        mods = ", ".join(sorted({cell(module_of(l.path)) for l in c.locations}))
        if c.kind == "fun":
            mods += " +\n" + t["fun_sub"]
        man = f"<<cvar.{c.name}>>" if c.name in pages["cvar"] else t["undocumented"]
        a(f"| `{c.name}` | {mono(c.default)} | {flags} | {mods} | {man}")
    a("|===")
    a("")
    a("[[generated-reference-commands]]")
    a(f"== {t['commands']}")
    a("")
    if cmds:
        a('[cols="3,3,4,3",options="header",frame=all,grid=all]')
        a("|===")
        a(t["cmd_head"])
        for c in cmds:
            man = f"<<cmd.{c.name}>>" if c.name in pages["cmd"] else t["undocumented"]
            h = f"`{c.handler}`" if c.handler else t["by_name"]
            a(f"| `{c.name}` | {cell(c.kind)} | {h} | {man}")
        a("|===")
    else:
        a(t["no_commands"])
    a("")
    if cov.get("appendix_c") and etl:
        # ETLegacy server cvars, only when the docs tree has Appendix C
        # (the links below point there; see the module docstring).
        rows = {n.lower(): n for n in cov["etl_rows"]}
        scope = sorted((c for c in etl.values() if etl_in_scope(c)), key=lambda c: c.name.lower())
        a("[[generated-reference-etl]]")
        a(f"== {t['etl']}")
        a("")
        a(t["etl_intro_fmt"].format(n=len(scope), ref=ref))
        a("")
        a('[cols="5,3,4,4,3",options="header",frame=all,grid=all]')
        a("|===")
        a(t["etl_head"])
        for c in scope:
            flags = " ".join(f"`{f}`" for f in c.flags) or t["none"]
            # No backslash inside the f-string expression: that is a syntax
            # error before Python 3.12, and CI may run an older python3.
            raw = c.default.replace("|", "\\|")
            default = mono(c.default) if c.resolved else f"`{raw}` {t['expression']}"
            doc = rows.get(c.name.lower())
            man = f"<<etl-cvar.{doc}>>" if doc else t["undocumented"]
            a(f"| `{c.name}` | {default} | {flags} | "
              f"link:{blob}/{c.location.path}#L{c.location.line}[`{c.location.path.rsplit('/', 1)[-1]}`] | {man}")
        a("|===")
        a("")
    a("[[generated-reference-source-notes]]")
    a(f"== {t['notes']}")
    a("")
    a(t["notes_intro"])
    a("")
    for item, label in ([(c, t["label_cvar"]) for c in cvars]
                        + [(c, t["label_command"]) for c in cmds]):
        a(f".`{item.name}` ({label})")
        a("[%collapsible]")
        a("====")
        for l in item.locations:
            a(f"link:{blob}/{l.path}#L{l.line}[`{l.path}:{l.line}`]")
            a("")
            if l.comment:
                # A literal block needs no escaping; only a line that is
                # exactly the delimiter would end it early.
                a("....")
                a(l.comment.replace("\n....\n", "\n. . . .\n"))
                a("....")
            else:
                a(t["no_comment"])
            a("")
        a("====")
        a("")
    return "\n".join(o).rstrip() + "\n"


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    here = Path(__file__).resolve().parent.parent
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--src", type=Path, help="local checkout of the mod")
    g.add_argument("--tag", help="mod git ref to download (tag/branch/sha)")
    g.add_argument("--latest", action="store_true", help="newest published mod release")
    ap.add_argument("--ref-name", help="label for --src builds (default: 'local')")
    ap.add_argument("--repo", default=DEFAULT_REPO)
    ap.add_argument("--docs", type=Path, default=here, help="docs repo root")
    ap.add_argument("--out", type=Path, default=here / "build/generated/reference.adoc")
    ap.add_argument("--json", type=Path, help="also write cvars/commands/coverage as JSON")
    # The German edition (book-de/) includes its own copy of the appendix.
    # Written from the same extraction in the same run, so both editions
    # always show the same mod release and no second download is needed.
    ap.add_argument("--out-de", type=Path, help="also write the appendix with German headings")
    ap.add_argument("--github-annotations", action="store_true")
    args = ap.parse_args(argv)

    try:
        if args.src:
            files, ref, sha = read_checkout(args.src), args.ref_name or "local", ""
        else:
            ref = latest_release_tag(args.repo) if args.latest else args.tag
            files, sha = fetch_tarball(args.repo, ref)
    except (urllib.error.URLError, KeyError, tarfile.TarError) as exc:
        print(f"error: could not get the mod source: {exc}", file=sys.stderr)
        return 2

    cvars, cmds = extract(files)
    # A parser that silently finds nothing would publish an empty appendix
    # and report every page as stale; fail loudly instead.
    if not files or not cvars:
        print(f"error: no VanguardMod cvars found in {len(files)} source files at {ref}; "
              "has the registration pattern changed?", file=sys.stderr)
        return 3

    etl = extract_etl(files)
    cov = coverage(cvars, cmds, args.docs, etl, files)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(write_adoc(cvars, cmds, cov, args.repo, ref, sha, etl), encoding="utf-8")
    if args.out_de:
        args.out_de.parent.mkdir(parents=True, exist_ok=True)
        args.out_de.write_text(write_adoc(cvars, cmds, cov, args.repo, ref, sha, etl, lang="de"),
                               encoding="utf-8")
    if args.json:
        # Same data as the appendix, for tools (the website bundle ships it
        # as reference.json so the site can use it without parsing HTML).
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps({
            "repo": args.repo, "mod_ref": ref, "commit": sha,
            "cvars": [{"name": c.name, "default": c.default, "flags": c.flags,
                       "fun_mode": c.kind == "fun",
                       "modules": sorted({module_of(l.path) for l in c.locations}),
                       "documented": c.name in cov["page_files"]["cvar"],
                       "sources": [dataclasses.asdict(l) for l in c.locations]} for c in cvars],
            "commands": [{"name": c.name, "handler": c.handler, "typed_at": c.kind,
                          "documented": c.name in cov["page_files"]["cmd"],
                          "sources": [dataclasses.asdict(l) for l in c.locations]} for c in cmds],
            "etl_cvars": [{"name": c.name, "default": c.default, "resolved": c.resolved,
                           "flags": c.flags, "in_appendix_c_scope": etl_in_scope(c),
                           "source": dataclasses.asdict(c.location)}
                          for c in sorted(etl.values(), key=lambda c: c.name.lower())],
            "coverage": {k: v for k, v in cov.items() if k not in ("page_files", "etl_rows")},
        }, indent=2) + "\n", encoding="utf-8")

    # Human-readable summary on stderr so stdout stays clean for annotations.
    say = lambda s: print(s, file=sys.stderr)  # noqa: E731
    say(f"mod {args.repo}@{ref} {sha[:7]}: {len(cvars)} cvars, {len(cmds)} commands -> {args.out}")
    for key, title in [("cvars_without_page", "cvars without a cvar/ page"),
                       ("cvar_pages_without_code", "cvar/ pages without code"),
                       ("cmds_without_page", "commands without a cmd/ page"),
                       ("cmd_pages_without_code", "cmd/ pages without code"),
                       ("pages_not_included", "pages not included in the book"),
                       ("etl_cvars_without_entry", "ETLegacy server cvars without an Appendix C row"),
                       ("etl_entries_without_code", "Appendix C rows without code"),
                       ("etl_default_mismatch", "Appendix C defaults that differ from the source")]:
        say(f"  {title}: {', '.join(cov[key]) or 'none'}")
    if args.github_annotations:
        annotate(cov, cvars, cmds, ref)
    return 0  # coverage gaps are warnings, never a failure


if __name__ == "__main__":
    sys.exit(main())
