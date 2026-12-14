"""Hashtags PIV v3.1 (14/12/2026, décision de Mathieu : on ne garde que les hashtags VUS dans sa recherche TikTok du 14/12).
Publications TikTok relevées : #gta6clips 611 K, #twitchmoments 901 K, #twitchstream 266 K, #twitchstreamers 182 K, #gta6cars 24,5 K, #gta6memes 17 K, #gta6hype 14 K, #gta6graphics 7,4 K.
TikTok (5) = #gta6 #gta6clips #twitchmoments #twitchstreamers + 1 tag de genre (#gta6memes | #gta6cars | #gta6graphics).
YouTube (5) = LES MÊMES 5 qu'en TikTok, en CamelCase (décision du 14/12 : mêmes hashtags partout).
Retirés (non vus, non vérifiés) : #gta6funnymoments, #gta6fails, #gta6reaction, #gta6police, #gta6gameplay, #gta6fr, tags streamer.
JAMAIS : #gtavi, #gta6news #gta6leaks, #twitchfr #streamerfr #clipsfr #gamingfr #fourire #momentculte #gamingmoments, #fyp #pourtoi #viral #shorts.
usage: python3 tools/hashtags.py --genre chaos|drole|reaction|decouverte [--theme police]   (--streamer, --specific et --index acceptés et ignorés)
"""
import argparse, json
GENRE = {"chaos": "#gta6memes", "drole": "#gta6memes", "reaction": "#gta6memes", "decouverte": "#gta6graphics"}
YT = {"#gta6memes": "#GTA6Memes", "#gta6cars": "#GTA6Cars", "#gta6graphics": "#GTA6Graphics"}
ap = argparse.ArgumentParser()
ap.add_argument("--genre", required=True, choices=list(GENRE)); ap.add_argument("--streamer", default="")
ap.add_argument("--theme", action="append", default=[]); ap.add_argument("--specific", action="append", default=[]); ap.add_argument("--index", type=int, default=0)
a = ap.parse_args()
g = GENRE[a.genre]
if any(k in t.lower() for t in a.theme for k in ("police", "chase", "course", "moto", "voiture", "car")): g = "#gta6cars"
tiktok = ["#gta6", "#gta6clips", "#twitchmoments", "#twitchstreamers", g]
print(json.dumps({"tiktok": tiktok, "youtube": ["#GTA6", "#GTA6Clips", "#TwitchMoments", "#TwitchStreamers", YT[g]], "avertissements": []}, ensure_ascii=False))
