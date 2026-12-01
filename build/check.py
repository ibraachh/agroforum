#!/usr/bin/env python3
"""Validate the generated site (docs/ARCHITECTURE.md §9). Python 3 stdlib only.

Checks every generated page: internal links/anchors resolve, exactly one H1 and no skipped
heading levels, <title> <= 60 and meta description <= 155 chars, html lang, canonical +
hreflang az/en/tr/x-default complete and pointing at existing pages, OG/Twitter tags,
JSON-LD parses (Organization everywhere, WebSite on home, Event on forum pages,
BreadcrumbList on sub-pages), no Azerbaijani-only text on EN/TR pages (heuristic: ə, and
ğ on EN, outside proper names), every <img> has width/height/alt matching the real file,
lazy/eager loading rules, no legacy style.css/main.js/i18n.js, sitemap.xml + robots.txt.

Usage: python3 build/check.py      (exit code 1 on any failure)
"""
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CONTENT, LANGS, SITE, check_links, image_size, parse, url_to_file  # noqa: E402

site = json.loads((CONTENT / "site.json").read_text(encoding="utf-8"))
BASE = site["baseUrl"].rstrip("/")
forums = {int(json.loads(p.read_text(encoding="utf-8"))["year"]): json.loads(p.read_text(encoding="utf-8"))
          for p in (CONTENT / "forums").glob("*.json")}
ERR = []


def err(page, msg):
    ERR.append(f"{page}: {msg}")


# ------------------------------------------------------------------ proper names (allowed in any language)

def collect_names():
    names = set()

    def walk(o, key=None):
        if isinstance(o, dict):
            for k, v in o.items():
                if k in ("name", "provider", "handle", "initials", "outlet") and isinstance(v, str):
                    names.add(v)
                if k == "name" and isinstance(v, dict):
                    names.update(x for x in v.values() if isinstance(x, str))
                walk(v, k)
        elif isinstance(o, list):
            for v in o:
                if key == "items" and isinstance(v, str):  # participantsByCategory: organisation names as plain strings
                    names.add(v)
                walk(v, key)
    walk(site)
    for f in forums.values():
        walk(f)
    # forms of names used inside running text
    names.update({"Türk Dünyası Tarım Birliyi", "Türk Dünyası Tarım Birliği", "Aqrar Jurnal", "Aqrar Jurnalda",
                  "Azərbaycanca", "Türkçe", "Boğaziçi", "Veysəloğlu", "Sezer Tarım ve Sağım Teknolojileri"})
    return sorted((n for n in names if n), key=len, reverse=True)


NAMES = collect_names()


def strip_names(text):
    for n in NAMES:
        if n in text:
            text = text.replace(n, " ")
    return text


def foreign_words(text, lang):
    letters = "ə" if lang == "tr" else "əğ"
    text = strip_names(text)
    return [w for w in re.findall(r"[\wəğıİüöçşƏĞÜÖÇŞ'’-]+", text) if any(c in w.lower() for c in letters)]


# ------------------------------------------------------------------ pages

def pages():
    out = {}
    for f in sorted(SITE.rglob("index.html")):
        rel = "/" + str(f.parent.relative_to(SITE)).replace("\\", "/") + "/"
        rel = rel.replace("/./", "/")
        if rel.startswith("/assets/"):
            continue
        out[rel] = f
    out["/404.html"] = SITE / "404.html"
    return out


PAGES = pages()
DOCS = {}


def doc(path):
    if path not in DOCS:
        f = PAGES.get(path) or url_to_file(path)
        if not f or not f.exists():
            return None
        DOCS[path] = parse(f.read_text(encoding="utf-8"))
    return DOCS[path]


def page_lang(path):
    m = re.match(r"^/(en|tr)/", path)
    return m.group(1) if m else "az"


def az_path(path):
    return re.sub(r"^/(en|tr)/", "/", path)


def check_page(path):
    d = doc(path)
    lang = page_lang(path)
    is404 = path == "/404.html"
    raw = PAGES[path].read_text(encoding="utf-8")
    # html lang
    if d.html_lang != lang:
        err(path, f'<html lang="{d.html_lang}"> expected "{lang}"')
    # legacy assets
    for bad in ("style.css", "main.js", "i18n.js"):
        if re.search(r'(href|src)="[^"]*' + re.escape(bad), raw):
            err(path, f"references legacy {bad}")
    # headings
    h1 = [h for h in d.headings if h[0] == 1]
    if len(h1) != 1:
        err(path, f"{len(h1)} <h1> elements (expected 1)")
    prev = 0
    for lvl, text in d.headings:
        if prev and lvl > prev + 1:
            err(path, f"heading level skipped: h{prev} -> h{lvl} ('{text[:40]}')")
        prev = lvl
    if d.headings and d.headings[0][0] != 1:
        err(path, "first heading is not h1")
    # title / description
    title = d.title or ""
    if not title:
        err(path, "missing <title>")
    elif len(title) > 60:
        err(path, f"title is {len(title)} chars (> 60): {title}")
    desc = (d.meta.get("description") or [""])[0]
    if not desc:
        err(path, "missing meta description")
    elif len(desc) > 155:
        err(path, f"description is {len(desc)} chars (> 155)")
    # canonical / hreflang
    if not is404:
        canon = [l.get("href") for l in d.link_rel if l.get("rel") == "canonical"]
        if canon != [BASE + path]:
            err(path, f"canonical {canon} != {BASE + path}")
        alts = {l.get("hreflang"): l.get("href") for l in d.link_rel if l.get("rel") == "alternate" and l.get("hreflang")}
        ap = az_path(path)
        want = {c: BASE + (ap if c == "az" else "/" + c + ap) for c in LANGS}
        want["x-default"] = BASE + ap
        for k, v in want.items():
            if alts.get(k) != v:
                err(path, f"hreflang {k} = {alts.get(k)} (expected {v})")
            elif not url_to_file(v[len(BASE):]).exists():
                err(path, f"hreflang {k} target missing")
        # language switch links to the same page
        for c in LANGS:
            target = ap if c == "az" else "/" + c + ap
            if f'class="lang__link" href="{target}"' not in raw:
                err(path, f"language switch has no link to {target}")
        for k in ("og:title", "og:description", "og:url", "og:image", "og:locale", "twitter:card", "twitter:image"):
            if not d.meta.get(k):
                err(path, f"missing <meta {k}>")
        if d.meta.get("og:url", [""])[0] != BASE + path:
            err(path, "og:url does not match canonical")
        loc = {"az": "az_AZ", "en": "en_US", "tr": "tr_TR"}[lang]
        if d.meta.get("og:locale", [""])[0] != loc:
            err(path, f"og:locale should be {loc}")
        img = d.meta.get("og:image", [""])[0]
        if img.startswith(BASE) and not url_to_file(img[len(BASE):]).exists():
            err(path, f"og:image file missing: {img}")
    else:
        if "noindex" not in (d.meta.get("robots") or [""])[0]:
            err(path, "404 page should be noindex")
    # JSON-LD
    types = []
    for block in d.jsonld:
        try:
            obj = json.loads(block)
        except ValueError as e:
            err(path, f"JSON-LD does not parse: {e}")
            continue
        for o in obj if isinstance(obj, list) else [obj]:
            types.append(o.get("@type"))
            if o.get("@type") in ("Event", "BusinessEvent"):
                for k in ("name", "startDate", "location", "organizer", "eventStatus", "eventAttendanceMode"):
                    if k not in o:
                        err(path, f"Event JSON-LD missing {k}")
                # endDate is optional (schema.org) and omitted while the end time is unconfirmed (2027);
                # never mix a datetime startDate with a date-only endDate
                sd, ed = str(o.get("startDate", "")), o.get("endDate")
                if ed is None and "T" not in sd:
                    err(path, "Event JSON-LD missing endDate")
                if ed is not None and ("T" in sd) != ("T" in str(ed)):
                    err(path, f"Event JSON-LD mixes datetime/date-only start/end: {sd} / {ed}")
                ap = az_path(path)
                y = int(ap.strip("/").split("/")[1]) if ap.startswith("/forums/2") else None
                if y and forums[y]["status"] != "completed" and "offers" not in o:
                    err(path, "upcoming Event JSON-LD has no offers")
    if "Organization" not in types:
        err(path, "no Organization JSON-LD")
    ap = az_path(path)
    if ap == "/" and "WebSite" not in types:
        err(path, "home has no WebSite JSON-LD")
    if re.match(r"^/forums/\d{4}/$", ap) and not ({"Event", "BusinessEvent"} & set(types)):
        err(path, "forum page has no Event JSON-LD")
    if ap not in ("/", "/404.html") and "BreadcrumbList" not in types:
        err(path, "sub-page has no BreadcrumbList JSON-LD")
    if ap not in ("/", "/404.html") and 'class="breadcrumbs"' not in raw:
        err(path, "sub-page has no visible breadcrumbs")
    # legacy hash redirect only on home
    has_redirect = "location.replace" in raw
    if (ap == "/") != has_redirect:
        err(path, "legacy hash redirect script must be on home pages only")
    # images
    first = True
    for a in d.imgs:
        src = a.get("src", "")
        for k in ("width", "height"):
            if not a.get(k):
                err(path, f"<img src={src}> missing {k}")
        if "alt" not in a:
            err(path, f"<img src={src}> missing alt")
        if not a.get("loading"):
            err(path, f"<img src={src}> missing loading attribute")
        if src.startswith("/"):
            f = url_to_file(src)
            real = image_size(f) if f.exists() else None
            if real and a.get("width") and a.get("height") and (int(a["width"]), int(a["height"])) != tuple(real):
                err(path, f"<img src={src}> says {a['width']}x{a['height']}, file is {real[0]}x{real[1]}")
        first = False
    eager = [a for a in d.imgs if a.get("loading") == "eager"]
    heroes = [a for a in eager if a.get("fetchpriority") == "high"]
    if not is404 and len(heroes) != 1:
        err(path, f"{len(heroes)} hero images with loading=eager fetchpriority=high (expected 1)")
    for a in d.imgs:
        if a.get("loading") == "lazy" and a.get("decoding") != "async":
            err(path, f"<img src={a.get('src')}> lazy without decoding=async")
    # language heuristic
    if lang in ("en", "tr"):
        bad = []
        for text, tl in d.texts + d.attr_texts:
            if tl and tl != lang:
                continue
            bad += foreign_words(text, lang)
        if bad:
            err(path, f"Azerbaijani-looking words on a {lang.upper()} page: {', '.join(sorted(set(bad))[:12])}")
    # absolute internal paths only
    for tag, attr, val in d.links:
        if not val.startswith(("/", "#", "http://", "https://", "mailto:", "tel:")):
            err(path, f"<{tag} {attr}='{val}'> not root-absolute")


def check_sitemap():
    sm = SITE / "sitemap.xml"
    if not sm.exists():
        ERR.append("sitemap.xml missing")
        return
    try:
        root = ET.parse(sm).getroot()
    except ET.ParseError as e:
        ERR.append(f"sitemap.xml does not parse: {e}")
        return
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "x": "http://www.w3.org/1999/xhtml"}
    locs = []
    for url in root.findall("s:url", ns):
        loc = url.find("s:loc", ns).text
        locs.append(loc)
        if not url_to_file(loc[len(BASE):]).exists():
            ERR.append(f"sitemap: {loc} does not exist")
        alts = {x.get("hreflang") for x in url.findall("x:link", ns)}
        if alts != {"az", "en", "tr", "x-default"}:
            ERR.append(f"sitemap: {loc} alternates {sorted(alts)}")
    expected = {BASE + p for p in PAGES if p != "/404.html"}
    missing = expected - set(locs)
    if missing:
        ERR.append(f"sitemap misses {sorted(missing)}")
    rb = SITE / "robots.txt"
    if not rb.exists() or f"Sitemap: {BASE}/sitemap.xml" not in rb.read_text(encoding="utf-8"):
        ERR.append("robots.txt missing or has no Sitemap line")


def main():
    for p in PAGES:
        if not PAGES[p].exists():
            ERR.append(f"{p}: file missing")
            continue
        check_page(p)
    ERR.extend(check_links(list(PAGES), doc))
    check_sitemap()
    # legacy single-page assets must not be served from the deploy root (outdated 2026 copy); they live in legacy/
    for bad in ("assets/css/style.css", "assets/js/main.js", "assets/js/i18n.js"):
        if (SITE / bad).exists():
            ERR.append(f"site/{bad}: legacy asset inside the deploy root (move it to legacy/)")
    # every page exists in all three languages
    for p in PAGES:
        if p == "/404.html":
            continue
        ap = az_path(p)
        for c in LANGS:
            q = ap if c == "az" else "/" + c + ap
            if q not in PAGES:
                ERR.append(f"{ap}: missing {c} version {q}")
    errs = list(dict.fromkeys(ERR))
    print(f"Checked {len(PAGES)} pages, sitemap.xml, robots.txt")
    if errs:
        for e in errs:
            print("  FAIL:", e)
        print(f"{len(errs)} failure(s)")
        return 1
    print("OK: all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
