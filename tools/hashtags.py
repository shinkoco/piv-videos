"""Hashtags PIV v3 (13/12/2026, décision de Mathieu : « les hashtags sont nuls et non recherchés »).
Les Français cherchent GTA 6 en ANGLAIS (étude vidIQ du 30/11 : gta 6 funny moments ~27 900/mois, gta 6 clips ~16 700, gta 6 reaction ~14 200 ; « gta 6 réaction » <750).
TikTok (5) = #gta6 #gta6clips #gta6funnymoments + 1 tag de genre + 1 tag streamer CONNU (sinon #gta6fr).
YouTube (3) = #GTA6 #GTA6FunnyMoments + le tag de genre.
JAMAIS : #gtavi, pseudos peu connus, génériques Twitch/gaming FR (#twitchfr #streamerfr #clipsfr #gamingfr #fourire #momentculte #gamingmoments), #fyp #pourtoi #viral #shorts.
usage: python3 tools/hashtags.py --genre chaos|drole|reaction|decouverte [--theme police] --streamer "<Nom>"   (--specific et --index acceptés et ignorés)
"""
import argparse, json, re, unicodedata
GENRE = {"chaos": "#gta6fails", "drole": "#gta6reaction", "reaction": "#gta6reaction", "decouverte": "#gta6gameplay"}
YT = {"#gta6fails": "#GTA6Fails", "#gta6reaction": "#GTA6Reaction", "#gta6gameplay": "#GTA6Gameplay", "#gta6police": "#GTA6Police"}
# streamers assez connus pour être recherchés (à compléter seulement avec des noms très connus)
CONNUS = {"michou", "zerator", "kameto", "gotaga", "squeezie", "inoxtag", "amine", "anyme", "anyme023", "locklear", "domingo", "joyca", "mastu", "sardoche", "kaatsup", "rebeudeter", "aminematue", "chowh1", "tonton"}
ap = argparse.ArgumentParser()
ap.add_argument("--genre", required=True, choices=list(GENRE)); ap.add_argument("--streamer", default="")
ap.add_argument("--theme", action="append", default=[]); ap.add_argument("--specific", action="append", default=[]); ap.add_argument("--index", type=int, default=0)
a = ap.parse_args()
g = GENRE[a.genre]
if any("police" in t.lower() or "chase" in t.lower() for t in a.theme): g = "#gta6police"
slug = re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", a.streamer.lower()).encode("ascii", "ignore").decode())
st = "#" + slug if slug in CONNUS else "#gta6fr"
tiktok = ["#gta6", "#gta6clips", "#gta6funnymoments", g, st]
print(json.dumps({"tiktok": tiktok, "youtube": ["#GTA6", "#GTA6FunnyMoments", YT[g]],
                  "avertissements": [] if slug in CONNUS or not slug else [f"{a.streamer} pas assez connu : #gta6fr à la place"]}, ensure_ascii=False))
