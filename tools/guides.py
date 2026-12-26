#!/usr/bin/env python3
"""Build the patient guides (uz/bemorlarga/ and ru/patsientam/) from src/guides/.

Each guide is a folder in src/guides/ with:

    guide.json   settings, related guides and the list of sources
    uz.md, ru.md the text in each language

Photos live in src/guides/images/ and their authors and licences in
src/guides/images.json. A guide with "draft": true is never published. To look
at drafts on this computer:

    python3 tools/guides.py --preview      (writes to .preview/, which is not published)

See src/guides/README.md for the text format.
"""
import datetime
import json
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blog  # noqa: E402
import pages  # noqa: E402

ROOT = blog.ROOT
SRC = os.path.join(ROOT, "src", "guides")
BASE = blog.BASE
LANGS = ["uz", "ru"]
FOLDER = {"uz": "uz/bemorlarga/", "ru": "ru/patsientam/"}
IMAGES = "guides/"
e = blog.e
inline_basic = blog.inline

# Patient pages use only the cookie-free counter, not Google Analytics.
ANALYTICS = "<!-- Visitor count: GoatCounter, without cookies -->\n" + re.search(
    r"<script data-goatcounter=.*?</script>", pages.ANALYTICS, re.S).group(0)

UI = {
    "uz": dict(
        name="Bemorlarga", title="Bemorlar uchun qoʻllanmalar", home="Bosh sahifa",
        heading="Kasalligingizni<br> tushuning",
        meta="Ortopediya boʻyicha bemorlar uchun qoʻllanmalar",
        desc="Tizza ogʻrigʻi, bel churrasi va ortopedik operatsiyalar haqida oddiy tilda, ilmiy manbalarga asoslangan qoʻllanmalar. Afsonalar va haqiqat.",
        sub="Tizza, bel va operatsiyalar haqida oddiy tilda. Har bir raqam ilmiy manbaga tayanadi.",
        all="Barcha qoʻllanmalar", read="Oʻqish", contents="Mundarija", sources="Manbalar", photos="Suratlar", photo="Surat",
        changed="tahrirlangan", domain="umumiy mulk",
        by="Muallif", role="ortopediya ordinatori (2-yil), Akfa Medline University Hospital, Toshkent",
        reviewed="Tibbiy tekshiruv", updated="Yangilangan", minutes="%d daqiqalik oʻqish",
        myth="Afsona", fact="Haqiqat", related="Yana oʻqing",
        note="Bu maʼlumot shifokor koʻrigi oʻrnini bosmaydi. Tashxis va davolashni shifokoringiz bilan hal qiling.",
        draft="Qoralama. Hali tibbiy tekshiruvdan oʻtmagan va eʼlon qilinmagan.",
        share="Ulashish", open_source="Manba"),
    "ru": dict(
        name="Пациентам", title="Памятки для пациентов", home="Главная",
        heading="Понять свой<br> диагноз",
        meta="Памятки для пациентов по ортопедии",
        desc="Боль в колене, грыжа поясничного отдела и ортопедические операции простым языком и со ссылками на исследования. Мифы и факты.",
        sub="О коленях, спине и операциях простым языком. За каждой цифрой стоит научный источник.",
        all="Все памятки", read="Читать", contents="Содержание", sources="Источники", photos="Фотографии", photo="Фото",
        changed="изменено", domain="общественное достояние",
        by="Автор", role="ординатор по ортопедии (2-й год), Akfa Medline University Hospital, Ташкент",
        reviewed="Медицинская проверка", updated="Обновлено", minutes="%d мин чтения",
        myth="Миф", fact="Факт", related="Читайте также",
        note="Эта информация не заменяет осмотр врача. Диагноз и лечение обсуждайте со своим врачом.",
        draft="Черновик. Ещё не прошёл медицинскую проверку и не опубликован.",
        share="Поделиться", open_source="Источник"),
}
AUTHOR = {"uz": "Asadbek Sultonov", "ru": "Асадбек Султонов"}


def fail(msg):
    sys.exit("ERROR: " + msg)


# ---------------------------------------------------------------- loading

def load(drafts=False):
    guides = []
    if not os.path.isdir(SRC):
        return guides
    for key in sorted(os.listdir(SRC)):
        conf = os.path.join(SRC, key, "guide.json")
        if not os.path.exists(conf):
            continue
        with open(conf, encoding="utf-8") as f:
            g = json.load(f)
        if g.get("draft", True) and not drafts:
            continue
        g["key"], g["v"] = key, {}
        for lang in LANGS:
            p = os.path.join(SRC, key, lang + ".md")
            if not os.path.exists(p):
                continue
            meta, body = blog.read_md(p)
            for k in ("slug", "title", "seo_title", "summary", "description"):
                if not meta.get(k):
                    fail("src/guides/%s/%s.md needs %s:" % (key, lang, k))
            if not re.match(r"^[a-z0-9]+(?:-[a-z0-9]+)*$", meta["slug"]):
                fail("src/guides/%s/%s.md: slug must be lowercase letters, numbers and dashes." % (key, lang))
            g["v"][lang] = dict(meta, body=body)
        if not g["v"]:
            fail("src/guides/%s has no text." % key)
        guides.append(g)
    return sorted(guides, key=lambda g: g.get("order", 99))


def load_images():
    with open(os.path.join(SRC, "images.json"), encoding="utf-8") as f:
        images = json.load(f)
    for key, im in images.items():
        with blog.Image.open(os.path.join(SRC, "images", im["file"])) as f:
            im["size"] = f.size
    return images


# ---------------------------------------------------------------- text

class Text:
    """Turns one guide's text into HTML, numbering its sources in order of use."""

    def __init__(self, guide, lang, images):
        self.g, self.lang, self.images = guide, lang, images
        self.ui = UI[lang]
        self.cited, self.used, self.toc = [], [], []

    def inline(self, text):
        def cite(m):
            out = []
            for key in m.group(1).split(","):
                key = key.strip().lstrip("@")
                if key not in self.g["sources"]:
                    fail("%s/%s.md cites unknown source %r" % (self.g["key"], self.lang, key))
                if key not in self.cited:
                    self.cited.append(key)
                n = self.cited.index(key) + 1
                out.append('<a href="#manba-%d" aria-label="%s %d">%d</a>' % (n, e(self.ui["open_source"]), n, n))
            return '<sup class="cite">%s</sup>' % ", ".join(out)
        return re.sub(r"\s*\[(@[^\]]+)\]", cite, inline_basic(text))

    def figure(self, alt, key, caption):
        if key not in self.images:
            fail("%s/%s.md uses unknown image %r" % (self.g["key"], self.lang, key))
        im = self.images[key]
        if key not in self.used:
            self.used.append(key)
        url = "../../" + IMAGES + im["file"]
        w, h = im["size"]
        cap = (self.inline(caption) + " " if caption else "") + '<span class="credit">%s: %s, %s</span>' % (
            self.ui["photo"], e(im["author"]), self.licence(im))
        return ('<figure class="post-figure"><button type="button" class="post-photo" data-full="%s" data-caption="%s">'
                '<img src="%s" alt="%s" width="%d" height="%d" loading="lazy" decoding="async"></button>'
                '<figcaption class="caption-2">%s</figcaption></figure>'
                % (e(url), e(re.sub(r"\s*\[@[^\]]+\]", "", caption or alt)), e(url), e(alt), w, h, cap))

    def licence(self, im):
        name = self.ui["domain"] if im["license"].lower() == "public domain" else im["license"]
        return ('<a href="%s" target="_blank" rel="noopener license">%s</a>' % (e(im["license_url"]), e(name))
                if im["license_url"] else e(name))

    def heading(self, text):
        n = len(self.toc) + 1
        self.toc.append((n, text))
        return '<h2 class="heading-5" id="q%d">%s</h2>' % (n, e(text))

    def table(self, lines):
        rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines]
        rows = [r for r in rows if not all(re.match(r"^:?-+:?$", c) for c in r)]
        head = "".join('<th scope="col">%s</th>' % self.inline(c) for c in rows[0])
        body = "".join('<tr><th scope="row">%s</th>%s</tr>' % (
            self.inline(r[0]), "".join('<td data-label="%s">%s</td>' % (e(rows[0][i + 1]), self.inline(c)) for i, c in enumerate(r[1:])))
            for r in rows[1:])
        return '<div class="guide-table"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (head, body)

    def box(self, kind, title, inner):
        if kind == "answer":
            return '<div class="guide-box guide-answer">%s</div>' % self.blocks(inner)
        if kind == "urgent":
            return ('<aside class="guide-box guide-urgent"><p class="title-1">%s</p>%s</aside>' % (e(title), self.blocks(inner)))
        if kind == "myth":
            return ('<section class="guide-myth"><h3 class="title-1"><span class="badge badge-muted">%s</span>%s</h3>'
                    '<div class="guide-fact"><span class="badge">%s</span>%s</div></section>'
                    % (e(self.ui["myth"]), e(title), e(self.ui["fact"]), self.blocks(inner)))
        fail("unknown box :::%s in %s/%s.md" % (kind, self.g["key"], self.lang))

    def blocks(self, md):
        out, img = [], re.compile(r'^!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)\s*$')
        parts = re.split(r"(?ms)^:::(\w+)[ \t]*([^\n]*)\n(.*?)^:::[ \t]*$", md)
        for i in range(0, len(parts), 4):
            for block in re.split(r"\n\s*\n", parts[i].strip()):
                lines = [l.rstrip() for l in block.splitlines() if l.strip()]
                if not lines:
                    continue
                if all(img.match(l) for l in lines):
                    figs = [self.figure(*img.match(l).groups()) for l in lines]
                    out.append(figs[0] if len(figs) == 1 else '<div class="post-gallery">%s</div>' % "".join(figs))
                elif lines[0].startswith("### "):
                    out.append('<h3 class="title-1">%s</h3>' % self.inline(lines[0][4:]))
                    if lines[1:]:
                        out.append("<p>%s</p>" % self.inline(" ".join(lines[1:])))
                elif lines[0].startswith("## "):
                    out.append(self.heading(lines[0][3:]))
                elif lines[0].startswith("|"):
                    out.append(self.table(lines))
                elif all(l.startswith("- ") for l in lines):
                    out.append('<ul class="bullets">%s</ul>' % "".join("<li>%s</li>" % self.inline(l[2:]) for l in lines))
                elif all(re.match(r"^\d+\. ", l) for l in lines):
                    out.append('<ol class="guide-steps">%s</ol>' % "".join(
                        "<li>%s</li>" % self.inline(re.sub(r"^\d+\. ", "", l)) for l in lines))
                else:
                    out.append("<p>%s</p>" % self.inline(" ".join(lines)))
            if i + 3 < len(parts):
                out.append(self.box(parts[i + 1], parts[i + 2].strip(), parts[i + 3]))
        return "\n".join(out)

    def sources(self):
        items = []
        for n, key in enumerate(self.cited, 1):
            s = self.g["sources"][key]
            items.append('<li id="manba-%d">%s <a class="text-link" href="%s" target="_blank" rel="noopener" lang="en">%s</a></li>'
                         % (n, e(s["cite"]), e(s["url"]), e(re.sub(r"^https?://(www\.)?", "", s["url"]))))
        return '<ol class="guide-sources caption-2" lang="en">%s</ol>' % "".join(items)

    def credits(self):
        items = []
        for key in self.used:
            im = self.images[key]
            links = ", ".join('<a class="text-link" href="%s" target="_blank" rel="noopener">Wikimedia Commons</a>' % e(u) for u in im["source"])
            items.append("<li>%s, %s, %s%s</li>" % (e(im["author"]), self.licence(im), links,
                                                    " (%s)" % e(self.ui["changed"]) if im.get("changed") else ""))
        return '<ul class="guide-sources caption-2">%s</ul>' % "".join(items)


# ---------------------------------------------------------------- pages

def path(guide, lang):
    return FOLDER[lang] + guide["v"][lang]["slug"] + ".html"


def switch(lang, paths):
    names = {"uz": "Oʻzbekcha", "ru": "Русский"}
    links = "\n      ".join('<a href="../../%s" data-lang="%s" hreflang="%s" lang="%s" aria-label="%s"%s>%s</a>' % (
        p, l, l, l, names[l], ' aria-current="true"' if l == lang else "", l.upper()) for l, p in paths)
    return lambda cls: '<div class="lang-switch%s" role="group" aria-label="%s">\n      %s\n    </div>' % (
        cls, e(blog.UI[lang]["language"]), links)


def shell(lang, title, desc, own, paths, image, og_type, ld, main, image_alt="", extra="", draft=False, lightbox=False):
    alternates = paths + [("x-default", paths[0][1])]
    out = blog.head(lang, title, desc, own, "", image, og_type, image_alt=image_alt, ld=ld, extra=extra,
                    alternates=alternates, analytics="" if draft else ANALYTICS, index=not draft,
                    note="src/guides/. Edit the text there")
    out += blog.nav(lang, "", blog_href="../blog/", extra=[("./", UI[lang]["name"], True)], switch=switch(lang, paths))
    return out + main + blog.footer(lang, lightbox)


def crumbs(lang, *trail):
    return blog.breadcrumbs(lang, (UI[lang]["name"], FOLDER[lang]), *trail)


def card(g, lang, images):
    v, im = g["v"][lang], images[g["cover"]]
    return f"""      <article class="post-card-wrap">
        <a class="post-card card" href="{v['slug']}.html">
          <span class="post-cover"><img src="../../{IMAGES}{im['file']}" alt="" width="{im['size'][0]}" height="{im['size'][1]}" loading="lazy" decoding="async"></span>
          <span class="post-card-body">
            <h2 class="title-1 post-card-title">{e(v['title'])}</h2>
            <span class="body-6 post-card-summary">{e(v['summary'])}</span>
            <span class="post-card-more button-sm">{e(UI[lang]['read'])} <svg class="icon icon-sm" aria-hidden="true"><use href="#i-arrow-right"/></svg></span>
          </span>
        </a>
      </article>"""


def render_index(lang, guides, images, draft):
    ui = UI[lang]
    here = [g for g in guides if lang in g["v"]]
    url = BASE + FOLDER[lang]
    ld = [{"@type": "CollectionPage", "@id": url + "#guides", "url": url, "name": ui["title"], "description": ui["desc"],
           "inLanguage": lang, "author": {"@id": pages.PERSON_ID},
           "hasPart": [{"@type": "Article", "headline": g["v"][lang]["title"], "url": BASE + path(g, lang)} for g in here]},
          crumbs(lang)]
    cards = "\n".join(card(g, lang, images) for g in here)
    # covers whose licence asks for a credit wherever the photo is shown
    covers = [images[g["cover"]] for g in here if images[g["cover"]].get("license_url") and not images[g["cover"]]["license"].startswith("CC0")]
    credits = "; ".join('<a href="%s">%s</a>, <a href="%s">%s</a>' % (e(c["source"][0]), e(c["author"]), e(c["license_url"]), e(c["license"])) for c in covers)
    photo_line = '<p class="caption-1 guide-list-credit">%s: %s</p>' % (e(ui["photo"]), credits) if credits else ""
    main = f"""
<main id="main">
  <section class="page-hero" id="top">
    <div class="container">
      <h1 class="heading-1 hero-title">{ui['heading']}</h1>
      <p class="body-7 hero-sub">{e(ui['sub'])}</p>
    </div>
  </section>
  <section class="section blog-list" aria-label="{e(ui['title'])}">
    <div class="container">
    <div class="post-grid">
{cards}
    </div>
    {photo_line}
    </div>
  </section>
</main>
"""
    paths = [(l, FOLDER[l]) for l in LANGS if any(l in g["v"] for g in guides)]
    return shell(lang, "%s · %s" % (ui["meta"], AUTHOR[lang]), ui["desc"], FOLDER[lang], paths, None, "website", ld, main, draft=draft)


def render(g, lang, guides, images):
    ui, v = UI[lang], g["v"][lang]
    t = Text(g, lang, images)
    body = t.blocks(v["body"])
    own = path(g, lang)
    url = BASE + own
    paths = [(l, path(g, l)) for l in LANGS if l in g["v"]]
    cover = images[g["cover"]]
    draft = g.get("draft", True)
    reviewer = g.get("reviewed_by")
    article = {
        "@type": "Article", "@id": url + "#article", "url": url, "headline": v["title"], "description": v["description"],
        "inLanguage": lang, "datePublished": g["published"], "dateModified": g["updated"],
        "image": BASE + IMAGES + cover["file"],
        "author": {"@type": "Person", "@id": pages.PERSON_ID, "name": AUTHOR[lang], "url": BASE + lang + "/about.html"},
        "publisher": {"@id": pages.PERSON_ID},
        "citation": [g["sources"][k]["cite"] for k in t.cited],
        "mainEntityOfPage": {"@type": "MedicalWebPage", "@id": url, "url": url, "name": v["title"], "inLanguage": lang,
                             "about": {"@type": g["about"]["type"], "name": v.get("topic", v["title"])},
                             "audience": {"@type": "PatientAudience"}},
    }
    if reviewer:
        article["mainEntityOfPage"].update(lastReviewed=g["reviewed_on"], reviewedBy={"@type": "Person", "name": reviewer["name"]})
    minutes = max(1, round(len(re.sub(r"<[^>]+>", " ", body).split()) / 170))
    byline = '<a class="text-link" href="../about.html" rel="author">%s</a>, %s' % (e(AUTHOR[lang]), e(ui["role"]))
    rows = [(ui["by"], byline)]
    if reviewer:
        rows.append((ui["reviewed"], "%s, %s" % (e(reviewer["name"]), e(reviewer["role"][lang]))))
    rows.append((ui["updated"], '%s · %s' % (blog.date_el(g["updated"], lang), e(ui["minutes"] % minutes))))
    info = "".join("<div><dt>%s</dt><dd>%s</dd></div>" % r for r in rows)
    toc = "".join('<li><a href="#q%d">%s</a></li>' % (n, e(h)) for n, h in t.toc)
    toc = ('<nav class="guide-toc" aria-label="%s"><p class="title-3">%s</p><ol class="body-6">%s</ol></nav>\n'
           % (e(ui["contents"]), e(ui["contents"]), toc))
    body = body.replace('<h2 class="heading-5" id="q1">', toc + '<h2 class="heading-5" id="q1">', 1)  # the short answer comes first
    rel = [x for k in g.get("related", []) for x in guides if x["key"] == k and lang in x["v"]]
    related = ""
    if rel:
        related = '<section class="guide-related"><h2 class="heading-5">%s</h2><ul class="bullets">%s</ul></section>' % (
            e(ui["related"]), "".join('<li><a class="text-link" href="%s.html">%s</a></li>' % (x["v"][lang]["slug"], e(x["v"][lang]["title"])) for x in rel))
    banner = '<p class="guide-draft caption-1">%s</p>' % e(ui["draft"]) if draft else ""
    main = f"""
<main id="main">
  <article class="post guide" id="top">
    <header class="post-header container-narrow">
      {banner}
      <a class="back-link caption-1" href="./"><svg class="icon icon-sm" aria-hidden="true"><use href="#i-arrow-left"/></svg>{e(ui['all'])}</a>
      <h1 class="heading-2 hero-title post-title">{e(v['title'])}</h1>
      <p class="body-7 hero-sub">{e(v['summary'])}</p>
      <dl class="guide-info caption-1">{info}</dl>
    </header>
    <div class="post-body container-narrow body-7">
{body}
      <p class="guide-note body-6">{e(ui['note'])}</p>
      {related}
      <h2 class="heading-5" id="manbalar">{e(ui['sources'])}</h2>
      {t.sources()}
      <h2 class="title-1">{e(ui['photos'])}</h2>
      {t.credits()}
    </div>
    <footer class="post-footer container-narrow">
      <div class="post-actions">
        <button type="button" class="btn btn-secondary" data-share data-title="{e(v['title'])}" data-msg-copied="{e(blog.UI[lang]['copied'])}" data-msg-error="{e(blog.UI[lang]['share_error'])}">
          <svg class="icon icon-sm" aria-hidden="true"><use href="#i-share"/></svg>
          <span>{e(ui['share'])}</span>
        </button>
        <p class="caption-1 share-status" role="status" aria-live="polite"></p>
      </div>
    </footer>
  </article>
</main>
"""
    ld = [article, crumbs(lang, (v["title"], own))]
    extra = ('<meta property="article:published_time" content="%s">\n<meta property="article:modified_time" content="%s">\n'
             % (g["published"], g["updated"]))
    return shell(lang, v["seo_title"], v["description"], own, paths, IMAGES + cover["file"], "article", ld, main,
                 image_alt=v["title"], extra=extra, draft=draft, lightbox=True), t


def add_to_sitemap(out, guides):
    groups = [([(l, FOLDER[l]) for l in LANGS if any(l in g["v"] for g in guides)], max(g["updated"] for g in guides))]
    groups += [([(l, path(g, l)) for l in LANGS if l in g["v"]], g["updated"]) for g in guides]
    rows = []
    for paths, day in groups:
        alts = "".join('\n    <xhtml:link rel="alternate" hreflang="%s" href="%s%s"/>' % (l, BASE, p) for l, p in paths + [("x-default", paths[0][1])])
        rows += ["  <url>\n    <loc>%s%s</loc>\n    <lastmod>%s</lastmod>%s\n  </url>\n" % (BASE, p, day, alts) for _, p in paths]
    f = os.path.join(out, "sitemap.xml")
    with open(f, encoding="utf-8") as fh:
        text = fh.read()
    with open(f, "w", encoding="utf-8") as fh:
        fh.write(text.replace("</urlset>", "".join(rows) + "</urlset>"))


def main(preview=False):
    out = os.path.join(ROOT, ".preview") if preview else ROOT
    guides = load(drafts=preview)
    if preview:
        shutil.rmtree(out, ignore_errors=True)
        shutil.copytree(ROOT, out, ignore=lambda d, names: [n for n in names if n.startswith(".") or n in (
            "src", "tools", "worker", "node_modules", "guides") or n.lower().endswith((".mp4", ".mov", ".webm"))])
    for folder in [IMAGES] + list(FOLDER.values()):  # start clean, so removed guides disappear
        shutil.rmtree(os.path.join(out, folder), ignore_errors=True)
    if not guides:
        print("Patient guides: none published")
        return
    if blog.Image is None:
        fail("patient guides need Pillow (python3 -m pip install Pillow).")
    images, used = load_images(), set()

    def write(rel, text):
        p = os.path.join(out, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)

    for lang in LANGS:
        if any(lang in g["v"] for g in guides):
            write(FOLDER[lang] + "index.html", render_index(lang, guides, images, all(g.get("draft", True) for g in guides)))
        for g in guides:
            if lang in g["v"]:
                page, t = render(g, lang, guides, images)
                unused = set(g["sources"]) - set(t.cited)
                if unused:
                    print("  note: %s/%s.md does not cite %s" % (g["key"], lang, ", ".join(sorted(unused))))
                used.update(t.used + [g["cover"]])
                write(path(g, lang), page)
    os.makedirs(os.path.join(out, IMAGES), exist_ok=True)
    for k in used:
        shutil.copy(os.path.join(SRC, "images", images[k]["file"]), os.path.join(out, IMAGES))
    if not preview:
        add_to_sitemap(out, guides)
    print("Built %d patient guides%s: %s" % (len(guides), " (preview, not published)" if preview else "", ", ".join(g["key"] for g in guides)))


if __name__ == "__main__":
    main(preview="--preview" in sys.argv)
