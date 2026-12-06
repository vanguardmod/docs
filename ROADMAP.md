# VanguardMod Roadmap

Status as of **2026-12-06**. This file tracks what is released, what comes
next and what is planned across the public `vanguardmod` repositories.

<!-- How this file is kept current (why: the first version sat untouched
     from 2026-12-04 while seven mod releases shipped, so it described
     PRs that had long been merged):
     - Update it with every release of the mod, the manual or a server
       tool: move the shipped items to "Released", start the next list.
     - The README guardian sweep checks it too (workspace checklist
       README-CHECKLIST.md): the date is recent and the "Next release"
       list matches the merged and open PRs.
     - Build it from facts (gh release list, gh pr list --state all,
       RELEASE_NOTES.md "Unreleased", the CHANGELOGs), not from memory.
     - Public repository: describe WolfGuard only at the level the mod
       README and the org profile already do; nothing from private repos. -->

**How this roadmap is maintained:** it is updated with every release and
checked by the README sweep that runs after each batch of changes, so the
date above and the "Next release" list follow the merged and open pull
requests.

Legend: ✅ done (merged) · 🚧 in progress (open or draft PR, or not merged
yet) · ⏳ waiting for assets · ⬜ planned · 💤 idea / deferred · ❌ rejected

---

## Overall

| Milestone | Target | Status |
|---|---|---|
| Phase 0: foundation (build and release pipeline, branding, WolfGuard hook surface) | 2026 | ✅ |
| Phase 1: playable mod and anti-cheat groundwork (Cup and Fun mode, admin system, manual, server tools, open WolfGuard side) | 2026 | 🚧 we are here |
| Public alpha | Q4 2026 | ⬜ |
| Public beta with WolfGuard | 2027 | ⬜ |

The mod stays at v0.x (alpha) until the public release.

---

## Released

### Mod ([vanguard](https://github.com/vanguardmod/vanguard))

Full notes per version: [`docs/RELEASE_NOTES.md`](https://github.com/vanguardmod/vanguard/blob/main/docs/RELEASE_NOTES.md)
and the [GitHub Releases](https://github.com/vanguardmod/vanguard/releases).

| Version | Date | Content |
|---|---|---|
| [v0.14.0](https://github.com/vanguardmod/vanguard/releases/tag/v0.14.0) | 2026-12-06 | Own artwork by wahke (dog tag models with a brighter allied tag, clip models, poison vignette), eleven more weapon wars, missile / mortar / killer cams, `!war` / `!insanity`, Venom rotary gun (once its assets are installed), `!bot` and the BOTS panel |
| [v0.13.1](https://github.com/vanguardmod/vanguard/releases/tag/v0.13.1) | 2026-12-06 | ESC menu and admin menu fixes (ADMIN entry clickable, full logo, wrapped results, bots no longer movable to the spectators) |
| [v0.13.0](https://github.com/vanguardmod/vanguard/releases/tag/v0.13.0) | 2026-12-06 | Fun-mode feature groups: items and classes, explosives and projectiles, sprees and insanity switches, play dead, poison syringes, dog tags; admin fun commands and the FUN panel |
| [v0.12.0](https://github.com/vanguardmod/vanguard/releases/tag/v0.12.0) | 2026-12-05 | Console-free admin panel, ESC menu ADMIN entry, hitbox accuracy |
| [v0.11.1](https://github.com/vanguardmod/vanguard/releases/tag/v0.11.1) | 2026-12-05 | Admin menu fixes |
| [v0.11.0](https://github.com/vanguardmod/vanguard/releases/tag/v0.11.0) | 2026-12-05 | Admin menu, German language, map-defined fun settings |
| [v0.10.0](https://github.com/vanguardmod/vanguard/releases/tag/v0.10.0) | 2026-12-05 | Fun-mode feature pack, admin system, global ban list |
| [v0.9.0](https://github.com/vanguardmod/vanguard/releases/tag/v0.9.0) | 2026-12-05 | WolfGuard bridge and enforcement, throwing knives |
| [v0.8.1](https://github.com/vanguardmod/vanguard/releases/tag/v0.8.1) | 2026-12-04 | Cup cvar rules, banner |
| [v0.8.0](https://github.com/vanguardmod/vanguard/releases/tag/v0.8.0) | 2026-12-04 | WolfGuard phase 1 (open signal collection) and builds for every platform |
| [v0.7.4](https://github.com/vanguardmod/vanguard/releases/tag/v0.7.4) | 2026-12-04 | Double-jump fixed, tunable fall damage, fast reload |
| v0.1.0 – v0.7.2.3 | 2026-04 – 2026-05 | Multi-region hitbox, Cup Mode foundation, WolfGuard null provider and hook surface, `vg_fun` foundation, fall-damage profile, double-jump, hotfixes |

### Manual ([docs](https://github.com/vanguardmod/docs))

Changes per version: [`CHANGELOG.md`](CHANGELOG.md).

| Version | Date | Content |
|---|---|---|
| [v0.10.0](https://github.com/vanguardmod/docs/releases/tag/v0.10.0) | 2026-12-06 | Mod v0.14.0: weapon wars, cameras, `!war` / `!insanity`, Venom, `!bot`, poison vignette, own models; Pterodactyl, FastDL and automatic updates |
| [v0.9.0](https://github.com/vanguardmod/docs/releases/tag/v0.9.0) | 2026-12-06 | Mod v0.13.0 fun features and QA fixes |
| [v0.8.0](https://github.com/vanguardmod/docs/releases/tag/v0.8.0) | 2026-12-05 | Admin panel (mod v0.12.0) |
| v0.1.0 – v0.7.1 | 2026-12-04 – 2026-12-05 | Book in English and German, cvar and command pages, hitbox, fun mode, admin system, WolfGuard, migration tables, website chapter |

### Server tools ([server-tools](https://github.com/vanguardmod/server-tools))

Changes per version: [`config-builder/CHANGELOG.md`](https://github.com/vanguardmod/server-tools/blob/main/config-builder/CHANGELOG.md).

| Release | Date | Content |
|---|---|---|
| [config-builder v0.10.2](https://github.com/vanguardmod/server-tools/releases/tag/config-builder-v0.10.2) | 2026-12-06 | ET colour-code preview, war / insanity rights |
| [config-builder v0.10.0](https://github.com/vanguardmod/server-tools/releases/tag/config-builder-v0.10.0) – v0.10.1 | 2026-12-06 | Native Go program (GUI and CLI) with the cvar search; Venom and `bot` rights for mod v0.14.0 |
| [config-builder v0.9.1](https://github.com/vanguardmod/server-tools/releases/tag/config-builder-v0.9.1) | 2026-12-06 | Cvar search, greyed dependent cvars |
| [config-builder v0.9.0](https://github.com/vanguardmod/server-tools/releases/tag/config-builder-v0.9.0) | 2026-12-06 | Mod v0.13.0 fun cvars, admin fun rights |
| config-builder v0.4.0 – v0.8.1 | 2026-12-04 – 2026-12-05 | Release binaries for all platforms, all ETLegacy server cvars, English/German UI, admin system and levels file editor, fun-mode cvars, cup cvar rules |
| [stats-shipper v0.1.0](https://github.com/vanguardmod/server-tools/releases/tag/stats-shipper-v0.1.0) | 2026-12-06 | Sends finished matches from `games.log` to vanguardmod.com (Linux x86_64/aarch64); systemd unit for the official servers |
| `vanguard-update` | merged 2026-12-04 | Server updater, in the repository; no tagged release yet |

---

## Next release

Mod **v0.15.0** and the manual / tool releases that go with it. Items are on
`main` (✅) or in open pull requests (🚧). Details of the merged mod work:
`## Unreleased` in
[`docs/RELEASE_NOTES.md`](https://github.com/vanguardmod/vanguard/blob/main/docs/RELEASE_NOTES.md).

| Item | Status | Pull requests |
|---|---|---|
| Dog tags in the scoreboard, +stats panel, awards and games.log stats | 🚧 | vanguard#101, docs#103, media#29 (merged), website#18 (staging) |
| XP save, prestige, skill rating and Lua in release builds | 🚧 | vanguard#100, docs#108, server-tools#56, website#23 |
| Key bindings page for VanguardMod commands (Controls > VANGUARDMOD) | 🚧 | vanguard#99, docs#105, media#27, website#20 |
| Official servers on the website home page | ✅ (staging), 🚧 manual | website#21, docs#107 |
| Official servers (Cup, Fun, Insanity/War): server package | ✅ merged, ⬜ not deployed yet | server-tools#50, #53, #54, #55 |
| Pterodactyl egg v1.1.0 (FastDL map sync, automatic updates) and image `ghcr.io/vanguardmod/gameserver` | ✅ released | pterodactyl#1–#4 |
| Match stats: `VG_Player` GUID-hash line in games.log, stats-shipper, `POST /api/v1/matches`, egg v1.2.0 (`STATS_KEY`), manual section | ✅ merged / released (egg v1.2.0, stats-shipper v0.1.0; website in staging) | vanguard#107, server-tools#59, website#28, pterodactyl#5, docs#112 |
| Match winner line `VG_Match` in games.log (exact winner for objective maps) | 🚧 | vanguard#109 |
| FastDL upload of release pk3s and the maps manifest | ✅ | vanguard#98 |

---

## Planned

### Mod

- ⬜ **Hitsounds per body region:** head, helmet, chest, stomach, groin,
  arm, hand, leg, knee, kill, headshot kill and team hit, with sounds by
  wahke.
- ⏳ **Venom and shotgun assets** (models, sounds) by wahke; the Venom code
  is released (v0.14.0) and switches itself on once they are installed.
- ⏳ **Announcer and effect sounds** (asset wishlist).
- ⬜ `/vg_link` sends the player name along with the link code.

### Known follow-ups

- ⬜ Omni-bot ignores kicked and guided projectiles.
- ⬜ The client's dynamite light and the bots assume a 30 s fuse, also when
  the fun mode changes it.
- ⬜ The 3 s self-pickup grace after `/vg_drop` as a cvar.
- ⬜ Bots knife in Weapon War.
- ⬜ etlded crashes with `logfile 2`.
- ⬜ BOTS panel fields refresh only when the panel is reopened.
- ⬜ Remove the `VG_DJ` double-jump diagnostic prints once the fix is
  confirmed on a live server.
- ⬜ Release notes v0.7.2.2: the date still says "TBD".

### WolfGuard

- ✅ Open side in the mod: hook surface, server-side signal collection and
  telemetry (v0.8.0), agent bridge and enforcement (v0.9.0), signed global
  ban list (v0.10.0). See the mod README and chapter 8 of the manual.
- 🚧 The WolfGuard judging service: a separate, closed agent on the game
  server for clear-cut cases plus statistical analysis in the
  vanguardmod.com backend.
- ⬜ Signed central policy and the "WolfGuard protected" server status.
- ⬜ Public beta with WolfGuard (2027).

### Website (vanguardmod.com)

- ⬜ Go live (the site still shows "Coming soon"); downloads, server list,
  leaderboards, player profiles, ban list and appeals are being built.
- ⬜ Online manual under `vanguardmod.com/{en,de}/docs`.

### Server tools

- ⬜ First tagged release of the updater `vanguard-update`.
- ⬜ Deploy the official servers (the package is merged, see above).

### Manual

- ⬜ Open owner items in the book: the WolfGuard agent's log lines, the
  stats dispatcher release, default temp-ban durations, appeal response
  times, data retention periods.

---

## Later / ideas

- 💤 XP save across maps for fun servers (check ETLegacy's `g_xpSaver` first).
- 💤 Refined AABB short-circuit for the hitbox (tighter than the player box).
- 💤 Lag-spike z-velocity clamp (needs network-emulation tests).
- 💤 Profile-guided optimisation, if ever needed.
- 💤 Live match tracker on the website.
- 💤 Client warning `CG_EntityEvent() es->eventParm < GAMESOUND_MAX`: seen
  once, comes from unmodified upstream code, not reproduced.

Deferred indefinitely or rejected:

- 💤 Triple-jump, per-class jump height, class-based fall modifiers (against cup orthodoxy).
- 💤 Jump pads and other map entities.
- ❌ Capsule count 15 → 11 (would bring back the capsule-alignment bug).
