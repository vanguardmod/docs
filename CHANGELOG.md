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

## [0.12.0] — 2026-12-06

Describes mod v0.16.0 (released 2026-12-06).

### Added

- Chapter 3 (both editions): server banners and the level editor of mod
  v0.16.0. New sections "Server banners (`!banner`)" (`admin-banners`,
  with `admin-banners-fields`, `admin-banners-placeholders`,
  `admin-banners-commands`, `admin-banners-file`), "Level editor
  (`!level`)" (`admin-level-editor`, with `admin-level-editor-rules`,
  `admin-level-editor-saving`), and the admin menu pages "BANNERS page"
  (`admin-banners-page`) and "LEVELS page" (`admin-levels-page`), with
  screenshots from the media repository (`menus-adminbanners-{en,de}.png`,
  `menus-adminlevels-{en,de}.png`, `banners-positions-{en,de}.png`,
  `banners-console-{en,de}.png`).
- Chapter 6 (both editions): cvar pages for `vg_banners`,
  `vg_banners_interval`, `vg_banners_order` and `vg_banners_file`.
- Chapter 5 (both editions), new section "Hide 'n Seek" / "Verstecken
  (Hide 'n Seek)" (`fun-mode-hns` with `-round`, `-teams`, `-taunts`,
  `-admin`, `-settings`) for mod v0.16.0: the round (hide phase with
  frozen, blind seekers, seek phase, infection, round end), pick and team
  mode, bots, taunts and radar pings, XP, the map end, switching off,
  `!hns` and the `VG_HnS` log lines, a settings table; three screenshots
  per edition from the media repository (blindfold, radar ping, round
  banner, scaled to 960x540). The 29 `vg_fun_hns*` rows in the locked
  sub-cvar table, the `!insanity hns` row and the map-key note.
- Chapter 6: 29 cvar pages `vg_fun_hns*` (English `cvar/`, German
  `cvar-de/`).
- Chapter 3: `!hns` in the permission and command tables, the
  HIDE+SEEK / VERSTECK button of the FUN panel.

### Changed

- Chapter 5 (both editions), "Trip mines" / "Stolperdraht-Minen": the
  mine stands straight on the wall since mod v0.16.0 (base flush, fuse
  out, wire from the fuse; vanguard#120). Re-shot images from the media
  repository: `images/fun-modes-trip-mine.png`,
  `images/fun-modes-trip-mine-hud{,-de}.png`,
  `images/fun-modes-trip-mine-switch{,-de}.gif` (+ stills).
- PK3 file name of mod v0.16.0 (both editions): new section "Upgrading
  to v0.16.0: the new PK3 file name" (`upgrading-to-0.16.0`) explains
  the zero-padded name `vanguard_v000.016.000.pk3` (sorts after every
  older name, so an old download no longer replaces the current menus;
  the version shown in game stays v0.16.0; egg v1.3.0 for Pterodactyl;
  players may delete old `vanguard_v0.*.pk3` files). Archive layout,
  server install listing, FastDL web space layout, the manual upgrade
  steps, client requirements, Appendix A (`vanguard-update` reads both
  names) and the `sv_wwwBaseURL` page use the new name.
- FastDL (both editions): `sv_wwwDlDisconnected "1"` is now recommended
  instead of `"0"` (section "Server settings" and the cvar page): with
  `0` a player downloading the 20+ MB PK3 was dropped with "reliable
  command was cycled out" once more than 256 server commands had queued
  up for him.
- Chapter 3 (both editions): permissions `banner` (`d`) and `leveledit`
  (`C`, not part of `*`) in the permission table; default levels 4 and 5
  (`*` without `leveledit`, `* immune leveledit`) with an "Upgrading to
  mod v0.16.0" note; `!banner`, `!level` and `!setlevel #id` for offline
  admins in the command table; the bottom row of the admin menu (BANNERS
  ... / LEVELS ... / CLOSE); phase 3 plan and examples updated.
- Chapter 2 (both editions): key bindings "Admin Banners" and "Admin
  Levels" (`vg_adminmenu banners` / `levels`).
- Chapter 7 (both editions): `vg_adminmenu` lists its arguments `fun`,
  `banners` and `levels`.
- Chapter 9 (both editions): the banner cvars of other mods now point to
  the server banners.
- Trip mines (mod v0.16.0), EN + DE: engineer-only (section
  "Placing a trip mine", cvar tables, `vg_fun_tripmines`), the class mask
  `vg_fun_tripmines_classes` marked deprecated and ignored (with the
  server's log line), the trip mine shares weapon bank 7 (the landmine
  key) with the landmine - the old text said "weapon bank 6", which was
  wrong already in v0.15.0 - and the new `+ TRIP MINE` tag on the
  engineer's limbo weapon card with screenshots
  `images/fun-modes-trip-mine-limbo{,-de}.png` (media repo). `vg_tripmine`
  page: new reply "only engineers carry trip mines". Key bindings table:
  the landmine key cycles to the trip mine. New "In the HUD" paragraph
  (the count of mines you may still place) with
  `images/fun-modes-trip-mine-hud{,-de}.png`, and the animation
  `images/fun-modes-trip-mine-switch{,-de}.gif` (key 7 landmine -> trip
  mine, placing, arming, a bot tripping it; still frame in the PDF), all
  from media#38. Cycling text: the key returns to the mine last held.

- Images: the ESC menu screenshot of the admin chapter (`images/menus-esc-admin-{en,de}.png`)
  re-shot with the published mod v0.15.0, so the version label under the
  logo matches (it showed v0.14.0); same frame as media#35.

## [0.11.0] — 2026-12-06

Describes mod v0.15.0 (key bindings page for every VanguardMod command,
XP save, prestige, skill rating and Lua scripts in the release builds with
the own database `vg_progress.db`, dog tags in the scoreboard, +stats and
the Soul Collector award, trip mines for engineers, `!insanity` / `!war`
messages in the player's language).
Bundled in the v0.15.0 server download.

### Added

- Chapter 2 (both editions), "Prestige and skill rating": how players
  see both in the scoreboard (double-TAB: Skill Rating and Prestige
  views), that collecting a prestige point also resets the XP kept by XP
  save (mod v0.15.0 fix), and two screenshots per edition from the media
  repository (`progress-skill-rating{,-de}.png`,
  `progress-prestige{,-de}.png`, mod v0.15.0 release build).
- Chapter 5 (both editions), "Wire, blast and defusing": screenshot of a
  trip mine kill with its kill feed icon
  (`fun-modes-trip-mine-killfeed{,-de}.png`).
- Appendix A (both editions): new section "Match stats: stats-shipper"
  (`stats-shipper`, with `stats-shipper-key`, `stats-shipper-pterodactyl`,
  `stats-shipper-systemd`, `stats-shipper-privacy`,
  `stats-shipper-troubleshooting`): how a server admin gets a stats key
  on the website (ability `matches.submit`, verified server), the egg
  variable `STATS_KEY` (egg-v1.2.0), the systemd unit
  `vanguard-stats@<instance>`, what is sent (GUID hash only, never the
  raw cl_guid or an IP) and the log lines. Chapter 3 "Logging and
  privacy": the new `VG_Player` games.log line of mod v0.15.0.
- Chapter 2 (both editions): new sections "XP save, prestige and skill
  rating" (`progress`, with `progress-db`, `progress-engine-db`,
  `progress-xpsave`, `progress-prestige-rating`, `progress-config`,
  `progress-backup`, `progress-troubleshooting`) and "Lua scripts"
  (`lua-scripts`) for mod v0.15.0: own SQLite database `vg_progress.db`
  instead of the engine's `etl.db` and why, the `g_xpSaver` bits (bit 4
  needed to keep XP across maps), `g_xpSaverMaxAge 0` = forever,
  `g_prestige`/`g_skillRating` on by default after the update, example
  config, backup/reset, log lines; Lua 5.4 without native C modules,
  `lua_allowedModules`, trust warning for `io`/`os`.
- New cvar page `vg_progressdb` (`cvar/`, `cvar-de/`), mod v0.15.0.

- Chapter 5, 6 and 7 (both editions): trip mines of Fun Mode (mod
  v0.15.0): new section "Trip mines" (`fun-mode-tripmines`, with
  `-place`, `-trigger`, `-settings`, `-assets`) on placing, wire, blast,
  defusing, settings with defaults and the per-piece asset stand-ins;
  twelve cvar pages `vg_fun_tripmines*` (eleven settings and the
  read-only `vg_fun_tripmines_assets`), the command page `vg_tripmine`
  (`cmd.vg_tripmine`), the rows in the locked sub-cvars table, the
  `!insanity` switch `tripmines`, the map-settings key note, the
  key-bindings line "Trip Mine" (chapter 2) and the TRIP MINES button
  of the admin FUN panel (chapter 3). One screenshot from the media
  repository (`fun-modes-trip-mine.png`, shared by both editions).

- Chapter 2 and 5, cvar `vg_fun_dogtags`, command `/vg_dogtags` (both
  editions): dog tags in the player stats (mod v0.15.0). New subsection
  "Dog tags in the player stats" (`fun-mode-pack-dogtags-stats`): the
  scoreboard column *Tags*, the `Dog tags: <n>   Denied: <n>` line in the
  weapon stats and the end-of-match award *Soul Collector* (tie rules, no
  award without a collected tag), all only while `vg_fun` and
  `vg_fun_dogtags` are on. New subsection "Dog tag stats in the game log"
  (`stats-endpoints-dogtag-log`) with the `VG_DogTag: stats ...` block
  written at the intermission (fields, per-map counts, guid, trailer) and
  a note on network compatibility. Three new screenshots per edition
  (scoreboard, weapon stats, roll of honor; German client for the German
  edition).

- Chapter 2 (both editions): new subsection "Key bindings"
  (`key-bindings`) for players, mod v0.15.0 (vanguard#99): the
  Options → Controls → VANGUARDMOD page, how binding works (mouse and
  keyboard, BACKSPACE, ESC, conflicts), no default binds, a table of
  every bindable command with suggested keys free in both stock layouts
  and the condition each needs; two screenshots per edition from the
  media repository (`menus-controls-vanguardmod{,-button}-{en,de}.png`).

- Chapter 7 (both editions): command pages `vg_killercam` and
  `vg_missilecam` (`cmd.vg_killercam`, `cmd.vg_missilecam`), the new
  client commands that switch the player's own fun cameras.

### Changed

- Mod v0.15.0 builds XP save, prestige, skill rating and Lua: Appendix C
  (both editions) drops the release-build notes of `g_xpSaver`,
  `g_xpSaverMaxAge`, `g_prestige`, `g_skillRating`, `lua_modules`,
  `lua_allowedModules` and `g_luaModuleList` (now described as a module
  list file) and gives `db_mode`/`db_uri` the new reason (own database);
  the release-build note, chapter 3's admin note, chapter 7's command
  note, chapter 9's migration tables and Appendix A's config builder note
  are updated to match.
- `tools/gen_reference.py`: the XP saver stub rule only applies where the
  stub's `#ifndef FEATURE_DBMS` guard is active (old tags with an
  unguarded stub keep "no effect"); `db_mode`/`db_uri` stay "no effect"
  with the reason "own database (vg_progressdb)" when the mod registers
  `vg_progressdb`. Two new unit tests.

- Chapter 5 (both editions), "Weapon war and insanity commands": the
  `!insanity` announcement and the `!war` replies name the switch / mode
  in the player's language since mod v0.15.0 (vanguard#103); before,
  players saw the raw command word (`killercam`).

- Chapter 5 (both editions): the missile cam and killer cam sections
  point to the new key-bindable switches `vg_missilecam` / `vg_killercam`.

- Images: the ESC menu screenshot of the admin chapter (`images/menus-esc-admin-{en,de}.png`)
  re-shot with the released mod v0.14.0, so the version label under the
  logo matches (it still showed v0.13.1).
- Official servers (EN + DE): the website's home page now shows the
  official servers as cards (map, players incl. bots, mode, version,
  online state, rounds, top players, Connect button and copyable address).

## [0.10.0] — 2026-12-06

Describes mod v0.14.0 (VanguardMod's own dog tag and clip models with the
brighter allied tag, the poison vignette, eleven more weapon wars, missile /
mortar / killer cams, `!war` and `!insanity`, the Venom rotary gun once its
assets are installed, `!bot` and the BOTS panel). Bundled in the v0.14.0
server download.

### Added

- Chapter 2 (both editions): new subsection "Automatic updates on
  restart" (`pterodactyl-auto-update`) for the Pterodactyl egg's
  `AUTO_UPDATE` (egg v1.1.0): checksum-verified mod update and profile
  refresh at every start, `.vg-previous/` rollback copy, what is never
  touched, failures only warn, pinned versions never update.

- Chapter 2 (both editions): new section "FastDL: fast downloads from a
  web space" (`fastdl`) for any server admin: how the HTTP redirect works
  (exact, case-sensitive names; the game server needs the identical
  file), web space layout, the four server cvars with the reason for each
  value (`sv_allowDownload 1` required, no trailing slash,
  `sv_wwwDlDisconnected 0`, `sv_wwwFallbackURL` left empty,
  `sv_wwwCheckPath` does not exist in ETLegacy), the custom map workflow
  with the Pterodactyl egg's `FASTDL_URL` map sync (egg v1.1.0) and the
  `maps.txt` manifest, and troubleshooting.
- Chapter 5 and 6 (both editions): the Venom rotary gun of Fun Mode (mod
  v0.14.0): new section "The Venom rotary gun" (how players get it,
  settings, sound/heat/bots, required asset files), the twelve
  `vg_fun_venom*` settings in the locked sub-cvars table, a note in the
  map keys, and cvar pages for the twelve settings plus the read-only
  `vg_fun_venom_available`. The gun is available once the weapon assets
  are installed; the mod does not ship them yet.
- Chapter 5 and the `vg_fun_weaponwar` cvar page (both editions): the
  weapon war mode `venom` and the `!insanity` switch `venom`, both
  available once the Venom's weapon assets are installed.
- Chapter 2 (both editions): new section "Hosting with Pterodactyl"
  (`pterodactyl`) on the VanguardMod egg and the image
  `ghcr.io/vanguardmod/gameserver` from vanguardmod/pterodactyl: importing
  the egg, one server per official profile (cup, fun, insanity, custom)
  with suggested limits, the required variables, `local.cfg`, updating by
  reinstall and pinning ETLegacy/VanguardMod versions.
- Appendix A (both editions): colour-code preview of config-builder
  v0.10.2 (`config-builder-color-preview`), the admin rights `war (X)`
  and `insanity (N)` in the levels editor; config builder screenshot
  re-shot with v0.10.2 (from the media repo).
- Chapter 8 (both editions): new section "Official servers"
  (`official-servers`): the three servers the project runs (Official
  Cup, Fun, Insanity/War, ports 27960-27962), the *Official* badge,
  sorting and filter of the server list, where their configuration lives
  (server-tools `official-servers/`) and how site admins mark a server
  official in /admin (*Mark official* / *Remove official*).
- Appendix A (both editions): new section "Finding a cvar"
  (`config-builder-search`) on the config builder's always-visible search
  (Ctrl+F, all tabs, Enter jumps to the field, Esc clears) with two new
  screenshots; profile files from the editor (Save profile... / Load
  profile file...); the admin permission `bot (I)`; greyed fields with
  "needs X=V" that stay editable.
- Chapter 6 (both editions): cvar page `cg_vg_poisonVignette`, the client
  cvar that scales or switches off the new poison vignette (mod
  vanguard#89); the client cvar group now covers `cg_vg_*` too.
- Chapter 5 (both editions): dog tags and `/vg_drop clip` describe
  VanguardMod's own models by wahke (team-coloured dog tag that hovers,
  spins and bobs, with a pickup sound; flat MP40/Thompson-style
  magazines); new close-up stills of both teams' tags and clips and a
  new GIF of a dropped clip changing hands; the dog tags and drop items
  GIFs re-recorded with the new models (media#19).
- Chapter 3 (both editions): bot control for admins (mod v0.14.0):
  the `!bot` command with its subcommands, the new permission `bot`
  (letter `I`, by default only levels 4 and 5) with an upgrade note,
  the BOTS ... button of the admin menu and the new BOTS panel section
  with screenshots (media `menus/menus-adminbots-*`).
- Chapter 5 (both editions): GIFs for infinite ammo, XP for damage and
  shootable projectiles (media#16, recorded with the mod v0.13.0
  release); the HTML shows the GIF, the PDF a still frame with a note.
- Chapter 5 (both editions): infinite-ammo GIF re-cut with the ammo
  counter inset on the bottom left (media#17); captions say so.
- Chapter 5 (both editions): the eleven weapon-war modes of mod v0.14.0
  (`grenade`, `riflenade`, `flamethrower`, `poison`, `smoke`,
  `binoculars`, `pliers`, `mortar`, `smg`, `mg`, `pistol`) with a
  mode/weapon/rules table, aliases, charge and refill rules; new sections
  for the missile cam (rocket and mortar), the killer cam (with its
  "Killed by" fallback) and the `!war` / `!insanity` admin commands
  (command and switch tables). Locked sub-cvar table extended.
- Cvar pages (both editions): `vg_fun_weaponwar_charge`,
  `vg_fun_weaponwar_pliers_damage`, `vg_fun_weaponwar_pliers_rate`,
  `vg_fun_weaponwar_smoke_damage`, `vg_fun_missilecam`,
  `vg_fun_killercam`, `vg_fun_killercam_time` and the client cvars
  `cg_vgKillerCam` and `cg_vgMissileCam` (since mod v0.14.0).
- Chapter 3 (both editions): permissions `war` (`X`) and `insanity`
  (`N`) and the `!war` / `!insanity` rows of the command table.
- Chapter 3 (both editions): FUN panel - the WEAPON WAR and INSANITY
  rows of mod v0.14.0 and `/vg_adminmenu fun`, with screenshot.
- Chapter 5 (both editions): stills of the flamethrower, smoke and
  mortar wars, the rocket camera and the killer camera, links to the
  GIFs of all eleven new war modes (media repository).

### Changed

- Cvar page `cg_vg_poisonVignette` (both editions): "Since" is now mod
  v0.14.0 (was "unreleased (after v0.13.1)").
- Chapter 3 (both editions): the FUN panel screenshot shows the VENOM
  buttons in the WEAPON WAR and INSANITY rows; Chapter 5 (both editions):
  the dog tags GIF and its PDF still are re-recorded with the brighter
  allied tag, and the killer cam still is re-shot without kill feed or
  respawn text (media repository).
- Cvar pages (both editions): `vg_fun_weaponwar` lists the new modes and
  aliases; `vg_fun_weaponwar_ammo_regen` now takes `-1` (never) and `0`
  means the mode's default (mod v0.14.0).
- Chapter 6 (both editions): the client-cvar group is titled
  "C (cg_vanguard*, cg_vg*, client)"; its id is unchanged.
- Chapter 5 (both editions): dog tags - the allied tag is now described
  as light grey-green (wahke brightened its texture for visibility in
  shadow, vanguard#95), and the own-tag rule
  says explicitly that it holds after a team switch too (the mod's
  pickup now checks the victim's identity before the team); the still
  `fun-modes-dog-tag-model.png` is re-shot with the new allied texture.
- Appendix A (both editions), config builder: describes
  `config-builder-v0.10.0`, the native Go program (fast start, nothing to
  install, command line unchanged). The download table gets an "Editor
  (GUI)" column: `linux-x86`, `linux-armv7` and `windows-arm64` are
  command line only (exit code 3 without a subcommand); the Linux editor
  needs glibc 2.35+ and the OpenGL/X11/Wayland client libraries; the
  Windows folder zip is gone; other systems build from source with Go
  instead of running Python. Screenshots re-taken with v0.10.0 (start
  page, admin levels, cup profile with a validation warning; media
  `config-builder/`); the GIFs of the former Python editor (language
  switch, admin levels, export, profile and validation) are replaced by
  these stills or dropped.
- Chapter 5 (both editions), poison syringes: describes the green poison
  vignette a poisoned player sees (fade, pulse, under the HUD, widescreen,
  spectators, never in cup mode) and links `cg_vg_poisonVignette`; the GIF
  and its PDF still are re-recorded with the vignette (media#18).
- Chapter 3 (both editions): admin menu screenshots re-shot for mod
  v0.14.0 (BOTS ... button in the MATCH column).
- Chapter 3 (both editions): ESC menu and admin menu screenshots re-shot
  with the mod v0.13.1 release build (media#15): the complete logo under
  the ESC menu, no line above ADMIN, and long answers in LAST RESULTS
  wrapped onto the next row; the Last results bullet says so.
- Chapter 3 (both editions): `!put` no longer moves bots to the
  spectators (mod v0.13.1); the command table says why and what to do
  instead (`bot maxbots`).
- Chapter 3 (both editions): admin menu and FUN panel screenshots re-shot
  with the mod v0.13.0 release build (media#14); no chat line, kill feed
  or name shows through the menu window any more.
- Build: `make check` also fails when a `[[cvar.*]]`, `[[cmd.*]]` or
  `[[etl-cvar.*]]` anchor lacks its name as reftext
  (``[[cvar.NAME,`NAME`]]``), with unit tests; README, CONTRIBUTING and
  CLAUDE.md describe the form.

### Fixed

- Cvar `vg_fun_dogtags` (both editions): the tag is VanguardMod's own
  dog tag model by wahke, not the stock mine marker.
- Cvar pages `sv_wwwDownload` and `sv_wwwBaseURL` (both editions): HTTPS
  works (not only plain HTTP); a failed HTTP download falls back to the UDP
  download (the old text tied that to `sv_wwwDlDisconnected`, which it is
  not); the mod PK3 is named `vanguard_vX.Y.Z.pk3`; names are
  case-sensitive and the URL has no trailing slash; both link to the new
  FastDL section.
- All outputs, both editions: a cross-reference to a cvar or command
  showed the section number ("Section 6.3.117" / "Abschnitt 6.3.117")
  instead of the name, in every cvar table, the chapters and Appendix B;
  a reference to an Appendix C row showed `[etl-cvar.NAME]`, one to the
  release-build note `[etl-server-cvars-release-builds]`. The anchors
  now carry the name (or a title) as link text, so references show the
  cvar or command name in monospace. Anchor ids and URLs are unchanged;
  chapter and section references keep their numbers.

## [0.9.0] — 2026-12-06

Describes mod v0.13.0 (fun-mode feature groups: explosives & projectiles,
sprees and insanity, admin fun commands with the FUN panel, play dead,
poison syringes, dog tags, items & classes). Bundled in the v0.13.0
server download.

### Changed

- Chapter 5 and the cvar pages (both editions), mod v0.13.0 QA fixes:
  `vg_fun_kick` has a new bit `64` for armed dynamite (range `0` –
  `127`, `16` = unarmed dynamite only); a kick ends the plant and sends
  the "defused" message. The dog tag now stands upright (new still from
  media#13), and the victim himself may deny his own tag after his
  respawn (`vg_fun_dogtags_deny`).
- Admin menu and FUN panel screenshots (chapter 3, both editions) cropped
  to the menu window; the old ones showed a stray chat line below it.
- Moving hitbox comparison GIF (+ PDF still) re-cut to 16:9 (media#9).
- Hitbox images (chapter 4, both editions) re-shot with the v0.12.0 overlay:
  standing front, prone side and the moving comparison GIF (+ PDF still);
  a sentence says so. Chapter 3: screenshot of the ESC menu with the ADMIN
  entry per edition. Changelog (chapter 2) and `/wg_status` (chapter 8)
  screenshots refreshed from the v0.12.0 release build (media#8).

### Added

- Chapter 5 (both editions), mod v0.13.0: GIFs for fear, instant spawn,
  no charge cost, playing dead, poison syringes, dog tags and wounded
  players being slower (HTML shows the GIF, the PDF a still frame), and
  a still of the dog tag lying in the world (media repository).
- Chapter 3 "FUN panel" / "Spaß-Panel" (mod v0.13.0, vanguard#76): the
  admin menu's FUN ... button and its panel for the admin fun commands
  (target, "All players", which buttons are active, last results), with
  screenshots per edition (media#11); chapter 5 points to it. The admin
  menu screenshots show the new button. The old line "there are no joke
  commands" now points to the fun commands.
- Chapter 5 "Items and classes" (both editions): one GIF per feature
  (drop, pick up any weapon, pack throw, adrenaline sharing, class
  takeover, uniform steal), a still frame in the PDF (media#10).
- Admin fun commands for mod v0.13.0, both editions: chapter 5 section
  "Admin fun commands" (`fun-mode-admin-commands`), the eight new
  permissions and a command row in chapter 3, and 8 cvar pages
  (`vg_fun_tyranny*`) in `cvar/` and `cvar-de/`; still of the admin-fun
  GIF with a link (media repo).
- Chapter 5 "Items and classes", both editions, for mod v0.13.0 (fun
  group A): dropping and giving items (`/vg_drop`), any class picks up
  any weapon, throwing packs further, medics share adrenaline, taking
  over a dead teammate's class, stealing a uniform from behind, and
  the server log lines; 35 new rows in the locked sub-cvar table.
- 35 cvar pages (`cvar/` and `cvar-de/`) for `vg_fun_drop*`,
  `vg_fun_pickany*`, `vg_fun_packthrow*`, `vg_fun_adrenshare*`,
  `vg_fun_classsteal*` and `vg_fun_livesteal*`, listed in chapter 6,
  and command pages for `vg_drop` and `vg_adrenother` (`cmd/` and
  `cmd-de/`), listed in chapter 7.
- Chapter 5 "Explosives and projectiles", both editions, for mod
  v0.13.0 (fun group B): kicking grenades away, party panzer and
  medpack panzer, rocket speed / gravity / guided / homing rockets,
  shooting projectiles out of the air, dynamite fuse time and chain
  reactions; a party-panzer pattern note in "Which keys a map may
  set"; 43 new rows in the locked sub-cvar table.
- 43 cvar pages (`cvar/` and `cvar-de/`) for `vg_fun_kick*`,
  `vg_fun_partypanzer*`, `vg_fun_panzer_*`, `vg_fun_rocket_*`,
  `vg_fun_vulnerable*` and `vg_fun_dynamite_*`, listed in chapter 6.
- Four animations (with PDF stills) from the media repository:
  grenade kick, party panzer, guided rocket, dynamite chain.
- Chapter 5, both editions: media for the fun-pack features that had
  none (mod v0.11.1, media repo PR #5): infinite-sprint, knockback,
  fast-reload and map-gravity GIFs (still in the PDF), headshot-only +
  instagib, regeneration and fall-damage stills with links to the GIFs,
  and the console join line naming a map-set value (`(map: gravity 150;
  ...)`) in the map-settings section.
- Chapter 5, both editions, for mod v0.13.0 (fun-mode group C): new
  sections "Kill announcements", "Killer health and distance", "Fear",
  "Instant spawn", "Infinite ammo", "No charge cost", "Crazy gravity"
  and "XP for damage and skills for every class"; 35 rows in the
  locked sub-cvars table; the map-keys section notes that the sound
  paths are not map-settable.
- 35 cvar pages in `cvar/` and `cvar-de/` (`vg_fun_sprees*`,
  `vg_fun_killerhp*`, `vg_fun_fear*`, `vg_fun_instantspawn*`,
  `vg_fun_infiniteammo*`, `vg_fun_nocharge*`, `vg_fun_crazygravity*`,
  `vg_fun_damagexp`, `vg_fun_classmod_carry`), included in chapter 6.
- Chapter 5: kill-announcement GIF (still in the PDF), killer-info and
  crazy-gravity stills with links to the GIFs (media repo).
- Fun Mode group D (chapter 5, EN + DE; describes mod v0.13.0): new
  sections "Playing dead", "Poison syringes", "Dog tags" and "Wounded
  players are slower" (ids `fun-mode-pack-playdead`,
  `fun-mode-pack-poison`, `fun-mode-pack-dogtags`,
  `fun-mode-pack-hurtspeed`) with a cvar table each, plus an example
  config (`fun-mode-pack-group-d-example`). 31 new cvar pages
  (`vg_fun_playdead*`, `vg_fun_poison*`, `vg_fun_dogtags*`,
  `vg_fun_hurtspeed*`, EN + DE, chapter 6) and the player commands
  `vg_playdead` and `vg_dogtags` (EN + DE, chapter 7).

## [0.8.0] — 2026-12-05

Describes mod v0.12.0 (console-free admin panel, multi-region hitbox
overlay). Bundled in the v0.12.0 server download.

### Added

- Chapter 3 "Admin panel" and command page `vg_adminpanel`, both
  editions, for mod v0.12.0: the console-free admin panel (RESULTS,
  BANS with UNBAN, ADMIN CHAT, player search), the LAST RESULTS strip
  and INFO PANEL button of the admin menu, the ESC-menu ADMIN entry;
  screenshots per edition.

### Changed

- The website (chapter 10, EN + DE): the German edition names every
  button and section with the German UI text of the site (*Verknüpfungscode
  anfordern*, *Clan gründen*, *Clan-Admin öffnen*, *Leitung übergeben*,
  roles *Anführer*/*Offizier*/*Mitglied*, …) instead of the English labels.
  Both editions note that the sign-in pages and the clan admin panel follow
  the user's language (EN/DE switch); the German edition shows the German
  /clan-admin screenshots; the account, clan and clan-admin screenshots in
  `images/` are refreshed from the media repo (current site UI).

- The website (chapter 10, EN + DE): screenshots of the account page, a
  clan page, the /clan-admin members page and the show-once invite link,
  plus a GIF of the player link code (still frame in the PDF). Taken on a
  local copy of the site with demo data; source: the media repository.

- Multi-region hitbox (chapter 4, EN + DE; describes mod v0.12.0): the
  HEAD region now sits on `tag_head` and turns with the head. A new
  bullet under lag compensation covers the renderer-exact skeleton
  (short-way angle lerp, legs/torso blend). A note explains that the dev
  overlay up to v0.11.x drew the capsules without the upper-body
  rotation (draw-only error). The `VG_DIAG_DUMP` sample shows the new
  head-frame lines and the `stock head ... gap=` line.

## [0.7.1] — 2026-12-05

Describes mod v0.11.1 (admin menu fixes). Bundled in the v0.11.1 server
download.

### Added

- In-game GIFs from the test rig, both editions (HTML shows the GIF, the
  PDF a still frame with a note): chapter 4 helmet pop, HUD head icon with
  and without helmet, stock boxes vs. multi-region hitboxes on a running
  bot; chapter 5 double jump, throwing knives, shove, goomba stomp,
  dragging. Low gravity and weapon war `panzer` show a still with a link
  to the GIF in the media repository, to keep the embedded GIF weight per
  edition under 6 MB.

### Changed

- Chapter 3 "In-game admin menu", both editions, for mod v0.11.1: new
  button names (REPORT, MUTE CHAT, RESTART THIS MAP ... / German MAP NEU
  STARTEN, TEAMS SPERREN, STUMMSCHALTEN ...), greyed-out buttons for
  commands the level lacks, input boxes and duration selector, the
  mouse-cursor fix; two screenshots per edition (level 5 and level 1).
  `vg_adminmenu` command page updated in both editions.
- Appendix A, both editions: `vg_admin_historyexpire`, `vg_fun_mapsettings`,
  `vg_fun_gravity` and `vg_fun_weaponwar off`/`none` are named as new in
  mod v0.11.0 (was "new after v0.10.0"); config builder v0.8.1 shows
  "since v0.11.0" for them.

## [0.7.0] — 2026-12-05

Describes mod v0.11.0 (admin menu, name history, client language,
map-defined fun settings). Bundled in the v0.11.0 server download.

### Added

- Chapter 9, both editions: ETPub → VanguardMod mapping tables in
  `[[migration-etpub]]` (43 cvar rows, 35 command rows; ETPub's shrubbot
  commands differ too much from Jaymod's to reuse that table), checked
  against ETPub 1.0.0 and the VanguardMod source. Only cvar/command
  names and documented behaviour from the public ETPub source tree are
  used (ET SDK licence, not GPL; sources cited above each table). No new
  headings.

- `tools/gen_reference.py` derives which ETLegacy cvars VanguardMod
  release builds lack or ignore, from the `#ifdef`s of the mod's
  `g_cvars.c` and the CMake flags of its release workflows (no hand list
  of names; two commented "no effect" rules for the XP saver stub and the
  `db_*` cvars). `make reference` warns when an Appendix C row of such a
  cvar lacks the release-build note (or carries a stale one), in both
  editions, and Appendix B marks them in its ETLegacy table. Unit tests
  in `tools/test_gen_reference.py`, run by `make check` and CI.

- Installation chapter (EN + DE): new section "Language (English /
  German)" (`client-language`) — the mod's own texts follow the client's
  `cl_lang`; how to switch and what stays English (mod: first release
  after v0.10.0).
- Animated GIFs of the config builder v0.7.0 in Appendix A, both
  editions (from the media repository's `gifs/`; the German edition
  shows the German UI): switching the language, choosing a profile with
  a validation warning and the live preview, the admin levels editor
  with a duplicate level number, and the export of `server.cfg` plus
  `vg_adminlevels.cfg`. The PDF shows a still frame of each with the
  note "Animation in the HTML/online version"; about 0.5 MB of GIFs per
  edition. No new headings.

- Admin system phase 2 (mod release after v0.10.0), both editions:
  in-game admin menu (`[[admin-menu]]`) and tab completion
  (`[[admin-tab-completion]]`), name history (`[[admin-name-history]]`),
  the commands `!finger`, `!seen`, `!ac` / `/ac`, `!report` and the
  offline `!ban #id`, the permissions `finger`, `seen`, `adminchat`,
  `report`, the new default levels with an upgrade note, the cvar page
  `vg_admin_historyexpire` and the command page `vg_adminmenu`.
- Fun Mode for map makers (mod release after v0.10.0, vanguard PR #58),
  both editions: chapter 5 section "For map makers" / "Für Mapper"
  (`[[fun-mode-map-settings]]` with `-worldspawn`, `-sidecar`, `-keys`,
  `-server`, `-no-script`, `-testing`): worldspawn keys, the sidecar
  `maps/<mapname>.vgfun`, the key whitelist, how overrides apply and are
  logged, why there is no mapscript command. New cvar pages
  `vg_fun_gravity` and `vg_fun_mapsettings`.

- Contributor guide for the manual: `CONTRIBUTING.md` and
  `CONTRIBUTING.de.md` (build and check, English + German rule, section
  ids, changelog rule), linked from the README. No change to the book.

- Chapter 9 (Migration), both editions: new section "From the ETLegacy
  `legacy` mod" (`[[migration-legacy]]`) with a cvar table (what changes:
  `fs_game`, no Lua / rating / prestige in release builds, no-op XP
  saver, netcode profile, hit model) and a WolfAdmin → VanguardMod
  command table; filled Jaymod cvar and command tables and an N!tmod cvar
  table. All rows come from public sources (cited in comments above each
  table) and were checked against the mod source; tables now have a
  Status column (same / renamed / different / not available /
  VanguardMod-only).

### Changed

- Both editions: every "release after v0.10.0" / "unreleased"
  ("Release nach v0.10.0" / "unveröffentlicht") label of the admin
  phase 2, map settings, `vg_fun_gravity`, `vg_fun_mapsettings` and
  `vg_fun_weaponwar off` now names v0.11.0 (chapters 3, 5, 9 and the
  cvar/command pages).
- Appendix A and C, both editions: config builder v0.8.0 (server-tools
  PR #29). The builder now marks the fields that release builds lack or
  ignore (grey name, orange note, not written at their default, warning
  when set), and the release-build note in Appendix A says so. Appendix A
  also gets the admin phase 2 rights `finger`/`seen`/`adminchat`/`report`,
  the phase 2 default levels template, `vg_admin_historyexpire`,
  `vg_fun_mapsettings`, `vg_fun_gravity` and `vg_fun_weaponwar off`/`none`,
  and the tab count goes to 334 cvars. Appendix C lists
  `vg_admin_historyexpire` in the _Server Admin_ tab. The fun-pack note no
  longer calls the pack unreleased (it shipped in mod v0.10.0).

- Chapter 3, admin menu (EN + DE): the unmute button is labelled UNMUTE
  (was UN-MUTE), REFRESH added to the list; the German edition gives the
  German button labels with the English names in brackets.

- Chapter 9: the "what VanguardMod offers" table is updated to v0.10.0
  (full `vg_fun_*` list, admin phase 2). The placeholder rows for
  NoQuarter, silEnT, ETPub and ETPro are replaced by short notes, and the
  unverified ETPro `g_realBody` row is removed (no public ETPro source
  confirmed it; `g_realBody` now appears in the N!tmod table).
- Chapter 5 "Infinite sprint and gravity" (id `fun-mode-pack-movement`
  unchanged) and "Which features are on?" describe `vg_fun_gravity` and
  the map-settings info; `vg_fun_weaponwar` accepts `off` / `none`;
  `vg_fun_lowgrav` explains how it combines with `vg_fun_gravity`.
- Chapter 3: "Planned: GUI and phase 2" is now "Planned: phase 3" (same
  id `admin-gui-plan`); the done items moved to their own sections.
- "The release after v0.9.0" placeholders now say v0.10.0, both editions:
  the "Since" rows of the cvar and command pages, the prose in chapters
  2, 3, 4, 5, 7, 8, 9 and 10 and on the `wg_bridge`, `vg_status` and
  `wg_status` pages, and the source comments. References to the release
  after v0.10.0 (admin phase 2) are unchanged. Chapter 5's fun-mode cvar
  table marks the 18 fun-pack rows "since v0.10.0" instead of
  "unreleased"; the chapter 9 admin row is merged with the phase-2 items
  (admin chat, reports, menu: release after v0.10.0).
- Multi-region hitbox diagnostics (EN + DE): the `VG_DIAG: mdx_hit_test`
  line now shows `attacker=`/`target=`, and the new `VG_DIAG: hit` line
  (region, damage, health before the hit, helmet state) is documented
  (mod v0.10.0).

### Fixed

- Appendix C (both editions) no longer says every ETLegacy cvar works on
  VanguardMod: a new note (`[[etl-server-cvars-release-builds]]`) and
  the rows themselves mark `lua_modules`, `lua_allowedModules`,
  `g_luaModuleList`, `g_skillRating`, `g_prestige`, `g_allowBotSwap`
  (debug builds only) and `g_synchronousClients` as not available in
  release builds, `g_xpSaver`, `g_xpSaverMaxAge`, `db_mode` and `db_uri`
  as without effect, and `omnibot_path`, `omnibot_flags` and
  `omnibot_playing` as not available on linux-armv7. Appendix A notes
  the config builder fields concerned, chapter 7's `bot` row mentions
  linux-armv7 and chapter 9 links the note.

## [0.6.1] — 2026-12-05

### Fixed

- The single-file HTML downloads (`vanguardmod-manual-vX.Y.Z.html`,
  `-de.html`) now embed their images (`-a data-uri`); before, they linked
  `../images/` and showed no screenshots when opened on their own.

## [0.6.0] — 2026-12-05

### Added

- Screenshots from the new media repository (vanguardmod/media, copied
  into `images/` with their media file names): start-up banner and in-game
  changelog menu (installation chapter), multi-region hitboxes standing,
  prone and with bullet traces plus how to show them with `vanguard_dev 1`
  and `cg_vanguardDevMultibox` (hitbox chapter), throwing knife, double
  jump, panzer weapon war and `/vg_funinfo` (Fun Mode features),
  `/wg_status` (WolfGuard chapter) and the config builder (Appendix A; the
  German edition shows the German UI). In-game and console shots are
  cropped to the subject in the manual copies to keep the PDF small; the
  full 1280x720 shots stay in the media repository. Captions in both
  editions; no new headings.

- Admin system (mod release after v0.9.0; owner decision 2026-12-05: own
  implementation, no Lua suite): chapter 3 *Server Admin* rewritten for
  the real system — identity, synopsis, targeting, durations, operation
  and files, quickstart (first admin via `vg_admin_setlevel`), permission
  table with letters, protection, default levels, editing levels,
  command table, local vs. WolfGuard bans, logging/privacy, security,
  planned GUI; new section ids `#admin-identity`, `#admin-targeting`,
  `#admin-durations`, `#admin-files`, `#admin-protection`,
  `#admin-default-levels`, `#admin-commands`, `#admin-local-bans`,
  `#admin-logging`, `#admin-security`, `#admin-gui-plan`. Cvar pages
  `vg_admin`, `vg_adminlevels`, `vg_admindb`, `vg_adminlog`,
  `vg_admin_warnexpire`, `vg_admin_warnlimit` and command pages `vg_adm`,
  `vg_admin_setlevel`, each also in German (`cvar-de/`, `cmd-de/`).

- Global WolfGuard ban list (mod release after v0.9.0): new section
  *Global ban list* (`#wolfguard-banlist`, with `#wolfguard-banlist-trust`
  and `#wolfguard-banlist-files`) in the WolfGuard chapter, cvar pages
  `wg_banlist`, `wg_banlist_url`, `wg_banlist_interval` and the
  serverinfo key `wg_bl`, command pages `wg_banlist_status` and
  `wg_banlist_refresh`, a privacy-table row, the `Ban list` banner line
  (installation chapter, `wg_status`) and the note on `wg_bridge` that
  the list is enforced without the bridge; German pages in `cvar-de/`
  and `cmd-de/` and the German chapter texts.

- `images/README.md`: screenshots come from the new
  [vanguardmod/media](https://github.com/vanguardmod/media) repository and,
  like the logo, are Copyright (c) VanguardMod, all rights reserved — not
  covered by this repository's GPL.
- Fun Mode feature pack (mod release after v0.9.0): cvar pages for the
  18 new cvars (`vg_fun_shove*`, `vg_fun_goomba*`, `vg_fun_weaponwar*`,
  `vg_fun_headshotonly`, `vg_fun_instagib`, `vg_fun_infinitesprint`,
  `vg_fun_lowgrav`, `vg_fun_regen_*`, `vg_fun_knockback`,
  `vg_fun_dragbodies`), the command page `vg_funinfo`, a new section
  *Fun Mode features* (`#fun-mode-pack`) in the Cup vs Fun chapter (EN
  and DE), the new rows in the locked sub-cvar table and the
  `Active features` line of `vg_status`; German pages in `cvar-de/` and
  `cmd-de/`. The "no announcement on
  connect" note is replaced by the join line.
- German edition, phase 2: every cvar and command page is translated
  (`cvar-de/`, 103 pages; `cmd-de/`, 7 pages; same file names and ids as
  `cvar/` and `cmd/`). German chapters 6 and 7 include them; the
  "noch englisch" notes are gone. `tools/check_editions.py` requires a
  German counterpart with the same ids for every English page. The
  web-bundle workflow exports `cvar-de/` and `cmd-de/` when a docs tag
  contains them.
- German edition, phase 2: the Appendix C tables are translated in
  `book-de/` (327 rows, same anchors and defaults; group titles,
  explanations and the "cannot set in server.cfg" reasons in German).
  `tools/check_editions.py` fails when an English Appendix C row is
  missing in German, when its default differs, or when a German row has
  no English one.
- Appendix A / Appendix C, config builder 0.6.0 (server-tools PR #22):
  the Fun Mode tab entry in Appendix C links the 18 fun-mode feature-pack
  cvars the builder now offers (EN and DE); Appendix A gets a note on them
  (cup lock: warning when changed with `vg_fun 0`; a misspelled
  `vg_fun_weaponwar` is an error), the cvar count is 325, and the
  "release after config-builder-v0.5.0" wording now names
  `config-builder-v0.6.0`; the download section names v0.6.0 as the
  current version (all nine binaries attached).
- Appendix A, config builder: the user interface is bilingual
  (English/German; OS locale, menu *Language / Sprache*, `--lang en|de`,
  `VGM_LANG`); generated `server.cfg` and cvar names stay English
  (server-tools PR #21).
- German edition of the manual (`book-de/`, `make pdf-de html-de
  web-de`; `make all` builds both editions). Same section ids as the
  English book, German captions (Kapitel, Anhang, Hinweis, ...).
  Releases attach `vanguardmod-manual-vX.Y.Z-de.pdf`, `-de.html` and
  `-de-web.zip` next to the unchanged English assets; the web bundle
  manifest gets a `lang` field. Phase 1: the cvar/command pages and the
  Appendix C tables are still English; Appendix B gets German headings
  (`tools/gen_reference.py --out-de`).
- `tools/check_editions.py` (`make check`, run in CI and before a
  release): fails when a chapter exists in only one edition, when the
  explicit ids of an English/German file pair differ, or when a heading
  has no explicit id.

### Changed

- Chapter 3 (`#server-admin`): the "no admin system" notice and the
  shrubbot reference model are replaced by the real admin system; the ids
  `#_synopsis`, `#_operation`, `#quickstart-checklist`, `#privileges`,
  `#_examples` and `#managing-acls` (now *Editing levels and permissions*)
  are kept. Chapter 7 intro and the migration chapter (table row,
  Jaymod, silEnT, ETPub) no longer say that VanguardMod has no admin
  system.

- Every section heading in `book/` now has an explicit id. The ids are
  the ones Asciidoctor generated before (e.g. `_about_this_manual`), so
  no URL changed; they are frozen so a translated title cannot change
  them.
- The same for every sub-section heading inside the `cvar/` and `cmd/`
  pages (`[[_see_also_7]]`, `[[_examples_6]]`, ...): explicit ids with
  exactly the previously rendered values (the full id list of the
  rendered English and German books is unchanged, with and without
  `make reference`). `tools/check_editions.py` now also fails on a heading
  without explicit id in `cvar/` and `cmd/`; new pages use page-named ids
  (`[[vg_fun_goomba-see-also]]`, see README "Editions").

- Appendix A, config builder: explanation under every field, the
  section list, empty password fields for the `none` default, and the
  `VanguardMod Server` placeholder host name in the profiles
  (server-tools PR #20). Appendix C: clearer password and `sv_master1`
  explanations.
- Appendix C "ETLegacy server cvars": every server-side ETLegacy 2.83.2
  cvar with its source default and a short explanation, grouped like the
  Config Builder's tabs, plus the cvars that cannot be set in
  `server.cfg`. Appendix A gets a "Tabs and fields" section for the
  extended builder. `tools/gen_reference.py` checks Appendix C against
  the mod source (missing rows, rows without code, wrong defaults), adds
  an ETLegacy server cvar table to Appendix B and writes it to the JSON
  output.
- Account linking in game (mod after v0.9.0, vanguard PR #42): command
  page `vg_link` in chapter 07, cvar pages `vg_link_enable` and the
  read-only serverinfo key `vg_link` (contract: `<c>.<g>`, up to three
  entries, 120 s) in chapter 06.

### Changed

- Chapter 10, `website-player-link`: renamed to "Linking your player to
  your website account" (anchor unchanged) and rewritten for the
  working `/vg_link` command; the "does not work yet" box is gone.
- Chapter 08 privacy table: the `guid_sha256` of a player who uses
  `/vg_link` is visible in serverinfo for two minutes.

## [0.5.0] — 2026-12-05

Describes mod v0.9.0.

### Added

- Throwing knives (fun mode, mod v0.9.0): cvar pages for
  `vg_fun_throwknives`, `_count`, `_damage`, `_speed`, `_classes` and
  `_lifetime` in chapter 06, and a command page for `vg_throwknife`.
- WolfGuard bridge and enforcement (mod v0.9.0), chapter 08: new sections
  "The bridge to the agent" (`wolfguard-bridge`, with its log lines and
  the open test agent `tools/wg_test_agent.py`), "Enforcement"
  (`wolfguard-enforcement`), "Deny cache" (`wolfguard-denycache`) and
  "Serverinfo keys" (`wolfguard-serverinfo`).
- Cvar pages `wg_bridge`, `wg_bridge_secret`, `wg_announce`,
  `wg_appeal_url`, `wg_cvarrules`, `wg_agent` and `wg_proof`; command
  pages `wg_players`, `wg_denycache` and `wg_cvarrules_apply` (internal
  marker). Appendix B now has full coverage for mod v0.9.0.
- `wg_status`: the player command `/wg_status`, and the new status lines
  (enforcement, serverinfo, cvar rules, players, bridge, deny cache).
- Chapter 05: `wg_cvarrules` in the rule switch table, the server-side
  `rate`/`snaps` check with its `cvar_violation` log line and the 10 s
  grace period, own rule sets via `wg_cvarrules <name>`, the 960-byte
  refusal of named sets.
- Chapter 02: "Upgrading from v0.8.x to v0.9.0" (`upgrading-to-0.9.0`).
- `tools/gen_reference.py`: resolves cvar defaults written as a string
  macro (`wg_appeal_url` was missing from Appendix B) and finds the
  console commands the WolfGuard bridge handles itself (`wg_denycache`).

### Changed

- Appendix A: config builder v0.5.0 (WolfGuard tab, `vanguard_cup_cvarrules`,
  the expected "unknown cvar" warning for `wg_telemetry_salt`); download
  examples point at v0.5.0.
- Start-up banner as printed by mod v0.9.0 (`WolfGuard: phase 2 bridge
  (verdicts via agent)`, `Provider: bridge off (no enforcement)` and the
  other `Provider` states) in chapters 02 and 08 and on the `wg_status`
  page, with a table of the older wordings.
- Chapter 08: the parts table (bridge and test agent shipped, agent not
  public yet), "What a banned user sees" with the real v0.9.0 kick and
  ban messages instead of the illustrative example, the `act` log line
  format with end time, source and outcome, and the privacy table (no
  name, IP or raw GUID over the bridge; deny cache file).
- Console lines of the client cvar rules: `WolfGuard: cvarrules ...`
  replaces the v0.8.1 `VG_Netcode: applying cup client cvar rules` line
  (chapters 04 and 05, `vanguard_netcode_profile`,
  `vanguard_cup_cvarrules`).
- Throwing-knife cvar pages: "Since" is now v0.9.0.

## [0.4.0] — 2026-12-04

### Added

- Cup client cvar rules (mod v0.8.1): new section "Client cvar rules (cup
  servers)" in chapter 05 -- the `sv_cvar` mechanism, turning the rules on
  and off (`vanguard_netcode_profile cup`, `vanguard_cup_cvarrules`,
  `rcon exec`, a `.config` `init` block, `sv_cvarempty`) and why an exec in
  `server.cfg` is not enough, what happens on a violation (silent reset, no
  report yet), the full rule table (tripwires, visual, network and input)
  with reasons, custom rule sets, and the pitfalls (`0` in `IN`/`OUT`, the
  1024-byte limit and the new warnings, `EQ` string compare). A short
  player-facing list "Settings a cup server enforces" in the same chapter,
  and a pointer from chapter 08.
- Cvar page for `vanguard_cup_cvarrules`; `vanguard_netcode_profile` and the
  cup-profile console example in chapter 04 mention the rules.
- Chapter 02: "Upgrading from v0.8.0 to v0.8.1", and the licence files in
  the release archives (`COPYING.txt` and `ACKNOWLEDGEMENTS.md` since
  v0.8.1).

### Changed

- Chapter 02, profile 2 (`cup-eslruleset.cfg`): uses
  `vanguard_netcode_profile "cup"` instead of a bare `sv_fps 40`, so the
  example also gets the v0.8.1 client cvar rules.
- Start-up banner and `wg_status` (chapter 02, chapter 08, `wg_status`
  page): quoted as printed by mod v0.8.1, `WolfGuard: phase 1 (log-only
  signal collection)` and `Provider: null (no enforcement)`, with a note
  that v0.8.0's `WolfGuard: [ NOT INCLUDED ]` / `Protection: disabled`
  meant the same. Removes the `TODO(banner)` notes.

## [0.3.0] — 2026-12-04

### Added

- Appendix A: the updater `vanguard-update` (server-tools): install with
  pipx or as a single file, the stop / update / start workflow, all options
  and exit codes, backups and `--rollback`, what it changes and what it never
  touches (`server.cfg`, logs, telemetry), cron and Windows Task Scheduler
  examples, the GitHub API limit, and the update status the website's server
  admin panel shows per server.
- Chapter 02: supported platforms for mod v0.8.0 (Linux x86_64, i386,
  aarch64, armv7 without bots; Windows x64 and x86; macOS universal; Windows
  on ARM uses the x64 modules), the server and client archives, and a section
  on upgrading from v0.7.x to v0.8.0.

- WolfGuard phase 1 (mod v0.8.0): cvar pages for `wg_telemetry`, `wg_checks`
  and `wg_integrity` in a new `wg_*` section of chapter 06; chapter 08 gets
  "Open signal collection" (telemetry, the five plausibility checks with
  their limits and log line, config integrity, the `WolfGuard: act` line)
  and two privacy rows; chapter 02 shows the integrity line at boot and the
  `[ALERT]` lines for a rejected provider; `wg_status` documents its new
  Provider/Telemetry/Checks/Integrity blocks. Telemetry is described as
  pseudonymous (no names, no raw GUIDs, no IPs), with a page for the new
  secret `wg_telemetry_salt` that keys the GUID hashes. Matches vanguard#28:
  check lines identify players by slot and `guid_hash` (no name), the
  `level` telemetry record on a 1↔2 switch, the salt in
  `etconfig_server.cfg` and the fixed-salt advice for containers and
  panels, the per-command cost of the default-on checks, and the first
  integrity evaluation one second into the map (one line per game start
  plus one per change).
- Appendix B, *Generated reference*: every cvar (name, default, flags,
  module) and console command VanguardMod registers, read from the source
  of the latest mod release by `tools/gen_reference.py` (`make reference`),
  with the developer comments from the code as collapsible source notes.
  Builds without network fall back to a placeholder appendix.
- Coverage check: CI, the release and the web-bundle workflow report cvars
  and commands without a page in `cvar/` / `cmd/` (and pages without code)
  as warning annotations; they never fail a build.
- Website bundle `vanguardmod-manual-vX.Y.Z-web.zip` (`make web`,
  `tools/web_bundle.rb`): per-chapter HTML fragments, `manifest.json`,
  `search-index.json`, `reference.json`, attached to every release for
  vanguardmod.com's `/docs` pages.
- `web-bundle.yml`: daily (and manual) check of the latest mod release;
  when it changed, the latest published docs release gets a rebuilt
  bundle, PDF and HTML so Appendix B matches the mod.
- Website pages for operators and players: chapter 08 *Server
  registration* now follows the server admin panel (becoming an operator,
  registering and verifying a server, API keys with abilities, shown once,
  never in a cvar; the heartbeat API; bans/appeals/dashboard in the panel;
  the agent's key file marked as planned) and closes the server-key TODO;
  new chapter 10 on the account page (two-factor sign-in, linking a player
  with `/vg_link`, which needs a future WolfGuard release; account
  deletion) and clans (`/clans`, founding, `/clan-admin`, invite links);
  chapter 01 lists the clans, account, online manual, trackers and server
  admin, and *Where to get help* names the website trackers; a privacy row
  for the website's security logs (IPs erased after six months).
- Links to the website's news page ({vg-website}/en/news) in chapter 01 and in
  the upgrade section of chapter 02, including the `?source=mod` filter for
  mod release notes.

- Cvar pages for the six cvars in the v0.7.4 code that had none (found by
  the reference generator's coverage check): the client overlay filters
  `cg_vanguardDevAlpha`, `cg_vanguardDevHitboxes`, `cg_vanguardDevMultibox`
  (new client group in chapter 06) and the diagnostics `vanguard_diag_branding`,
  `vanguard_diag_movement`, `vanguard_perf_stats`.

- Links to the website's public pages: downloads (chapter 02, chapter 01,
  appendix A), server list and player profiles (chapter 01), and the cup and
  fun leaderboards (chapters 01 and 05). Chapter 05 now says how each board
  ranks: cup by a single ELO rating from rated cup matches, fun by total
  score.
- Players with a publicly listed ban are hidden from both leaderboards and
  get a *Banned* note on their profile (chapters 05 and 08); the server list
  shows each verified server's address with a copy button and an `et://`
  connect link (chapter 01).

### Changed

- Chapter 02 describes the v0.8.0 layout: the server unpacks
  `vanguard-vX.Y.Z-server.zip` (loose `qagame`/`tvgame` for seven platforms),
  the PK3 carries only `cgame`/`ui`; the quick install and the upgrade
  procedure no longer say that the PK3 alone is the whole mod, and the
  upgrade points to `vanguard-update`. The boot banner examples in chapter 02
  and `wg_status` show v0.8.0.

- WolfGuard build model (owner decision D1, mod v0.8.0): chapters 02 and 08
  and `wg_status` no longer describe a "community" and a "protected" build.
  There is one open mod build for every server; judging moves to a separate,
  closed WolfGuard agent (planned). New section "How WolfGuard is put
  together"; server registration is described as the agent's planned flow;
  the boot-banner smoke test explains why every server shows
  `[ NOT INCLUDED ]` for now.

- README: brought up to date with the repository (chapter and `cmd/` layout,
  independent manual versioning, draft releases from tags, CHANGELOG rule);
  dropped the wrong claim that the mod release zips bundle the manual.
- Chapter 08: appeals now go through the live website form
  ({vg-website}/<locale>/appeal: verified account, ban-id, 30–5000 character
  statement, optional evidence link, one open appeal per ban, no kicks, no
  guaranteed response time) instead of Discord. Ban detail pages use the
  `WG-XXXX-XXXX` id (old numeric URLs are gone), id lookup is tolerant of
  case, dashes and I/L/O. New "Public ban API" section for
  `/api/v1/bans`.
- Mod v0.7.4 is released: the "upcoming" marks on the Tier-2 fall-damage and
  fast-reload cvars are gone (chapter 05 and the cvar pages), and their
  "Since" now says v0.7.4, because v0.7.3 was never released. Chapters 02, 03,
  04 and 09 name v0.7.4 instead of "the v0.7.4 development line"; the boot
  banner examples (chapter 02, `wg_status`) show v0.7.4.
- Double-jump (chapter 05 and `vg_fun_doublejump`): notes that it only
  works mid-air, with client prediction, from v0.7.4 on.
- Appendix A follows config-builder v0.4.0: errors vs warnings (exit code
  `0` with warnings only, `generate` writes the file unless there is an
  error), `--warnings-as-errors`, the new text and JSON output, and which
  release files to expect (all nine platforms from server-tools#14, all
  attached to v0.4.0 as the first such release: Linux
  x64/ARM64/x86/ARMv7, Windows x64/x86/ARM64, macOS ARM64/x64; only Linux
  x64 and Windows x64 guaranteed, the others when their build succeeds;
  glibc floors; macOS quarantine; Windows GUI-subsystem output; run from
  source with Python 3.10+ everywhere else).

### Fixed

- The web bundle and the daily refresh printed the manual version as
  "vv0.2.0" in the preface; they now pass the bare number like the release
  build.

## [0.2.0] — 2026-12-04

### Added

- Chapter 06 now includes the 13 cvar pages written in PR #5
  (`vanguard_dev`, `vanguard_dmg_*`, `vanguard_hitbox_mode`,
  `vanguard_netcode_profile`), sorted into the `vanguard_*` section.
- Cvar page for `g_debugHitboxes` (inherited ETLegacy cheat cvar that outlines
  engine bounding boxes), in a new "Debugging" group of chapter 06.
- Appendix A "Server Tools": the config builder from the server-tools
  repository (download from GitHub Releases, the `cup`/`public`/`scrim`
  profiles, `generate`/`validate` on the command line and their exit codes),
  with a note on the error/warning split coming after config-builder v0.3.0.

### Changed

- Chapter 08: ban tiers now follow the canonical five-tier model
  (observed, flagged, kick, temp ban, global ban) shared with the mod and
  the website; the old three-tier table and the tier-model TODO are gone.
- Chapter 08: links the public ban list ({vg-website}/en/bans and /de/bans)
  and says what it shows (running temp bans, global bans in force) and never
  shows (observed/flagged/kick, IP, GUID, admin data); new temp bans always
  have an end date, migrated ones may not. The ban-id format is now
  `WG-XXXX-XXXX` (Crockford base32). Appeals describe today's Discord route;
  the website form is announced but not linked until it is live.

### Removed

- Chapter 06: the TODO for `vanguard_falldamage_profile`. That cvar was never
  built; fall damage is tuned with the `vg_fun_falldmg_*` cvars instead.

## [0.1.0] — 2026-12-04

### Added

- `CHANGELOG.md`; the release workflow now uses the matching section as the
  release description.
- `ROADMAP.md`: cross-repo roadmap of planned and finished work (PR #2).
- Cvar reference for all 20 `vg_fun_*` sub-cvars, one page each: fall
  damage (mod v0.7.1), double-jump (v0.7.2), Tier-2 landing thresholds and
  stun (v0.7.3, upcoming), fast reload (v0.7.4, upcoming) (PR #1).
- Session end rule in `CLAUDE.md` (PR #3).
- Command pages under `cmd/` for the VanguardMod server console commands
  `vg_status` and `wg_status`, with their real output; chapter 07 now
  includes them and lists all inherited ETLegacy server console commands.
- Cvar pages for `vanguard_netcode_profile`, `vanguard_dev`,
  `vanguard_hitbox_mode` and the ten `vanguard_dmg_*` multipliers (not yet
  included in chapter 06, to avoid a conflict with PR #1).
- Chapter 02: the exact boot banner (community and protected build) and the
  `VG_Hitbox` / `VG_Netcode` / `VG_Fun` start-up lines; the `mode=` tags in
  the game log.
- Chapter 04: lag compensation (bone state is rewound, history window per
  `sv_fps`, netcode profiles) and the real `VG_DIAG:` / `VG_DIAG_DUMP:` line
  formats.
- Chapter 09: table of what VanguardMod offers on the target side of a
  migration.

### Changed

- Chapter 05 (Cup vs Fun Mode): the locked sub-cvar table is filled in; the
  connect-announcement placeholder now describes what the mod actually does
  (server-info cvar, console banner, `VG_Fun` log line, `vg_status`) (PR #1).
- Open TODOs in chapters 02, 03, 08 and 09 that need a decision or data from
  the project owner now say exactly what is missing.
- `Makefile`: `cmd/` pages are build dependencies.

### Fixed

- `vg_fun` page: introduced in mod v0.7.0 (not v0.5.3), `CVAR_SERVERINFO`
  flag added, the non-existent `vg_fun_lowgravity` example removed (PR #1).
- Locked sub-cvars are *ignored* while `vg_fun 0`; they do not snap back to
  the cup default (PR #1).
- Chapter 03: states that VanguardMod has no `!`-command admin system and no
  admin-file cvar (release builds also have no Lua, so no WolfAdmin); lists
  what admins use instead (rcon, server console commands, referees).
- Chapters 01, 02, 03, 07, 09 and `g_motd`: removed references to the
  non-existent `!admintest`, `!help`, `!levedit` and `!ready`; the rcon
  example uses `/rconPassword` instead of the non-existent `/rcon login`.
- Chapter 02: stats endpoints are marked as not implemented; `VG_DIAG` lines
  go to the server console / `etconsole.log`, not to `g_log`.
- Chapter 04: the impactpoint table now matches the mod's enum and
  `human_base.hit` (there is no NECK or ARMS impactpoint; values were off by
  one); strict mode off applies `vanguard_dmg_default`, not the legacy AABB.
- `vanguard_hitbox_debug`, `vanguard_diag_dump`, `vanguard_hitbox_strict`:
  output location, dump re-arm behaviour, and strict mode is not locked by
  `vg_fun`.
- Chapter 08: notes the actual rejection text `WolfGuard: connection
  rejected` and the three-vs-four ban tier mismatch with `WOLFGUARD.md`.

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

[Unreleased]: https://github.com/vanguardmod/docs/compare/v0.12.0...HEAD
[0.12.0]: https://github.com/vanguardmod/docs/compare/v0.11.0...v0.12.0
[0.11.0]: https://github.com/vanguardmod/docs/compare/v0.10.0...v0.11.0
[0.10.0]: https://github.com/vanguardmod/docs/compare/v0.9.0...v0.10.0
[0.9.0]: https://github.com/vanguardmod/docs/compare/v0.8.0...v0.9.0
[0.8.0]: https://github.com/vanguardmod/docs/compare/v0.7.1...v0.8.0
[0.7.1]: https://github.com/vanguardmod/docs/compare/v0.7.0...v0.7.1
[0.7.0]: https://github.com/vanguardmod/docs/compare/v0.6.1...v0.7.0
[0.6.1]: https://github.com/vanguardmod/docs/compare/v0.6.0...v0.6.1
[0.6.0]: https://github.com/vanguardmod/docs/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/vanguardmod/docs/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/vanguardmod/docs/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/vanguardmod/docs/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/vanguardmod/docs/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/vanguardmod/docs/compare/v0.0.1...v0.1.0
[0.0.1]: https://github.com/vanguardmod/docs/releases/tag/v0.0.1
