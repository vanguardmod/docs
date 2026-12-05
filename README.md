# VanguardMod Manual

[![CI](https://github.com/vanguardmod/docs/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/vanguardmod/docs/actions/workflows/ci.yml)
[![Release](https://github.com/vanguardmod/docs/actions/workflows/release.yml/badge.svg)](https://github.com/vanguardmod/docs/actions/workflows/release.yml)

Source of the manual for [VanguardMod](https://github.com/vanguardmod/vanguard),
the competitive Wolfenstein: Enemy Territory mod for ETLegacy. It is
written for server admins and players: installation, server
administration, the multi-region hitbox, cup vs. fun mode, every cvar
and command, WolfGuard (bans and appeals) and migrating from other mods.

Written in [AsciiDoc](https://asciidoc.org/), rendered to PDF with
asciidoctor-pdf and to a single HTML file with Asciidoctor.

## Status

- **Latest release: [v0.4.0](https://github.com/vanguardmod/docs/releases/tag/v0.4.0)**
  (2026-12-04), assets `vanguardmod-manual-v0.4.0.pdf` and `.html`.
- Changes since then: see `[Unreleased]` in [`CHANGELOG.md`](CHANGELOG.md).
- Cross-repo plan and progress: [`ROADMAP.md`](ROADMAP.md).

## Get the manual

Download the PDF or HTML from
[GitHub Releases](https://github.com/vanguardmod/docs/releases).
<!-- The mod's release zips do NOT contain the manual (checked against
     vanguard/.github/workflows/release.yml); the old README claimed
     they did. -->
The mod release zips do not bundle the manual; get it here (or, once
it is live, from the downloads page on [vanguardmod.com](https://vanguardmod.com)).

## Building locally

Requirements: Ruby >= 3.0 and Bundler (CI uses Ruby 3.2).

    bin/setup     # once: installs the gems into vendor/bundle (no sudo)
    make pdf      # -> build/vanguardmod-manual.pdf
    make html     # -> build/vanguardmod-manual.html
    make          # both
    make reference  # Appendix B from the latest mod release (needs network;
                    # MOD_TAG=v0.7.4 for a given tag)
    make web      # -> build/vanguardmod-manual-<version>-web.zip
    make watch    # rebuild the PDF on every change (needs entr)
    make clean

Without `make reference` the book contains a short placeholder for
Appendix B, so offline builds still work. Run `make reference` before
`make pdf`/`html`/`web` to get the real tables; the targets pick the
generated file up automatically.

The version printed in the manual comes from `git describe --tags`;
override it with `make pdf VERSION=0.4.0`.

## Repository layout

    book/
      master.adoc                entry point, includes everything below
      attributes.adoc            branding constants (name, version, URLs)
      01-intro.adoc … 09-migration.adoc
                                 chapters: intro, installation, server admin,
                                 multi-region hitbox, cup vs fun mode, cvars,
                                 commands, WolfGuard, migration
      appendix-a-server-tools.adoc
                                 appendix A: the config builder (server-tools repo)
      appendix-b-generated-reference-stub.adoc
                                 offline placeholder for appendix B (generated)
    cvar/        one page per cvar, included from book/06-cvars.adoc
    cmd/         one page per console command, included from book/07-commands.adoc
    images/      figures (book sets :imagesdir: to this folder)
    theme/       asciidoctor-pdf theme (VanguardMod branding)
    bin/setup    one-time Bundler setup
    tools/gen_reference.py
                 generates Appendix B + coverage report from the mod source
    tools/web_bundle.rb
                 builds the website bundle (chapter fragments, manifest, search index)
    CHANGELOG.md manual changelog (Keep a Changelog), also the release text
    ROADMAP.md   roadmap across all vanguardmod repositories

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
  replaces the three assets (`gh release upload --clobber`). The release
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
3. The tag runs [`release.yml`](.github/workflows/release.yml): it generates
   Appendix B from the latest mod release, builds PDF + HTML + web bundle,
   attaches them as `vanguardmod-manual-vX.Y.Z.{pdf,html}` and
   `vanguardmod-manual-vX.Y.Z-web.zip`
   and uses the matching CHANGELOG section as the release text. It
   **fails** if that section is missing. The release is created as a
   **draft**; publish it on GitHub after checking it.

[`ci.yml`](.github/workflows/ci.yml) generates the reference (coverage
warnings), builds PDF, HTML and the web bundle on every pull request and
every push to `main` and keeps them as 14-day artifacts. The website only
picks up **published** releases: the draft from step 3 becomes visible on
vanguardmod.com/docs within an hour of publishing it.

## Contributing

- One cvar = one file in `cvar/`, one command = one file in `cmd/`;
  include new pages from `book/06-cvars.adoc` / `book/07-commands.adoc`.
- Cross-references: `<<anchor-id,Display Text>>`.
- Never hardcode the mod name, version or URLs; use the attributes from
  `book/attributes.adoc` (e.g. `{vg-name}`, `{vg-website}`).

## License

GPL-3.0-or-later, same as the mod. See [`LICENSE`](LICENSE).
