# VanguardMod Roadmap

Status as of **2026-12-04**. This file is the single place that tracks what is planned and what
is done across all `vanguardmod` repositories.

> **Sources.** The roadmap was reconstructed from release notes, changelogs, CLAUDE.md files and
> inline TODOs. The original phase plans (`PHASE_6_PLAN.md`, `PHASE_6_AUDIT.md`, `DEV_MODE.md`,
> `docs/notes/*`) live in `vanguard/.notes-private/`. That folder is local-only and was never
> committed, so this file does not include them. Merge their content here once they are recovered.

Legend: ✅ done · 🔀 done, PR open (waiting for merge) · 🚧 in progress / partially done · ⬜ open · 💤 deferred

---

## Overall

| Milestone | Target | Status |
|---|---|---|
| Phase 0 — Foundation (org, build infra, AC plugin interface, branding) | 2026 | 🚧 mostly done; see per-repo sections |
| Public alpha | Q4 2026 | ⬜ |
| Public beta with WolfGuard Tier 1 | 2027 | ⬜ |

The org profile (`.github/profile/README.md`) still says "Phase 0 (we are here)" and shows a 5%
progress badge. Both are stale. It links to this file as "the full roadmap".

---

## vanguard (the mod)

### Done (released)

| Version | Date | Content |
|---|---|---|
| v0.1.0 – v0.3.x | 2026-04-26 – 04-29 | Initial releases, hitbox visualisation and diagnostic builds |
| v0.4.0 | 2026-04-29 | Phase 6 major release (multi-region hitbox) |
| v0.4.1 – v0.4.4 | 2026-04-29 – 04-30 | HEAD anchor fixes, strict hitbox, SPDX, build infra and auto-versioning |
| v0.5.0 | 2026-04-30 | Cup-Mode foundation |
| v0.5.1 – v0.5.2.4 | 2026-04-30 – 05-02 | Strict-hitbox enforcement, Phase 7.0.1 capsule alignment, Phase 8.0 SIGSEGV hotfix, branding and hitbox quick-wins, release-pipeline fix |
| v0.6.0 | 2026-05-02 | WolfGuard foundation (null provider, hook surface) |
| v0.6.1 | 2026-05-02 | Phase 7.3 cup-movement foundation |
| v0.6.2 | 2026-05-02 | Copyright attribution sweep |
| v0.7.0.1 | 2026-05-03 | UI: Branding-2 mod-list colour codes, Discord link |
| v0.7.1 | 2026-05-03 | vg_fun: fall-damage profile |
| v0.7.1.1 | 2026-05-03 | Performance hotfix (hot-path optimisations) |
| v0.7.2 | 2026-05-03 | vg_fun: double-jump |
| v0.7.2.1 | 2026-05-03 | Hotfix: splash damage restored, double-jump trigger |
| v0.7.2.2 | 2026-05-03 | Diagnostic-first hotfix: registry overflow on map_restart, `PM_CheckJump` diag |
| v0.7.2.3 | 2026-05-03 | CS_SERVERINFO overflow fix + airborne `VG_DJ[A]` diag (**latest**) |

Tooling: ✅ `scripts/release.sh` supports four-part versions (`vX.Y.Z.H`).

### Done, waiting for merge (2026-12-04)

All tested on a local etlded + client test rig (screenshots, rcon, bots) and with every `ci.yml`
step run locally. Merge order for the stack: #12 → #13 → #15 → #16; #18 sits on #14.

- 🔀 **v0.7.2.4** — airborne double-jump fixed (PR #12). Root cause: `PM_CheckJump` was only
  reached from `PM_WalkMove`, so mid-air presses never got there.
- 🔀 **v0.7.2.5** — cgame prediction for double-jump (PR #13). The `vg_fun_*` values reach cgame
  through a dedicated configstring `CS_VG_FUN` (45), not `CS_SERVERINFO` (that one overflowed in
  v0.7.2.1/.2). Prediction error during a double-jump dropped from ~120 units to ~0.
- 🔀 **v0.7.3** — Tier-2 fall damage: `vg_fun_falldmg_delta_*`, `vg_fun_falldmg_kb_*` (PR #15).
  Server-only, so no configstring sync needed.
- 🔀 **v0.7.4** — fast reload: `vg_fun_fastreload_multiplier` (PR #16), predicted on both sides.
- 🔀 **unreleased** — fun-mode throwing knives: `vg_fun_throwknives_*`, weapalt or `vg_throwknife`
  with the knife, pick-up refills, bots do not throw (vanguard PR #36).
- 🔀 Test server launcher works as documented: executable bit, `vanguard/` symlink, `omnibot_path`,
  no WET paks in `build/vanguard/` (PR #14).
- 🔀 `VANGUARD_VERSION` synced to v0.7.2.3 (PR #17).
- 🔀 `docs/BUILDING.md` rewritten from the real CI/release flow (PR #18).
- 🔀 Profile dialog: VanguardMod logo and text instead of ET Legacy (PR #19).

### Open / next

- ⬜ Tag releases for the merged stack (v0.7.2.4 … v0.7.4) via `scripts/release.sh` and write their
  release notes.
- ⬜ Remove the `VG_DJ` diagnostic prints once the double-jump fix is confirmed on a live server.
- ⬜ `scripts/bootstrap.sh` and `scripts/release.sh` are committed without the executable bit.
- ⬜ XP-save (`vg_fun_xpsave_persist_across_maps`) and class modifiers (`vg_fun_classmod_*`) — vg_fun backlog.
- ⬜ In-game announcement of cup/fun mode on connect (today only serverinfo, console banner, `vg_status`).
- 💤 Client warning `CG_EntityEvent() es->eventParm < GAMESOUND_MAX` seen once; comes from
  unmodified upstream code, not reproduced.
- ⬜ **BOOTSTRAP Step 3**: wire WolfGuard hooks into `qagame` and include `cmake/WolfGuard.cmake` in the active root CMakeLists.
- ⬜ **BOOTSTRAP Step 4**: protected (native) build.
- ⬜ `CHANGELOG.yml` upcoming: "Fade in first-person weapon when being revived".
- ⬜ Release notes for v0.7.2.2 and v0.7.2.3 still say "(TBD)" for the date.

### Planned for v0.8.0

- 💤 Q2: refined AABB short-circuit (tighter-than-player AABB)
- 💤 Lag-spike z-velocity clamp (needs netem test infra)
- 💤 Profile-guided optimisation (if needed)
- 💤 WolfGuard whitelist flag / velocity check (v0.8.x)

### Deferred indefinitely / rejected

- 💤 Triple-jump, per-class jump height, class-based fall modifiers (cup-orthodox)
- 💤 Jump-pads / map entities (Phase 13+)
- ❌ Capsule count reduction 15→11 (would regress the Phase 7.0.2 fix)

---

## vanguard-dev (bot-test-mode dev build)

- ✅ Subtree architecture (`upstream/` = vanguard @ `2063f9e`), `build.sh`, `update-upstream.sh`, `verify-clean-upstream.sh`, smoke test, CI
- ✅ Hook injector `dev/hooks/apply-hooks.py` with idempotent `/* vanguard-dev: ... */` markers
- 🔀 `dev/hooks/README.md` documenting the marker convention; flaky `smoke.sh` symbol check fixed (PR #1)
- ⬜ Sync upstream to the latest vanguard (the subtree is at v0.7.2.3 minus the two follow-up chore commits)

---

## wolfguard (proprietary anti-cheat)

- ✅ Design: `vanguard/docs/WOLFGUARD.md` (hook surface, four ban tiers, provider contract, trust boundary)
- ✅ Null provider in `vanguard/wolfguard/` (community build)
- ⬜ Real implementation: the `wolfguard` repo holds only an initial commit
- ⬜ Tier 1 for the public beta (2027)

---

## server-tools / config-builder

- ✅ v0.1.0 (2026-05-01)
- ✅ v0.2.0 / Phase 2 (2026-05-03): cvar database and profiles moved out to YAML, pydantic schema, CLI, GUI split, package layout, admin docs (M4–M11)
- 🔀 **The GitHub Release for v0.2.0 is missing.** The release workflow read
  `config-builder/CHANGELOG.md` from inside `working-directory: config-builder`. Fixed in PR #2;
  after the merge the tag needs a re-run (or a new tag).
- 🔀 All 21 `vg_fun` cvars in a new "Fun Mode" tab, new `float` cvar type, `public` profile turns on
  fun mode with the recommended fall damage (PR #3).
- ⬜ Planned (CHANGELOG "Unreleased"):
  - Tooltips with full doc and default value on every cvar field
  - GUI: tkinter → customtkinter
  - Cross-cvar validation rule engine from `cvars.yaml`
  - Live profile reload
  - Per-cvar `requires` field
  - `since_version` / `deprecated` warnings in the GUI

---

## website (vanguardmod.com)

Stack: Laravel 13, Filament 5, Livewire, Reverb, Sanctum, spatie/permission. Work happens on `staging`,
which is **22+ commits ahead of `main`**.

### Done

- ✅ 15 migrations, 14 models; BanResource (Filament) with audit log; EloEngine with tests
- ✅ Public Bans API `/api/v1/bans`; home landing with live stats (Redis-cached)
- ✅ i18n EN/DE with localized routes; Plesk deploy script
- ✅ (staging) Multi-panel admin architecture: role rename, three panels (admin, server-admin, clan-admin), `canAccessPanel`, MyServerResource
- ✅ (staging) PageContent + `/imprint` and `/privacy` (bilingual, seeded), footer links
- ✅ (staging) Fortify auth: login, register, reset, verification; role-aware redirect
- ✅ (staging) Self-healing `member` role in `CreateNewUser` + backfill migration for roleless users

### Open / next

- 🚧 Seeder: stop creating the local dev admin account on `staging`; removing existing dev accounts there
  waits for the owner's OK
- 🚧 `system:seed` command and issue tracker: being built on `staging` (2026-12-04)
- ⬜ Merge `staging` → `main` (needs an explicit "merge to main")
- ⬜ Cleanup migration for leftover `.test` users (e.g. `admin@vanguardmod.test`), called "next ticket" in the backfill migration
- ⬜ Replace the real legal copy in Impressum and Datenschutz (currently placeholders)
- ⬜ **Next major feature: issue tracker with bidirectional GitHub sync** (decisions are documented in
  the website's CLAUDE.md on staging; no code yet)
- ⬜ From the org vision: server browser, live match tracker, player stats, server-owner portal

---

## docs (this repo)

- ✅ AsciiDoc book skeleton (9 chapters), cvar pages for inherited ETL cvars, installation walkthrough
- 🔀 vg_fun reference: 20 sub-cvar pages, chapter 05 table filled, wrong facts fixed (PR #1)
- ⬜ Remaining open TODOs in `book/` (chapter 05 ones are solved by PR #1):
  - 02 installation: boot banner text, `WolfGuard active` log line, multi-endpoint dispatcher
  - 03 server-admin: admin-config cvar name/path, full command list, cross-links
  - 04 hitbox: lag-compensation strategy, sample `VG_DIAG` output
  - 06 cvars: document VG-specific cvars (Phase 7.x+)
  - 07 commands: per-command pages
  - 08 wolfguard: server-key file path, appeal SLA, ban-id format, retention and privacy URL
  - 09 migration: cvar/command tables for Jaymod, NoQuarter, Silent, ETPub, ETPro, N!tmod

---

## Housekeeping

- ⬜ Fill or delete the three empty GitHub Projects on the personal account
- ⬜ Track the open items above as GitHub issues or milestones (all repos currently have zero)
- ⬜ Update the org profile phase and progress badge
- ⬜ Code comments: review and extend explanatory comments in VanguardMod-specific code (requested 2026-12-04)
- ⬜ Merge the `wip/session-end-rule-20261204` branches (docs, vanguard, vanguard-dev, server-tools, wolfguard)
