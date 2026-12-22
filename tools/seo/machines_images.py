"""Images 2D des machines : prépare les fichiers web à partir des dessins d'Echo.

    python3 machines_images.py je-vous-reviens /chemin/dessin-2400x3200.png

Écrit dans assets/machines/2d/ :
  <machine>-{480,960}.webp        portrait 3:4 (cartes, téléphone)
  <machine>-large-{1400,2600}.webp  haut de page sur ordi : le fond du dessin est
                                    prolongé vers la gauche, sous le titre

Après un nouveau dessin : augmenter IMG_V (machines_pages.py) et les ?v= des fonds
--page / --page2 (site.css), et accorder --mc avec le fond moyen affiché.
"""
import os
import sys

import numpy as np
from PIL import Image, ImageFilter

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "rouages-ia-deploy-netlify 4", "assets", "machines", "2d")
RATIO = 1.9    # largeur / hauteur de l'image large
FONDU = 44     # pixels de fondu entre le fond prolongé et le dessin


def main(name, src):
    os.makedirs(OUT, exist_ok=True)
    im = Image.open(src).convert("RGB")
    for w in (480, 960):
        im.resize((w, w * im.height // im.width), Image.LANCZOS).save(os.path.join(OUT, f"{name}-{w}.webp"), quality=84, method=6)

    im = im.resize((1200, 1200 * im.height // im.width), Image.LANCZOS)
    w, h = im.size
    left = int(h * RATIO) - w
    a = np.asarray(im)
    # Couleur du fond ligne par ligne : la médiane ignore les objets qui touchent le bord.
    band = a[:, :40].reshape(h, -1, 3)
    prof = np.median(band, axis=1).astype("float32")
    k = 161
    pad = np.pad(prof, ((k // 2, k // 2), (0, 0)), mode="edge")
    prof = np.stack([np.convolve(pad[:, c], np.ones(k) / k, "valid") for c in range(3)], axis=1)
    grain = float(np.std(band.mean(axis=2) - np.median(band.mean(axis=2), axis=1, keepdims=True)))
    rng = np.random.default_rng(7)
    noise = Image.fromarray(np.clip(rng.normal(128, 40, (h, left + FONDU)), 0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(.6))
    n = np.asarray(noise).astype("float32") - 128
    n *= min(grain, 6) / max(n.std(), 1e-3)
    # Sous le texte, le fond reste clair de haut en bas (contraste du noir); il rejoint
    # l'ombre du dessin en approchant de la jonction.
    clair = prof[: h // 2].mean(axis=0)
    t = np.clip((np.arange(left + FONDU) / left - .55) / .45, 0, 1).astype("float32")
    t = (t * t * (3 - 2 * t))[None, :, None]
    ext = Image.fromarray(np.clip(clair * (1 - t) + prof[:, None, :] * t + n[:, :, None], 0, 255).astype("uint8"))
    out = Image.new("RGB", (left + w, h))
    out.paste(im, (left, 0))
    ramp = np.concatenate([np.full(left, 255), np.linspace(255, 0, FONDU)]).astype("uint8")
    mask = Image.fromarray(np.tile(ramp, (h, 1)))
    out.paste(ext, (0, 0), mask)
    for ww in (1400, 2600):
        out.resize((ww, ww * h // out.width), Image.LANCZOS).save(os.path.join(OUT, f"{name}-large-{ww}.webp"), quality=82, method=6)
    print(name, "fond moyen #%02X%02X%02X" % tuple(int(v) for v in prof[: h // 2].mean(axis=0)))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
