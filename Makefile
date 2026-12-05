# VanguardMod Docs — build entry point
#
# Usage:
#   make pdf       Build the manual PDF (English edition, book/)
#   make html      Build the single-file HTML manual (English)
#   make pdf-de    German edition (book-de/) -> build/vanguardmod-manual-de.pdf
#   make html-de   German edition -> build/vanguardmod-manual-de.html
#   make web-de    German website bundle build/vanguardmod-manual-$(VERSION)-de-web.zip
#   make all       pdf + html of both editions
#   make check     Editions in sync (tools/check_editions.py) + generator unit tests
#   make reference Generate Appendix B from the mod source (needs network;
#                  MOD_TAG=v0.7.4 for a given tag, default: latest release)
#   make web       Build the website bundle build/vanguardmod-manual-$(VERSION)-web.zip
#                  (chapter fragments + manifest + search index, consumed by
#                  vanguardmod.com's `docs:sync`; see README.md)
#   make clean     Remove all build artefacts
#   make watch     Rebuild PDF on file change (needs entr)

RAW_VERSION := $(shell git describe --tags --always --dirty 2>/dev/null || echo "dev")
VERSION ?= $(if $(filter v%,$(RAW_VERSION)),$(RAW_VERSION),v$(RAW_VERSION))

OUT      := build
MASTER   := book/master.adoc
SOURCES  := $(shell find book cvar cmd -name '*.adoc')
THEME    := theme/vanguardmod-theme.yml

# --- German edition ----------------------------------------------------------
# book-de/ mirrors book/ file for file (same names, same section ids; see
# tools/check_editions.py). A sibling folder rather than book/de/ because
# every relative path in the chapters (../images, ../cvar, ../cmd) then
# stays identical in both editions, the per-file pairing is a plain name
# match, and the web-bundle workflow can export it like book/. The English
# targets and file names are unchanged; German outputs carry "-de".
# The German book includes the German reference pages cvar-de/ and cmd-de/
# (phase 2; same file names and ids as cvar/ and cmd/). It still depends on
# $(SOURCES) as well: book-de/ pulls shared parts from book/ where needed,
# and a rebuild after an English change is cheap.
MASTER_DE  := book-de/master.adoc
SOURCES_DE := $(shell find book-de cvar-de cmd-de -name '*.adoc' 2>/dev/null) $(SOURCES)

ASCIIDOCTOR     ?= bundle exec asciidoctor
ASCIIDOCTOR_PDF ?= bundle exec asciidoctor-pdf
PYTHON          ?= python3

# --- Generated reference (Appendix B) ---------------------------------------
# tools/gen_reference.py writes this file from the mod source. It is a build
# artefact (under build/, never committed). When it exists, every target below
# passes it to Asciidoctor as `vg-reference`; when it does not, book/master.adoc
# falls back to the committed placeholder. The check runs in the recipe (shell
# `test -f`), not at Makefile parse time, so `make reference html` works in one
# invocation.
REFERENCE := $(OUT)/generated/reference.adoc
REF_ATTR   = $$(test -f $(REFERENCE) && echo "-a vg-reference=$(abspath $(REFERENCE))")
# Same appendix with German headings for book-de/ (written in the same
# `make reference` run, so both editions show the same mod release).
REFERENCE_DE := $(OUT)/generated/reference-de.adoc
REF_ATTR_DE   = $$(test -f $(REFERENCE_DE) && echo "-a vg-reference=$(abspath $(REFERENCE_DE))")
# Mod tag to generate from; empty = latest published mod release.
MOD_TAG   ?=
# Extra generator flags; CI passes --github-annotations so coverage gaps
# show up as warnings on the run and the PR.
REF_FLAGS ?=

# --- Content tree and website bundle -----------------------------------------
# CONTENT is the docs tree whose book/cvar/cmd/images/theme pdf, html and web
# render. It is this checkout by default; the web-bundle workflow points it at
# an exported docs release tag, so an already released manual is rebuilt with
# the current tooling when a new mod release changes the generated reference.
CONTENT   ?= .
WEB_DIR   := $(OUT)/web
WEB_ZIP   := $(OUT)/vanguardmod-manual-$(VERSION)-web.zip
WEB_DIR_DE := $(OUT)/web-de
WEB_ZIP_DE := $(OUT)/vanguardmod-manual-$(VERSION)-de-web.zip

.PHONY: all pdf html pdf-de html-de clean watch reference web web-de check

all: pdf html pdf-de html-de

pdf: $(OUT)/vanguardmod-manual.pdf

$(OUT)/vanguardmod-manual.pdf: $(SOURCES) $(THEME)
	@mkdir -p $(OUT)
	$(ASCIIDOCTOR_PDF) \
	    -a pdf-theme=vanguardmod \
	    -a pdf-themesdir=$(CONTENT)/theme \
	    -a vg-version=$(VERSION) \
	    -a revnumber=$(VERSION) \
	    $(REF_ATTR) \
	    -D $(OUT) \
	    -o vanguardmod-manual.pdf \
	    $(CONTENT)/$(MASTER)

# -a data-uri embeds every image (logo, screenshots) into the single HTML
# file as base64, so the downloaded .html shows its images on its own. Without
# it the file links ../images/*.png, which only exists in a checkout. The web
# bundle (make web) keeps separate image files and is not affected.
html: $(OUT)/vanguardmod-manual.html

$(OUT)/vanguardmod-manual.html: $(SOURCES)
	@mkdir -p $(OUT)
	$(ASCIIDOCTOR) \
	    -a vg-version=$(VERSION) \
	    -a revnumber=$(VERSION) \
	    $(REF_ATTR) \
	    -a data-uri \
	    -D $(OUT) \
	    -o vanguardmod-manual.html \
	    $(CONTENT)/$(MASTER)

# German edition: same theme, same attributes from the command line; the
# language (captions, :lang: de) is set in book-de/master.adoc itself, so
# these recipes differ from the English ones only in master, reference and
# output name.
pdf-de: $(OUT)/vanguardmod-manual-de.pdf

$(OUT)/vanguardmod-manual-de.pdf: $(SOURCES_DE) $(THEME)
	@mkdir -p $(OUT)
	$(ASCIIDOCTOR_PDF) \
	    -a pdf-theme=vanguardmod \
	    -a pdf-themesdir=$(CONTENT)/theme \
	    -a vg-version=$(VERSION) \
	    -a revnumber=$(VERSION) \
	    $(REF_ATTR_DE) \
	    -D $(OUT) \
	    -o vanguardmod-manual-de.pdf \
	    $(CONTENT)/$(MASTER_DE)

html-de: $(OUT)/vanguardmod-manual-de.html

$(OUT)/vanguardmod-manual-de.html: $(SOURCES_DE)
	@mkdir -p $(OUT)
	$(ASCIIDOCTOR) \
	    -a vg-version=$(VERSION) \
	    -a revnumber=$(VERSION) \
	    $(REF_ATTR_DE) \
	    -a data-uri \
	    -D $(OUT) \
	    -o vanguardmod-manual-de.html \
	    $(CONTENT)/$(MASTER_DE)

# Always regenerated (phony): the mod release it reads changes outside this
# repo, so file timestamps cannot tell when it is stale.
reference:
	$(PYTHON) tools/gen_reference.py \
	    $(if $(MOD_TAG),--tag $(MOD_TAG),--latest) \
	    --docs $(CONTENT) \
	    --out $(REFERENCE) \
	    --out-de $(REFERENCE_DE) \
	    --json $(OUT)/generated/reference.json \
	    $(REF_FLAGS)

# The website bundle. tools/web_bundle.rb renders the book with the
# Asciidoctor API (body-only HTML, one fragment per chapter, cross-chapter
# links rewritten) and writes manifest.json + search-index.json; the zip is
# what the release carries and what the website downloads. Run
# `make reference` first so Appendix B and the mod tag in the manifest are
# filled in (without it the bundle carries the placeholder appendix).
# The zip is made from inside the folder so entries are relative
# (manifest.json at the archive root, which the website validates).
web:
	rm -rf $(WEB_DIR) $(WEB_ZIP)
	bundle exec ruby tools/web_bundle.rb \
	    --content $(CONTENT) \
	    --version $(VERSION) \
	    --reference $(REFERENCE) \
	    --reference-json $(OUT)/generated/reference.json \
	    --out $(WEB_DIR)
	cd $(WEB_DIR) && $(PYTHON) -m zipfile -c $(abspath $(WEB_ZIP)) *

# German website bundle: same tool with --lang de (reads book-de/, labels
# from the German captions, manifest "lang": "de", PDF asset name -de).
web-de:
	rm -rf $(WEB_DIR_DE) $(WEB_ZIP_DE)
	bundle exec ruby tools/web_bundle.rb \
	    --content $(CONTENT) \
	    --lang de \
	    --version $(VERSION) \
	    --reference $(REFERENCE_DE) \
	    --reference-json $(OUT)/generated/reference.json \
	    --out $(WEB_DIR_DE)
	cd $(WEB_DIR_DE) && $(PYTHON) -m zipfile -c $(abspath $(WEB_ZIP_DE)) *

# Fails when book/ and book-de/ drift apart (missing chapter file, different
# section ids, a heading without an explicit id). CI runs it before building.
# Second step: unit tests of tools/gen_reference.py (release-build check);
# stdlib only, no network. -B: no __pycache__ left in tools/.
check:
	$(PYTHON) tools/check_editions.py --docs $(CONTENT)
	$(PYTHON) -B -m unittest discover -s tools -p 'test_*.py'

watch:
	@command -v entr >/dev/null || { echo "entr not installed"; exit 1; }
	@find book book-de cvar cmd cvar-de cmd-de theme -name '*.adoc' -o -name '*.yml' | entr -c make pdf pdf-de

clean:
	rm -rf $(OUT)
