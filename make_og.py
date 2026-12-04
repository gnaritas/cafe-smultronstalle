#!/usr/bin/env python3
"""og.png 1200x630 — Cafe Smultronstalle — 'hidden gem' poster.
Spruce ink, cream paper, butter rules, wild-strawberry red accent. Shop identity only."""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1200, 630
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public", "og.png")

INK = (33, 54, 43)      # spruce
INK2 = (46, 74, 59)
CREAM = (250, 245, 234)
BUTTER = (227, 185, 78)
BERRY = (176, 74, 63)
MOSS = (125, 155, 118)

def font(paths, size):
    bases = ["/System/Library/Fonts/Supplemental/", "/System/Library/Fonts/"]
    for b in bases:
        for n in paths:
            p = b + n
            if os.path.exists(p):
                try: return ImageFont.truetype(p, size)
                except Exception: pass
    return ImageFont.load_default()

serif = lambda s: font(["Iowan Old Style.ttc", "Palatino.ttc", "Georgia.ttf", "Times New Roman.ttf"], s)
sans = lambda s: font(["Futura.ttc", "HelveticaNeue.ttc", "Arial.ttf"], s)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

# spruce band bottom third — the forest floor of the "hidden gem"
d.rectangle([0, 452, W, H], fill=INK)
# butter rules at the very top and on the band edge
d.rectangle([0, 0, W, 6], fill=BUTTER)
d.rectangle([0, 446, W, 452], fill=BUTTER)

def center(text, f, y, fill, tracking=0):
    if tracking:
        widths = [d.textbbox((0,0), ch, font=f)[2]-d.textbbox((0,0), ch, font=f)[0] for ch in text]
        tw = sum(widths) + tracking*(len(text)-1)
        x = (W-tw)/2
        for ch,w in zip(text,widths):
            bb = d.textbbox((0,0), ch, font=f)
            d.text((x - bb[0], y), ch, font=f, fill=fill)
            x += w + tracking
        return tw
    bb = d.textbbox((0,0), text, font=f)
    d.text(((W-(bb[2]-bb[0]))/2 - bb[0], y), text, font=f, fill=fill)
    return bb[2]-bb[0]

# kicker
center("B R O A D   B R O O K   ·   E A S T   W I N D S O R   ·   C O N N E C T I C U T", sans(21), 46, MOSS)

# brand
center("Cafe Smultronstalle", serif(96), 96, INK)
center("S W E D I S H   B A K I N G", sans(30), 224, BERRY, tracking=8)

# double butter rule under brand
d.rectangle([W/2-150, 292, W/2+150, 295], fill=BUTTER)
d.rectangle([W/2-150, 301, W/2+150, 304], fill=BUTTER)

# meaning line
center("smultronställe — Swedish for “hidden gem”", serif(40), 330, INK2)

# wild strawberry glyph, left and right of the meaning line (simple geometry)
def berry(cx, cy, s=1.0):
    # body: downward rounded triangle approximated by polygon
    pts = [(cx-16*s, cy-10*s), (cx+16*s, cy-10*s), (cx+11*s, cy+6*s), (cx, cy+18*s), (cx-11*s, cy+6*s)]
    d.polygon(pts, fill=BERRY)
    # leaves
    d.polygon([(cx-14*s, cy-10*s), (cx-4*s, cy-20*s), (cx, cy-12*s)], fill=MOSS)
    d.polygon([(cx+14*s, cy-10*s), (cx+4*s, cy-20*s), (cx, cy-12*s)], fill=MOSS)
    # seeds
    for dx, dy in [(-7, -3), (0, 2), (7, -3), (-3, 7), (4, 8)]:
        d.ellipse([cx+dx*s-1.5, cy+dy*s-1.5, cx+dx*s+1.5, cy+dy*s+1.5], fill=CREAM)

berry(W/2-230, 350, 1.15)
berry(W/2+230, 350, 1.15)

# offerings line on the cream
center("Cardamom buns   ·   House-made pastries   ·   Coffee & tea", sans(26), 400, INK)

# band copy — now open + address
center("Now open — 6 Wapping Road, Broad Brook", sans(27), 492, CREAM)
center("cafesmultronstalle.com   ·   @smultronstallecafe", sans(22), 540, BUTTER)

img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
