#!/usr/bin/env python3
"""Trames halftone (points et lignes) pour rouagesia.com.

Usage : python3 -I tools/halftone/halftone.py   (depuis la racine du dépôt)

Produit dans « rouages-ia-deploy-netlify 4/assets/halftone/ » :
  - photo-bandes.png    : photo du fondateur découpée en 5 bandes verticales,
                          chacune avec une trame différente (points, lignes,
                          vagues, lignes verticales, croisillons). Encre sur papier.
  - vague.png           : grande vague de points « grunge » (encre, fond
                          transparent) pour le haut de l'accueil.
  - banniere.png       : bande pleine largeur en 5 trames, sous le héros.
  - engrenage-bandes.png: engrenage 8 dents en 5 bandes tramées, laiton sur
                          transparent, pour le bloc contact (fond encre).
Chaque trame est un seuil : un pixel est encré si sa densité dépasse la
valeur de la trame à cet endroit. Suréchantillonnage ×2 pour adoucir.
Prérequis : numpy, pillow, fonttools, brotli.
"""
import math
import os

import numpy as np
from PIL import Image, ImageFilter, ImageOps

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SITE = os.path.join(ROOT, "rouages-ia-deploy-netlify 4")
OUT = os.path.join(SITE, "assets", "halftone")
INK = (27, 29, 31)
PAPER = (218, 210, 193)  # --paper-2 : jamais de blanc
BRASS = (217, 168, 92)   # --brass-hi, lisible sur l'encre


# ---------- trames : renvoient une valeur 0..1 par pixel ----------
def _frac(v):
    return v - np.floor(v)


def s_dots(x, y, cell, angle=45):
    a = math.radians(angle)
    u = (x * math.cos(a) + y * math.sin(a)) / cell
    v = (-x * math.sin(a) + y * math.cos(a)) / cell
    fu, fv = _frac(u) - 0.5, _frac(v) - 0.5
    return np.clip((fu * fu + fv * fv) * 2.0, 0, 1)


def s_hlines(x, y, cell):
    return np.abs(2 * _frac(y / cell) - 1)


def s_vlines(x, y, cell):
    return np.abs(2 * _frac(x / cell) - 1)


def s_waves(x, y, cell):
    return s_hlines(x, y + cell * 0.9 * np.sin(x / (cell * 2.2)), cell)


def s_cross(x, y, cell):
    return np.minimum(s_hlines(x, y, cell), s_vlines(x, y, cell)) ** 0.6


def screen(dark, fn, cell, ss=2):
    """dark : tableau 0..1 (1 = encre pleine). Renvoie la couverture 0..1."""
    h, w = dark.shape
    big = np.array(Image.fromarray((dark * 255).astype(np.uint8)).resize((w * ss, h * ss), Image.BILINEAR)) / 255.0
    yy, xx = np.mgrid[0:h * ss, 0:w * ss].astype(np.float32) / ss
    ink = (big > fn(xx, yy, cell)).astype(np.uint8) * 255
    return np.array(Image.fromarray(ink).resize((w, h), Image.BOX)) / 255.0


def compose(cov, fg, bg=None):
    """Couverture → image RGB (sur bg) ou RGBA (transparent)."""
    h, w = cov.shape
    if bg is None:
        a = (cov * 255).astype(np.uint8)
        rgb = np.zeros((h, w, 3), np.uint8) + np.array(fg, np.uint8)
        return Image.fromarray(np.dstack([rgb, a]), "RGBA")
    c = cov[..., None]
    out = np.array(bg, np.float32) * (1 - c) + np.array(fg, np.float32) * c
    return Image.fromarray(out.astype(np.uint8), "RGB")


def bandes(dark, cells, gap, bg=None, fg=INK):
    """5 bandes verticales, une trame par bande, séparées par un vide."""
    h, w = dark.shape
    fns = [s_vlines, s_dots, s_waves, s_hlines, s_cross]
    cov = np.zeros_like(dark)
    bw = (w - gap * 4) / 5
    for i, fn in enumerate(fns):
        x0, x1 = int(i * (bw + gap)), int(i * (bw + gap) + bw)
        cov[:, x0:x1] = screen(dark[:, x0:x1], fn, cells[i])
    return compose(cov, fg, bg)


# ---------- images ----------
def photo_bandes(src, dst, size=960):
    im = Image.open(src).convert("L").resize((size, size), Image.LANCZOS)
    im = ImageOps.autocontrast(im, cutoff=1)
    im = im.point(lambda v: int(255 * (v / 255) ** 0.6))
    im = im.filter(ImageFilter.UnsharpMask(radius=4, percent=140, threshold=2))
    dark = 1 - np.array(im, np.float32) / 255.0
    img = bandes(dark, cells=[9, 10, 9, 8, 11], gap=18, bg=PAPER)
    img.convert("P", palette=Image.ADAPTIVE, colors=16).save(dst, optimize=True)


def vague(dst, w=1800, h=1100, seed=7):
    """Ruban de points qui ondule en diagonale, bords rongés par du bruit."""
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    t = xx / w
    centre = h * (0.95 - 0.75 * t) + 90 * np.sin(t * 5.5)
    largeur = 120 + 260 * t
    ruban = np.exp(-((yy - centre) / largeur) ** 2)
    # deuxième ruban plus fin, décalé
    centre2 = h * (1.15 - 0.7 * t) + 60 * np.sin(t * 7 + 1)
    ruban2 = 0.7 * np.exp(-((yy - centre2) / (60 + 120 * t)) ** 2)
    d = np.maximum(ruban, ruban2) * (0.25 + 0.85 * t)  # s'éteint vers la gauche
    bruit = rng.random((h // 8, w // 8)).astype(np.float32)
    bruit = np.array(Image.fromarray((bruit * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
                     .filter(ImageFilter.GaussianBlur(6))) / 255.0
    d = np.clip(d * (0.55 + 0.9 * bruit), 0, 1)
    cov = screen(d, lambda x, y, c: s_dots(x, y, c, angle=20), 15, ss=1)
    compose(cov, INK).save(dst, optimize=True)


def texte_masque(texte, w, h, largeur):
    """Masque 0..1 du texte en Archivo 800 condensé (police du site), bords adoucis."""
    from io import BytesIO
    from fontTools.ttLib import TTFont
    from PIL import ImageDraw, ImageFont
    f = TTFont(os.path.join(SITE, "assets", "fonts", "archivo-latin-1.woff2"))
    f.flavor = None
    buf = BytesIO()
    f.save(buf)
    taille = h
    while True:
        buf.seek(0)
        font = ImageFont.truetype(buf, taille)
        font.set_variation_by_axes([800, 75])
        x0, y0, x1, y1 = font.getbbox(texte)
        if x1 - x0 <= w * largeur:
            break
        taille -= 8
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).text(((w - (x1 - x0)) / 2 - x0, (h - (y1 - y0)) / 2 - y0), texte, font=font, fill=255)
    return np.array(m.filter(ImageFilter.GaussianBlur(4)), np.float32) / 255.0


def banniere(dst, w=1800, h=640, seed=11):
    """Bannière pleine largeur : vague de densité en 5 bandes, encre sur papier."""
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    t = xx / w
    c1 = h * (0.5 + 0.32 * np.sin(t * 6.3 + 0.6))
    d = np.exp(-((yy - c1) / (h * 0.30)) ** 2)
    d = np.maximum(d, 0.85 * np.exp(-(((xx - w * 0.72) ** 2) / (w * 0.16) ** 2 + ((yy - h * 0.4) ** 2) / (h * 0.5) ** 2)))
    bruit = rng.random((h // 10, w // 10)).astype(np.float32)
    bruit = np.array(Image.fromarray((bruit * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
                     .filter(ImageFilter.GaussianBlur(5))) / 255.0
    d = np.clip(0.58 + d * (0.35 + 0.4 * bruit), 0, 1)
    # « rouages ia » découpé dans la trame : les points rapetissent jusqu'à
    # disparaître dans les lettres, qui restent couleur papier.
    lettres = texte_masque("rouages ia", w, h, largeur=0.80)
    d = d * (1 - lettres)
    img = bandes(d, cells=[10, 12, 10, 9, 13], gap=26, bg=PAPER)
    img.convert("P", palette=Image.ADAPTIVE, colors=16).save(dst, optimize=True)


def engrenage_bandes(dst, size=1000):
    """Engrenage 8 dents dégradé (sombre en bas à gauche), en 5 bandes laiton."""
    from PIL import ImageDraw
    S = size
    m = Image.new("L", (S, S), 0)
    d = ImageDraw.Draw(m)
    cx = cy = S / 2
    # même engrenage que le bloc contact du site (viewBox 0 0 64 64)
    path = ("52.00 32.00 55.63 36.20 54.83 39.42 49.65 41.41 48.18 43.76 48.65 49.29 46.11 51.42 "
            "40.74 49.99 38.18 51.02 35.31 55.77 32.00 56.00 28.50 51.69 25.82 51.02 20.70 53.17 "
            "17.89 51.42 17.59 45.87 15.82 43.76 10.41 42.49 9.17 39.42 12.19 34.76 12.00 32.00 "
            "8.37 27.80 9.17 24.58 14.35 22.59 15.82 20.24 15.35 14.71 17.89 12.58 23.26 14.01 "
            "25.82 12.98 28.69 8.23 32.00 8.00 35.50 12.31 38.18 12.98 43.30 10.83 46.11 12.58 "
            "46.41 18.13 48.18 20.24 53.59 21.51 54.83 24.58 51.81 29.24").split()
    k = S / 48.0
    pts = [((float(path[i]) - 8) * k, (float(path[i + 1]) - 8) * k) for i in range(0, len(path), 2)]
    d.polygon(pts, fill=255)
    rh = 9.5 * k
    d.ellipse((cx - rh, cy - rh, cx + rh, cy + rh), fill=0)
    mask = np.array(m, np.float32) / 255.0
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    shade = np.clip(0.25 + 0.75 * ((S - xx) * 0.4 + yy * 0.6) / S, 0, 1)
    dark = mask * shade
    bandes(dark, cells=[11, 13, 11, 10, 14], gap=22, fg=BRASS).save(dst, optimize=True)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    photo_bandes(os.path.join(SITE, "yassine-marouazi.jpg"), os.path.join(OUT, "photo-bandes.png"))
    vague(os.path.join(OUT, "vague.png"))
    engrenage_bandes(os.path.join(OUT, "engrenage-bandes.png"))
    banniere(os.path.join(OUT, "banniere.png"))
    for f in sorted(os.listdir(OUT)):
        print(f, os.path.getsize(os.path.join(OUT, f)) // 1024, "Ko")
