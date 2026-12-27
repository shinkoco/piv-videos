#!/usr/bin/env python3
"""Impression à points (blister) : python3 dots.py "TEXTE" sortie.png [pas=8] [taille=15]
Points blancs sur fond transparent (le blister du compte à rebours). Pas conseillés : nom du jeu 8, petites lignes 5-6, date 13."""
import sys, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
def dots(txt, name, step=10, size=15, seed=7):
    r = np.random.default_rng(seed)
    f = ImageFont.truetype(subprocess.check_output(['fc-match', '-f', '%{file}', 'DejaVu Sans Mono:bold']).decode(), size)
    b = f.getbbox(txt); m = Image.new('1', (b[2] + 2, b[3] + 2), 0); d = ImageDraw.Draw(m); d.fontmode = '1'; d.text((1, 0), txt, font=f, fill=1)
    a = np.array(m.crop(m.getbbox()))
    o = np.zeros((a.shape[0] * step + 8, a.shape[1] * step + 8), 'u1')
    for j, i in zip(*np.nonzero(a)):
        cv2.circle(o, (int((i * step + step / 2 + 4 + r.normal(0, .5)) * 8), int((j * step + step / 2 + 4 + r.normal(0, .5)) * 8)), int(step * .5 * 8 * r.uniform(.84, 1.02)), int(r.uniform(215, 255)), -1, cv2.LINE_AA, 3)
    cv2.imwrite(name, np.dstack([np.full(o.shape + (3,), 255, 'u1'), o]))
if __name__ == '__main__':
    dots(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 8, int(sys.argv[4]) if len(sys.argv) > 4 else 15)
