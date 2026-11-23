"""Shared helpers for build.py and check.py (Python 3 stdlib only)."""
import html
import struct
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
CONTENT = ROOT / "content"
LANGS = ("az", "en", "tr")
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


def image_size(path):
    """Return (width, height) of a PNG/JPEG/GIF/WebP file, or None."""
    try:
        with open(path, "rb") as f:
            head = f.read(32)
            if head[:8] == b"\x89PNG\r\n\x1a\n":
                return struct.unpack(">II", head[16:24])
            if head[:6] in (b"GIF87a", b"GIF89a"):
                return struct.unpack("<HH", head[6:10])
            if head[:4] == b"RIFF" and head[8:12] == b"WEBP":
                f.seek(12)
                chunk = f.read(30)
                kind = chunk[:4]
                if kind == b"VP8X":
                    w = int.from_bytes(chunk[12:15], "little") + 1
                    h = int.from_bytes(chunk[15:18], "little") + 1
                    return w, h
                if kind == b"VP8 ":
                    w, h = struct.unpack("<HH", chunk[14:18])
                    return w & 0x3FFF, h & 0x3FFF
                if kind == b"VP8L":
                    b = chunk[9:13]
                    w = 1 + (((b[1] & 0x3F) << 8) | b[0])
                    h = 1 + (((b[3] & 0xF) << 10) | (b[2] << 2) | ((b[1] & 0xC0) >> 6))
                    return w, h
                return None
            if head[:2] == b"\xff\xd8":
                f.seek(2)
                while True:
                    m = f.read(2)
                    if len(m) < 2 or m[0] != 0xFF:
                        return None
                    marker = m[1]
                    if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
                        continue
                    seglen = struct.unpack(">H", f.read(2))[0]
                    if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                        f.read(1)
                        h, w = struct.unpack(">HH", f.read(4))
                        return w, h
                    f.seek(seglen - 2, 1)
    except (OSError, struct.error):
        return None
    return None


class Doc(HTMLParser):
    """Collects what the checks need from one HTML page."""

    def __init__(self, page_lang=None):
        super().__init__(convert_charrefs=True)
        self.page_lang = page_lang
        self.ids = set()
        self.links = []        # (tag, attr, value)
        self.imgs = []         # attrs dict
        self.headings = []     # (level, text)
        self.title = None
        self.meta = {}         # name/property -> content
        self.link_rel = []     # attrs dict for <link>
        self.jsonld = []
        self.html_lang = None
        self.texts = []        # (text, effective_lang)
        self.attr_texts = []   # (text, effective_lang)
        self._stack = []       # (tag, lang)
        self._in = None        # "title" | "script-ld" | "script" | "style"
        self._buf = []
        self._h = None

    def _lang(self):
        for _, lg in reversed(self._stack):
            if lg:
                return lg
        return self.page_lang

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.html_lang = a.get("lang")
            if self.page_lang is None:
                self.page_lang = (a.get("lang") or "")[:2]
        lg = (a.get("lang") or "")[:2] or None
        if tag not in VOID:
            self._stack.append((tag, lg))
        cur = lg or self._lang()
        if a.get("id"):
            self.ids.add(a["id"])
        for k in ("href", "src", "poster", "data-src", "data-poster"):
            if a.get(k):
                self.links.append((tag, k, a[k]))
        if tag == "img":
            self.imgs.append(a)
        for k in ("alt", "aria-label", "title"):
            if a.get(k) and tag not in ("link", "meta"):
                self.attr_texts.append((a[k], cur))
        if tag == "meta":
            key = a.get("name") or a.get("property")
            if key:
                self.meta.setdefault(key, []).append(a.get("content", ""))
        if tag == "link":
            self.link_rel.append(a)
        if tag == "title":
            self._in, self._buf = "title", []
        elif tag == "script":
            self._in = "script-ld" if a.get("type") == "application/ld+json" else "script"
            self._buf = []
        elif tag == "style":
            self._in = "style"
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._h = (int(tag[1]), [])

    def handle_endtag(self, tag):
        if tag == "title" and self._in == "title":
            self.title = "".join(self._buf).strip()
            self._in = None
        elif tag == "script" and self._in in ("script", "script-ld"):
            if self._in == "script-ld":
                self.jsonld.append("".join(self._buf))
            self._in = None
        elif tag == "style" and self._in == "style":
            self._in = None
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6") and self._h:
            self.headings.append((self._h[0], " ".join("".join(self._h[1]).split())))
            self._h = None
        if tag in VOID:
            return
        for i in range(len(self._stack) - 1, -1, -1):
            if self._stack[i][0] == tag:
                del self._stack[i:]
                break

    def handle_data(self, data):
        if self._in in ("title", "script-ld", "script"):
            self._buf.append(data)
            return
        if self._in == "style":
            return
        if self._h:
            self._h[1].append(data)
        if data.strip():
            self.texts.append((data, self._lang()))


def parse(text, page_lang=None):
    d = Doc(page_lang)
    d.feed(text)
    d.close()
    return d


def url_to_file(path):
    """Map a root-absolute URL path to a file under site/ (or None)."""
    p = unquote(path)
    if p.endswith("/"):
        p += "index.html"
    f = SITE / p.lstrip("/")
    if f.is_dir():
        f = f / "index.html"
    return f


def check_links(pages, get_doc):
    """pages: iterable of url paths of generated pages; get_doc(urlpath) -> Doc or None.
    Returns a list of error strings for broken internal links/anchors."""
    errors = []
    for page in pages:
        doc = get_doc(page)
        for tag, attr, val in doc.links:
            if val.startswith(("http://", "https://", "mailto:", "tel:", "data:")):
                continue
            if val.startswith("//"):
                continue
            parts = urlsplit(val)
            if parts.scheme:
                continue
            if not parts.path:
                if parts.fragment and parts.fragment not in doc.ids:
                    errors.append(f"{page}: <{tag} {attr}='{val}'> anchor not found on page")
                continue
            if not parts.path.startswith("/"):
                errors.append(f"{page}: <{tag} {attr}='{val}'> is not root-absolute")
                continue
            f = url_to_file(parts.path)
            if not f.exists():
                errors.append(f"{page}: <{tag} {attr}='{val}'> target missing ({f.relative_to(ROOT)})")
                continue
            if parts.fragment and f.suffix == ".html":
                target_path = parts.path if parts.path.endswith((".html", "/")) else parts.path + "/"
                tdoc = get_doc(target_path) if target_path.endswith("/") else None
                if tdoc is None:
                    tdoc = parse(f.read_text(encoding="utf-8"))
                if parts.fragment not in tdoc.ids:
                    errors.append(f"{page}: <{tag} {attr}='{val}'> anchor #{parts.fragment} not found")
    return errors


def esc(s):
    return html.escape("" if s is None else str(s), quote=True)
