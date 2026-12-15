#!/usr/bin/env python3
"""Effet halftone (trame de points) pour rouagesia.com.

Usage : python3 -I tools/halftone/halftone.py   (depuis la racine du dépôt)

Produit dans « rouages-ia-deploy-netlify 4/assets/halftone/ » :
  - fondateur.png : photo du fondateur tramée (points encre sur papier).
  - trame.svg     : trame de points laiton, gros en bas à droite, qui
                    rapetissent vers le haut à gauche (décor du héros).
Les points suivent une grille tournée à 45° comme en imprimerie.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFilter, ImageOps

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SITE = os.path.join(ROOT, "rouages-ia-deploy-netlify 4")
OUT = os.path.join(SITE, "assets", "halftone")
INK = (27, 29, 31)
PAPER = (218, 210, 193)  # --paper-2, jamais de blanc


def grid(w, h, cell, angle=45):
    """Centres d'une grille tournée couvrant w × h."""
    a = math.radians(angle)
    ca, sa = math.cos(a), math.sin(a)
    r = int(math.hypot(w, h) / cell) + 2
    cx, cy = w / 2, h / 2
    for i in range(-r, r + 1):
        for j in range(-r, r + 1):
            x = cx + (i * ca - j * sa) * cell
            y = cy + (i * sa + j * ca) * cell
            if -cell <= x <= w + cell and -cell <= y <= h + cell:
                yield x, y


def photo(src, dst, size=960, cell=8, ss=3, gamma=0.55):
    im = Image.open(src).convert("L").resize((size, size), Image.LANCZOS)
    im = ImageOps.autocontrast(im, cutoff=1)
    # éclaircit les tons moyens (sinon le visage se bouche) et garde les contours
    im = im.point(lambda v: int(255 * (v / 255) ** gamma))
    im = im.filter(ImageFilter.UnsharpMask(radius=4, percent=120, threshold=2))
    blur = im.filter(ImageFilter.BoxBlur(cell / 2))
    S = size * ss
    canvas = Image.new("RGB", (S, S), PAPER)
    d = ImageDraw.Draw(canvas)
    rmax = cell * 0.66  # les points foncés se touchent
    for x, y in grid(size, size, cell):
        px = blur.getpixel((min(max(int(x), 0), size - 1), min(max(int(y), 0), size - 1)))
        dark = 1 - px / 255
        r = rmax * math.sqrt(dark)
        if r < 0.5:
            continue
        r *= ss
        d.ellipse((x * ss - r, y * ss - r, x * ss + r, y * ss + r), fill=INK)
    canvas.resize((size, size), Image.LANCZOS).save(dst, quality=82) if dst.endswith(".jpg") \
        else canvas.resize((size, size), Image.LANCZOS).convert("P", palette=Image.ADAPTIVE, colors=16).save(dst)


def trame(dst, w=900, h=900, cell=18, color="#B8823D"):
    """Points qui grossissent vers le coin bas-droit (dégradé radial)."""
    out = []
    for x, y in grid(w, h, cell):
        if not (0 <= x <= w and 0 <= y <= h):
            continue
        t = math.hypot(w - x, h - y) / math.hypot(w, h)  # 0 au coin bas-droit
        v = max(0.0, 1 - t / 0.85)
        r = cell * 0.5 * v ** 1.2
        if r < 0.6:
            continue
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}"/>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
           f'preserveAspectRatio="xMaxYMax slice"><g fill="{color}">' + "".join(out) + "</g></svg>")
    with open(dst, "w") as f:
        f.write(svg)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    photo(os.path.join(SITE, "yassine-marouazi.jpg"), os.path.join(OUT, "fondateur.png"))
    trame(os.path.join(OUT, "trame.svg"))
    print("ok :", os.listdir(OUT))
