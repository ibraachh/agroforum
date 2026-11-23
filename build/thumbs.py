#!/usr/bin/env python3
"""Generate downscaled image copies used by build.py (srcset / grid thumbnails) and the small header logo.

Run once after adding photos:  python3 build/thumbs.py   (needs Pillow; build.py itself stays stdlib-only
and falls back to the originals when a thumbnail is missing). Output: site/assets/img/thumbs/<same path>-<w>.<ext>.
Originals are never modified or deleted.
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "site" / "assets" / "img"
OUT = IMG / "thumbs"
WIDTHS = (800, 1200)
SKIP = ("thumbs", "logo", "partners", "sponsors", "favicon")


def save(im, dest, fmt):
    dest.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "JPEG":
        im.convert("RGB").save(dest, "JPEG", quality=78, optimize=True, progressive=True)
    else:
        im.save(dest, "PNG", optimize=True)


def main():
    made = 0
    for src in sorted(IMG.rglob("*")):
        if src.suffix.lower() not in (".jpg", ".jpeg", ".png") or any(p in SKIP for p in src.relative_to(IMG).parts):
            continue
        with Image.open(src) as im:
            fmt = "JPEG" if src.suffix.lower() in (".jpg", ".jpeg") else "PNG"
            for w in WIDTHS:
                if im.width <= w:
                    continue
                rel = src.relative_to(IMG)
                dest = OUT / rel.parent / f"{rel.stem}-{w}{src.suffix}"
                if dest.exists() and dest.stat().st_mtime >= src.stat().st_mtime:
                    continue
                h = round(im.height * w / im.width)
                save(im.resize((w, h), Image.LANCZOS), dest, fmt)
                made += 1
    # header logo (light version — the header is dark green): shown 38-44 px tall -> ~3x density copy
    logo = IMG / "logo" / "logo-footer.png"
    small = IMG / "logo" / "logo-footer-360.png"
    if logo.exists() and (not small.exists() or small.stat().st_mtime < logo.stat().st_mtime):
        with Image.open(logo) as im:
            im.resize((360, round(im.height * 360 / im.width)), Image.LANCZOS).save(small, "PNG", optimize=True)
            made += 1
    print(f"thumbs: {made} file(s) written")


if __name__ == "__main__":
    main()
