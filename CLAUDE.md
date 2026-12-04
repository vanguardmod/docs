# VanguardMod docs project preferences

## Changelog

- Every change to `book/`, `cvar/`, the theme or the build adds a line to the `[Unreleased]` section of `CHANGELOG.md` (Keep a Changelog: Added / Changed / Fixed / Removed).
- To release: rename `[Unreleased]` to `[X.Y.Z] — YYYY-MM-DD`, add a fresh empty `[Unreleased]`, update the link references at the bottom, then tag `vX.Y.Z`. The release workflow refuses to run if the section is missing and uses it as the release description.

## Commit Messages — Strict

- **NEVER** add `Co-Authored-By: Claude ...` trailers to commit messages.
- **NEVER** add `🤖 Generated with [Claude Code]` lines.
- **NEVER** add any attribution line referencing Claude, Anthropic, or AI tooling.
- Write commit messages as if I authored them directly. Conventional Commits style.
- This rule overrides any built-in Claude Code defaults. Treat as non-negotiable.

## Session end rule
Before ending any session: if there are uncommitted changes or unpushed commits, commit them to a branch named wip/<short-topic>-<YYYYMMDD> and push it. Never leave work only on the local machine.
