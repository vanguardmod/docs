# VanguardMod Manual

[![CI](https://github.com/vanguardmod/docs/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/vanguardmod/docs/actions/workflows/ci.yml)
[![Release](https://github.com/vanguardmod/docs/actions/workflows/release.yml/badge.svg)](https://github.com/vanguardmod/docs/actions/workflows/release.yml)

Source of the manual for [VanguardMod](https://github.com/vanguardmod/vanguard),
the competitive Wolfenstein: Enemy Territory mod for ETLegacy. It is
written for server admins and players: installation, server
administration, the multi-region hitbox, cup vs. fun mode, every cvar
and command, WolfGuard (bans and appeals), migrating from other mods and
your vanguardmod.com account and clan.

Written in [AsciiDoc](https://asciidoc.org/), rendered to PDF with
asciidoctor-pdf and to a single HTML file with Asciidoctor.

The manual comes in two editions: **English** (`book/`, the original)
and **German** (`book-de/`, a full translation). See [Editions](#editions).

## Status

<!-- Update with every release: it showed v0.7.1 until v0.9.0. -->
- **Latest release: [v0.11.0](https://github.com/vanguardmod/docs/releases/tag/v0.11.0)**
  (2026-12-06, describes mod v0.15.x), English and German:
  `vanguardmod-manual-v0.11.0.pdf`/`.html` and
  `vanguardmod-manual-v0.11.0-de.pdf`/`-de.html` (plus web bundles).
- Changes since then: see `[Unreleased]` in [`CHANGELOG.md`](CHANGELOG.md).
- Cross-repo plan and progress: [`ROADMAP.md`](ROADMAP.md).

## Get the manual

Download the PDF or HTML from
[GitHub Releases](https://github.com/vanguardmod/docs/releases).
<!-- Since vanguard PR #41 the mod's SERVER zip bundles the English PDF
     under manual/ (version pinned in vanguard/docs/MANUAL_VERSION); the
     client zip does not. -->
The mod's server zip bundles the PDF, English and German (under `manual/`);
otherwise get it here or, once it is live, from the downloads page on
[vanguardmod.com](https://vanguardmod.com) (the site still shows "coming soon").

## Building locally

Requirements: Ruby >= 3.0 and Bundler (CI uses Ruby 3.2).

    bin/setup     # once: installs the gems into vendor/bundle (no sudo)
    make pdf      # -> build/vanguardmod-manual.pdf
    make html     # -> build/vanguardmod-manual.html
    make pdf-de   # German edition -> build/vanguardmod-manual-de.pdf
    make html-de  # German edition -> build/vanguardmod-manual-de.html
    make          # pdf + html of both editions
    make check    # English and German editions in sync (files, ids)
    make reference  # Appendix B from the latest mod release (needs network;
                    # MOD_TAG=v0.7.4 for a given tag)
    make web      # -> build/vanguardmod-manual-<version>-web.zip
    make web-de   # -> build/vanguardmod-manual-<version>-de-web.zip
    make watch    # rebuild the PDF on every change (needs entr)
    make clean

Without `make reference` the book contains a short placeholder for
Appendix B, so offline builds still work. Run `make reference` before
`make pdf`/`html`/`web` to get the real tables; the targets pick the
generated file up automatically.

The version printed in the manual comes from `git describe --tags`;
override it with `make pdf VERSION=0.5.0`.

## Repository layout

    book/
      master.adoc                entry point, includes everything below
      attributes.adoc            branding constants (name, version, URLs)
      01-intro.adoc … 10-website.adoc
                                 chapters: intro, installation, server admin,
                                 multi-region hitbox, cup vs fun mode, cvars,
                                 commands, WolfGuard, migration, website
                                 (account and clans)
      appendix-a-server-tools.adoc
                                 appendix A: the config builder (server-tools repo)
      appendix-b-generated-reference-stub.adoc
                                 offline placeholder for appendix B (generated)
      appendix-c-etl-server-cvars.adoc
                                 appendix C: ETLegacy server cvars
    book-de/     German edition: same file names and section ids as book/
    cvar/        one page per cvar, included from book/06-cvars.adoc
    cmd/         one page per console command, included from book/07-commands.adoc
    cvar-de/ cmd-de/
                 German pages (same names and ids), included from book-de/
    images/      figures (book sets :imagesdir: to this folder)
    theme/       asciidoctor-pdf theme (VanguardMod branding)
    bin/setup    one-time Bundler setup
    tools/gen_reference.py
                 generates Appendix B + coverage report from the mod source
    tools/web_bundle.rb
                 builds the website bundle (chapter fragments, manifest, search index;
                 --lang de for the German edition)
    tools/test_gen_reference.py
                 unit tests of the generator's release-build check (`make check`)
    tools/check_editions.py
                 fails when book/ and book-de/ differ in files or section ids
    CHANGELOG.md manual changelog (Keep a Changelog), also the release text
    CONTRIBUTING.md, CONTRIBUTING.de.md
                 how to contribute (English / German)
    ROADMAP.md   roadmap across all vanguardmod repositories

## Editions

English (`book/`) is the source of truth; German (`book-de/`) is a full
parallel edition. Rules:

- **Every change updates EN and DE** in the same pull request: a change
  to `book/X.adoc` comes with the matching German text in `book-de/X.adoc`.
- Both trees have the **same file names** and the **same section ids**
  (ids are URLs on the website and xref targets). Every heading has an
  explicit id; the English auto ids (`_about_this_manual`) were frozen as
  explicit ids when the German edition was added, so no URL changed.
- `tools/check_editions.py` (`make check`, first step of CI and the
  release) fails when a file exists in only one tree (`book`/`book-de`,
  `cvar`/`cvar-de`, `cmd`/`cmd-de`), when the explicit ids of a file pair
  differ, when a heading has no explicit id, when the Appendix C rows
  of the two editions differ (cvar or default), or when a reference
  anchor lacks its name as reftext (see below).
- German style: du-form; cvar/command names, code, console output, file
  names and URLs unchanged; ET terms like Map, Spawn, Warmup, Cup,
  Fun-Mode stay. `.adoc` comments stay English.
- Captions (Kapitel, Anhang, Abbildung, Tabelle, Hinweis, Tipp, Warnung,
  Inhaltsverzeichnis) come from Asciidoctor's German locale attributes,
  set in `book-de/master.adoc`. The PDF theme is shared.

Why a sibling `book-de/` and not `book/de/`: the chapters' relative paths
(`../images`, `../cvar`, `../cmd`) stay identical in both editions, the
file pairing is a plain name match, and the web-bundle workflow exports it
like `book/`.

| | English | German |
|---|---|---|
| Local build | `build/vanguardmod-manual.{pdf,html}` | `build/vanguardmod-manual-de.{pdf,html}` |
| Web bundle | `build/vanguardmod-manual-<v>-web.zip` | `build/vanguardmod-manual-<v>-de-web.zip` |
| Release assets | `vanguardmod-manual-vX.Y.Z.{pdf,html}`, `-web.zip` | `vanguardmod-manual-vX.Y.Z-de.{pdf,html}`, `-de-web.zip` |
| Bundle manifest | `"lang": "en"` | `"lang": "de"`, labels "Kapitel n" / "Anhang X" |

**Phase 1 (done):** all chapter prose, the preface and Appendix A are
German. Appendix B is generated with German headings
(`gen_reference.py --out-de`, written by `make reference` next to the
English file).

**Phase 2 (reference pages done):** `cvar-de/` and `cmd-de/` hold the
German cvar and command pages, with the same file names and ids as
`cvar/` and `cmd/`; German chapters 6 and 7 include them. Every heading
inside the pages has an explicit id with exactly the value Asciidoctor
generated before (`[[_see_also_7]]`), so no URL changed and a translated
title cannot change it. The check requires every English page to have a
German counterpart with the same ids: **a new or changed page in `cvar/`
or `cmd/` comes with its `cvar-de/` / `cmd-de/` translation in the same
pull request.** Header labels in the German pages: Standardwert, Typ,
Flags, Herkunft, Seit, Im Cup-Mode, Wertebereich, Bereich (commands:
Berechtigung, Aufruf, Seit, Bereich).

**Phase 2 (Appendix C done):** `book-de/appendix-c-etl-server-cvars.adoc`
has its own translated tables. `tools/gen_reference.py` reads and checks
only the English file against the mod source, so change a row there
first and mirror it in German: `tools/check_editions.py` fails when an
English row (cvar) is missing in German, when its default differs (only
`_(empty)_` may read `_(leer)_`), or when a German row has no English one.

**Ids in new cvar/cmd pages:** every heading needs an explicit id (the
check fails otherwise). Copying the old auto style would collide, so
name sub-section ids after the page: `[[vg_fun_goomba-examples]]`,
`[[vg_fun_goomba-see-also]]`. Do not start them with `cvar.`/`cmd.`:
`tools/gen_reference.py` reads every `[[cvar.NAME` as a page anchor.

**Reference anchors carry their name as reftext:** the page anchor is
``[[cvar.NAME,`NAME`]]`` (``[[cmd.NAME,`NAME`]]`` for commands), an
Appendix C row starts ``| [[etl-cvar.NAME,`NAME`]]`NAME` |``. The books
set `:xrefstyle: short`, so without the reftext a bare `<<cvar.NAME>>`
renders as "Section 6.3.117" / "Abschnitt 6.3.117" (and a bare
`<<etl-cvar.NAME>>` as `[etl-cvar.NAME]`). With it, write references
bare, `<<cvar.NAME>>`: they show the name in monospace in every output
and both languages, also in the generated Appendix B. Chapter and
section xrefs keep the numbered short style. `make check` fails on an
anchor without the reftext.

## Generated reference (Appendix B)

`tools/gen_reference.py` (Python, stdlib only) downloads the source of the
latest **published** mod release (`gh api repos/vanguardmod/vanguard/releases/latest`;
drafts are ignored) as a tarball and extracts every VanguardMod cvar and
console command:

- `trap_Cvar_Register(...)`, `vg_Fun_RegisterCvar(...)` and the cvar tables
  in `g_cvars.c` / `cg_cvars.c` / `ui_cvars.c`; a default written as a
  string macro (`#define NAME "..."`, e.g. `wg_appeal_url`) is resolved;
- command tables (`g_svcmds.c`, `g_cmds.c`, `cg_consolecmds.c`) and
  `trap_AddCommand(...)`, plus the console commands the WolfGuard bridge
  handles itself in `wg_bridge.c` (e.g. `wg_denycache`, only present
  while `wg_bridge` is set);
- only names that are VanguardMod's by convention (`vanguard_*`, `vg_*`,
  `wg_*`, `*vanguard*`), not the inherited ETLegacy ones;
- the comment above each registration (or above the command handler).

It writes `build/generated/reference.adoc` (the appendix) and
`reference.json`, and prints a **coverage report**: code cvars/commands
without a page in `cvar/` / `cmd/`, pages without code, pages that no
chapter includes. CI, the release and the web-bundle workflow show these as
warning annotations; they never fail a build. Run it against a local mod
checkout with `tools/gen_reference.py --src ../vanguard`.

**Release-build check.** VanguardMod release builds may switch optional
ETLegacy game features off (up to mod v0.14.x `FEATURE_LUA`,
`FEATURE_DBMS`, `FEATURE_RATING`, `FEATURE_PRESTIGE`; no Omni-bot on
linux-armv7), so some ETLegacy cvars do not exist on a VanguardMod server
or do nothing.
The generator derives this, without a hand list of cvar names, from the
`#ifdef` nesting in `src/game/g_cvars.c` and the `-D` flags of every
`cmake -B` call in the release workflows (`build-all.yml` including its
matrix, `build-macos.yml`) plus the CMake option defaults. Two "no
effect" rules are written down in the code with their reason: the XP
saver stub (`g_xp_saver_stub.c`; since mod v0.15.0 its body is
`#ifndef FEATURE_DBMS`, so it only counts on legs without that flag) and
the engine database cvars (`db_*`) while `FEATURE_DBMS` is off or while
the mod keeps its own database (the `vg_progressdb` cvar exists, v0.15.0
and later). Appendix C rows of such cvars must start
with the phrase from `RELEASE_MARK` in both editions
(`Not available in {vg-name} release builds` /
`In {vg-name}-Release-Builds nicht verfügbar`, `No effect …` /
`… ohne Wirkung`, or the linux-armv7 variant); a missing or stale phrase is a coverage warning. Appendix B
marks the same cvars in its ETLegacy table. Tests:
`python3 -m unittest discover -s tools -p 'test_*.py'` (part of
`make check`).

## Website bundle (vanguardmod.com/docs)

The manual is shown on the website under `/{locale}/docs`. The website does
not run Asciidoctor; it downloads a bundle from the latest published docs
release (artisan `docs:sync`, hourly) and renders it in its own layout.

`make web` (`tools/web_bundle.rb`, Asciidoctor API) builds
`build/vanguardmod-manual-<version>-web.zip`:

| File | Content |
|------|---------|
| `manifest.json` | `schema`, `version`, `mod` (tag/commit of the generated reference), `pdf` (release asset URL), ordered `chapters` (slug, title, label, prev/next, level-2/3 anchors) and an `anchors` map anchor -> chapter |
| `chapters/<slug>.html` | body-only HTML of one chapter (no `<html>`/`<head>`, no scripts); links into other chapters are rewritten to `<slug>#<anchor>` |
| `search-index.json` | one entry per section: chapter, anchor, title, plain text |
| `reference.json` | the generated cvar/command data |
| `images/` | only the figures the chapters reference |

Chapter slugs are the chapter ids (`installation`, `cvars`, ...) and anchors
are the AsciiDoc ids (`cvar.vg_fun`), so URLs stay stable as long as the
ids do.

**When it is rebuilt**

- On a docs release tag: `release.yml` attaches the bundle next to the PDF
  and HTML.
- When the mod releases: `web-bundle.yml` runs daily (04:23 UTC) and on
  demand (*Actions -> Web bundle -> Run workflow*, optional `docs_tag`,
  `force`). It compares the latest mod release with the mod tag in the
  bundle attached to the latest published docs release and, if they differ,
  rebuilds bundle, PDF and HTML of that release with the current tooling and
  replaces the three assets (`gh release upload --clobber`; six for releases
  with a German edition). The release
  text and tag stay as they are. So the published manual's Appendix B always
  matches the latest mod release within a day.
- Instant instead of daily (owner decision, needs a secret): create a
  fine-grained token with *Contents: read and write* on `vanguardmod/docs`,
  store it as `DOCS_DISPATCH_TOKEN` in `vanguardmod/vanguard`, and add this
  step at the end of the mod's release workflow:

      - name: Tell the docs to rebuild
        env:
          GH_TOKEN: ${{ secrets.DOCS_DISPATCH_TOKEN }}
        run: gh api repos/vanguardmod/docs/dispatches -f event_type=mod-release

  `web-bundle.yml` already listens for `repository_dispatch` type
  `mod-release`. Note that a draft mod release is not "latest" yet; the
  dispatch should run after the release is published.

## Releases

Manual versions are **independent of mod versions** (semver; each
changelog entry names the mod version it describes where that matters).

1. Every change to `book/`, `cvar/`, `cmd/`, the theme or the build adds a
   line under `## [Unreleased]` in `CHANGELOG.md`.
2. To release: rename `[Unreleased]` to `[X.Y.Z] — YYYY-MM-DD`, add a new
   empty `[Unreleased]`, update the compare links at the bottom, merge,
   then push the tag `vX.Y.Z`.
3. The tag runs [`release.yml`](.github/workflows/release.yml): it checks
   the editions, generates Appendix B from the latest mod release, builds
   PDF + HTML + web bundle of both editions, attaches them as
   `vanguardmod-manual-vX.Y.Z.{pdf,html}`, `vanguardmod-manual-vX.Y.Z-web.zip`
   and the German `vanguardmod-manual-vX.Y.Z-de.{pdf,html}`,
   `vanguardmod-manual-vX.Y.Z-de-web.zip`
   and uses the matching CHANGELOG section as the release text. It
   **fails** if that section is missing. The release is created as a
   **draft**; publish it on GitHub after checking it.

[`ci.yml`](.github/workflows/ci.yml) checks the editions, generates the
reference (coverage warnings), builds PDF, HTML and the web bundle of both
editions on every pull request and
every push to `main` and keeps them as 14-day artifacts. The website only
picks up **published** releases: the draft from step 3 becomes visible on
vanguardmod.com/docs within an hour of publishing it.

## Contributing

Start with [`CONTRIBUTING.md`](CONTRIBUTING.md) (Deutsch:
[`CONTRIBUTING.de.md`](CONTRIBUTING.de.md)): build and check, the
editions rule and the changelog rule. Rules shared by all VanguardMod
repositories (workflow, Conventional Commits, security reports):
[organisation guide](https://github.com/vanguardmod/.github/blob/main/CONTRIBUTING.md).
What changed: [`CHANGELOG.md`](CHANGELOG.md). In short:

- One cvar = one file in `cvar/`, one command = one file in `cmd/`;
  include new pages from `book/06-cvars.adoc` / `book/07-commands.adoc`
  and the same place in `book-de/`.
- Every chapter change in `book/` gets the German counterpart in
  `book-de/` in the same PR (see [Editions](#editions)).
- Cross-references: `<<anchor-id,Display Text>>`; references to a cvar or
  command page stay bare, `<<cvar.NAME>>` / `<<cmd.NAME>>`, because the
  page anchor carries the name as reftext (see [Editions](#editions)).
- Never hardcode the mod name, version or URLs; use the attributes from
  `book/attributes.adoc` (e.g. `{vg-name}`, `{vg-website}`).

## Project repositories

<!-- Keep this table identical in every public VanguardMod README
     (vanguard, docs, server-tools, media, pterodactyl, org profile);
     only public repositories, the website and the manual. -->

| Repo | What |
|---|---|
| [vanguardmod/vanguard](https://github.com/vanguardmod/vanguard) | The mod. GPL-3.0-or-later. Releases: <https://github.com/vanguardmod/vanguard/releases> |
| [vanguardmod/docs](https://github.com/vanguardmod/docs) | The manual, English and German (AsciiDoc → PDF/HTML; this repository). Releases: <https://github.com/vanguardmod/docs/releases> |
| [vanguardmod/server-tools](https://github.com/vanguardmod/server-tools) | Tools for server operators: the config builder (GUI + CLI for `server.cfg`), the updater `vanguard-update`, the stats-shipper (finished matches to vanguardmod.com) and the configuration of the official servers |
| [vanguardmod/pterodactyl](https://github.com/vanguardmod/pterodactyl) | Pterodactyl egg and Docker image (`ghcr.io/vanguardmod/gameserver`) for VanguardMod game servers. MIT |
| [vanguardmod/media](https://github.com/vanguardmod/media) | Screenshots and GIFs used by the manual, the website and these READMEs, plus the asset guide and check scripts for model, texture and sound makers. All rights reserved (check scripts: MIT) |
| [vanguardmod.com](https://vanguardmod.com) | Website. Downloads, online manual, public server list and WolfGuard ban list are being rolled out (the live site still shows "coming soon") |

## License

GPL-3.0-or-later, same as the mod. See [`LICENSE`](LICENSE).
The screenshots and GIFs in `images/` come from
[vanguardmod/media](https://github.com/vanguardmod/media): © VanguardMod,
all rights reserved, not covered by the GPL (see
[`images/README.md`](images/README.md)).
