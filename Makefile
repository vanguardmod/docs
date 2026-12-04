# VanguardMod Docs — build entry point
#
# Usage:
#   make pdf       Build the manual PDF
#   make html      Build the single-file HTML manual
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

.PHONY: all pdf html clean watch reference web

all: pdf html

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

html: $(OUT)/vanguardmod-manual.html

$(OUT)/vanguardmod-manual.html: $(SOURCES)
	@mkdir -p $(OUT)
	$(ASCIIDOCTOR) \
	    -a vg-version=$(VERSION) \
	    -a revnumber=$(VERSION) \
	    $(REF_ATTR) \
	    -D $(OUT) \
	    -o vanguardmod-manual.html \
	    $(CONTENT)/$(MASTER)

# Always regenerated (phony): the mod release it reads changes outside this
# repo, so file timestamps cannot tell when it is stale.
reference:
	$(PYTHON) tools/gen_reference.py \
	    $(if $(MOD_TAG),--tag $(MOD_TAG),--latest) \
	    --docs $(CONTENT) \
	    --out $(REFERENCE) \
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

watch:
	@command -v entr >/dev/null || { echo "entr not installed"; exit 1; }
	@find book cvar theme -name '*.adoc' -o -name '*.yml' | entr -c make pdf

clean:
	rm -rf $(OUT)
