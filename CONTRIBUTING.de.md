# Beim VanguardMod-Handbuch mitmachen

**English:** [CONTRIBUTING.md](CONTRIBUTING.md)

Die allgemeinen Regeln (Ablauf, Conventional Commits, Kommentar-Regel,
Changelog, Englisch + Deutsch, Bug-Reports, Sicherheit) stehen im
[Leitfaden der Organisation](https://github.com/vanguardmod/.github/blob/main/CONTRIBUTING.de.md).
Diese Datei ergänzt, was beim Handbuch besonders ist. Details zu jedem
Werkzeug stehen in der [README](README.md) (englisch).

## Fehler gefunden?

Eröffne ein Issue mit dem Kapitel oder Cvar-Namen und dem, was falsch
ist, oder schick einen Pull Request. Falsches Verhalten der Mod selbst
gehört nach [vanguard](https://github.com/vanguardmod/vanguard/issues).

## Lokal bauen und prüfen

Voraussetzungen: Ruby >= 3.0 und Bundler (die CI nutzt Ruby 3.2),
Python 3 für die Werkzeuge.

    bin/setup     # einmalig: Gems nach vendor/bundle
    make check    # englische und deutsche Ausgabe synchron (erster CI-Schritt)
    make          # PDF + HTML beider Ausgaben
    make web      # Website-Bundle (optional)

Die Builds müssen **ohne Warnungen** laufen. `make reference` braucht
Netzwerk; ohne es nutzt das Buch einen Platzhalter für Anhang B, was
für die meisten Änderungen reicht. Die CI
(`.github/workflows/ci.yml`) führt dieselben Schritte bei jedem Pull
Request aus.

## Regeln für das Handbuch

- **Englisch und Deutsch im selben Pull Request.** Eine Änderung an
  `book/X.adoc` kommt mit dem deutschen Text in `book-de/X.adoc`;
  `cvar/`, `cmd/` gehören zu `cvar-de/`, `cmd-de/`. Gleiche
  Dateinamen, gleiche Abschnitts-IDs; sonst schlägt `make check` fehl.
  Kannst du kein Deutsch schreiben, sag es im Pull Request, dann
  ergänzt es ein Maintainer.
- **Abschnitts-IDs sind URLs** auf vanguardmod.com. Jede Überschrift
  hat eine explizite ID; benenne bestehende IDs nicht ohne Grund um
  (und vermerke es im Changelog).
- **Referenz-Anker tragen den Namen:** eine Cvar-Seite beginnt mit
  ``[[cvar.NAME,`NAME`]]`` (Befehle: ``[[cmd.NAME,`NAME`]]``). Verlinke
  sie ohne eigenen Text, `<<cvar.NAME>>`: der Link zeigt dann den Namen
  statt „Abschnitt 6.3.117“. `make check` schlägt bei einem Anker ohne
  ihn fehl.
- Ein Cvar = eine Datei in `cvar/`, ein Befehl = eine Datei in `cmd/`,
  eingebunden in `book/06-cvars.adoc` / `book/07-commands.adoc` und an
  derselben Stelle in `book-de/`.
- Mod-Name, Version oder URLs nie fest eintragen; nutze die Attribute
  aus `book/attributes.adoc`.
- Kein rohes HTML (das Website-Bundle lehnt Skripte ab).
- `build/` und den generierten Anhang B nie committen; ändere
  stattdessen `tools/gen_reference.py`.
- Python-Werkzeuge nutzen nur die Standardbibliothek, Ruby-Werkzeuge nur
  die Gems aus dem `Gemfile`. Kommentiere jede Änderung an den
  Werkzeugen (warum, nicht nur was).
- **Changelog:** Jede Änderung an `book/`, `cvar/`, `cmd/`, dem Theme
  oder dem Build bekommt eine Zeile unter `## [Unreleased]` in
  [CHANGELOG.md](CHANGELOG.md). Das Release nutzt diesen Abschnitt als
  Beschreibung.
- Bilder kommen aus dem Repository
  [media](https://github.com/vanguardmod/media) (gleiche Dateinamen).

## Releases

Nur Maintainer: `[Unreleased]` in die Version umbenennen, `vX.Y.Z`
taggen; der Release-Workflow baut PDF, HTML und Web-Bundles beider
Ausgaben und hängt sie an (siehe [README → Releases](README.md#releases)).
