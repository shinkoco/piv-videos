#!/usr/bin/env python3
"""Choix des hashtags Partners in Vice (stratégie v2 du 30/11/2026, voir HASHTAGS.md).

Usage :
  python3 tools/hashtags.py --genre chaos --streamer "Kai Cenat"
  python3 tools/hashtags.py --genre decouverte --streamer Michou --theme "#vicecity"
  python3 tools/hashtags.py --genre reaction --streamer "Antoine Daniel" --specific "#leonida"
Genres : chaos (poursuite, police, accident, chute) | drole | reaction | decouverte (monde vivant, détails, carte)
Sortie JSON : {"tiktok": [5 hashtags], "youtube": [3 hashtags], "avertissements": [...]}.
L'indice de rotation = nombre de clips déjà dans published.json (modifiable avec --index).
Règle : jamais deux hashtags de la même famille de mots dans une publication, sauf « GTA 6 » (max 2 : un cœur + un
hashtag de niche). Aucun hashtag interdit (#fyp, #pourtoi, #viral, #shorts, actu/leaks/Rockstar officiel).
"""
import argparse, json, os, re, sys, unicodedata

# Interdits : distribution factice, ou promesse de contenu officiel / d'actu que nos clips de streamers ne sont pas.
BANNED = {"fyp", "pourtoi", "foryou", "foryoupage", "viral", "shorts", "short", "gta6news", "gta6leaks", "gta6leak",
          "leaks", "leak", "rockstargames", "gta6actualites", "gta6nouveautes", "gta6infos"}

# Familles de mots (sous-chaînes). « gta6 » est autorisée 2 fois (cœur + niche), toutes les autres 1 seule fois.
FAMILIES = [("gta6", ("gta6", "gtavi", "grandtheftauto")), ("twitch", ("twitch",)), ("stream", ("stream",)),
            ("clip", ("clip",)), ("fail", ("fail",)), ("rire", ("funny", "drole", "rire", "humour", "culte")),
            ("reaction", ("reaction",)), ("gaming", ("gaming", "gameplay", "jeuxvideo", "gamer")),
            ("vicecity", ("vicecity",)), ("leonida", ("leonida",)), ("police", ("police", "chase", "poursuite")),
            ("voiture", ("cars", "voiture", "crash")), ("moment", ("moment",))]
MAX_PER_FAMILY = {"gta6": 2}


def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]", "", s)


def fams(tag):
    t = norm(tag)
    return {f for f, subs in FAMILIES if any(s in t for s in subs)}


BASES = {
    # Cœur : un seul géant par post (volumes TikTok : #gta6 451 k publications, #gtavi 121 k sur 30 jours).
    "coeur": ["#gta6", "#gtavi"],
    # Niche GTA (repères TokConnect : #gta6clips 16 k publications / 78 M de vues en 7 jours, #gta6gameplay 8 k / 34 M, #gta6fr 6 k / 21 M).
    "niche": ["#gta6clips", "#gta6fr", "#gta6gameplay"],
    # Identité streaming FR : seuls #twitchfr (202 k publications) et #twitchclips (2,7 M) ont un repère chiffré ; le reste est à tester.
    "identite": ["#twitchfr", "#streamerfr", "#twitchclips", "#clipsfr", "#gamingfr"],
    # Genres de clips (volumes non vérifiés : à tester et mesurer)
    "chaos": ["#gamingfails", "#gtapolice", "#gtachase", "#gtacrash", "#gtacars"],
    "drole": ["#funnygaming", "#gamingmoments", "#momentculte", "#funnyclips", "#fourire"],
    "reaction": ["#streamerreaction", "#gamingreaction", "#reaction", "#reactionfr"],
    "decouverte": ["#vicecity", "#leonida", "#gamingmoments", "#openworld"],
}
# YouTube : 3 hashtags affichés au-dessus du titre. Les gens en France cherchent surtout en anglais (vidIQ, 30/11).
YT_GENRE = {"chaos": "#GTA6FunnyMoments", "drole": "#GTA6FunnyMoments", "reaction": "#GTA6Reaction",
            "decouverte": "#ViceCity"}


def camel(name):
    parts = re.findall(r"[A-Za-zÀ-ÿ0-9]+", unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode())
    return "#" + "".join(p[:1].upper() + p[1:] for p in parts)


def pick(genre, index, streamer, theme, specific):
    warns, chosen, count = [], [], {}

    def add(tag, why):
        tag = "#" + tag.lstrip("#")
        n = norm(tag)
        if n in BANNED or any(b in n for b in ("gta6news", "gta6leak", "rockstargames")):
            warns.append(f"{tag} refusé ({why})")
            return False
        if any(norm(tag) == norm(c) for c in chosen):
            return False
        f = fams(tag)
        for fam in f:
            if count.get(fam, 0) >= MAX_PER_FAMILY.get(fam, 1):
                return False
        for fam in f:
            count[fam] = count.get(fam, 0) + 1
        chosen.append(tag)
        return True

    def rot(key):
        lst = BASES[key]
        return [lst[(index + i) % len(lst)] for i in range(len(lst))]

    handle = "#" + norm(streamer)
    cands = [rot("coeur")[0], handle, rot("niche")[0], rot(genre)[0]]
    cands += list(specific) + list(theme) + rot("identite")
    cands += rot("niche")[1:] + rot("coeur")[1:] + rot(genre)[1:]
    for t in cands:
        if len(chosen) >= 5:
            break
        add(t, "interdit : distribution factice, actu ou contenu officiel")
    if len(chosen) < 5:
        warns.append("moins de 5 hashtags possibles sans doublon de famille")
    # YouTube : #GTA6 + hashtag anglais du genre + streamer
    yt = ["#GTA6", camel(streamer)]
    g = YT_GENRE[genre]
    yt.insert(1, g)
    return {"tiktok": chosen[:5], "youtube": yt[:3], "avertissements": warns}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--genre", required=True, choices=["chaos", "drole", "reaction", "decouverte"])
    ap.add_argument("--streamer", required=True, help="nom affiché du streamer (jamais un handle deviné)")
    ap.add_argument("--theme", action="append", default=[], help="hashtag réellement présent dans la vidéo (ex. #vicecity)")
    ap.add_argument("--specific", action="append", default=[], help="hashtag du sujet précis, seulement s'il existe")
    ap.add_argument("--index", type=int, default=None)
    a = ap.parse_args()
    idx = a.index
    if idx is None:
        try:
            idx = len(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "published.json"))))
        except Exception:
            idx = 0
    json.dump(pick(a.genre, idx, a.streamer, a.theme, a.specific), sys.stdout, ensure_ascii=False)
    print()
