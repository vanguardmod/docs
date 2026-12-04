# Changelog

All notable changes to the **VanguardMod manual** are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).
Manual versions are independent of mod versions; each entry names the mod
version it describes where that matters.

Every change to the book, the cvar pages or the build adds a line under
`[Unreleased]`. On release, that section is renamed to the new version and
the release workflow uses it as the GitHub Release description.

## [Unreleased]

### Added

- `CHANGELOG.md`; the release workflow now uses the matching section as the
  release description.
- `ROADMAP.md`: cross-repo roadmap of planned and finished work (PR #2).
- Cvar reference for all 20 `vg_fun_*` sub-cvars, one page each: fall
  damage (mod v0.7.1), double-jump (v0.7.2), Tier-2 landing thresholds and
  stun (v0.7.3, upcoming), fast reload (v0.7.4, upcoming) (PR #1).
- Session end rule in `CLAUDE.md` (PR #3).

### Changed

- Chapter 05 (Cup vs Fun Mode): the locked sub-cvar table is filled in; the
  connect-announcement placeholder now describes what the mod actually does
  (server-info cvar, console banner, `VG_Fun` log line, `vg_status`) (PR #1).

### Fixed

- `vg_fun` page: introduced in mod v0.7.0 (not v0.5.3), `CVAR_SERVERINFO`
  flag added, the non-existent `vg_fun_lowgravity` example removed (PR #1).
- Locked sub-cvars are *ignored* while `vg_fun 0`; they do not snap back to
  the cup default (PR #1).

## [0.0.1] — 2026-05-05

First manual skeleton (released as a draft only).

### Added

- AsciiDoc book with nine chapters: introduction, installation, server
  administration, multi-region hitbox, cup vs fun mode, cvars, commands,
  WolfGuard, migration from other mods.
- Installation chapter: server requirements, quick install, upgrading, an
  annotated `server.cfg` walkthrough with three profiles.
- Server-admin chapter: quickstart, privileges, ACL semantics, ETLegacy
  admin landscape.
- 39 cvar pages for inherited ETLegacy cvars (identity, capacity and access,
  networking, security and flood, match, gametype, maps, logging) plus
  `vg_fun` and the `vanguard_hitbox_*` / `vanguard_diag_dump` cvars.
- WolfGuard chapter (registration, ban tiers, banned-user view, privacy),
  per-mod migration sections, stop-gap command index.
- Build: `Makefile` (`make pdf`, `make html`), PDF theme, `bin/setup`,
  CI that builds the PDF on every push, tag-triggered release workflow.

[Unreleased]: https://github.com/vanguardmod/docs/compare/v0.0.1...HEAD
[0.0.1]: https://github.com/vanguardmod/docs/releases/tag/v0.0.1
