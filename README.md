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

- **Latest release: [v0.2.0](https://github.com/vanguardmod/docs/releases/tag/v0.2.0)**
  (2026-12-04), assets `vanguardmod-manual-v0.2.0.pdf` and `.html`.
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
    make watch    # rebuild the PDF on every change (needs entr)
    make clean

The version printed in the manual comes from `git describe --tags`;
override it with `make pdf VERSION=0.3.0`.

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
    cvar/        one page per cvar, included from book/06-cvars.adoc
    cmd/         one page per console command, included from book/07-commands.adoc
    images/      figures (book sets :imagesdir: to this folder)
    theme/       asciidoctor-pdf theme (VanguardMod branding)
    bin/setup    one-time Bundler setup
    CHANGELOG.md manual changelog (Keep a Changelog), also the release text
    ROADMAP.md   roadmap across all vanguardmod repositories

## Releases

Manual versions are **independent of mod versions** (semver; each
changelog entry names the mod version it describes where that matters).

1. Every change to `book/`, `cvar/`, `cmd/`, the theme or the build adds a
   line under `## [Unreleased]` in `CHANGELOG.md`.
2. To release: rename `[Unreleased]` to `[X.Y.Z] — YYYY-MM-DD`, add a new
   empty `[Unreleased]`, update the compare links at the bottom, merge,
   then push the tag `vX.Y.Z`.
3. The tag runs [`release.yml`](.github/workflows/release.yml): it builds
   PDF + HTML, attaches them as `vanguardmod-manual-vX.Y.Z.{pdf,html}`
   and uses the matching CHANGELOG section as the release text. It
   **fails** if that section is missing. The release is created as a
   **draft**; publish it on GitHub after checking it.

[`ci.yml`](.github/workflows/ci.yml) builds PDF and HTML on every pull
request and every push to `main` and keeps the PDF as a 14-day artifact.

## Contributing

- One cvar = one file in `cvar/`, one command = one file in `cmd/`;
  include new pages from `book/06-cvars.adoc` / `book/07-commands.adoc`.
- Cross-references: `<<anchor-id,Display Text>>`.
- Never hardcode the mod name, version or URLs; use the attributes from
  `book/attributes.adoc` (e.g. `{vg-name}`, `{vg-website}`).

## License

GPL-3.0-or-later, same as the mod. See [`LICENSE`](LICENSE).
