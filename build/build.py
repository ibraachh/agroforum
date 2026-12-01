#!/usr/bin/env python3
"""Static site generator for agrobusiness.az (Python 3 stdlib only).

Reads content/site.json + content/forums/*.json and writes every page in AZ / EN / TR
into site/ (plus 404.html, sitemap.xml, robots.txt). Spec: docs/ARCHITECTURE.md.

Usage: python3 build/build.py
Exit code is non-zero on any missing translation, missing image/asset file or broken internal link.
"""
import datetime as _dt
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CONTENT, LANGS, ROOT, SITE, check_links, esc, image_size, parse  # noqa: E402

ERRORS = []
WARNINGS = []
TODAY = _dt.date.today()

MONTHS = {
    "az": ["yanvar", "fevral", "mart", "aprel", "may", "iyun", "iyul", "avqust", "sentyabr", "oktyabr", "noyabr", "dekabr"],
    "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
    "tr": ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"],
}

# ---------------------------------------------------------------- data

def load():
    site = json.loads((CONTENT / "site.json").read_text(encoding="utf-8"))
    forums = {}
    for f in sorted((CONTENT / "forums").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        forums[int(d["year"])] = d
    return site, forums


SITE_DATA, FORUMS = load()
S = SITE_DATA
ACTIVE = int(S["activeForum"])
BASE = S["baseUrl"].rstrip("/")
LANG_META = {l["code"]: l for l in S["languages"]}


def completed():
    return sorted([y for y, f in FORUMS.items() if f["status"] == "completed"], reverse=True)


def is_l(v):
    return isinstance(v, dict) and all(k in v for k in LANGS)


def t(v, lang, where="?"):
    """Translate an L value ({az,en,tr}) or pass a plain string through."""
    if v is None:
        return ""
    if isinstance(v, (int, float)):
        return str(v)
    if isinstance(v, str):
        return v
    if is_l(v):
        s = v.get(lang)
        if s is None or not str(s).strip():
            ERRORS.append(f"missing '{lang}' translation at {where}")
            return v.get("az") or ""
        return s
    ERRORS.append(f"not a translatable value at {where}: {str(v)[:80]}")
    return ""


import hashlib as _hashlib
ASSET_V = {k: _hashlib.md5((ROOT / "site" / "assets" / sub).read_bytes()).hexdigest()[:8]
           for k, sub in (("css", "css/site.css"), ("js", "js/site.js"))}


def u(key, lang, **fmt):
    """Look up a UI string in site.json by dotted path, translate and fill {placeholders}."""
    node = S
    for part in key.split("."):
        if not isinstance(node, dict) or part not in node:
            ERRORS.append(f"missing site.json key '{key}'")
            return key
        node = node[part]
    s = t(node, lang, key)
    for k, v in fmt.items():
        s = s.replace("{" + k + "}", str(v))
    return s


def L(lang, path):
    """Language-prefixed root-absolute URL for an AZ path."""
    if not path.startswith("/") or path.startswith("/assets/"):
        return path
    return path if lang == "az" else "/" + lang + path


def abs_url(path):
    return BASE + path


def fmt_date(iso, lang):
    d = _dt.date.fromisoformat(iso[:10])
    m = MONTHS[lang][d.month - 1]
    return f"{d.day} {m} {d.year}"


def att(**kw):
    out = []
    for k, v in kw.items():
        if v is None or v is False:
            continue
        k = k.rstrip("_").replace("_", "-")
        out.append(f" {k}" if v is True else f' {k}="{esc(v)}"')
    return "".join(out)


def asset_exists(src, where):
    if not src.startswith("/"):
        ERRORS.append(f"{where}: path not root-absolute: {src}")
        return False
    f = SITE / src.lstrip("/")
    if not f.exists():
        ERRORS.append(f"{where}: missing file {src}")
        return False
    return True


THUMB_WIDTHS = (800, 1200)


def thumb_path(src, w):
    """Path of a pre-generated downscaled copy (build/thumbs.py), or None if it does not exist."""
    stem, dot, ext = src.rpartition(".")
    tp = f"/assets/img/thumbs{stem[len('/assets/img'):] if stem.startswith('/assets/img') else stem}-{w}.{ext}"
    return tp if (SITE / tp.lstrip("/")).exists() else None


def srcset_for(src, w):
    """srcset of thumbnails narrower than the original plus the original itself."""
    if not w:
        return None
    items = [(tw, thumb_path(src, tw)) for tw in THUMB_WIDTHS if tw < w]
    items = [(tw, tp) for tw, tp in items if tp]
    if not items:
        return None
    return ", ".join([f"{tp} {tw}w" for tw, tp in items] + [f"{src} {w}w"])


def img(im, lang, eager=False, cls=None, alt=None, sizes=None, where="img", style=None, thumb=None):
    """thumb=N: use the N-px thumbnail as src (for grids/cards; the original stays the lightbox href).
    sizes given: add a srcset of the thumbnails + original."""
    if not im:
        return ""
    src = im["src"]
    asset_exists(src, where)
    w, h = im.get("width"), im.get("height")
    if not w or not h:
        real = image_size(SITE / src.lstrip("/"))
        if real:
            w, h = real
        else:
            ERRORS.append(f"{where}: no width/height for {src}")
    a = alt if alt is not None else t(im.get("alt"), lang, where + ".alt")
    srcset = srcset_for(src, w) if sizes else None
    if thumb and w and h and w > thumb and thumb_path(src, thumb):
        src = thumb_path(src, thumb)
        w, h = image_size(SITE / src.lstrip("/")) or (thumb, round(h * thumb / w))
    return "<img" + att(
        src=src, srcset=srcset, width=w, height=h, alt=a, class_=cls, sizes=sizes if srcset else None, style=style,
        loading="eager" if eager else "lazy", decoding="async" if not eager else None,
        fetchpriority="high" if eager else None) + ">"


def ext_link(href, text, lang, cls=None, extra=""):
    return (f'<a{att(class_=cls, href=href, target="_blank", rel="noopener")}{extra}>{text}'
            f'<span class="visually-hidden"> {esc(u("ui.externalLink", lang))}</span></a>')


# ---------------------------------------------------------------- icons (inline SVG, 24px grid)

ICON_PATHS = {
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "sprout": '<path d="M12 21V11"/><path d="M12 11C12 7 9 4 4 4c0 4.5 3 7 8 7z"/><path d="M12 13c0-3.5 2.5-6 8-6 0 4-3 6-8 6z"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3z"/>',
    "building": '<path d="M3 21h18M5 21V9l7-5 7 5v12M9 21v-6h6v6M9 11h.01M15 11h.01"/>',
    "crate": '<path d="M3 7l9-4 9 4v10l-9 4-9-4z"/><path d="M3 7l9 4 9-4M12 11v10"/>',
    "chip": '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
    "flag": '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
    "mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
    "handshake": '<path d="M2 11l4-4 4 2 3-2 3 1 4-2 2 5-4 4-3 3a2 2 0 0 1-3 0l-1-1-1 1a2 2 0 0 1-3-1l-2-2z"/><path d="M10 9l-2 3a1.5 1.5 0 0 0 2.5 1.6L13 10"/>',
    "stand": '<path d="M3 9h18l-2-5H5zM5 9v11h14V9M9 20v-6h6v6"/>',
    "people": '<circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17" cy="9" r="2.5"/><path d="M15.5 14.2A5 5 0 0 1 21 19"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5h.01"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    "phone": '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
    "ticket": '<path d="M3 8a2 2 0 0 0 2-2h14a2 2 0 0 0 2 2v2a2 2 0 0 0 0 4v2a2 2 0 0 0-2 2H5a2 2 0 0 0-2-2v-2a2 2 0 0 0 0-4z"/><path d="M14 6v12" stroke-dasharray="2 2"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "arrow-left": '<path d="M19 12H5M11 6l-6 6 6 6"/>',
    "external": '<path d="M14 4h6v6M20 4l-9 9"/><path d="M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
    "play": '<path d="M8 5v14l11-7z"/>',
    "doc": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
}
SOCIAL_PATHS = {
    "instagram": '<path d="M12 2.2c3.2 0 3.6 0 4.9.1 1.2.1 1.8.3 2.2.4.6.2 1 .5 1.4.9.4.4.7.8.9 1.4.2.4.4 1 .4 2.2.1 1.3.1 1.7.1 4.9s0 3.6-.1 4.9c-.1 1.2-.3 1.8-.4 2.2-.2.6-.5 1-.9 1.4-.4.4-.8.7-1.4.9-.4.2-1 .4-2.2.4-1.3.1-1.7.1-4.9.1s-3.6 0-4.9-.1c-1.2-.1-1.8-.3-2.2-.4-.6-.2-1-.5-1.4-.9-.4-.4-.7-.8-.9-1.4-.2-.4-.4-1-.4-2.2C2.2 15.6 2.2 15.2 2.2 12s0-3.6.1-4.9c.1-1.2.3-1.8.4-2.2.2-.6.5-1 .9-1.4.4-.4.8-.7 1.4-.9.4-.2 1-.4 2.2-.4C8.4 2.2 8.8 2.2 12 2.2zm0 3.2A6.6 6.6 0 1 0 18.6 12 6.6 6.6 0 0 0 12 5.4zm0 10.9A4.3 4.3 0 1 1 16.3 12 4.3 4.3 0 0 1 12 16.3zm6.9-11.1a1.5 1.5 0 1 1-1.5-1.5 1.5 1.5 0 0 1 1.5 1.5z"/>',
    "youtube": '<path d="M23 7.5s-.2-1.6-.9-2.3c-.8-.9-1.8-.9-2.2-1C16.7 4 12 4 12 4s-4.7 0-7.9.2c-.4 0-1.4 0-2.2 1-.7.7-.9 2.3-.9 2.3S.8 9.4.8 11.3v1.4c0 1.9.2 3.8.2 3.8s.2 1.6.9 2.3c.8.9 1.9.8 2.4.9 1.7.2 7.7.2 7.7.2s4.7 0 7.9-.2c.4 0 1.4-.1 2.2-1 .7-.7.9-2.3.9-2.3s.2-1.9.2-3.8v-1.4c0-1.9-.2-3.8-.2-3.8zM9.7 15.1V8.9l5 3.1-5 3.1z"/>',
    "facebook": '<path d="M22 12a10 10 0 1 0-11.6 9.9v-7H7.9V12h2.5V9.8c0-2.5 1.5-3.9 3.8-3.9 1.1 0 2.2.2 2.2.2v2.5h-1.3c-1.2 0-1.6.8-1.6 1.6V12h2.8l-.4 2.9h-2.4v7A10 10 0 0 0 22 12z"/>',
    "linkedin": '<path d="M4.98 3.5A2.5 2.5 0 1 1 5 8.5a2.5 2.5 0 0 1 0-5zM3 9h4v12H3zM9 9h3.8v1.7h.1c.5-1 1.8-2 3.7-2 4 0 4.7 2.6 4.7 6V21h-4v-5.3c0-1.3 0-2.9-1.8-2.9s-2 1.4-2 2.8V21H9z"/>',
}


def icon(name, cls=None):
    p = ICON_PATHS.get(name) or ICON_PATHS["info"]
    return (f'<svg{att(class_=cls)} viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{p}</svg>')


def social_icon(name):
    return (f'<svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true" '
            f'focusable="false">{SOCIAL_PATHS.get(name, "")}</svg>')


# ---------------------------------------------------------------- forum helpers

def fpath(year):
    return f"/forums/{year}/"


def reg_url(forum, lang):
    r = forum.get("registration") or {}
    if r.get("status") == "open" and r.get("url"):
        return t(r["url"], lang, f"{forum['year']}.registration.url")
    return None


def num(v, lang):
    """Digit-group plain integers of 4+ digits per language (en 2,000 / tr 2.000; az unchanged)."""
    if v is None:
        return v
    m = re.fullmatch(r"(~?)(\d{4,})", str(v))
    if not m or lang == "az":
        return v
    sep = "," if lang == "en" else "."
    d = m.group(2)
    groups = []
    while d:
        groups.insert(0, d[-3:])
        d = d[:-3]
    return m.group(1) + sep.join(groups)


# Comparison columns: stat "key" (preferred) -> EN-label substrings used only for editions whose stats carry no keys.
# Keys avoid label collisions such as "organis" matching "Participants, organisers and volunteers".
STAT_KEYS = {
    "countries": ("countries", ("countr",)),
    "companies": ("organisations", ("compan", "organis")),
    "participants": ("people", ("participant",)),
    "days": ("days", ("day",)),
}


def stat_obj(forum, column):
    key, needles = STAT_KEYS[column]
    stats = forum.get("stats", [])
    if any(s.get("key") for s in stats):
        return next((s for s in stats if s.get("key") == key), None)
    for s in stats:
        lab = t(s["label"], "en").lower()
        if any(n in lab for n in needles):
            return s
    return None


def stat_value(forum, column):
    s = stat_obj(forum, column)
    return s["value"] if s else None


def venue_line(forum, lang):
    return f"{forum['venue']['name']}, {t(forum['venue']['city'], lang)}"


def date_line(forum, lang, weekday=True):
    d = t(forum["dates"]["display"], lang, f"{forum['year']}.dates.display")
    wd = forum["dates"].get("weekday")
    if weekday and wd:
        d += f", {t(wd, lang)}"
    return d


def time_line(forum, lang):
    st = forum["dates"].get("startTime")
    if not st:
        return ""
    bt = u("ui.labels.bakuTime", lang)
    return f"{st} {bt}" if lang == "en" else f"{bt} {st}"


def partner_name(item, lang):
    if item.get("nameL"):
        return t(item["nameL"], lang)
    return t(item["name"], lang)


def partner_url(item, lang):
    if item.get("urlL"):
        return t(item["urlL"], lang)
    return item.get("url")


def organisers(forum, lang="en"):
    for g in forum.get("partners", []):
        if "organis" in t(g["role"], "en").lower():
            return g["items"]
    return []


def initials(name):
    words = [w for w in name.replace("(", " ").replace(")", " ").split() if not w.rstrip(".").lower() in ("prof", "dr", "ph.d", "phd")]
    return "".join(w[0] for w in words[:2]).upper()


# ---------------------------------------------------------------- shared components

def section_head(lang, title, eyebrow=None, lead=None, hid=None, center=False, level=2, extra=""):
    cls = "section-head" + (" section-head--center" if center else "")
    out = [f'<div class="{cls}">']
    if eyebrow:
        out.append(f'<p class="eyebrow">{esc(eyebrow)}</p>')
    out.append(f'<h{level}{att(id=hid)}>{esc(title)}</h{level}>')
    if lead:
        out.append(f'<p class="lead">{esc(lead)}</p>')
    out.append(extra + "</div>")
    return "".join(out)


def section(inner, cls="", sid=None, labelledby=None, extra_attrs=""):
    c = "section" + (" " + cls if cls else "")
    return f'<section{att(class_=c, id=sid, aria_labelledby=labelledby)}{extra_attrs}><div class="container">{inner}</div></section>'


def breadcrumbs(lang, trail):
    """trail: list of (label, az_path or None for current)."""
    items = []
    for label, path in trail:
        if path is None:
            items.append(f'<li><span aria-current="page">{esc(label)}</span></li>')
        else:
            items.append(f'<li><a href="{esc(L(lang, path))}">{esc(label)}</a></li>')
    return f'<nav class="breadcrumbs" aria-label="{esc(u("ui.breadcrumbs.ariaLabel", lang))}"><ol>{"".join(items)}</ol></nav>'


def breadcrumb_ld(lang, trail, path):
    els = []
    for i, (label, p) in enumerate(trail, 1):
        els.append({"@type": "ListItem", "position": i, "name": label, "item": abs_url(L(lang, p if p else path))})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": els}


def hero_media(lang, image, mobile=None, style=None):
    """Hero <img>, wrapped in <picture> with a portrait/mobile <source> (max-width: 640px) when given."""
    main = img(image, lang, eager=True, sizes="100vw", style=style, where="hero")
    if not mobile or not mobile.get("src"):
        return main
    msrc = mobile["src"]
    asset_exists(msrc, "hero.mobile")
    mw, mh = mobile.get("width"), mobile.get("height")
    if not (mw and mh):
        mw, mh = image_size(SITE / msrc.lstrip("/")) or (None, None)
    mset = srcset_for(msrc, mw)
    mpos = mobile.get("objectPosition")
    if mpos and style:
        WARNINGS.append(f"hero.mobile objectPosition {mpos} ignored ({msrc}); the <img> style applies to both sources")
    return ('<picture>'
            f'<source{att(media="(max-width: 640px)", srcset=mset or msrc, sizes="100vw" if mset else None, width=mw, height=mh)}>'
            f'{main}</picture>')


def hero(lang, image, h1, *, badge=None, badge_cls="", eyebrow=None, meta=(), lead=None, actions="", crumbs=None,
         compact=False, object_position=None, edition=None, mobile_image=None):
    cls = "hero" + (" hero--compact" if compact else "")
    style = f"object-position:{object_position}" if object_position else None
    out = [f'<section{att(class_=cls, data_edition=edition)} aria-labelledby="page-title">',
           f'<div class="hero__media">{hero_media(lang, image, mobile_image, style)}</div>',
           '<div class="container hero__content">']
    if crumbs:
        out.append(crumbs)
    if badge:
        out.append(f'<p class="badge{(" " + badge_cls) if badge_cls else ""}">{esc(badge)}</p>')
    if eyebrow:
        out.append(f'<p class="eyebrow">{esc(eyebrow)}</p>')
    out.append(f'<h1 id="page-title">{esc(h1)}</h1>')
    if meta:
        out.append('<p class="hero__meta">' + "".join(
            f'<span class="meta-item">{icon(ic)}<span><span class="visually-hidden">{esc(lab)}: </span>{esc(val)}</span></span>'
            for ic, lab, val in meta if val) + "</p>")
    if lead:
        out.append(f'<p class="hero__lead">{esc(lead)}</p>')
    if actions:
        out.append(f'<div class="hero__actions">{actions}</div>')
    out.append("</div></section>")
    return "".join(out)


def forum_meta(forum, lang):
    return [
        ("calendar", u("ui.labels.date", lang), date_line(forum, lang)),
        ("clock", u("ui.labels.time", lang), time_line(forum, lang)),
        ("pin", u("ui.labels.venue", lang), venue_line(forum, lang)),
    ]


def ticket_button(lang, cls="btn btn--primary", label_key="ui.buttons.buyTicket", forum=None):
    forum = forum or FORUMS[ACTIVE]
    url = reg_url(forum, lang)
    if url:
        return ext_link(url, esc(u(label_key, lang)), lang, cls=cls)
    return f'<a class="{cls}" href="#contact">{esc(u("ui.buttons.contactOrganisers", lang))}</a>'


def news_list(lang, items, level=3, current=None):
    """News cards. The heading link is stretched over the card; the "read more" pill is its visible, always-on
    affordance (aria-hidden: same target as the heading link, so it is not a second link for AT).
    `current` = path of the page being rendered: an item linking to that same page gets no link and no pill."""
    out = ['<div class="news-list">']
    for n in items:
        href = L(lang, n["href"]) if n.get("href") else None
        if href and current and href.split("#")[0] == L(lang, current):
            href = None
        external = bool(href) and href.startswith("http")
        title = esc(t(n["title"], lang, "news.title"))
        if href and external:
            h = ext_link(href, title, lang)
        else:
            h = f'<a href="{esc(href)}">{title}</a>' if href else title
        more = (f'<span class="news-item__more" aria-hidden="true">{esc(u("ui.buttons.readMore", lang))}'
                f'{icon("external" if external else "arrow")}</span>') if href else ""
        out.append(
            '<article class="news-item">'
            '<p class="news-item__meta">'
            + (f'<time datetime="{esc(n["date"])}">{esc(fmt_date(n["date"], lang))}</time>' if n.get("date") else "")
            + f'<span class="tag">{esc(t(n["tag"], lang, "news.tag"))}</span></p>'
            f'<h{level}>{h}</h{level}>'
            f'<p>{esc(t(n["text"], lang, "news.text"))}</p>'
            + more + '</article>')
    out.append("</div>")
    return "".join(out)


def carousel(lang, cards, labelledby, cls="panel-list"):
    """Horizontal scroll-snap carousel (contract: .carousel[data-carousel] > .carousel__bar + .carousel__track).
    Works without JS (native horizontal scroll / swipe); site.js wires the arrows, keys and the position counter."""
    n = len(cards)
    if n < 2:
        return f'<div class="{cls}">{"".join(cards)}</div>'
    bar = ('<div class="carousel__bar">'
           f'<p class="carousel__count" data-carousel-count aria-hidden="true"><b>1</b> / {n}</p>'
           '<div class="carousel__nav">'
           f'<button type="button" class="carousel__btn" data-carousel-prev aria-label="{esc(u("ui.buttons.prevSlide", lang))}" aria-disabled="true">{icon("arrow-left")}</button>'
           f'<button type="button" class="carousel__btn" data-carousel-next aria-label="{esc(u("ui.buttons.nextSlide", lang))}">{icon("arrow")}</button>'
           '</div></div>')
    return (f'<div class="carousel" data-carousel>{bar}'
            f'<div class="carousel__track {cls}" tabindex="0" role="group" aria-labelledby="{esc(labelledby)}">{"".join(cards)}</div></div>')


def feature_grid(lang, items, level=3):
    out = ['<ul class="feature-grid">']
    for it in items:
        out.append(f'<li class="feature">{icon(it.get("icon", "info"), "feature__icon")}'
                   f'<h{level}>{esc(t(it["title"], lang, "feature.title"))}</h{level}>'
                   f'<p>{esc(t(it["text"], lang, "feature.text"))}</p></li>')
    out.append("</ul>")
    return "".join(out)


def stat_grid(lang, stats, where):
    out = ['<ul class="stat-grid">']
    for s in stats:
        out.append(f'<li class="stat"><b class="stat__value">{esc(num(s["value"], lang))}</b>'
                   f'<span class="stat__label">{esc(t(s["label"], lang, where))}</span></li>')
    out.append("</ul>")
    return "".join(out)


def stat_table(lang):
    th = lambda k: esc(u("ui.statsTable." + k, lang))  # noqa: E731
    rows = []
    for y in completed():
        f = FORUMS[y]
        cells = [stat_value(f, c) for c in ("countries", "companies", "participants", "days")]
        rows.append(
            f'<tr><th scope="row"><a href="{esc(L(lang, fpath(y)))}">{y}</a><br><span class="muted">{esc(t(f["editionLabel"], lang))}</span></th>'
            f'<td>{esc(t(f["dates"]["display"], lang))}</td><td>{esc(f["venue"]["name"])}</td>'
            + "".join(f'<td class="num">{esc(num(c, lang) or "—")}</td>' for c in cells) + "</tr>")
    return ('<div class="table-wrap"><table class="stat-table">'
            f'<caption>{esc(u("ui.labels.statsTableCaption", lang))}. {esc(u("ui.labels.statsSourceNote", lang))}</caption>'
            f'<thead><tr><th scope="col">{th("forum")}</th><th scope="col">{th("date")}</th><th scope="col">{th("venue")}</th>'
            f'<th scope="col" class="num">{th("countries")}</th><th scope="col" class="num">{th("companies")}</th>'
            f'<th scope="col" class="num">{th("participants")}</th><th scope="col" class="num">{th("days")}</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div>')


def edition_cards(lang, years, level=3):
    out = ['<div class="edition-grid">']
    for y in years:
        f = FORUMS[y]
        inline = []
        for key in ("countries", "companies", "participants"):
            st = stat_obj(f, key)
            if st:
                if st.get("short"):            # optional per-stat short label, e.g. "280 people"
                    lab = t(st["short"], lang, f"{y}.stats.short")
                elif "organis" in t(st["label"], "en").lower():
                    lab = u("ui.labels.organisations", lang)
                else:
                    lab = u("ui.labels." + key, lang)
                inline.append(f'<li><b>{esc(num(st["value"], lang))}</b> {esc(lab)}</li>')
        out.append(
            f'<article class="edition-card" data-edition="{y}">'
            f'<div class="edition-card__media">{img(f["cardImage"], lang, where=f"{y}.cardImage", thumb=800, sizes=GRID_SIZES)}'
            f'<span class="edition-card__year">{y}</span></div>'
            '<div class="edition-card__body">'
            f'<p class="edition-card__meta">{esc(t(f["dates"]["display"], lang))} · {esc(f["venue"]["name"])}</p>'
            f'<h{level}><a href="{esc(L(lang, fpath(y)))}">{esc(t(f["editionLabel"], lang))}</a></h{level}>'
            f'<p>{esc(t(f["summary"], lang, f"{y}.summary"))}</p>'
            + (f'<ul class="stat-inline">{"".join(inline)}</ul>' if inline else "")
            + "</div></article>")
    out.append("</div>")
    return "".join(out)


def partner_groups(lang, groups, placeholder=False, level=3, where="partners"):
    out = []
    for gi, g in enumerate(groups):
        cards = []
        for it in g["items"]:
            name = partner_name(it, lang)
            url = partner_url(it, lang)
            logo = it.get("logo")
            logo_html = (f'<span class="partner-card__logo">{img(logo, lang, alt="", where=where + ".logo")}</span>'
                         if logo else "")
            name_html = ext_link(url, esc(name), lang) if url else esc(name)
            note = t(it.get("note"), lang, where + ".note") if it.get("note") else ""
            cards.append(f'<li class="partner-card">{logo_html}<span class="partner-card__name">{name_html}</span>'
                         + (f'<span class="partner-card__note">{esc(note)}</span>' if note else "") + "</li>")
        if placeholder and gi == len(groups) - 1:
            cards.append(partner_placeholder(lang))
        out.append(f'<div class="partner-group"><h{level} class="partner-group__title">{esc(t(g["role"], lang, where + ".role"))}</h{level}>'
                   f'<ul class="partner-grid">{"".join(cards)}</ul></div>')
    return "".join(out)


def partner_placeholder(lang):
    mail = S["contacts"]["email"]
    return ('<li class="partner-card partner-card--placeholder">'
            f'<span class="partner-card__name"><a href="mailto:{esc(mail)}">{esc(u("ui.comingSoon.partnerCardTitle", lang))}</a></span>'
            f'<span class="partner-card__note">{esc(u("ui.comingSoon.partnerCardText", lang))}</span></li>')


GRID_SIZES = "(min-width: 1100px) 360px, (min-width: 700px) 45vw, 92vw"


def gallery_grid(lang, images, group, where="gallery"):
    out = [f'<div class="gallery-grid">']
    for im in images:
        out.append(f'<a class="gallery-item" href="{esc(im["src"])}" data-lightbox="{esc(group)}">'
                   f'{img(im, lang, where=where, thumb=800, sizes=GRID_SIZES)}</a>')
    out.append("</div>")
    return "".join(out)


def video_dims(v):
    w, h = v.get("width"), v.get("height")
    real = image_size(SITE / v["poster"].lstrip("/")) if v.get("poster") else None
    if real:
        return real
    return w or 540, h or 960


def reels(lang, videos, title, level=2, nested=False, hid="reels-title", lead=None):
    if not videos and not nested:
        videos = []
    cards = []
    for v in videos:
        asset_exists(v["src"], "video.src")
        asset_exists(v["poster"], "video.poster")
        vt = t(v["title"], lang, "video.title")
        yr = v.get("_year")
        ylab = u("ui.labels.videoYear", lang, year=yr) if yr else ""
        w, h = video_dims(v)
        cards.append(
            f'<button type="button" class="reel" data-src="{esc(v["src"])}" data-poster="{esc(v["poster"])}" '
            f'aria-label="{esc(u("ui.labels.watchVideo", lang, title=(ylab + ": " + vt) if ylab else vt))}">'
            f'<img src="{esc(v["poster"])}" width="{w}" height="{h}" alt="" loading="lazy" decoding="async">'
            + (f'<span class="reel__year">{esc(ylab)}</span>' if ylab else "")
            + f'<span class="reel__title">{esc(vt)}</span></button>')
    head = (f'<div class="reels__head"><div><h{level} id="{hid}">{esc(title)}</h{level}>'
            + (f'<p class="lead">{esc(lead)}</p>' if lead else "") + '</div>'
            f'<div class="reels__nav"><button type="button" data-reels-toggle aria-pressed="false" hidden>{esc(u("ui.buttons.pauseMotion", lang))}</button>'
            f'<button type="button" data-reels-prev>{esc(u("ui.buttons.previous", lang))}</button>'
            f'<button type="button" data-reels-next>{esc(u("ui.buttons.next", lang))}</button></div></div>')
    body = f'{head}<div class="reels__viewport"><div class="reels__track">{"".join(cards)}</div></div>'
    if nested:
        return f'<section class="reels" data-reels aria-labelledby="{hid}">{body}</section>'
    return f'<section class="section section--tint" id="videos" data-reels aria-labelledby="{hid}"><div class="container">{body}</div></section>'


def doc_list(lang, docs):
    out = ['<div class="doc-list">']
    for d in docs:
        asset_exists(d["href"], "documents.href")
        fmt = (d.get("format") or d["href"].rsplit(".", 1)[-1]).upper()
        out.append(f'<a class="doc" href="{esc(d["href"])}" hreflang="{esc(d.get("lang", "az"))}" target="_blank" rel="noopener">'
                   f'<span>{esc(t(d["title"], lang, "documents.title"))}<small>{esc(fmt)} · {esc(d.get("lang", "az").upper())}</small></span></a>')
    out.append("</div>")
    return "".join(out)


def coming_soon(lang, title, text):
    return (f'<div class="coming-soon">{icon("clock", "coming-soon__icon")}'
            f'<div><strong>{esc(title)}</strong><p>{esc(text)}</p></div></div>')


def cta_band(lang, title, text, actions, eyebrow=None, hid="cta-title"):
    return (f'<section class="cta-band" aria-labelledby="{hid}"><div class="container"><div>'
            + (f'<p class="eyebrow">{esc(eyebrow)}</p>' if eyebrow else "")
            + f'<h2 id="{hid}">{esc(title)}</h2><p>{esc(text)}</p></div>'
            f'<div class="actions">{actions}</div></div></section>')


def contact_actions(lang, cls="btn btn--on-dark"):
    c = S["contacts"]
    return (f'<a class="{cls}" href="mailto:{esc(c["email"])}">{icon("mail")}{esc(u("ui.buttons.sendEmail", lang))}</a>'
            f'<a class="{cls}" href="{esc(c["phoneHref"])}">{icon("phone")}{esc(c["phoneDisplay"])}</a>')



def _pick(d, *keys):
    for k in keys:
        if isinstance(d, dict) and d.get(k) not in (None, "", []):
            return d[k]
    return None


def _name(v, lang, where):
    """A proper name (plain string), an L value, or {"name"/"nameL": ...}."""
    if isinstance(v, dict) and not is_l(v):
        v = _pick(v, "nameL", "name", "title", "label")
    return t(v, lang, where) if v is not None else ""


def country_chips(lang, countries, where="countries"):
    if not countries:
        return ""
    if isinstance(countries, dict):
        countries = _pick(countries, "items", "list") or []
    names = [_name(c, lang, where) for c in countries]
    names = [n for n in names if n]
    if not names:
        return ""
    lis = "".join(f'<li class="chip">{esc(n)}</li>' for n in names)
    return (f'<div class="chips-block"><h3 class="chips-block__title">{esc(u("ui.labels.participatingCountries", lang))}'
            f' <span class="chips-block__n">{len(names)}</span></h3><ul class="chip-list">{lis}</ul></div>')


def org_groups(lang, groups, where="participantsByCategory"):
    """Collapsible <details> per category: summary = category + count, body = organisation list."""
    out = ['<div class="org-groups">']
    for gi, g in enumerate(groups):
        cat = _pick(g, "category", "title", "label", "group", "name")
        items = _pick(g, "items", "organisations", "organizations", "orgs", "names", "list") or []
        names = [_name(i, lang, f"{where}[{gi}].items") for i in items]
        names = [n for n in names if n]
        count = g.get("count") or len(names)
        body = (f'<ul class="org-list">{"".join(f"<li>{esc(n)}</li>" for n in names)}</ul>' if names else "")
        if g.get("note"):
            body += f'<p class="muted">{esc(t(g["note"], lang, f"{where}[{gi}].note"))}</p>'
        out.append(f'<details class="org-group"><summary><span class="org-group__title">{esc(t(cat, lang, f"{where}[{gi}].category"))}</span>'
                   f'<span class="org-group__count">{esc(num(count, lang))}</span></summary>{body}</details>')
    out.append("</div>")
    return "".join(out)


PRESS_VISIBLE = 6


def press_card(lang, it, where):
    outlet = _pick(it, "outlet", "source", "publisher", "media")
    outlet = t(outlet, lang, where + ".outlet") if outlet is not None else ""
    url = _pick(it, "url", "href", "link")
    raw = _pick(it, "title", "headline")
    if is_l(raw):                      # translated headline: shown in the page language
        title, tlang = t(raw, lang, where + ".title"), lang
    else:                              # original headline: keep its language
        title, tlang = str(raw or ""), (it.get("lang") or it.get("titleLang") or "az")
    if not outlet and url:
        outlet = re.sub(r"^www\.", "", url.split("/")[2]) if "://" in url else ""
    kind = str(_pick(it, "type", "kind", "format") or "article").lower()
    is_video = kind in ("video", "youtube", "tv", "broadcast", "stream")
    badge = u("ui.labels.pressVideo" if is_video else "ui.labels.pressArticle", lang)
    date = it.get("date")
    date_html = ""
    if date:
        try:
            date_html = f'<time datetime="{esc(date)}">{esc(fmt_date(date, lang))}</time>'
        except ValueError:
            date_html = esc(t(date, lang, where + ".date"))
    lang_attr = f' lang="{esc(tlang)}"' if tlang != lang else ""
    if url:
        head = (f'<a href="{esc(url)}" target="_blank" rel="noopener">{esc(title)}'
                f'<span class="visually-hidden" lang="{lang}"> {esc(u("ui.externalLink", lang))}</span></a>')
    else:
        head = esc(title)
    return (f'<li class="press-item{" press-item--video" if is_video else ""}">'
            f'<p class="press-item__meta"><span class="press-item__outlet">{esc(outlet)}</span>'
            f'<span class="tag press-item__type">{icon("play" if is_video else "doc")}{esc(badge)}</span></p>'
            f'<h3 class="press-item__title"{lang_attr}>{head}</h3>'
            f'<p class="press-item__foot">{date_html}'
            + (f'<span class="press-item__ext" aria-hidden="true">{icon("external")}</span>' if url else "")
            + '</p></li>')


def press_section(lang, f, year):
    items = sorted(f.get("press") or [], key=lambda it: str(it.get("date") or "9999"))
    cards = [press_card(lang, it, f"{year}.press[{i}]") for i, it in enumerate(items)]
    stats = f.get("pressStats")
    stats_html = ""
    if isinstance(stats, list) and stats:
        stats_html = '<div class="press-stats">' + stat_grid(lang, stats, f"{year}.pressStats") + "</div>"
    elif stats:
        stats_html = f'<p class="press-stats press-stats--text">{esc(t(stats, lang, f"{year}.pressStats"))}</p>'
    body = f'<ul class="press-list">{"".join(cards[:PRESS_VISIBLE])}</ul>'
    rest = cards[PRESS_VISIBLE:]
    if rest:
        body += ('<details class="press-more"><summary class="btn btn--secondary">'
                 f'<span class="press-more__open">{esc(u("ui.buttons.showMore", lang, n=len(rest)))}</span>'
                 f'<span class="press-more__close">{esc(u("ui.buttons.showLess", lang))}</span></summary>'
                 f'<ul class="press-list">{"".join(rest)}</ul></details>')
    src = f.get("pressSource")
    src_html = ""
    if src:
        if isinstance(src, dict) and not is_l(src):
            txt = _pick(src, "text", "label", "name")
            href = _pick(src, "url", "href")
            txt = t(txt, lang, f"{year}.pressSource") if txt is not None else ""
            src_html = esc(txt) + (" " + ext_link(href, esc(_pick(src, "linkText") and t(src["linkText"], lang) or href), lang) if href else "")
        else:
            src_html = esc(t(src, lang, f"{year}.pressSource"))
        src_html = f'<p class="source-note">{src_html}</p>'
    return section(section_head(lang, u("ui.labels.press", lang), hid="press-title") + stats_html + body + src_html,
                   cls="section--tint" if not f.get("documents") else "", sid="press", labelledby="press-title",
                   extra_attrs=f' data-edition="{year}"')


# ---------------------------------------------------------------- layout

NAV_PREV = lambda: completed()  # noqa: E731


def header(lang, path):
    act = ACTIVE
    sub_id = "nav-sub-forums"

    def link(label, p, current=None):
        cur = (current if current is not None else p == path)
        href = L(lang, p) if p.startswith("/") else p
        return f'<a class="nav__link" href="{esc(href)}"{" aria-current=\"page\"" if cur else ""}>{esc(label)}</a>'

    prev_items = []
    for y in completed():
        p = fpath(y)
        prev_items.append(f'<li><a href="{esc(L(lang, p))}"{" aria-current=\"page\"" if p == path else ""}>'
                          f'{esc(u("nav.forumYear", lang, year=y))}</a></li>')
    prev_items.append(f'<li><a href="{esc(L(lang, "/forums/"))}"{" aria-current=\"page\"" if path == "/forums/" else ""}>'
                      f'{esc(u("nav.allForums", lang))}</a></li>')
    in_prev = path == "/forums/" or any(path == fpath(y) for y in completed())
    items = [
        f'<li class="nav__item">{link(u("nav.about", lang), "/about/")}</li>',
        f'<li class="nav__item">{link(u("nav.activeForum", lang, year=act), fpath(act))}</li>',
        f'<li class="nav__item nav__item--sub{" nav__item--current" if in_prev else ""}">'
        f'<button type="button" class="nav__toggle" aria-expanded="false" aria-controls="{sub_id}">{esc(u("nav.previousForums", lang))}</button>'
        f'<ul class="nav__sub" id="{sub_id}">{"".join(prev_items)}</ul></li>',
        f'<li class="nav__item">{link(u("nav.gallery", lang), "/gallery/")}</li>',
        f'<li class="nav__item">{link(u("nav.partners", lang), fpath(act) + "#partners", current=False)}</li>',
        f'<li class="nav__item"><a class="nav__link" href="#contact">{esc(u("nav.contact", lang))}</a></li>',
    ]
    langs = []
    for code in LANGS:
        m = LANG_META[code]
        cur = code == lang
        langs.append(f'<a class="lang__link" href="{esc(L(code, "/" if path.endswith(".html") else path))}" hreflang="{code}" lang="{code}"'
                     f'{" aria-current=\"true\"" if cur else ""} title="{esc(m["name"])}">'
                     f'<span aria-hidden="true">{esc(m["short"])}</span><span class="visually-hidden">{esc(m["name"])}</span></a>')
    logo = S["logo"]["header"]
    return (
        f'<a class="skip-link" href="#main">{esc(u("ui.skipLink", lang))}</a>'
        '<header class="site-header"><div class="container site-header__inner">'
        f'<a class="brand" href="{esc(L(lang, "/"))}">'
        f'<img src="{esc(logo["src"])}" width="{logo["width"]}" height="{logo["height"]}" alt="{esc(t(logo["alt"], lang))}" loading="eager" decoding="async"></a>'
        f'<nav class="nav" id="site-nav" aria-label="{esc(u("nav.ariaLabel", lang))}">'
        f'<ul class="nav__list">{"".join(items)}</ul>'
        f'<div class="lang" role="group" aria-label="{esc(u("nav.language", lang))}">{"".join(langs)}</div>'
        '</nav>'
        f'{ticket_button(lang, cls="btn btn--primary site-header__cta")}'
        f'<button type="button" class="nav-burger" aria-expanded="false" aria-controls="site-nav" aria-label="{esc(u("nav.openMenu", lang))}"><span></span></button>'
        '</div></header>')


def footer(lang):
    c = S["contacts"]
    logo = S["logo"]["footer"]
    made = S["logo"]["madeBy"]
    socials = "".join(
        f'<li><a href="{esc(s["url"])}" target="_blank" rel="noopener" aria-label="{esc(s["name"])}">{social_icon(s["id"])}</a></li>'
        for s in c["socials"])
    forum_links = [f'<li><a href="{esc(L(lang, fpath(ACTIVE)))}">{esc(u("nav.activeForum", lang, year=ACTIVE))}</a></li>']
    forum_links += [f'<li><a href="{esc(L(lang, fpath(y)))}">{esc(u("nav.forumYear", lang, year=y))}</a></li>' for y in completed()]
    forum_links.append(f'<li><a href="{esc(L(lang, "/forums/"))}">{esc(u("nav.allForums", lang))}</a></li>')
    sec_links = [
        (u("nav.about", lang), "/about/"),
        (u("nav.gallery", lang), "/gallery/"),
        (u("ui.labels.tickets", lang), fpath(ACTIVE) + "#tickets"),
        (u("nav.partners", lang), fpath(ACTIVE) + "#partners"),
        (u("ui.labels.sponsorship", lang), fpath(ACTIVE) + "#sponsorship"),
    ]
    reg = reg_url(FORUMS[ACTIVE], lang)
    contact = [
        f'<li><a href="mailto:{esc(c["email"])}">{esc(c["email"])}</a></li>',
        f'<li><a href="{esc(c["phoneHref"])}">{esc(c["phoneDisplay"])}</a></li>',
        f'<li><span>{esc(t(c["address"], lang))}</span></li>',
    ]
    if reg:
        contact.append(f'<li>{ext_link(reg, esc(u("ui.buttons.buyTicketOn", lang)), lang)}</li>')
    after = S["footer"]["madeByAfter"].get(lang, "")
    return (
        '<footer class="site-footer" id="contact"><div class="container"><div class="site-footer__grid">'
        f'<div><a class="brand" href="{esc(L(lang, "/"))}">{img(logo, lang, where="footer.logo")}</a>'
        f'<p>{esc(t(S["org"]["tagline"], lang))}</p>'
        f'<ul class="socials" aria-label="{esc(u("ui.labels.socials", lang))}">{socials}</ul></div>'
        f'<div><h2 class="site-footer__title">{esc(u("footer.forumHeading", lang))}</h2><ul>{"".join(forum_links)}</ul></div>'
        f'<div><h2 class="site-footer__title">{esc(u("footer.sectionsHeading", lang))}</h2><ul>'
        + "".join(f'<li><a href="{esc(L(lang, p))}">{esc(lab)}</a></li>' for lab, p in sec_links) + '</ul></div>'
        f'<div><h2 class="site-footer__title">{esc(u("footer.contactHeading", lang))}</h2><ul>{"".join(contact)}</ul></div>'
        '</div><div class="site-footer__bottom">'
        f'<p>{esc(u("footer.copyright", lang, year=max(TODAY.year, 2026)))}</p>'
        f'<p>{esc(u("footer.madeByBefore", lang))} '
        f'<a href="{esc(made["url"])}" target="_blank" rel="noopener">{img(made, lang, alt=made["alt"], where="footer.madeBy")}</a>'
        + (f' {esc(after)}' if after else "") + '</p>'
        '</div></div></footer>')


def org_ld(lang):
    c = S["contacts"]
    return {
        "@context": "https://schema.org", "@type": "Organization", "@id": BASE + "/#organization",
        # identical on every page/language: one @id = one set of properties
        "name": t(S["org"]["name"], "az"),
        "alternateName": [S["org"]["brand"]] + [t(S["org"]["name"], l) for l in LANGS if l != "az" and t(S["org"]["name"], l) != S["org"]["brand"]],
        "url": BASE + "/",
        "logo": abs_url(S["logo"]["full"]["src"]), "email": c["email"], "telephone": c["phone"],
        "foundingDate": str(S["org"]["foundingYear"]),
        "address": {"@type": "PostalAddress", "addressLocality": "Baku", "addressCountry": "AZ"},
        "sameAs": [s["url"] for s in c["socials"]],
    }


def event_ld(forum, lang, path):
    d = forum["dates"]
    start = d.get("startISO") or (d["start"] + (f"T{d['startTime']}:00+04:00" if d.get("startTime") else ""))
    end = d.get("end") or d["start"]
    if d.get("endTime"):
        end = f"{end}T{d['endTime']}:00+04:00"
    elif "T" in start:
        end = None  # end time not confirmed: omit endDate rather than mix a datetime start with a date-only end
    ev = {
        "@context": "https://schema.org", "@type": "BusinessEvent",
        "name": t(forum["editionLabel"], lang), "alternateName": t(forum["title"], lang),
        "description": t(forum["summary"], lang), "url": abs_url(L(lang, path)),
        "startDate": start, **({"endDate": end} if end else {}), "inLanguage": lang,
        "eventStatus": "https://schema.org/EventScheduled",
        "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
        "location": {"@type": "Place", "name": forum["venue"]["name"],
                     "address": {"@type": "PostalAddress", "addressLocality": "Baku", "addressCountry": "AZ"}},
        "image": [abs_url(forum["heroImage"]["src"])],
        "organizer": [{"@type": "Organization", "name": partner_name(i, "en"), **({"url": i["url"]} if i.get("url") else {})}
                      for i in organisers(forum)] or {"@id": BASE + "/#organization"},
    }
    url = reg_url(forum, lang)
    if forum["status"] != "completed" and url:
        ev["offers"] = {"@type": "Offer", "url": url, "availability": "https://schema.org/InStock"}
    return ev


def jsonld_tag(obj):
    s = json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'<script type="application/ld+json">{s}</script>'


LEGACY = {
    "y2026": "/forums/2026/", "f2026": "/forums/2026/",
    "y2024": "/forums/2024/", "f2024": "/forums/2024/", "panels": "/forums/2024/", "speakers": "/forums/2024/",
    "y2023": "/forums/2023/", "f2023": "/forums/2023/", "seminars-2023": "/forums/2023/", "speakers-2023": "/forums/2023/",
    "sponsors": "/forums/2027/#sponsorship", "sponsorship": "/forums/2027/#sponsorship",
    "partners": "/forums/2027/#partners", "tickets": "/forums/2027/#tickets",
    "gallery": "/gallery/", "reels": "/gallery/", "about": "/about/", "editions": "/forums/",
}


def legacy_script():
    m = json.dumps(LEGACY, separators=(",", ":"))
    return ('<script>(function(){var h=location.hash.slice(1),m=' + m + ',t=h&&m[h];if(!t)return;'
            'var p=location.pathname.match(/^\\/(en|tr)\\//);location.replace((p?"/"+p[1]:"")+t)})();</script>')


def layout(lang, path, title, desc, body, *, ld=(), og_image=None, head_extra="", alternates=True, robots=None,
           og_type="website"):
    m = LANG_META[lang]
    og = og_image or S["seo"]["ogImage"]
    asset_exists(og["src"], "og:image")
    canonical = abs_url(L(lang, path))
    alt_links = ""
    og_alt = ""
    if alternates:
        alt_links = "".join(f'<link rel="alternate" hreflang="{c}" href="{esc(abs_url(L(c, path)))}">' for c in LANGS)
        alt_links += f'<link rel="alternate" hreflang="x-default" href="{esc(abs_url(L("az", path)))}">'
        og_alt = "".join(f'<meta property="og:locale:alternate" content="{LANG_META[c]["locale"]}">' for c in LANGS if c != lang)
    icon_ = S["logo"]["icon"]
    head = (
        '<!DOCTYPE html>\n'
        f'<html lang="{m["htmlLang"]}">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f'<title>{esc(title)}</title>\n'
        f'<meta name="description" content="{esc(desc)}">\n'
        + (f'<meta name="robots" content="{robots}">\n' if robots else "")
        + (f'<link rel="canonical" href="{esc(canonical)}">\n' if alternates else "")
        + alt_links + "\n"
        f'<meta name="theme-color" content="{esc(S["seo"]["themeColor"])}">\n'
        f'<meta property="og:type" content="{og_type}">\n'
        f'<meta property="og:site_name" content="{esc(t(S["seo"]["siteName"], lang))}">\n'
        f'<meta property="og:title" content="{esc(title)}">\n'
        f'<meta property="og:description" content="{esc(desc)}">\n'
        f'<meta property="og:url" content="{esc(canonical)}">\n'
        f'<meta property="og:image" content="{esc(abs_url(og["src"]))}">\n'
        f'<meta property="og:image:width" content="{og["width"]}">\n<meta property="og:image:height" content="{og["height"]}">\n'
        f'<meta property="og:image:alt" content="{esc(t(og.get("alt"), lang))}">\n'
        f'<meta property="og:locale" content="{m["locale"]}">\n{og_alt}\n'
        f'<meta name="twitter:card" content="{esc(S["seo"]["twitterCard"])}">\n'
        f'<meta name="twitter:title" content="{esc(title)}">\n<meta name="twitter:description" content="{esc(desc)}">\n'
        f'<meta name="twitter:image" content="{esc(abs_url(og["src"]))}">\n'
        f'<link rel="icon" type="image/png" href="{esc(icon_["src"])}">\n'
        f'<link rel="apple-touch-icon" href="{esc(icon_["src"])}">\n'
        '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&amp;display=swap">\n'
        f'<link rel="stylesheet" href="/assets/css/site.css?v={ASSET_V["css"]}">\n'
        f'<script src="/assets/js/site.js?v={ASSET_V["js"]}" defer></script>\n'
        + head_extra
        + "".join(jsonld_tag(x) for x in ([org_ld(lang)] + list(ld)))
        + "\n</head>\n<body>\n")
    return (head + header(lang, path) + f'\n<main id="main" tabindex="-1">\n{body}\n</main>\n' + footer(lang)
            + (sticky_cta(lang) if alternates else "") + "\n</body>\n</html>\n")


def sticky_cta(lang):
    """Floating "Bilet al" pill (old-site behaviour): shown by site.js after the hero, hidden near the footer."""
    f = FORUMS[ACTIVE]
    url = reg_url(f, lang)
    if not url:
        return ""
    when = t(f["dates"]["display"], lang, f"{ACTIVE}.dates.display")
    return (f'\n<a class="sticky-cta" data-sticky-cta href="{esc(url)}" target="_blank" rel="noopener">'
            f'<span class="sticky-cta__label">{esc(u("ui.buttons.buyTicket", lang))}</span>'
            f'<span class="sticky-cta__meta">{esc(when)}</span>{icon("arrow")}'
            f'<span class="visually-hidden"> — {esc(t(f["editionLabel"], lang))} {esc(u("ui.externalLink", lang))}</span></a>')


# ---------------------------------------------------------------- templates

def render_home(lang):
    path = "/"
    f = FORUMS[ACTIVE]
    H = S["home"]
    hero_img = H["heroImage"]
    actions = (ticket_button(lang, cls="btn btn--primary btn--lg")
               + f'<a class="btn btn--on-dark btn--lg" href="{esc(L(lang, fpath(ACTIVE) + "#partners"))}">{esc(u("ui.buttons.becomePartner", lang))}</a>')
    open_ = (f.get("registration") or {}).get("status") == "open"
    parts = [hero(lang, hero_img, t(f["title"], lang),
                  badge=u("ui.labels.ticketsOnSale", lang) if open_ else u("ui.status.upcoming", lang), badge_cls="badge--upcoming",
                  eyebrow=t(H["hero"]["eyebrow"], lang), meta=forum_meta(f, lang), lead=t(H["hero"]["lead"], lang),
                  actions=actions, object_position=hero_img.get("objectPosition"),
                  mobile_image=H.get("heroImageMobile") or f.get("heroImageMobile"))]
    # countdown strip
    iso = f["dates"].get("startISO")
    if iso:
        cells = "".join(f'<li class="countdown__cell"><span data-cd="{k}">--</span><span class="countdown__unit">{esc(u("ui.countdown." + k, lang))}</span></li>'
                        for k in ("days", "hours", "mins", "secs"))
        parts.append(f'<div class="countdown" data-countdown="{esc(iso)}" role="group" aria-label="{esc(u("ui.countdown.label", lang))}">'
                     '<div class="container"><div class="countdown__head">'
                     f'<span class="countdown__label">{esc(u("ui.countdown.label", lang))}</span>'
                     f'<span class="countdown__date">{esc(date_line(f, lang))} · {esc(time_line(f, lang))} · {esc(f["venue"]["name"])}</span></div>'
                     f'<ul class="countdown__grid" aria-hidden="true">{cells}</ul></div></div>')
    # 2 news
    news = sorted([n for y in FORUMS for n in FORUMS[y].get("news", [])], key=lambda n: n.get("date") or "9999", reverse=True)[:3]
    press_year = next((y for y in completed() if FORUMS[y].get("press")), None)
    news_actions = ""
    if press_year:
        news_actions = (f'<div class="actions"><a class="btn btn--secondary" href="{esc(L(lang, fpath(press_year) + "#press"))}">'
                        f'{esc(u("ui.buttons.pressCoverage", lang, year=press_year))}{icon("arrow")}</a></div>')
    parts.append(section(section_head(lang, t(H["news"]["title"], lang), t(H["news"]["eyebrow"], lang), hid="news-title")
                         + news_list(lang, news) + news_actions, sid="news", labelledby="news-title"))
    # 3 about
    A = H["aboutShort"]
    parts.append(section(
        section_head(lang, t(A["title"], lang), t(A["eyebrow"], lang), hid="about-title")
        + f'<div class="prose"><p>{esc(t(A["text"], lang))}</p></div>'
        + f'<div class="actions"><a class="btn btn--secondary" href="{esc(L(lang, "/about/"))}">{esc(t(A["link"], lang))}{icon("arrow")}</a></div>',
        cls="section--tint", labelledby="about-title"))
    # 4 why attend
    W = H["whyAttend"]
    parts.append(section(section_head(lang, t(W["title"], lang), t(W["eyebrow"], lang), t(W["lead"], lang), hid="why-title")
                         + feature_grid(lang, W["items"]), labelledby="why-title"))
    # 5 what to expect
    E = H["whatToExpect"]
    parts.append(section(section_head(lang, t(E["title"], lang), t(E["eyebrow"], lang), t(E["lead"], lang), hid="expect-title")
                         + feature_grid(lang, S["formats"])
                         + f'<p class="format-note">{esc(t(E["note"], lang))}</p>', cls="section--tint", labelledby="expect-title"))
    # 6 numbers
    St = H["stats"]
    held = len(completed())
    parts.append(section(
        section_head(lang, t(St["title"], lang), t(St["eyebrow"], lang),
                     f'{t(St["lead"], lang)} {u("ui.labels.editionsHeld", lang, n=held)}.', hid="numbers-title")
        + stat_table(lang), labelledby="numbers-title"))
    # 7 previous editions
    Ed = H["editions"]
    parts.append(section(
        section_head(lang, t(Ed["title"], lang), t(Ed["eyebrow"], lang), t(Ed["lead"], lang), hid="editions-title")
        + edition_cards(lang, completed())
        + f'<div class="actions"><a class="btn btn--secondary" href="{esc(L(lang, "/forums/"))}">{esc(u("ui.buttons.allForums", lang))}{icon("arrow")}</a></div>',
        cls="section--tint", labelledby="editions-title"))
    # 8 partners 2027
    P = H["partners"]
    parts.append(section(
        section_head(lang, t(P["title"], lang), t(P["eyebrow"], lang), t(P["lead"], lang), hid="partners-title")
        + partner_groups(lang, f["partners"], placeholder=True, where=f"{ACTIVE}.partners")
        + f'<div class="actions"><a class="btn btn--secondary" href="{esc(L(lang, fpath(ACTIVE) + "#sponsorship"))}">{esc(u("ui.buttons.becomeSponsor", lang))}{icon("arrow")}</a></div>',
        sid="partners-2027", labelledby="partners-title"))
    # 9 gallery highlights + reels
    G = H["gallery"]
    vids = [dict(v, _year=y) for y in sorted(FORUMS, reverse=True) for v in FORUMS[y].get("videos", [])]
    parts.append(section(
        section_head(lang, t(G["title"], lang), t(G["eyebrow"], lang), t(G["lead"], lang), hid="gallery-title")
        + gallery_grid(lang, H["galleryHighlights"][:8], "home", where="home.galleryHighlights")
        + f'<div class="actions"><a class="btn btn--secondary" href="{esc(L(lang, "/gallery/"))}">{esc(u("ui.buttons.viewGallery", lang))}{icon("arrow")}</a></div>'
        + '<div style="margin-top:56px">' + reels(lang, vids, t(G["reelsTitle"], lang), level=3, nested=True, hid="home-reels-title") + '</div>',
        cls="section--tint", sid="highlights", labelledby="gallery-title"))
    # 10 final CTA
    C = H["finalCta"]
    parts.append(cta_band(lang, t(C["title"], lang), t(C["text"], lang),
                          ticket_button(lang, cls="btn btn--primary btn--lg")
                          + f'<a class="btn btn--on-dark" href="{esc(L(lang, fpath(ACTIVE) + "#sponsorship"))}">{esc(u("ui.buttons.becomeSponsor", lang))}</a>'
                          + f'<a class="btn btn--ghost" href="mailto:{esc(S["contacts"]["email"])}">{esc(u("ui.buttons.contactOrganisers", lang))}</a>'))
    seo = S["pages"]["home"]["seo"]
    website = {"@context": "https://schema.org", "@type": "WebSite", "name": t(S["seo"]["siteName"], lang),
               "url": abs_url(L(lang, "/")), "inLanguage": lang, "publisher": {"@id": BASE + "/#organization"}}
    return layout(lang, path, t(seo["title"], lang), t(seo["description"], lang), "\n".join(parts),
                  ld=[website, event_ld(f, lang, fpath(ACTIVE))], head_extra=legacy_script() + "\n")


def render_about(lang):
    path = "/about/"
    A = S["about"]
    f = FORUMS[ACTIVE]
    trail = [(u("ui.breadcrumbs.home", lang), "/"), (u("ui.breadcrumbs.about", lang), None)]
    parts = [hero(lang, S["home"]["galleryHighlights"][0], t(A["h1"], lang), lead=t(A["lead"], lang), compact=True,
                  crumbs=breadcrumbs(lang, trail))]
    # what it is
    parts.append(section(section_head(lang, t(A["whatItIs"]["title"], lang), hid="what-title")
                         + '<div class="prose">' + "".join(f"<p>{esc(t(p, lang))}</p>" for p in A["whatItIs"]["paragraphs"]) + "</div>",
                         labelledby="what-title"))
    # aims
    aims = A["aims"]
    parts.append(section(section_head(lang, t(aims["title"], lang), lead=t(aims["lead"], lang), hid="aims-title")
                         + '<ol class="grid grid--2">' + "".join(
                             f'<li class="card"><span class="eyebrow">{i:02d}</span><p>{esc(t(it, lang))}</p></li>'
                             for i, it in enumerate(aims["items"], 1)) + "</ol>",
                         cls="section--tint", labelledby="aims-title"))
    # audience
    au = A["audience"]
    parts.append(section(section_head(lang, t(au["title"], lang), lead=t(au["text"], lang), hid="audience-title")
                         + feature_grid(lang, S["home"]["whyAttend"]["items"]), labelledby="audience-title"))
    # why it matters
    wm = A["whyItMatters"]
    parts.append(section(section_head(lang, t(wm["title"], lang), hid="matters-title")
                         + '<div class="prose">' + "".join(f"<p>{esc(t(p, lang))}</p>" for p in wm["paragraphs"]) + "</div>",
                         cls="section--tint", labelledby="matters-title"))
    # history
    hi = A["history"]
    tl = []
    for y in sorted(FORUMS):
        fo = FORUMS[y]
        cur = fo["status"] != "completed"
        tl.append(f'<li data-edition="{y}"{" class=\"is-current\"" if cur else ""}>'
                  f'<time datetime="{esc(fo["dates"]["start"])}">{esc(t(fo["dates"]["display"], lang))}</time>'
                  f'<h3><a href="{esc(L(lang, fpath(y)))}">{esc(t(fo["editionLabel"], lang))}</a></h3>'
                  f'<p>{esc(t(fo["summary"], lang))}</p></li>')
    parts.append(section(section_head(lang, t(hi["title"], lang), lead=t(hi["intro"], lang), hid="history-title")
                         + f'<ol class="timeline">{"".join(tl)}</ol>', sid="history", labelledby="history-title"))
    # international
    it = A["international"]
    cstats = [{"value": stat_value(FORUMS[y], "countries"), "label": {l: f'{y} · {u("ui.labels.countries", l)}' for l in LANGS}}
              for y in sorted(completed()) if stat_value(FORUMS[y], "countries")]
    parts.append(section(section_head(lang, t(it["title"], lang), lead=t(it["text"], lang), hid="intl-title")
                         + stat_grid(lang, cstats, "about.international")
                         + f'<p class="source-note">{esc(u("ui.labels.statsSourceNote", lang))}</p>',
                         cls="section--tint", labelledby="intl-title"))
    # formats
    fm = A["formats"]
    parts.append(section(section_head(lang, t(fm["title"], lang), lead=t(fm["lead"], lang), hid="formats-title")
                         + feature_grid(lang, S["formats"]), labelledby="formats-title"))
    # organisers of active forum
    org = [g for g in f["partners"] if "organis" in t(g["role"], "en").lower()]
    parts.append(section(section_head(lang, t(A["organisers"]["title"], lang), hid="org-title")
                         + partner_groups(lang, org, where="about.organisers"),
                         cls="section--tint", labelledby="org-title"))
    c = A["cta"]
    parts.append(cta_band(lang, t(c["title"], lang), t(c["text"], lang),
                          ticket_button(lang, cls="btn btn--primary btn--lg")
                          + f'<a class="btn btn--on-dark" href="{esc(L(lang, fpath(ACTIVE)))}">{esc(u("ui.buttons.toActiveForum", lang, year=ACTIVE))}</a>'))
    seo = S["pages"]["about"]["seo"]
    return layout(lang, path, t(seo["title"], lang), t(seo["description"], lang), "\n".join(parts),
                  ld=[breadcrumb_ld(lang, trail, path)])


def render_forum_upcoming(lang, year):
    path = fpath(year)
    f = FORUMS[year]
    trail = [(u("ui.breadcrumbs.home", lang), "/"), (u("nav.activeForum", lang, year=year), None)]
    open_ = (f.get("registration") or {}).get("status") == "open"
    actions = (ticket_button(lang, cls="btn btn--primary btn--lg", forum=f)
               + f'<a class="btn btn--on-dark btn--lg" href="#partners">{esc(u("ui.buttons.becomePartner", lang))}</a>')
    hero_img = S["home"]["heroImage"]
    parts = [hero(lang, hero_img, t(f["editionLabel"], lang), badge=u("ui.labels.ticketsOnSale", lang) if open_ else u("ui.status.upcoming", lang),
                  badge_cls="badge--upcoming", meta=forum_meta(f, lang), lead=t(f["summary"], lang), actions=actions,
                  crumbs=breadcrumbs(lang, trail), compact=True, object_position=hero_img.get("objectPosition"), edition=str(year),
                  mobile_image=f.get("heroImageMobile") or S["home"].get("heroImageMobile"))]
    # key facts + overview
    orgs = ", ".join(partner_name(i, lang) for i in organisers(f))
    ticketing = [i for g in f["partners"] if "ticket" in t(g["role"], "en").lower() for i in g["items"]]
    facts = [
        (u("ui.labels.date", lang), date_line(f, lang)),
        (u("ui.labels.time", lang), time_line(f, lang)),
        (u("ui.labels.venue", lang), venue_line(f, lang)),
        (u("ui.labels.organisers", lang), orgs),
        (u("ui.labels.ticketingPartner", lang), ", ".join(partner_name(i, lang) for i in ticketing)),
        (u("ui.labels.edition", lang), t(f["editionLabel"], lang)),
    ]
    facts_html = '<ul class="grid grid--3">' + "".join(
        f'<li class="card"><span class="eyebrow">{esc(k)}</span><strong>{esc(v)}</strong></li>' for k, v in facts if v) + "</ul>"
    sq = f.get("squareImage") or f["cardImage"]
    parts.append(section(
        section_head(lang, u("ui.labels.keyFacts", lang), hid="facts-title")
        + '<div class="split"><div class="prose">' + "".join(f"<p>{esc(t(p, lang))}</p>" for p in f.get("overview", [])) + "</div>"
        + f'<div>{img(sq, lang, where=f"{year}.squareImage")}</div></div>'
        + '<div class="actions"></div>' + facts_html,
        sid="overview", labelledby="facts-title"))
    # tickets
    url = reg_url(f, lang)
    bb = S["logo"]["birbilet"]
    days_label = u("ui.ticket.daysLeft", lang).replace("{n}", "").strip()
    days0 = max(0, (_dt.date.fromisoformat(f["dates"]["start"]) - TODAY).days)
    rows = [(u("ui.labels.date", lang), t(f["dates"]["display"], lang)), (u("ui.labels.time", lang), f["dates"].get("startTime") or ""),
            (u("ui.labels.venue", lang), f["venue"]["name"])]
    ticket = ""
    if url:
        ticket = (f'<a class="ticket3d" data-ticket3d="{esc(f["dates"].get("startISO", f["dates"]["start"]))}" href="{esc(url)}" target="_blank" rel="noopener">'
                  '<div class="ticket3d__card"><div class="ticket3d__main">'
                  f'<div class="ticket3d__top">{img(bb, lang, alt="BirBilet", where="ticket.logo")}<span class="ticket3d__kicker">{esc(u("ui.ticket.admit", lang))}</span></div>'
                  f'<div class="ticket3d__title">{esc(t(f["editionLabel"], lang))}</div>'
                  '<div class="ticket3d__rows">' + "".join(f'<div><span>{esc(k)}</span><b>{esc(v)}</b></div>' for k, v in rows if v) + '</div>'
                  '</div><div class="ticket3d__stub">'
                  f'<b data-ticket-days>{days0}</b><span class="ticket3d__days-label">{esc(days_label)}</span>'
                  '<span class="ticket3d__barcode" aria-hidden="true"></span>'
                  f'<span class="ticket3d__cta">{esc(u("ui.buttons.buyTicket", lang))}</span></div></div>'
                  f'<span class="visually-hidden"> {esc(u("ui.externalLink", lang))}</span></a>')
    parts.append(section(
        '<div class="tickets"><div>'
        + section_head(lang, u("ui.labels.ticketsTitle", lang), u("ui.labels.tickets", lang), u("ui.ticket.includes", lang), hid="tickets-title")
        + f'<p class="muted">{esc(u("ui.ticket.priceNote", lang))}</p>'
        + f'<div class="actions">{ticket_button(lang, cls="btn btn--primary btn--lg", label_key="ui.buttons.buyTicketOn", forum=f)}</div>'
        + f'<p class="ticket-provider">{img(bb, lang, alt="BirBilet", where="ticket.provider")}<span>{esc(u("ui.labels.ticketingPartner", lang))}</span></p>'
        + f'</div>{ticket}</div>', cls="section--tint", sid="tickets", labelledby="tickets-title"))
    # programme + speakers (coming soon)
    parts.append(section(section_head(lang, u("ui.labels.programme", lang), hid="programme-title")
                         + coming_soon(lang, u("ui.comingSoon.generic", lang), u("ui.comingSoon.programme", lang)),
                         sid="programme", labelledby="programme-title"))
    parts.append(section(section_head(lang, u("ui.labels.speakers", lang), hid="speakers-title")
                         + coming_soon(lang, u("ui.comingSoon.generic", lang), u("ui.comingSoon.speakers", lang)),
                         sid="speakers", labelledby="speakers-title"))
    # partners
    P = S["home"]["partners"]
    parts.append(section(
        section_head(lang, t(P["title"], lang), t(P["eyebrow"], lang), t(P["lead"], lang), hid="partners-title")
        + partner_groups(lang, f["partners"], placeholder=True, where=f"{year}.partners")
        + f'<p class="source-note">{esc(u("ui.comingSoon.partners", lang))}</p>',
        cls="section--tint", sid="partners", labelledby="partners-title"))
    # sponsorship
    pa = f.get("participation") or {}
    if pa:
        forms = "".join(f'<li class="tag">{esc(t(x, lang))}</li>' for x in pa.get("forms", []))

        def pkgs(group):
            out = []
            for p in pa.get("packages", []):
                if p.get("group") != group:
                    continue
                out.append('<article class="package">'
                           f'<h4>{esc(t(p["name"], lang))}</h4>'
                           + (f'<p class="muted">{esc(t(p["quotaLabel"], lang))}</p>' if p.get("quotaLabel") else "")
                           + "<ul>" + "".join(f"<li>{esc(t(i, lang))}</li>" for i in p["includes"]) + "</ul></article>")
            return "".join(out)
        pdfs = [d for d in f.get("documents", []) if d["href"].endswith(".pdf")]
        pdf = next((d for d in pdfs if d.get("lang") == lang), pdfs[0] if pdfs else None)
        mail = S["contacts"]["email"]
        parts.append(section(
            section_head(lang, u("ui.labels.sponsorshipTitle", lang), u("ui.labels.sponsorship", lang), u("ui.labels.sponsorshipLead", lang), hid="sponsorship-title")
            + f'<h3>{esc(u("ui.labels.participationForms", lang))}</h3><ul class="actions" style="margin-top:16px;list-style:none">{forms}</ul>'
            + f'<h3 style="margin-top:48px">{esc(u("ui.labels.participantPackages", lang))}</h3><div class="package-grid" style="margin-top:24px">{pkgs("participant")}</div>'
            + f'<h3 style="margin-top:48px">{esc(u("ui.labels.sponsorPackages", lang))}</h3><div class="package-grid" style="margin-top:24px">{pkgs("sponsorship")}</div>'
            + f'<p class="format-note">{esc(t(pa.get("pricesNote"), lang))}</p>'
            + '<div class="actions">'
            + f'<a class="btn btn--primary" href="mailto:{esc(mail)}">{icon("mail")}{esc(u("ui.buttons.requestOffer", lang))}</a>'
            + f'<a class="btn btn--secondary" href="{esc(S["contacts"]["phoneHref"])}">{icon("phone")}{esc(S["contacts"]["phoneDisplay"])}</a>'
            + (f'<a class="btn btn--ghost" href="{esc(pdf["href"])}" hreflang="{esc(pdf["lang"])}" target="_blank" rel="noopener">{esc(u("ui.buttons.downloadPdf", lang))}</a>' if pdf else "")
            + '</div>', sid="sponsorship", labelledby="sponsorship-title"))
    # documents
    if f.get("documents"):
        parts.append(section(section_head(lang, u("ui.labels.documents", lang), lead=u("ui.labels.documentsLead", lang), hid="docs-title")
                             + doc_list(lang, f["documents"]), cls="section--tint", sid="documents", labelledby="docs-title"))
    # FAQ
    faq_items = []
    for q in S["faq"]["items"]:
        link = ""
        if q.get("link"):
            lt = q["link"]["type"]
            if lt == "tickets" and url:
                link = f'<p>{ext_link(url, esc(t(q["link"]["label"], lang)), lang)}</p>'
            elif lt == "sponsorship":
                link = f'<p><a href="#sponsorship">{esc(t(q["link"]["label"], lang))}</a></p>'
        faq_items.append(f'<details class="faq__item"><summary>{esc(t(q["q"], lang))}</summary><p>{esc(t(q["a"], lang))}</p>{link}</details>')
    parts.append(section(section_head(lang, t(S["faq"]["title"], lang), hid="faq-title")
                         + f'<div class="faq">{"".join(faq_items)}</div>', sid="faq", labelledby="faq-title"))
    C = S["home"]["finalCta"]
    parts.append(cta_band(lang, u("ui.buttons.contactOrganisers", lang), t(C["text"], lang),
                          ticket_button(lang, cls="btn btn--primary btn--lg", forum=f) + contact_actions(lang)))
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang,
              "mainEntity": [{"@type": "Question", "name": t(q["q"], lang),
                              "acceptedAnswer": {"@type": "Answer", "text": t(q["a"], lang)}} for q in S["faq"]["items"]]}
    return layout(lang, path, t(f["seo"]["title"], lang), t(f["seo"]["description"], lang), "\n".join(parts),
                  ld=[event_ld(f, lang, path), breadcrumb_ld(lang, trail, path), faq_ld], og_image=f["heroImage"])


def render_forum_archive(lang, year):
    path = fpath(year)
    f = FORUMS[year]
    trail = [(u("ui.breadcrumbs.home", lang), "/"), (u("ui.breadcrumbs.forums", lang), "/forums/"),
             (u("nav.forumYear", lang, year=year), None)]
    meta = [("calendar", u("ui.labels.date", lang), date_line(f, lang)),
            ("pin", u("ui.labels.venue", lang), venue_line(f, lang))]
    parts = [hero(lang, f["heroImage"], t(f["editionLabel"], lang), badge=u("ui.status.completed", lang), badge_cls="badge--done",
                  eyebrow=t(f["title"], lang), meta=meta, lead=t(f["summary"], lang), compact=True,
                  crumbs=breadcrumbs(lang, trail), edition=str(year), mobile_image=f.get("heroImageMobile"))]
    # overview (+ poster if any)
    prose = '<div class="prose">' + "".join(f"<p>{esc(t(p, lang, f'{year}.overview'))}</p>" for p in f.get("overview", [])) + "</div>"
    ov = f.get("overviewImage") or f.get("poster")
    if ov:
        landscape = (ov.get("width") or 0) > (ov.get("height") or 0)
        media = (f'<a class="gallery-item overview__media" href="{esc(ov["src"])}" data-lightbox="overview-{year}">'
                 + img(ov, lang, where=f"{year}.overviewImage", thumb=1200 if landscape else None,
                       sizes="(min-width: 900px) 560px, 92vw" if landscape else None) + '</a>')
        prose = (f'<div class="split overview{" overview--landscape" if landscape else ""}">{prose}<div>{media}</div></div>')
    parts.append(section(section_head(lang, u("ui.labels.overview", lang), hid="overview-title") + prose,
                         sid="overview", labelledby="overview-title", extra_attrs=f' data-edition="{year}"'))
    # stats
    if f.get("stats"):
        src = t(f["statsNote"], lang) if f.get("statsNote") else u("ui.labels.statsSourceNote", lang)
        parts.append(section(section_head(lang, u("ui.labels.archiveStats", lang, year=year), hid="stats-title")
                             + stat_grid(lang, f["stats"], f"{year}.stats")
                             + country_chips(lang, f.get("countries"), f"{year}.countries")
                             + f'<p class="source-note">{esc(src)}</p>', cls="section--tint", sid="stats", labelledby="stats-title"))
    # agenda
    if f.get("agenda"):
        items = []
        for a in f["agenda"]:
            tm = a.get("time", "")
            start = tm.split("–")[0].split("-")[0].strip()
            extra = ""
            for k in ("subtitle", "label", "note"):
                if a.get(k):
                    extra += f'<p class="muted">{esc(t(a[k], lang, f"{year}.agenda.{k}"))}</p>'
            people = a.get("people") or []
            items.append(f'<li class="agenda__item"><time datetime="{esc(start)}">{esc(tm)}</time><div>'
                         f'<p class="agenda__title">{esc(t(a["title"], lang, f"{year}.agenda.title"))}</p>{extra}</div>'
                         + (f'<ul class="agenda__people">{"".join(f"<li>{esc(t(p, lang))}</li>" for p in people)}</ul>' if people else "")
                         + "</li>")
        parts.append(section(section_head(lang, u("ui.labels.programme", lang), hid="agenda-title")
                             + f'<ol class="agenda">{"".join(items)}</ol>', sid="programme", labelledby="agenda-title",
                             extra_attrs=f' data-edition="{year}"'))
    # panels
    if f.get("panels"):
        kinds = {p["kind"] for p in f["panels"]}
        ptitle = (u("ui.labels.panelsSeminars", lang) if "seminar" in kinds
                  else u("ui.labels.openingAndPanels", lang) if "opening" in kinds else u("ui.labels.panels", lang))
        arts = []
        for i, p in enumerate(f["panels"]):
            po = p.get("poster")
            sq = po and abs(po["width"] - po["height"]) < 10
            cls = "panel" + (" panel--square" if sq else "")
            h = []
            if po:
                h.append(f'<a class="panel__poster" href="{esc(po["src"])}" data-lightbox="panels-{year}">{img(po, lang, where=f"{year}.panel.poster")}</a>')
            h.append(f'<p class="panel__no">{esc(t(p["no"], lang))}</p>')
            h.append(f'<h3>{esc(t(p["title"], lang, f"{year}.panel.title"))}</h3>')
            if p.get("subtitle"):
                h.append(f'<p class="muted">{esc(t(p["subtitle"], lang))}</p>')
            if p.get("date") or p.get("time"):
                h.append(f'<p class="panel__date">{esc(t(p.get("date"), lang) or p.get("time"))}</p>')
            if p.get("moderator"):
                mo = p["moderator"]
                h.append(f'<p class="panel__mod">{esc(u("ui.labels.moderator", lang))}: <b>{esc(mo["name"])}</b>'
                         + (f', {esc(t(mo.get("role"), lang))}' if mo.get("role") else "") + "</p>")
            if p.get("speakers"):
                lis = []
                for s in p["speakers"]:
                    li = f'<b>{esc(s["name"])}</b>' + (f', {esc(t(s.get("role"), lang))}' if s.get("role") else "")
                    if s.get("topic"):
                        li += f'<br><span>{esc(u("ui.labels.topic", lang))}: {esc(t(s["topic"], lang))}</span>'
                    if s.get("note"):
                        li += f' <span class="muted">({esc(t(s["note"], lang))})</span>'
                    lis.append(f"<li>{li}</li>")
                h.append(f'<ul class="speaker-list">{"".join(lis)}</ul>')
            arts.append(f'<article class="{cls}">{"".join(h)}</article>')
        parts.append(section(section_head(lang, ptitle, hid="panels-title") + carousel(lang, arts, "panels-title"),
                             cls="section--tint" if not f.get("agenda") else "section--tint", sid="panels", labelledby="panels-title",
                             extra_attrs=f' data-edition="{year}"'))
    # speakers
    if f.get("speakers"):
        groups = {}
        for s in f["speakers"]:
            groups.setdefault(s.get("group", "opening"), []).append(s)
        glabel = {"opening": "ui.labels.openingSpeakers", "moderator": "ui.labels.moderators", "panel": "ui.labels.panelSpeakers"}
        blocks = []
        for g in [x for x in ("opening", "moderator", "panel") if x in groups] + [x for x in groups if x not in glabel]:
            cards = []
            for s in groups[g]:
                ph = s.get("photo")
                media = (f'<span class="speaker-card__photo">{img(ph, lang, alt="", where=f"{year}.speaker.photo")}</span>' if ph
                         else f'<span class="speaker-card__initials" aria-hidden="true">{esc(s.get("initials") or initials(s["name"]))}</span>')
                cards.append(f'<li class="speaker-card">{media}<span class="speaker-card__name">{esc(s["name"])}</span>'
                             f'<span class="speaker-card__role">{esc(t(s.get("role"), lang, f"{year}.speaker.role"))}</span></li>')
            title = u(glabel[g], lang) if g in glabel else g
            blocks.append(f'<div class="partner-group"><h3 class="partner-group__title">{esc(title)}</h3><ul class="speaker-grid">{"".join(cards)}</ul></div>')
        parts.append(section(section_head(lang, u("ui.labels.archiveSpeakers", lang, year=year), hid="speakers-title") + "".join(blocks),
                             sid="speakers", labelledby="speakers-title", extra_attrs=f' data-edition="{year}"'))
    # partners
    if f.get("partners"):
        parts.append(section(section_head(lang, u("ui.labels.archivePartners", lang, year=year), hid="partners-title")
                             + partner_groups(lang, f["partners"], where=f"{year}.partners"),
                             cls="section--tint", sid="partners", labelledby="partners-title"))
    if f.get("participantsByCategory"):
        parts.append(section(section_head(lang, u("ui.labels.participatingOrganisations", lang), hid="orgs-title",
                                          lead=t(f["participantsNote"], lang) if f.get("participantsNote") else None)
                             + org_groups(lang, f["participantsByCategory"], f"{year}.participantsByCategory"),
                             sid="organisations", labelledby="orgs-title"))
    # gallery
    if f.get("gallery"):
        parts.append(section(section_head(lang, u("ui.labels.galleryYear", lang, year=year), hid="gallery-title")
                             + gallery_grid(lang, f["gallery"], f"gallery-{year}", where=f"{year}.gallery"),
                             sid="gallery", labelledby="gallery-title"))
    # videos
    if f.get("videos"):
        parts.append(reels(lang, f["videos"], u("ui.labels.videos", lang), hid="videos-title"))
    # news / documents
    if f.get("news"):
        press_link = (f'<div class="actions"><a class="btn btn--secondary" href="#press">{esc(u("ui.buttons.pressCoverage", lang, year=year))}'
                      f'{icon("arrow")}</a></div>') if f.get("press") else ""
        parts.append(section(section_head(lang, u("ui.labels.newsYear", lang, year=year), hid="news-title")
                             + news_list(lang, sorted(f["news"], key=lambda n: n.get("date") or "9999"), current=fpath(year)) + press_link,
                             sid="news", labelledby="news-title"))
    if f.get("documents"):
        parts.append(section(section_head(lang, u("ui.labels.documents", lang), lead=u("ui.labels.archiveDocumentsLead", lang), hid="docs-title")
                             + doc_list(lang, f["documents"]), cls="section--tint", sid="documents", labelledby="docs-title"))
    if f.get("press"):
        parts.append(press_section(lang, f, year))
    # other editions
    years = sorted(FORUMS)
    i = years.index(year)
    nav = []
    if i > 0:
        py = years[i - 1]
        nav.append(f'<a rel="prev" href="{esc(L(lang, fpath(py)))}"><small>{esc(u("ui.buttons.prevEdition", lang))}</small>{esc(t(FORUMS[py]["editionLabel"], lang))} · {py}</a>')
    nav.append(f'<a href="{esc(L(lang, "/forums/"))}"><small>{esc(u("ui.labels.otherEditions", lang))}</small>{esc(u("ui.buttons.allForums", lang))}</a>')
    if i < len(years) - 1:
        ny = years[i + 1]
        nav.append(f'<a rel="next" href="{esc(L(lang, fpath(ny)))}"><small>{esc(u("ui.buttons.nextEdition", lang))}</small>{esc(t(FORUMS[ny]["editionLabel"], lang))} · {ny}</a>')
    parts.append(section(section_head(lang, u("ui.labels.otherEditions", lang), hid="other-title")
                         + f'<nav class="edition-nav" aria-labelledby="other-title">{"".join(nav)}</nav>', labelledby="other-title"))
    af = FORUMS[ACTIVE]
    parts.append(cta_band(lang, t(S["pages"]["forums"]["activeBanner"], lang), t(af["summary"], lang),
                          f'<a class="btn btn--primary btn--lg" href="{esc(L(lang, fpath(ACTIVE)))}">{esc(u("ui.buttons.toActiveForum", lang, year=ACTIVE))}</a>',
                          eyebrow=u("ui.status.upcoming", lang)))
    return layout(lang, path, t(f["seo"]["title"], lang), t(f["seo"]["description"], lang), "\n".join(parts),
                  ld=[event_ld(f, lang, path), breadcrumb_ld(lang, trail, path)], og_image=f["heroImage"])


def render_forums_index(lang):
    path = "/forums/"
    F = S["pages"]["forums"]
    trail = [(u("ui.breadcrumbs.home", lang), "/"), (u("ui.breadcrumbs.forums", lang), None)]
    first = FORUMS[completed()[0]]
    parts = [hero(lang, first["heroImage"], t(F["h1"], lang), lead=t(F["lead"], lang), compact=True, crumbs=breadcrumbs(lang, trail))]
    af = FORUMS[ACTIVE]
    parts.append(cta_band(lang, t(F["activeBanner"], lang), t(af["summary"], lang),
                          f'<a class="btn btn--primary btn--lg" href="{esc(L(lang, fpath(ACTIVE)))}">{esc(u("ui.buttons.toActiveForum", lang, year=ACTIVE))}</a>'
                          + ticket_button(lang, cls="btn btn--on-dark"), eyebrow=u("ui.status.upcoming", lang), hid="active-title"))
    parts.append(section(section_head(lang, u("ui.breadcrumbs.forums", lang), lead=u("ui.labels.statsSourceNote", lang), hid="list-title")
                         + edition_cards(lang, completed()), labelledby="list-title"))
    parts.append(section(section_head(lang, t(S["home"]["stats"]["title"], lang), lead=u("ui.labels.editionsHeld", lang, n=len(completed())) + ".", hid="numbers-title")
                         + stat_table(lang), cls="section--tint", labelledby="numbers-title"))
    items = [{"@type": "ListItem", "position": i, "url": abs_url(L(lang, fpath(y))), "name": t(FORUMS[y]["editionLabel"], lang)}
             for i, y in enumerate(completed(), 1)]
    return layout(lang, path, t(F["seo"]["title"], lang), t(F["seo"]["description"], lang), "\n".join(parts),
                  ld=[breadcrumb_ld(lang, trail, path), {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": items}])


def render_gallery(lang):
    path = "/gallery/"
    G = S["pages"]["gallery"]
    trail = [(u("ui.breadcrumbs.home", lang), "/"), (u("ui.breadcrumbs.gallery", lang), None)]
    years = [y for y in sorted(FORUMS, reverse=True) if FORUMS[y].get("gallery")]
    cover = FORUMS[years[0]]["gallery"][1] if years and len(FORUMS[years[0]]["gallery"]) > 1 else S["home"]["heroImage"]
    tabs = "".join(f'<a class="btn btn--on-dark btn--sm" href="#photos-{y}">{esc(u("nav.forumYear", lang, year=y))}</a>' for y in years)
    vids = [dict(v, _year=y) for y in sorted(FORUMS, reverse=True) for v in FORUMS[y].get("videos", [])]
    if vids:
        tabs += f'<a class="btn btn--on-dark btn--sm" href="#videos">{esc(u("ui.labels.videos", lang))}</a>'
    parts = [hero(lang, cover, t(G["h1"], lang), lead=t(G["lead"], lang), compact=True, crumbs=breadcrumbs(lang, trail),
                  actions=f'<nav class="actions" style="margin-top:0" aria-label="{esc(u("ui.labels.byYear", lang))}">{tabs}</nav>')]
    for i, y in enumerate(years):
        fo = FORUMS[y]
        lead = f'{t(fo["dates"]["display"], lang)} · {venue_line(fo, lang)}'
        parts.append(section(
            section_head(lang, u("ui.labels.galleryYear", lang, year=y), t(fo["editionLabel"], lang), lead, hid=f"photos-{y}-title",
                         extra=f'<p><a class="btn btn--ghost section-head__link" href="{esc(L(lang, fpath(y)))}">{esc(u("ui.buttons.viewForum", lang))}{icon("arrow")}</a></p>')
            + gallery_grid(lang, fo["gallery"], f"gallery-{y}", where=f"{y}.gallery"),
            cls="section--tint" if i % 2 else "", sid=f"photos-{y}", labelledby=f"photos-{y}-title",
            extra_attrs=f' data-edition="{y}"'))
    parts.append(reels(lang, vids, u("ui.labels.reels", lang), hid="videos-title"))
    seo = G["seo"]
    return layout(lang, path, t(seo["title"], lang), t(seo["description"], lang), "\n".join(parts),
                  ld=[breadcrumb_ld(lang, trail, path)], og_image=S["home"]["heroImage"])


def render_404():
    N = S["pages"]["notFound"]
    cards = []
    for i, lang in enumerate(LANGS):
        hl = "h1" if i == 0 else "h2"
        links = (f'<a class="btn btn--primary" href="{esc(L(lang, "/"))}">{esc(t(N["links"]["home"], lang))}</a> '
                 f'<a class="btn btn--ghost" href="{esc(L(lang, fpath(ACTIVE)))}">{esc(u("nav.activeForum", lang, year=ACTIVE))}</a> '
                 f'<a class="btn btn--ghost" href="{esc(L(lang, "/forums/"))}">{esc(t(N["links"]["forums"], lang))}</a>')
        cards.append(f'<div lang="{lang}"><{hl}>{esc(t(N["title"], lang))}</{hl}><p>{esc(t(N["text"], lang))}</p>{links}</div>')
    body = ('<div class="error-page"><div class="container">'
            '<p class="error-page__code" aria-hidden="true">404</p>'
            f'<div class="error-page__langs">{"".join(cards)}</div></div></div>')
    title = " / ".join(dict.fromkeys(t(N["title"], l) for l in LANGS)) + " (404)"
    title = "404 — " + t(N["title"], "az") + " / " + t(N["title"], "en")
    return layout("az", "/404.html", title, t(N["seo"]["description"], "az") + " " + t(N["seo"]["description"], "en"), body,
                  alternates=False, robots="noindex")


# ---------------------------------------------------------------- write

def page_paths():
    paths = ["/", "/about/", fpath(ACTIVE), "/forums/"] + [fpath(y) for y in completed()] + ["/gallery/"]
    return paths


def render(lang, path):
    if path == "/":
        return render_home(lang)
    if path == "/about/":
        return render_about(lang)
    if path == "/forums/":
        return render_forums_index(lang)
    if path == "/gallery/":
        return render_gallery(lang)
    y = int(path.strip("/").split("/")[1])
    if FORUMS[y]["status"] == "completed":
        return render_forum_archive(lang, y)
    return render_forum_upcoming(lang, y)


def out_file(lang, path):
    p = L(lang, path)
    return SITE / p.lstrip("/") / "index.html"


def sitemap(paths):
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for p in paths:
        for lang in LANGS:
            lines.append("  <url>")
            lines.append(f"    <loc>{esc(abs_url(L(lang, p)))}</loc>")
            for c in LANGS:
                lines.append(f'    <xhtml:link rel="alternate" hreflang="{c}" href="{esc(abs_url(L(c, p)))}"/>')
            lines.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{esc(abs_url(L("az", p)))}"/>')
            lines.append(f"    <lastmod>{TODAY.isoformat()}</lastmod>")
            lines.append("  </url>")
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def validate_content():
    """Every L field complete; image files exist with the declared size."""
    def walk(o, where):
        if isinstance(o, dict):
            if any(k in o for k in LANGS) and all(isinstance(o.get(k), (str, type(None))) for k in LANGS if k in o) \
                    and set(o.keys()) <= set(LANGS) | {"_note"}:
                for k in LANGS:
                    if not (o.get(k) or "").strip() and not (where.endswith("madeByAfter") and k == "en"):
                        ERRORS.append(f"missing '{k}' translation at {where}")
                return
            if "src" in o and isinstance(o.get("src"), str) and o["src"].startswith("/assets/img/"):
                f = SITE / o["src"].lstrip("/")
                if not f.exists():
                    ERRORS.append(f"{where}: missing image {o['src']}")
                elif o.get("width") and o.get("height"):
                    real = image_size(f)
                    if real and tuple(real) != (o["width"], o["height"]):
                        ERRORS.append(f"{where}: {o['src']} is {real[0]}x{real[1]}, data says {o['width']}x{o['height']}")
            for k, v in o.items():
                if k in ("sources", "_note", "_why"):
                    continue
                walk(v, f"{where}.{k}")
        elif isinstance(o, list):
            for i, v in enumerate(o):
                walk(v, f"{where}[{i}]")
    walk(S, "site")
    for y, f in FORUMS.items():
        walk(f, str(y))
        if f["status"] == "completed" and f.get("registration", {}).get("status") == "open":
            ERRORS.append(f"{y}: completed forum has open registration")
    if ACTIVE not in FORUMS:
        ERRORS.append(f"activeForum {ACTIVE} has no content/forums/{ACTIVE}.json")


def main():
    validate_content()
    rendered = {}
    paths = page_paths()
    for path in paths:
        for lang in LANGS:
            rendered[L(lang, path)] = render(lang, path)
    rendered["/404.html"] = render_404()
    # write
    for url, html_text in rendered.items():
        f = SITE / "404.html" if url == "/404.html" else SITE / url.lstrip("/") / "index.html"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(html_text, encoding="utf-8")
    (SITE / "sitemap.xml").write_text(sitemap(paths), encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
    # internal link check on the generated output
    docs = {url: parse(h) for url, h in rendered.items()}
    ERRORS.extend(check_links(list(docs), lambda p: docs.get(p)))
    # summary
    print(f"Built {len(rendered)} pages ({len(paths)} x {len(LANGS)} languages + 404), sitemap.xml ({len(paths) * len(LANGS)} URLs), robots.txt")
    for url in rendered:
        d = docs[url]
        print(f"  {url:<22} {d.title}")
    for w in WARNINGS:
        print("WARNING:", w)
    if ERRORS:
        seen = list(dict.fromkeys(ERRORS))
        print(f"\n{len(seen)} error(s):", file=sys.stderr)
        for e in seen:
            print("  ERROR:", e, file=sys.stderr)
        return 1
    print("OK: no errors")
    return 0


if __name__ == "__main__":
    sys.exit(main())
