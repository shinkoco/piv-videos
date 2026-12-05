"""Carte de transition du classement (1 s) : gros chiffre blanc sur le fond violet de l'endcard, thème en rose.
usage: python3 rankcard.py out.png N "LES PIRES CONDUCTEURS" """
import subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
fp = subprocess.run(["fc-match", "-f", "%{file}", "Inter Display:bold"], capture_output=True, text=True).stdout
W, H = 1080, 1920
im = Image.new("RGBA", (W, H), (27, 10, 60, 255))
g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((240, 620, 840, 1220), fill=(123, 63, 228, 150))
im.alpha_composite(g.filter(ImageFilter.GaussianBlur(90)))
d = ImageDraw.Draw(im)
d.text((540, 900), sys.argv[2], font=ImageFont.truetype(fp, 720 if len(sys.argv[2]) <= 2 else 170), fill="white", anchor="mm")
t = sys.argv[3].upper(); size = 64
while ImageFont.truetype(fp, size).getlength(t) > 800 and size > 30: size -= 2
d.text((540, 1400), t, font=ImageFont.truetype(fp, size), fill=(255, 61, 168), anchor="mm")
im.convert("RGB").save(sys.argv[1]); print("OK", sys.argv[1])
