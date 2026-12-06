# Contributing to the VanguardMod manual

**Deutsch:** [CONTRIBUTING.de.md](CONTRIBUTING.de.md)

The general rules (workflow, Conventional Commits, comment rule,
changelog, English + German, bug reports, security) are in the
[organisation guide](https://github.com/vanguardmod/.github/blob/main/CONTRIBUTING.md).
This file adds what is special about the manual. Details on every tool
are in the [README](README.md).

## Found a mistake?

Open an issue with the chapter or cvar name and what is wrong, or send
a pull request. Wrong behaviour of the mod itself belongs in
[vanguard](https://github.com/vanguardmod/vanguard/issues).

## Build and check locally

Requirements: Ruby >= 3.0 and Bundler (CI uses Ruby 3.2), Python 3 for
the tools.

    bin/setup     # once: gems into vendor/bundle
    make check    # English and German editions in sync (CI's first step)
    make          # PDF + HTML of both editions
    make web      # website bundle (optional)

The builds must stay **warning-free**. `make reference` needs network
access; without it the book uses a placeholder for Appendix B, which is
fine for most changes. CI (`.github/workflows/ci.yml`) runs the same
steps on every pull request.

## Rules for the manual

- **English and German in the same pull request.** A change to
  `book/X.adoc` comes with the German text in `book-de/X.adoc`;
  `cvar/`, `cmd/` pair with `cvar-de/`, `cmd-de/`. Same file names, same
  section ids; `make check` fails otherwise. If you cannot write
  German, say so in the pull request and a maintainer adds it.
- **Section ids are URLs** on vanguardmod.com. Every heading has an
  explicit id; do not rename existing ids without a reason (and note it
  in the changelog).
- **Reference anchors carry the name:** a cvar page starts with
  ``[[cvar.NAME,`NAME`]]`` (commands: ``[[cmd.NAME,`NAME`]]``). Link to
  it bare, `<<cvar.NAME>>`: the link then shows the name instead of
  "Section 6.3.117". `make check` fails on an anchor without it.
- One cvar = one file in `cvar/`, one command = one file in `cmd/`,
  included from `book/06-cvars.adoc` / `book/07-commands.adoc` and the
  same place in `book-de/`.
- Never hardcode the mod name, version or URLs; use the attributes in
  `book/attributes.adoc`.
- No raw HTML passthrough (the website bundle refuses scripts).
- Never commit `build/` or the generated Appendix B; change
  `tools/gen_reference.py` instead.
- Python tools use only the standard library; Ruby tools only the gems
  in the `Gemfile`. Comment every change to the tools (why, not only
  what).
- **Changelog:** every change to `book/`, `cvar/`, `cmd/`, the theme or
  the build adds a line under `## [Unreleased]` in
  [CHANGELOG.md](CHANGELOG.md). The release uses that section as its
  description.
- Images come from the [media](https://github.com/vanguardmod/media)
  repository (same file names).

## Releases

Maintainers only: rename `[Unreleased]` to the version, tag `vX.Y.Z`;
the release workflow builds and attaches PDF, HTML and web bundles of
both editions (see [README → Releases](README.md#releases)).
