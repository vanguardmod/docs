# frozen_string_literal: true
#
# tools/web_bundle.rb: build the website bundle of the manual.
#
# vanguardmod.com renders the manual inside its own layout (route
# /{locale}/docs/{chapter}). It does not run Asciidoctor; it downloads this
# bundle from the docs GitHub release (artisan `docs:sync`) and shows the
# pre-rendered fragments. Bundle layout (all paths relative, UTF-8):
#
#   manifest.json        what the site needs to build navigation:
#                        version, mod tag of the generated reference, the
#                        ordered chapters (slug, title, label, anchors for the
#                        sidebar TOC), an anchor -> chapter map, PDF asset.
#   search-index.json    one entry per section: chapter slug, anchor id,
#                        title, plain text (for client-side search).
#   chapters/<slug>.html body-only HTML of one top-level section (preface,
#                        chapter or appendix). No <html>/<head>, no scripts,
#                        no inline event handlers; the site still sanitizes.
#   images/...           figures the fragments reference as "images/<file>".
#   reference.json       the cvar/command data from tools/gen_reference.py
#                        (only when `make reference` ran).
#
# Stable ids: chapter slugs are derived from the chapter's AsciiDoc id
# ([[installation]] -> "installation"), section anchors are the AsciiDoc ids
# ([[cvar.vg_fun]] stays "cvar.vg_fun"). Renaming an id in the book breaks
# links on the website exactly like it breaks <<xrefs>> in the book.
#
# Cross-chapter links: Asciidoctor renders every <<xref>> as href="#id"
# because the book is one document. A fragment only holds one chapter, so
# links whose target lives in another chapter are rewritten to
# "<slug>#<id>". That is relative to /{locale}/docs/, the folder the chapter
# pages live in, so the website needs no rewriting of its own.
#
# Why Ruby and the Asciidoctor API (not the CLI plus HTML splitting): the
# API gives the parsed document tree, so chapters, their ids, titles,
# numbers and the owner of every anchor come straight from Asciidoctor
# instead of being re-parsed out of HTML. Asciidoctor is already a
# dependency (Gemfile), so nothing new is installed.
#
# Editions: the manual exists in English (book/master.adoc) and German
# (book-de/master.adoc). `--lang de` renders the German book; the bundle
# layout, chapter slugs and anchors are the same (the editions share all
# ids, checked by tools/check_editions.py), so the website can switch
# language without changing the URL path below /{locale}/docs/. Only the
# manifest's "lang", the chapter labels and the PDF asset name differ.
#
# Usage (normally via `make web` / `make web-de`):
#   bundle exec ruby tools/web_bundle.rb --content . --version v0.3.0 \
#     --reference build/generated/reference.adoc \
#     --reference-json build/generated/reference.json --out build/web

require 'asciidoctor'
require 'cgi'
require 'fileutils'
require 'json'
require 'optparse'
require 'time'

# Bundle format version. Bump when the website must change to read a new
# bundle (it refuses unknown major versions instead of rendering garbage).
SCHEMA = 1

# Upper bound per search entry: enough for a cvar page, keeps the index
# small (the site loads it once per visit).
SEARCH_TEXT_MAX = 4000

opts = { content: '.', out: 'build/web' }
OptionParser.new do |o|
  o.banner = 'usage: web_bundle.rb --version V [--content DIR] [--reference FILE] ' \
             '[--reference-json FILE] [--out DIR] [--lang en|de]'
  o.on('--content DIR') { |v| opts[:content] = v }
  o.on('--version V') { |v| opts[:version] = v }
  o.on('--reference FILE') { |v| opts[:reference] = v }
  o.on('--reference-json FILE') { |v| opts[:reference_json] = v }
  o.on('--out DIR') { |v| opts[:out] = v }
  o.on('--lang LANG') { |v| opts[:lang] = v }
end.parse!
abort 'error: --version is required' unless opts[:version]

# Release tags are vX.Y.Z; the Makefile may pass "0.3.0" or "v0.3.0".
version = opts[:version].start_with?('v') ? opts[:version] : "v#{opts[:version]}"
content = File.expand_path(opts[:content])
# English is the source edition in book/; every other edition lives in
# book-<lang>/ with the same file names (see README.md "Editions").
lang = opts[:lang] || 'en'
abort "error: --lang must be a short language code, got #{lang.inspect}" unless lang =~ /\A[a-z]{2}\z/
book_dir = lang == 'en' ? 'book' : "book-#{lang}"
master = File.join(content, book_dir, 'master.adoc')
abort "error: no #{book_dir}/master.adoc in #{content}" unless File.file?(master)
# Release asset suffix: "" for English (names unchanged since v0.1.0),
# "-de" for German (vanguardmod-manual-vX.Y.Z-de.pdf).
asset_suffix = lang == 'en' ? '' : "-#{lang}"
out = File.expand_path(opts[:out])

ref_json = nil
if opts[:reference_json] && File.file?(opts[:reference_json])
  ref_json = JSON.parse(File.read(opts[:reference_json]))
end

attributes = {
  # The book writes "v{vg-version}", so the attribute carries the bare
  # number (release.yml passes "0.3.0" the same way); the manifest and the
  # file names keep the "v" prefix of the tag.
  'vg-version' => version.delete_prefix('v'),
  'revnumber' => version.delete_prefix('v'),
  # Figures are copied to images/ in the bundle.
  'imagesdir' => 'images',
  # No icon font on the website: admonitions render their text label
  # ("Note", "Warning") instead of <i class="fa ...">.
  'icons!' => '',
  # Syntax colours as inline style="" attributes: the site needs no
  # Rouge stylesheet, and the fragments stay self-contained.
  'rouge-css' => 'style',
  # The site draws its own sidebar TOC from manifest.json.
  'toc!' => '',
  # Visible "#" anchor links next to headings (<a class="anchor">).
  'sectanchors' => '',
  # Marks the website build, in case the book wants ifdef::vg-web[].
  'vg-web' => ''
}
if opts[:reference] && File.file?(opts[:reference])
  attributes['vg-reference'] = File.expand_path(opts[:reference])
end

# Collect Asciidoctor warnings so a broken xref or include fails the build
# here, the same way `asciidoctor -v` is expected to stay clean in CI.
logger = Asciidoctor::MemoryLogger.new
Asciidoctor::LoggerManager.logger = logger

doc = Asciidoctor.load_file(master,
                            safe: :unsafe,
                            standalone: false,
                            attributes: attributes)

# Top-level sections are the preface, the chapters and the appendices
# (the book includes every chapter with leveloffset=+1, so they are level 1).
chapters = doc.sections.select { |s| s.level == 1 }

def slug_for(sect)
  # Auto ids look like "_preface"; drop the leading underscore and use
  # dashes so the URL reads /docs/preface.
  sect.id.sub(/\A_+/, '').tr('_', '-')
end

def plain(html)
  CGI.unescapeHTML(html.to_s.gsub(/<[^>]+>/, ' ')).gsub(/\s+/, ' ').strip
end

# The level-1 section that contains a node (walks up the parent chain).
def chapter_of(node)
  n = node
  n = n.parent while n && !(n.context == :section && n.level == 1)
  n
end

slug_of = {}
chapters.each { |c| slug_of[c] = slug_for(c) }
dupes = slug_of.values.group_by(&:itself).select { |_, v| v.size > 1 }.keys
abort "error: duplicate chapter slugs #{dupes.join(', ')}" unless dupes.empty?

# id -> chapter slug for every registered anchor (sections, blocks,
# inline [[anchors]]). Catalog refs are filled during load_file.
anchor_chapter = {}
doc.catalog[:refs].each do |id, node|
  ch = chapter_of(node)
  anchor_chapter[id] = slug_of[ch] if ch && slug_of[ch]
end

FileUtils.rm_rf(out)
FileUtils.mkdir_p(File.join(out, 'chapters'))

manifest_chapters = []
search = []

chapters.each_with_index do |ch, i|
  slug = slug_of[ch]
  html = ch.convert

  # Rewrite in-document links that point into another chapter (see header).
  html = html.gsub(/href="#([^"]+)"/) do
    id = CGI.unescapeHTML(Regexp.last_match(1))
    target = anchor_chapter[id]
    if target.nil? || target == slug
      %(href="##{Regexp.last_match(1)}")
    elsif id == chapters.find { |c| slug_of[c] == target }.id
      %(href="#{target}")
    else
      %(href="#{target}##{Regexp.last_match(1)}")
    end
  end

  # Belt and braces: the book has no raw HTML, but a passthrough could
  # smuggle a script in. The website sanitizes too; failing here makes the
  # author notice instead of the sanitizer silently dropping content.
  if html =~ /<script\b|\son[a-z]+\s*=/i
    abort "error: chapter #{slug} contains a script or an inline event handler"
  end

  File.write(File.join(out, 'chapters', "#{slug}.html"), html)

  # Sidebar anchors: the chapter's level-2 and level-3 sections (level 3
  # are the individual cvar/command pages in the reference chapters).
  anchors = ch.find_by(context: :section) { |s| s != ch && s.level <= 3 }.map do |s|
    { 'id' => s.id, 'title' => plain(s.title), 'level' => s.level }
  end

  # Labels come from the book's own caption attributes, so the German
  # bundle says "Kapitel 3" / "Anhang B" without a second word list here.
  label = if ch.sectname == 'appendix'
            "#{doc.attr('appendix-caption', 'Appendix')} #{ch.numeral}"
          elsif ch.numbered && ch.sectname == 'chapter'
            "#{doc.attr('chapter-signifier', 'Chapter')} #{ch.numeral}"
          end

  manifest_chapters << {
    'slug' => slug,
    'id' => ch.id,
    'title' => plain(ch.title),
    'label' => label,
    'kind' => ch.sectname,              # preface | chapter | appendix
    'file' => "chapters/#{slug}.html",
    'prev' => i.positive? ? slug_of[chapters[i - 1]] : nil,
    'next' => i < chapters.size - 1 ? slug_of[chapters[i + 1]] : nil,
    'anchors' => anchors
  }

  # Search entries: every section of the chapter, with its *own* text (the
  # blocks before its first subsection), so a hit names the most specific
  # section. Converting a block a second time is side-effect free here
  # (captions and numbers are assigned while parsing).
  ([ch] + ch.find_by(context: :section) { |s| s != ch }).each do |s|
    own = s.blocks.reject { |b| b.context == :section }.map { |b| plain(b.convert) }.join(' ')
    search << {
      'chapter' => slug,
      'id' => s.id,
      'title' => plain(s.title),
      'level' => s.level,
      'text' => own[0, SEARCH_TEXT_MAX]
    }
  end
end

# Figures: copy only the images the fragments actually reference. The
# images/ folder also holds the 2 MB PDF title logo, which the web pages
# never show; shipping it would make every bundle download 10x larger.
src_images = File.join(content, 'images')
used = Dir.glob(File.join(out, 'chapters', '*.html'))
          .flat_map { |f| File.read(f).scan(/src="images\/([^"?#]+)"/).flatten }.uniq
used.each do |rel|
  src = File.expand_path(rel, src_images)
  # Never follow "images/../../" out of the images folder.
  abort "error: image path escapes images/: #{rel}" unless src.start_with?(src_images + File::SEPARATOR)
  abort "error: referenced image missing: images/#{rel}" unless File.file?(src)
  dst = File.join(out, 'images', rel)
  FileUtils.mkdir_p(File.dirname(dst))
  FileUtils.cp(src, dst)
end
FileUtils.cp(opts[:reference_json], File.join(out, 'reference.json')) if ref_json

pdf_name = "vanguardmod-manual-#{version}#{asset_suffix}.pdf"
manifest = {
  'schema' => SCHEMA,
  # Edition language. Added after schema 1 shipped; additive, so the schema
  # number stays (a reader that does not know the key assumes English).
  'lang' => lang,
  'title' => plain(doc.doctitle),
  'version' => version,
  'built_at' => Time.now.utc.iso8601,
  # Where the generated reference came from; null if the bundle was built
  # without `make reference` (placeholder appendix).
  'mod' => ref_json && {
    'repo' => ref_json['repo'],
    'tag' => ref_json['mod_ref'],
    'commit' => ref_json['commit'],
    'cvars' => ref_json['cvars'].size,
    'commands' => ref_json['commands'].size
  },
  'pdf' => {
    'file' => pdf_name,
    'url' => "https://github.com/vanguardmod/docs/releases/download/#{version}/#{pdf_name}"
  },
  'release_url' => "https://github.com/vanguardmod/docs/releases/tag/#{version}",
  'chapters' => manifest_chapters,
  'anchors' => anchor_chapter.sort.to_h,
  'search_index' => 'search-index.json'
}

File.write(File.join(out, 'manifest.json'), JSON.pretty_generate(manifest) + "\n")
File.write(File.join(out, 'search-index.json'), JSON.generate(search) + "\n")

problems = logger.messages.select { |m| m[:severity] != :INFO && m[:severity] != :DEBUG }
problems.each do |m|
  msg = m[:message]
  text = msg.respond_to?(:text) ? msg.text : msg.to_s
  loc = msg.respond_to?(:source_location) && msg.source_location ? " (#{msg.source_location})" : ''
  warn "asciidoctor #{m[:severity]}: #{text}#{loc}"
end
abort 'error: Asciidoctor reported problems, see above' unless problems.empty?

warn "web bundle #{version} (#{lang}): #{chapters.size} chapters, #{search.size} search entries, " \
     "#{anchor_chapter.size} anchors, mod #{ref_json ? ref_json['mod_ref'] : 'none'} -> #{out}"
