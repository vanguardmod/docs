#!/usr/bin/env python3
"""Unit tests for the release-build check of tools/gen_reference.py.

Why these tests exist: Appendix C once described lua_modules, g_skillRating
and friends as working, although VanguardMod release builds compile them
out. The generator now derives which ETLegacy cvars a release build lacks
from the #ifdefs in g_cvars.c and the CMake flags of the release
workflows. That derivation is text parsing of YAML/CMake/C (stdlib only),
so a quiet regression would silently drop the warnings again. The tests
feed small, hand-written snippets shaped like the real mod files and check
the result; they need no network and no mod checkout.

Run: python3 -m unittest discover -s tools -p 'test_*.py'
(`make check` and the CI "Check editions" job run them.)
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_reference as g  # noqa: E402

# Shaped like src/game/g_cvars.c: rows inside #ifdef blocks, a nested
# block, an #else branch and a macro nothing defines (ALLOW_GSYNC).
G_CVARS = """\
static cvarTable_t gameCvarTable[] = {
	{ &g_always, "g_always", "1", 0, 0, qfalse, qfalse },
#ifdef FEATURE_LUA
	{ &lua_modules, "lua_modules", "", 0, 0, qfalse, qfalse },
#endif
#ifdef FEATURE_OMNIBOT
	{ &g_OmniBotPath, "omnibot_path", "x", 0, 0, qfalse, qfalse },
#ifdef ETLEGACY_DEBUG
	{ &g_allowBotSwap, "g_allowBotSwap", "0", 0, 0, qfalse, qfalse },
#endif
#endif
#ifdef FEATURE_MULTIVIEW
	{ &g_multiview, "g_multiview", "0", 0, 0, qfalse, qfalse },
#else
	{ &g_nomultiview, "g_nomultiview", "0", 0, 0, qfalse, qfalse },
#endif
#ifdef ALLOW_GSYNC
	{ &g_synchronousClients, "g_synchronousClients", "0", 0, 0, qfalse, qfalse },
#endif
	{ &g_xpSaver, "g_xpSaver", "0", 0, 0, qfalse, qfalse },
};
"""

# Shaped like src/db/db_sqlite3.c (engine registration).
DB_C = 'void DB_Init(void) { db_mode = Cvar_Get("db_mode", "2", CVAR_ARCHIVE); }\n'

CMAKE = """\
option(FEATURE_MULTIVIEW		"Enable multiview support (mod)"		ON)
option(FEATURE_DBMS				"Enable dbms support (sqlite3)"		ON)
cmake_dependent_option(FEATURE_LUA		"Enable Lua support (mod)"	ON "BUILD_SERVER_MOD" OFF)
cmake_dependent_option(FEATURE_RATING	"Enable skill rating (mod)"	ON "FEATURE_DBMS" OFF)
cmake_dependent_option(FEATURE_OMNIBOT	"Enable Omni-bot (mod)"		ON "( NOT MINGW AND WIN32 ) OR FORCE_OMNIBOT" OFF)
"""

# Shaped like .github/workflows/build-all.yml: a matrix job whose cmake
# call splices in matrix.cmake_args, and a packaging job without matrix.
BUILD_ALL = """\
jobs:
  build:
    strategy:
      matrix:
        include:
          - platform: linux-i386
            runner: ubuntu-22.04
            cmake_args: -DCROSS_COMPILE32=ON -DFEATURE_OMNIBOT=ON
          - platform: linux-armv7
            runner: ubuntu-22.04
            cmake_args: -DCROSS_COMPILE32=OFF -DFEATURE_OMNIBOT=OFF
    steps:
      - name: Configure
        run: |
          cmake -B build-mod \\
            ${{ matrix.cmake_args }} \\
            -DBUILD_MOD=ON -DFEATURE_LUA=OFF \\
            -DFEATURE_DBMS=OFF -DFEATURE_RATING=OFF
  package:
    steps:
      - run: |
          cmake -B build \\
            -DFEATURE_OMNIBOT=ON \\
            -DBUILD_MOD=ON -DFEATURE_LUA=OFF \\
            -DFEATURE_DBMS=OFF -DFEATURE_RATING=OFF
"""

BUILD_MACOS = """\
      - run: |
          cmake -B build-mod \\
            '-DCMAKE_OSX_ARCHITECTURES=x86_64;arm64' \\
            -DFEATURE_OMNIBOT=ON -DFORCE_OMNIBOT=ON \\
            -DFEATURE_LUA=OFF -DFEATURE_DBMS=OFF -DFEATURE_RATING=OFF
"""


# Shaped like the v0.15.0 stub: comment header, include, body only
# without FEATURE_DBMS (the real g_xp_saver.c is #ifdef FEATURE_DBMS).
GUARDED_STUB = """\
/*
 * g_xp_saver_stub.c - only used without FEATURE_DBMS.
 */
#include "g_local.h"

#ifndef FEATURE_DBMS
void G_XPSaver_Load(gclient_t *cl)  { (void)cl; }
#endif
"""

# v0.15.0 registers the mod's own database file in the game cvar table.
OWN_DB_ROW = '\t{ &vg_progressdb, "vg_progressdb", "vg_progress.db", 0, 0, qfalse, qfalse },\n};\n'


def sources(stub: bool = True, guarded: bool = False, own_db: bool = False) -> dict[str, str]:
    cvars = G_CVARS.replace("};\n", OWN_DB_ROW) if own_db else G_CVARS
    files = {"src/game/g_cvars.c": cvars, "src/db/db_sqlite3.c": DB_C}
    if stub:
        files["src/game/g_xp_saver_stub.c"] = (GUARDED_STUB if guarded else
                                               "void G_XPSaver_Load(gclient_t *cl) { }\n")
    return files


def build_files() -> dict[str, str]:
    return {"CMakeLists.txt": CMAKE,
            ".github/workflows/build-all.yml": BUILD_ALL,
            ".github/workflows/build-macos.yml": BUILD_MACOS,
            # Not a release workflow: must not add a leg.
            ".github/workflows/ci.yml": "cmake -B x -DFEATURE_LUA=ON\n"}


def statuses(stub: bool = True, build: dict[str, str] | None = None,
             guarded: bool = False, own_db: bool = False) -> dict[str, g.Release]:
    src = sources(stub, guarded, own_db)
    etl = g.extract_etl(src)
    ctx = g.build_context(build_files() if build is None else build, src)
    return {n: g.release_status(c, ctx) for n, c in etl.items()}


class GuardTests(unittest.TestCase):
    def test_nesting_and_else(self):
        lines = G_CVARS.split("\n")
        guards = g.preprocessor_guards(G_CVARS)
        at = {ln.split('"')[1]: guards[i] for i, ln in enumerate(lines) if '"' in ln}
        self.assertEqual(at["g_always"], ())
        self.assertEqual(at["lua_modules"], (("FEATURE_LUA", True),))
        self.assertEqual(at["g_allowBotSwap"], (("FEATURE_OMNIBOT", True), ("ETLEGACY_DEBUG", True)))
        self.assertEqual(at["g_nomultiview"], (("FEATURE_MULTIVIEW", False),))

    def test_unknown_if_expression_counts_as_built(self):
        guards = g.preprocessor_guards("#if X > 2\nrow\n#endif\n")
        self.assertEqual(guards[1], (("?", True),))


class LegTests(unittest.TestCase):
    def test_matrix_and_plain_legs(self):
        legs = g.release_legs(build_files())
        self.assertEqual([l for l, _ in legs], ["linux-i386", "linux-armv7", "linux-x86_64", "macos"])
        flags = dict(legs)
        self.assertEqual(flags["linux-armv7"]["FEATURE_OMNIBOT"], "OFF")
        self.assertEqual(flags["linux-i386"]["FEATURE_LUA"], "OFF")
        self.assertEqual(flags["macos"]["CMAKE_OSX_ARCHITECTURES"], "x86_64;arm64")


class StatusTests(unittest.TestCase):
    def test_statuses(self):
        r = statuses()
        self.assertEqual(r["g_always"].status, "yes")
        self.assertEqual(r["lua_modules"].status, "unavailable")       # -DFEATURE_LUA=OFF everywhere
        self.assertEqual(r["omnibot_path"].status, "partial")          # off on armv7 only
        self.assertEqual(r["omnibot_path"].missing_on, ["linux-armv7"])
        self.assertEqual(r["g_allowBotSwap"].status, "unavailable")    # debug-only macro
        self.assertEqual(r["g_multiview"].status, "yes")               # option default ON
        self.assertEqual(r["g_nomultiview"].status, "unavailable")     # #else branch
        self.assertEqual(r["g_synchronousClients"].status, "unavailable")  # never defined
        self.assertEqual(r["g_xpSaver"].status, "no_effect")           # stub file present
        self.assertEqual(r["db_mode"].status, "no_effect")             # FEATURE_DBMS off everywhere

    def test_stub_rule_follows_the_stub_file(self):
        self.assertEqual(statuses(stub=False)["g_xpSaver"].status, "yes")

    def test_dbms_on_somewhere_means_db_cvars_work(self):
        b = build_files()
        b[".github/workflows/build-macos.yml"] = BUILD_MACOS.replace("-DFEATURE_DBMS=OFF", "-DFEATURE_DBMS=ON")
        self.assertEqual(statuses(build=b)["db_mode"].status, "yes")

    def test_guarded_stub_follows_feature_dbms(self):
        # v0.15.0 layout: stub body under #ifndef FEATURE_DBMS. With DBMS
        # off on every leg it is still the stub that runs ...
        self.assertEqual(g.stub_guard(GUARDED_STUB), "FEATURE_DBMS")
        r = statuses(guarded=True)
        self.assertEqual(r["g_xpSaver"].status, "no_effect")
        self.assertIn("FEATURE_DBMS=OFF", r["g_xpSaver"].reason)
        # ... with DBMS on in a release leg the real saver is compiled.
        b = build_files()
        b[".github/workflows/build-macos.yml"] = BUILD_MACOS.replace("-DFEATURE_DBMS=OFF", "-DFEATURE_DBMS=ON")
        self.assertEqual(statuses(build=b, guarded=True)["g_xpSaver"].status, "yes")
        # An unguarded (pre-v0.15.0) stub keeps "no effect" even then.
        self.assertEqual(statuses(build=b)["g_xpSaver"].status, "no_effect")

    def test_own_database_keeps_db_cvars_without_effect(self):
        b = build_files()
        b[".github/workflows/build-macos.yml"] = BUILD_MACOS.replace("-DFEATURE_DBMS=OFF", "-DFEATURE_DBMS=ON")
        r = statuses(build=b, guarded=True, own_db=True)
        self.assertEqual(r["db_mode"].status, "no_effect")
        self.assertIn("vg_progressdb", r["db_mode"].reason)
        self.assertEqual(r["g_xpSaver"].status, "yes")

    def test_no_workflows_means_no_claims(self):
        r = statuses(build={"CMakeLists.txt": CMAKE})
        self.assertTrue(all(x.status == "yes" for x in r.values()))


class MarkTests(unittest.TestCase):
    def test_unmarked_and_stale_rows(self):
        src = sources()
        etl = g.extract_etl(src)
        rel = {n: g.release_status(c, g.build_context(build_files(), src)) for n, c in etl.items()}
        with tempfile.TemporaryDirectory() as d:
            docs = Path(d)
            (docs / "book").mkdir()
            (docs / "book-de").mkdir()
            (docs / g.APPENDIX_C_EDITIONS["en"]).write_text(
                "| [[etl-cvar.lua_modules]]`lua_modules` | _(empty)_ | "
                "*Not available in {vg-name} release builds* (built without Lua). Lua.\n"
                "| [[etl-cvar.omnibot_path]]`omnibot_path` | `+x+` | Folder.\n"
                "| [[etl-cvar.g_always]]`g_always` | `+1+` | "
                "*No effect in {vg-name} release builds* oops.\n", encoding="utf-8")
            (docs / g.APPENDIX_C_EDITIONS["de"]).write_text(
                "| [[etl-cvar.lua_modules]]`lua_modules` | _(leer)_ | "
                "*In {vg-name}-Release-Builds nicht verfügbar* (ohne Lua gebaut).\n",
                encoding="utf-8")
            unmarked, stale = g.release_marks(etl, rel, docs)
        self.assertEqual(len(unmarked), 1)
        self.assertIn("omnibot_path", unmarked[0])
        self.assertIn("for linux-armv7", unmarked[0])
        self.assertEqual(len(stale), 1)
        self.assertIn("g_always", stale[0])


if __name__ == "__main__":
    unittest.main()
