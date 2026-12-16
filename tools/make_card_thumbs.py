#!/usr/bin/env python3
"""Make the small card images for /projects/ (2026-12-16, site audit: 960-1600 px sources were shown at 295 px).

For every page in _portfolio/ it takes the card image (front matter `card_thumb`, else `teaser`), crops the centre to 2:1 (the shape
of the card; the CSS used object-fit: cover, so the picture does not change) and writes images/thumbs/<slug>-480.webp and -960.webp.
_includes/project-card.html uses them as srcset when they exist, and the original file when they do not.
Run from the site folder after adding a project or changing a card image:   python3 tools/make_card_thumbs.py
"""
import glob, pathlib, re, sys
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'images' / 'thumbs'
OUT.mkdir(exist_ok=True)
SIZES = (480, 960)

for page in sorted(glob.glob(str(ROOT / '_portfolio' / '*.md'))):
    text = open(page, encoding='utf-8').read().split('\n---\n', 1)[0]
    def field(name):
        m = re.search(r'^%s:\s*(\S+)' % name, text, re.M)
        return m.group(1).strip('"\'') if m else None
    src = field('card_thumb') or field('teaser')
    link = field('permalink')
    if not src or not link:
        print('skip (no image or permalink):', page); continue
    slug = link.strip('/').split('/')[-1]
    path = ROOT / src.lstrip('/')
    if not path.exists():
        print('missing image', path); continue
    im = Image.open(path).convert('RGB')
    w, h = im.size
    # centre crop to 2:1
    if w / h > 2:
        nw = h * 2; im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:
        nh = w // 2; im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    for width in SIZES:
        out = OUT / f'{slug}-{width}.webp'
        im.resize((width, width // 2), Image.LANCZOS).save(out, 'WEBP', quality=84, method=6)
    print(f'{slug}: {path.name} {w}x{h} -> ' + ', '.join(f'{(OUT / f"{slug}-{s}.webp").stat().st_size // 1024} KB' for s in SIZES))
