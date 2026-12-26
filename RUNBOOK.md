# ⛔ SOURCES « nocheck_* » (release « sources » et todo.txt) : trailers officiels réservés au TEST du nouvel axe (trailers + fun facts), fait à part avec Mathieu. La tâche les IGNORE : ne pas les monter, ne pas les noter dans done.txt, ne pas les retirer de todo.txt, ne pas les compter dans les sources en attente.
# ⚠️ DIRECTION v5 « MOMENTS CHAUDS » (décision de Mathieu, 21/12/2026) — PRIORITAIRE SUR TOUT LE RESTE
Raison : bilan du 21/12 (ANALYSES/2026-12-21-bilan-niche.md) : vues plafonnées à 500–800 sur TikTok, aucune vidéo >1 000. On ne poste plus « des clips GTA 6 » en général, UNIQUEMENT des moments chauds / viraux.
- Sélection : ne prendre que des clips déjà chauds : source récente (moins de 72 h), vues bien au-dessus de la normale de la chaîne/du streamer (≥2× sa médiane, ou plusieurs dizaines de milliers de vues), ou sujet qui buzze sur GTA 6 ce jour-là (bande-annonce, annonce, bug/événement viral du jeu, streamer connu). Vérifier avec WebSearch/WebFetch/vidIQ (zéro dépense).
- CONTRÔLE DES VUES (obligatoire) : le Mac écrit <id>.info.json (view_count, upload_date, channel_follower_count) dans la release « sources ». Avant d'utiliser une source, lancer `python3 tools/check_views.py <id>.info.json` : seules les sources avec "chaud": true sont montées ; sinon l'ajouter à sources/done.txt et en prendre une autre. (Le cloud ne peut pas lire YouTube : le contrôle se fait sur l'info.json, après téléchargement.) Dans todo.txt, privilégier les vidéos récentes et déjà très vues ; mentionner dans le HUB les vues de la source.
- Qualité avant quantité : s'il n'y a pas assez de moments chauds, publier MOINS (minimum 1 vidéo par jour sur TikTok, 0 si rien de chaud) ; ne jamais combler avec un clip banal. Plus de classement « n°3, n°2, n°1 » de remplissage.
- Vitesse : poster le jour même (ou dans les 24 h) tant que le moment est chaud, pas de file de plusieurs jours.
- YouTube Shorts : envoyer les moments chauds le soir (20:00–21:00 Paris, jamais en journée : erreur « daily limit » constatée). Au besoin 2–3 par soir, tant qu'ils sont chauds.
- Crédit à la source toujours visible ; hashtags v3.1 et légendes v4 inchangés ; hook = ce qui rend le moment chaud (sans mentir).
- HUB : noter chaque jour pour chaque vidéo pourquoi elle est « chaude » (source, vues d'origine).
- Test jusqu'au 04/01/2027 : objectif >1 000 vues en moyenne sur les vidéos « chaudes ». Sinon : décision (arrêt ou nouveau pivot) avec Mathieu.

# ⚠️ LÉGENDES v4 (14/12, Mathieu : option B + éviter au max un ban) — REMPLACE les modèles Classement/Tribunal. HASHTAGS : les MÊMES 5 sur TikTok et YouTube (hashtags.py donne "tiktok" en minuscules et "youtube" en CamelCase). COURT (12:00, 18:00), TikTok et YouTube Shorts : ligne 1 = accroche curiosité + « GTA 6 » (ex. « Il pensait sauter le pont… GTA 6 😳 », sans révéler la chute) ; ligne 2 = question d'engagement (« Tu l'aurais vu venir ? 👇 ») ; ligne 3 = « 🎥 Issu du live Twitch de <Nom> » ; ligne 4 = les 5 hashtags. YouTube : titre 40-70 caractères avec « GTA 6 » en tête, même description. LONG (21:00) : « <Thème> dans GTA 6 (n°3 <X>, n°2 <Y>, n°1 <Z>). Ton n°1 ? 👇 » + crédit des 3 streamers (« 🎥 Issus des lives Twitch de X, Y et Z ») + 5 hashtags. ANTI-BAN : jamais de lien ni d'URL ; crédit en texte seul ; l'accroche ne ment pas (la chute montrée existe vraiment) ; pas de #shorts #fyp #pourtoi #viral ; jamais #gta6news #gta6leaks ni les mots « leak », « actualités » ; légende différente à chaque vidéo (varier la question d'engagement, jamais le même texte copié) ; pas de promesse de gain ni d'appel à s'abonner/liker ; pas de mention d'une autre plateforme ; l'horaire est 12:00 / 18:00 / 21:00 (l'ancien 17:00 des sections plus bas est périmé).
# ⚠️⚠️ FORMAT v4 « REPOST AMÉLIORÉ » (14/12/2026, Mathieu) — REMPLACE séries/Tribunal/Classement v3/charte v3 (les blocs ⚠️ plus bas sur le Tribunal, la charte v3 et le court standard sont OBSOLÈTES ; HASHTAGS v3.1, LÉGENDES v4 et ACCROCHES CURIOSITÉ restent valables).
#  3 vidéos TikTok/jour : 12:00 COURT, 18:00 COURT, 21:00 LONG. Outil UNIQUE : python3 tools/make_v4.py spec.json out.mp4 (lire sa docstring).
#  Charte C2 : jeu PLEIN ÉCRAN 9:16 (recadrage via "focus"), bulle blanche « post » en haut (photo du streamer tirée de sa webcam via "cam", nom, « en live sur GTA 6 », CITATION EXACTE de 4-8 mots entre « », 1 MOT CLÉ coloré via "key"), sous-titres en encart blanc mot clé violet.
#  COURT (12-25 s) : "tease" = le moment fort (1,5-2,5 s) d'abord, puis le moment entier ("cut"), puis REPLAY ×0,5 zoomé de la chute ("chute", auto), bruitages auto (impact sur la chute, souffle avant le replay), fin nette = boucle.
#  LONG (61-70 s, monétisable, jamais de Tribunal) : "mode": "classement" (3 items n°3→n°1, le meilleur en dernier) OU "extrait" (1 moment long qui tient 55-65 s) ; chaque item a replay + "score" (« NOTE PIV : x/10 ») + "chat" (2-3 VRAIS messages du tchat Twitch si récupérables via tools/chat.py, sinon rien, jamais inventés). Il faut que ÇA CLAQUE : uniquement les moments les plus forts de la semaine.
#  Bulle d'accroche : visible 3 s seulement (géré par l'outil). Sous-titres : si la source a déjà ses sous-titres incrustés (streamer qui sous-titre son live), "source_subs": true, sinon les nôtres (encart blanc). Jamais les deux.
#  YouTube (Buffer) : les 2 courts du jour en Shorts. Le long reste TikTok.
# ⚠️ ACCROCHES CURIOSITÉ (13/12, Mathieu, PRIORITÉ) : nos vidéos plafonnent à 500-800 vues car l'accroche DÉCRIT le moment (« Plouf à moto », « Conduite zen ») : rien ne retient. Désormais le "hook" de chaque clip (carte de titre) doit créer une QUESTION ou annoncer une CHUTE sans la révéler, 6 mots max, en français parlé : ex. « Il pensait sauter le pont… », « Personne ne l'avait vu venir », « Il a tenu 4 secondes », « Regarde la voiture à gauche », « Ça devait être simple… ». INTERDIT : un hook qui donne le résultat ou qui n'est qu'un nom + action. Le "tease" d'ouverture montre la TENSION (juste avant), jamais le résultat ; la chute reste pour la fin. Classement : chaque item a aussi un hook curiosité (le n°1 encore plus fort). 1re phrase de la légende TikTok = même principe (question ou suspense) + « GTA 6 ». Note dans hub notes, chaque jour, les 3 hooks utilisés ; le bilan du lundi compare les vues avant/après le 14/12.
# ⚠️ HASHTAGS v3.1 (14/12, Mathieu) : REMPLACE v3 et v2. On ne garde que les hashtags VUS dans sa recherche TikTok (publications : #gta6clips 611 K, #twitchmoments 901 K, #twitchstream 266 K, #twitchstreamers 182 K, #gta6cars 24,5 K, #gta6memes 17 K, #gta6graphics 7,4 K). TikTok = #gta6 #gta6clips #twitchmoments #twitchstreamers + 1 tag de genre (#gta6memes | #gta6cars pour moto/course/police | #gta6graphics pour découverte). YouTube = #GTA6 #GTA6FunnyMoments + le tag de genre. Plus de tag streamer, plus de #gta6fr, #gta6funnymoments (TikTok), #gta6fails, #gta6reaction, #gta6police, #gta6gameplay. Toujours via tools/hashtags.py, sans retouche. JAMAIS #gtavi, #gta6news, #gta6leaks, #twitchfr #streamerfr #clipsfr #gamingfr #fourire #momentculte #gamingmoments #fyp #pourtoi #viral #shorts.
# (ancien bloc v3 du 13/12, OBSOLÈTE) ⚠️ HASHTAGS v3 (13/12, Mathieu) : REMPLACE la v2. TikTok = #gta6 #gta6clips #gta6funnymoments + 1 tag de genre (#gta6fails | #gta6reaction | #gta6police | #gta6gameplay) + #<streamer> SEULEMENT s'il est très connu (liste dans tools/hashtags.py), sinon #gta6fr. YouTube = #GTA6 #GTA6FunnyMoments + le tag de genre. Toujours via tools/hashtags.py, sans retouche. JAMAIS #gtavi, petits pseudos, #twitchfr #streamerfr #clipsfr #gamingfr #fourire #momentculte #gamingmoments. La règle « pas deux hashtags de la même famille » est ABANDONNÉE pour la famille gta6.
# ⚠️ 12:00 COURT STANDARD (07/12, Mathieu) : en plus du Tribunal (18:00) et du Classement (21:00), 1 COURT de 15-25 s à 12:00 pour la portée et les abonnés : un BEAU clip, de préférence tiré d'une vidéo de YOUTUBEUR de la release « sources » (sinon Twitch), meilleur moment en ouverture ("tease"), make_reaction.py "short": true, label « GTA 6 · <créateur> ». Il part aussi en YouTube Short (avec le n°1 du classement = 2 Shorts/24 h).
# ⚠️ CHARTE v3 (07/12, option A validée par Mathieu) : accroche = CARTE PLEINE alignée à gauche (x=130), étiquette de série en petit au-dessus du titre (« CLASSEMENT · N°3 », « TRIBUNAL · AFFAIRE 1 », sinon « GTA 6 · <streamer> »), violet = Classement, magenta = Tribunal ; plus de repères 1/3 ni #N ; sous-titres = encart BLANC, texte noir, mot accentué en VIOLET. Tout est dans make_reaction.py (champs "serie", "label", "streamer") : ne rien forcer d'autre ; emojis de l'accroche retirés automatiquement.
# ⚠️ ACCROCHE (06/12, Mathieu) : la bulle d'accroche ne doit JAMAIS couvrir la tête du streamer : en layout split elle est placée au milieu (haut de la zone jeu, y=790), repère #N / 1/3 descendu à y=1080. Réglé dans make_reaction.py, ne pas forcer de "hook_y".
# ⚠️ INSTAGRAM SUPPRIMÉ (26/11, Mathieu a retiré le compte Instagram de Buffer pour y connecter Kess Quiz) : plus AUCUN post Instagram, plus aucune mention d'Instagram dans le HUB. Ne jamais utiliser le channel 6afb16d7ece6dfde5fe51faf. PIV = TikTok (Zernio, auto) + YouTube (Buffer) uniquement.
# ⚠️ TOUT EN AUTOMATIQUE (DÉCISION DÉFINITIVE de Mathieu, confirmée le 26/11) — REMPLACE toute mention de « brouillon » ou de publication à la main, y compris dans les sections datées plus bas : TikTok, YouTube et Instagram sont programmés en publication automatique, jamais de brouillon ni de rappel manuel. TikTok : Zernio posts_create_post, scheduled_for = heure de publication (12:00 court / 17:00 court / 21:00 long), timezone Europe/Paris, tiktok_settings draft:false (+ privacyLevel PUBLIC_TO_EVERYONE, allowComment, allowDuet, allowStitch, contentPreviewConfirmed, expressConsentGiven, videoCoverTimestampMs). Légende complète dans le post (sans lien, 5 hashtags). channel.drafts = [] toujours. 3 TikTok/jour max. Instagram et YouTube : Buffer, schedulingType automatic. Si une publication est refusée : ne pas contourner, ne pas repasser en brouillon, le signaler dans alerts.
# ⚠️ LÉGENDES : jamais de lien (twitch.tv, youtube.com…) nulle part — « 🎥 Issu du live Twitch de <Nom> ».
# ⚠️ SILENCE (décision de Mathieu, 30/11/2026) : il ne lit pas les récaps. TOUT passe par le HUB (hub/piv.json). RÉPONSE FINALE de la tâche = UNE seule ligne : « PIV : OK ». Seulement s'il y a une ERREUR ou un GROS blocage non résolu : 2 à 3 phrases en français (quoi, et ce que Mathieu doit faire), en plus de l'alerte du HUB. Aucun récap, aucune liste de clips, aucune statistique, aucun lien, pas de Slack. Voir la section « COMMUNICATION : TOUT PASSE PAR LE HUB » à la fin.
# ⚠️ HASHTAGS ET MOTS-CLÉS : stratégie v2 du 30/11 dans HASHTAGS.md (FAIT FOI, remplace toutes les sections et lignes de hashtags plus bas). Lancer tools/hashtags.py à chaque clip. « GTA 6 » en tête des titres YouTube et dans la 1re phrase des légendes TikTok. Jamais #gta6infos, #gta6news, #rockstargames, #gta6nouveautés, ni les mots « actualités », « nouveautés », « leak ».
# ⚠️ NOUVEL ANGLE « SÉRIES » DEPUIS LE 05/12/2026 (décision de Mathieu ; REMPLACE le format des clips ci-dessous quand il y a contradiction). Constat : 15 vidéos à 604-689 vues, abonnés bloqués, longs vus en entier <1 %. On garde le même style visuel PIV (split cam/jeu, bulle d'accroche, sous-titres à mot rose, fond violet + avatar), seule la STRUCTURE change : promesse dès la 1re seconde, n°1 gardé pour la fin, question finale, rendez-vous quotidien.
#  MISE À JOUR 05/12 (13h40, décision de Mathieu : « A + C, toutes les vidéos au-dessus de 61 s, thème du Classement libre selon les clips du jour, Tribunal en 2 affaires, B en bonus hebdo ») : 2 VIDÉOS PAR JOUR, TOUTES DE 61-70 s (plus aucun court). 
#  1) 21:00 = LONG « CLASSEMENT DE VICE CITY » (61-70 s) : THÈME LIBRE, choisi d'après les meilleurs clips disponibles du jour/de la semaine (« les 3 pires crashs de la semaine », « 3 streamers contre la police »…), jamais un thème imposé par le jour. 3 clips de 3 streamers DIFFÉRENTS de 19-21 s, compte à rebours 3 → 2 → 1 (cartes de 1 s + tag « #N »), écran de fin « TON N°1 ? » + teaser du lendemain. Outil : `python3 tools/make_classement.py spec.json out.mp4` (docstring : chaque item = spec make_reaction avec "rank", 1 part avec "cut" de 19-21 s, PAS de "tease" ; erreur si durée hors 61-70 s). Légende : « Classement de Vice City : <thème> dans GTA 6 (n°3 <X>, n°2 <Y>, n°1 <Z>). Ton n°1 ? 👇 » + hashtags.py.
#  2) 18:00 = LONG « TRIBUNAL DE VICE CITY » (61-70 s), 2 AFFAIRES par vidéo : 2 clips litigieux (action discutable, fail, coup de chance) de 2 streamers différents, chacun coupé juste avant la chute (cut de ~20-22 s) ; accroche « COUPABLE OU INNOCENT ? ⚖️ » ; les verdicts tombent à la fin (carte « VERDICTS », puis la vraie fin de chaque clip de 6-7 s avec pop « COUPABLE 🔨 » / « INNOCENT ✅ »). Outil : `python3 tools/make_tribunal.py spec.json out.mp4` (docstring : par affaire "src", "cam", "cut", "verdict_cut", "verdict", "hook" ; erreur si durée hors 61-70 s). Légende : « Tribunal de Vice City : 2 affaires, 2 verdicts dans GTA 6. Ton verdict ? 👇 ».
#  3) BONUS « CE QUE TU N'AS PAS VU DANS GTA 6 » : 1 fois par semaine MAXIMUM, à la place du Tribunal de 18:00, seulement si un vrai détail ressort ET est vérifié (61-70 s : 2-3 détails du monde vivant tirés de clips, accroche « Tu l'avais vu ? 👀 »), sinon pas de bonus.
#  4) YouTube (Buffer) : 2 Shorts courts (15-25 s) par 24 h glissantes = EXTRAITS des 2 vidéos du jour (le n°1 du classement ; une affaire du tribunal avec son verdict), via make_reaction "short": true ; les vidéos longues restent TikTok uniquement.
#  5) Hashtags : tools/hashtags.py inchangé (genre = thème). Aucun lien dans les légendes. Le jeu doit rester visible l'essentiel du temps.
#  6) OBJECTIF : bilan mi-janvier, viser plus de 1 000 vues de moyenne par vidéo.
#  7) VERDICT FERME dans 2 semaines (~19/12) : si les abonnés ne bougent pas (61 le 23/11 → comparer), passer en pilote automatique minimal ou arrêter. Bilan chaque lundi dans l'onglet ANALYSES : comparer classement / tribunal / court standard (vues, fin de visionnage, abonnés gagnés).
# ⚠️ FORMAT DES CLIPS DEPUIS LE 01/12 (décision de Mathieu le 30/11, pour la MONÉTISATION TikTok qui ne paie que les vidéos de PLUS d'une minute) : TikTok = 2 clips COURTS de 15 à 25 s (12:00 et 17:00) + 1 clip LONG de 61 à 70 s CHAQUE JOUR à 21:00 (jamais sous 61 s ; temps morts coupés, tease du meilleur moment en tête, un moment fort de 61 à 70 s sans remplissage) ; YouTube = 2 Shorts COURTS par 24 h glissantes (le long reste TikTok uniquement). Cela remplace « 3 courts par jour », « 1 long par semaine » et « 2 courts + 1 long » plus bas. Un moment d'action fort peut devenir un clip court (le meilleur passage de 15 à 25 s, option "short": true).
# ⚠️ ÉTAT ACTUEL AU 20/11/2026 — CE RÉSUMÉ FAIT FOI (en cas de contradiction plus bas)
- TikTok : publication AUTOMATIQUE programmée à l'heure de publication (voir la première ligne). Lister les posts Zernio avant d'envoyer pour ne rien doubler.
- TikTok (Zernio 6afc525031be0a779a30b36e) : 3 vidéos/jour MAX à 12:00, 17:00, 21:00. Légendes SANS URL, 5 hashtags, jamais #shorts.
- YouTube (Buffer) : 2 Shorts par 24 h GLISSANTES (validé par Mathieu le 21/11). TEST HEBDO : tous les 7 jours (le dimanche), programmer un 3e Short dans la fenêtre ; s'il passe sans erreur, noter « 3/24 h OK » dans notes (jamais dans alerts) et le RUNBOOK ; sinon le replanifier et rester à 2. (Buffer envoie avec 1-3 min de retard, donc des créneaux fixes identiques chaque jour échouent). RÈGLE DE CALCUL (20/11) : avant de programmer un Short, lire dans Buffer les sentAt des 2 derniers Shorts envoyés ; le nouveau dueAt doit être ≥ (sentAt de l'AVANT-DERNIER) + 24 h 20 min. Viser ~14:30-16:00 et ~20:00-22:00 ; si l'heure calculée dépasse 22:30, reporter au lendemain. Priorité clips streamers. Chaque matin, recalculer et replanifier les posts en erreur. VÉRIF OBLIGATOIRE (22/11, erreur Kai Cenat programmé 12:30 alors que fenêtre libre à 15:30) : après chaque create/edit YouTube, relister les posts et contrôler pour CHAQUE post programmé que dueAt ≥ sentAt (ou dueAt) du post 2 rangs avant + 24 h 20 ; sinon le décaler avant de finir.
- Instagram (Buffer) : clips A, B et diaporama. Max 10 posts en attente par chaîne Buffer.
- Chaque matin : réponses aux commentaires TikTok (max 15, replied_comments.json) ; liste « Chauffe TikTok » (channel.warmup, 5 liens, comptes vérifiés uniquement) ; rotation des visuels (visuals_used.json).
- Sources clips : Twitch public d'abord, YouTube : ⚠️ BLOQUÉ depuis le cloud (testé 21/11 : « Sign in to confirm you're not a bot », les listes passent mais pas le téléchargement) → ne pas compter dessus ; secours = clips Twitch d'autres streamers (FR puis US). STREAMERS FR VÉRIFIÉS (21/11, liste validée avec Mathieu) — Twitch : squeezie, michou, aminematue (Amine), jltomy, kamet0 (Kameto, arc GTA VI), zerator, gotaga, domingo, anyme023, byilhann (Bylhan, marathon histoire GTA VI, confirmé par Mathieu le 22/11), helydia (Helydia, a découvert GTA 6 en live « dans un jet privé », ajoutée le 22/11 ; joue aussi à Valorant, ne prendre que ses lives GTA 6) ; À SURVEILLER : inoxtag (Inox — bonne chaîne confirmée par Mathieu le 23/11, mais pas de GTA 6 en live ; ne l'utiliser que s'il lance GTA 6), locklear (ajouté par Mathieu le 23/11 ; VODs réservées aux abonnés, seuls ses clips publics sont accessibles ; aucun clip GTA 6 vu le 23/11 → ne l'utiliser que si un clip public GTA 6 existe) ; YouTube : LaSalle (youtube.com/channel/UCyMy3i-BaVOmOwTZskm52Ew, vidéos GTA 6). Faire tourner les streamers : jamais le même streamer 2 jours de suite si un autre a du GTA 6 récent. TikTok : Michou @michouoff, Anyme @anyme023.
- STREAMERS US (21/11, demandé par Mathieu) : AUTORISÉS, max 1 clip US par jour (les autres restent FR). Twitch vérifiés avec GTA 6 : kaicenat (Kai Cenat), xqc, ishowspeed (IShowSpeed), summit1g, + (22/11, liste de Mathieu) tfue (speedrun story), nickmercs (« mon premier GTA »), ludwig (run non-létal), timthetatman (playthrough), lirik (playthrough). Non retenus : hasanabi (politique), shroud (WoW), altoar (inactif), CriticalRole (D&D), Gaules/auronplay (portugais/espagnol). Toujours SOUS-TITRES EN FRANÇAIS (transcrire l'anglais avec faster-whisper, traduire en français naturel, mot-clé en rose) + accroche en français. Légende FR : « 🎥 Kai Cenat en live sur Twitch ».
- CLIPS DE STREAMERS OBLIGATOIRES (21/11) : MINIMUM 2 clips de streamers par jour (A et B), même si les moments sont moyens : jamais de journée avec un seul clip. Diaporamas/sondages seulement en 3e position (et sur Instagram). Si Twitch ne donne rien, prendre YouTube (VOD publiques, autres streamers FR).
- CLIPS (validé 20/11) : template « Réaction PIV » via tools/make_reaction.py spec.json out.mp4 (voir docstring). 60 s MINIMUM (2-3 clips Twitch du même streamer), webcam en haut, filet rose, accroche courte, sous-titres mot-clé rose, emojis/pops sur les temps forts, NOIR ET BLANC sur la désolation, repères 1/3-3/3, outro 3 s. Plus de gros titre, classement ni barre de progression. make_compil.py = ANCIEN, ne plus l'utiliser pour les clips. Repérer la webcam en regardant une image du clip (crop x,y,w,h). Template « Série » (bulle webcam, épisodes) : à construire plus tard.
- [ABANDONNÉ 21/11, voir ANTI-BANNISSEMENT] COUVERTURES (validé 20/11, option A) : 1re image de chaque diaporama = tools/make_cover.py (barre « ACTU GTA VI · SUJET », pastille rose catégorie, titre 2 lignes Inter Display Black MAJUSCULES, sous-titre rose, avatar). Titres au « tu » qui promettent un bénéfice (ex. « ARGENT ILLIMITÉ — 5 astuces cachées dans GTA 6 »). Inspiration : @radioleonida.fr.
- RÉTENTION (22/11, d'après les stats : les gens regardent 6-14 s sur nos clips de 60-99 s ; notre meilleur TikTok = 24 s / 822 vues ; YouTube ~1 000 vues/Short quelle que soit la durée) :
  a) TOUS les clips (TikTok + YouTube) commencent par le meilleur moment : option "tease" de make_reaction.py (2-3 s du pic : cri, chute, 6 étoiles), puis le clip démarre.
  b) Clips longs SERRÉS : 61-70 s max, couper tous les temps morts (option "cut").
  c) TEST 1 SEMAINE (22/11→29/11) : TikTok = 2 COURTS (12:00 et 17:00) + 1 LONG (21:00) ; YouTube = 1 court + 1 long par 24 h. Bilan fait le 29/11 (voir « FORMAT DES CLIPS DEPUIS LE 01/12 » en tête).
- FORMAT TIKTOK (validé 21/11, MODIFIÉ par le test du 22/11 ci-dessus) : 12:00 = clip LONG (60 s+, monétisation) ; 17:00 = clip COURT 15-25 s (portée/abonnés : meilleur moment d'un clip long, réplique culte ou chute, coupé juste avant la fin pour la boucle ; make_reaction.py avec "short": true, sans repères ni outro) ; 21:00 = clip LONG. Le clip court va aussi en YouTube Short et Reel Instagram si un créneau est libre.
- WEEK-END (21/11) : samedi et dimanche, les 3 TikTok sont 3 CLIPS DE STREAMERS (pas de diaporama), horaires 12:00, 17:00, 21:00 ; Instagram peut recevoir en plus le diaporama.
- ZONES SÛRES TikTok (CORRIGÉES 21/11, mesurées sur iPhone de Mathieu) : les écrans de téléphone rognent ~110 px de CHAQUE côté. Tout texte/encart dans le rectangle x 130→950 (largeur max 800), y 230→1500 ; rien à droite de x=930 entre y 1000 et 1700 (icônes). Avant chaque export, vérifier une image du clip avec le cadre de contrôle (tools/safezone_check.py video.mp4 <seconde> check.jpg) et corriger si un élément dépasse. Accroche ≤ 20 caractères pour tenir sur 1 ligne.
- ANTI-BANNISSEMENT (21/11, décision de Mathieu, PRIORITÉ ABSOLUE) — politiques YouTube « contenu réutilisé » et « contenu générique ou répétitif », mêmes principes sur TikTok :
  1. YouTube : UNIQUEMENT des clips de streamers. ZÉRO diaporama sur YouTube (YouTube cite les diaporamas sans narration comme non monétisables).
  2. TikTok : clips de streamers en priorité ; diaporama max 1 par semaine et seulement s'il apporte une vraie info (actu sourcée), jamais une simple galerie d'images. Les diaporamas déjà publiés restent en ligne.
  3. Instagram : clips + diaporamas autorisés.
  4. FINI LE MODÈLE FIXE : make_reaction.py tire au hasard un style différent (bulle, position de l'accroche, filet — TOUJOURS dans les couleurs de la charte v2 : violet, magenta, rose, blanc ; jamais de jaune ni de cyan, MAJ 23/11) — ne jamais forcer le même style 2 clips de suite. Varier aussi chaque jour : formulation des accroches, emojis, effets (noir et blanc, zoom), structure des légendes. make_cover.py (couverture fixe façon Radio Leonida) est ABANDONNÉ.
  4b. LAYOUTS (21/11, idée de Mathieu) : alterner "split" (webcam en haut / jeu en bas : moments d'ACTION) et "double" (live complet en haut, gros plan visage du streamer en bas, accroche au milieu : moments où le streamer PARLE/RÉAGIT, parfait pour les clips COURTS). En "double", renseigner "zoom" = cadre serré sur le visage.
  5. VALEUR AJOUTÉE dans chaque clip : 1 à 2 « réactions de la chaîne » en pop-up (champ pops), écrites par nous, ex. « On aurait fait pareil 😂 », « Le pire c'est qu'il avait raison », « Rockstar l'a fait exprès 👀 ». Jamais 2 fois la même phrase dans la semaine.
- VARIÉTÉ DES STREAMERS (24/11, demandé par Mathieu) : tools/streamers.json contient maintenant TOUS les streamers du RUNBOOK (FR principaux + pépites FR + US). Chaque jour, lancer `python3 tools/clips.py LAST_DAY` (il les interroge tous) et choisir les 3 clips parmi des streamers DIFFÉRENTS ; jamais le même streamer deux jours de suite, ni deux fois le même jour sauf manque. Faire tourner les pépites (Chowh1, Samuel Etienne, Bylhan, Nikos, Hctuan, Altair…). Un clip avec scène suggestive ou musique de fond protégée est écarté.
- Slack ARRÊTÉ (20/11) : plus aucun message Slack, tout passe par le HUB (hub/piv.json → alerts).
- Jamais : automatiser likes/commentaires, deviner un handle, fan art/IA, VidIQ, outils payants.

# Partners in Vice — runbook de la tâche quotidienne

Chaîne de clips GTA 6 en français : TikTok @partnersinvicefr + YouTube « Partners in Vice | GTA 6 🌴 ».
Publication via le connecteur **Buffer** (organisation « My organization ») :
- YouTube channelId `6afa0f34ece6dfde5fd78fb8`
- TikTok channelId `6afa0f0eece6dfde5fd78eaa`
- Instagram (Reels) channelId `6afb16d7ece6dfde5fe51faf` — `metadata.instagram = {type: "reel", shouldShareToFeed: true}`,
  hashtags dans la légende (le 1er commentaire est payant sur Buffer gratuit), `thumbnailOffset` comme TikTok.

Les vidéos sont hébergées dans ce dépôt public (`clips/AAAA-MM-JJ/…mp4`), servies par
`https://raw.githubusercontent.com/shinkoco/piv-videos/main/<chemin>`.

## Règles
- Ne rien faire avant le **2026-11-19** (sortie de GTA 6) : si la date est antérieure, écrire « pas encore » dans le rapport et s'arrêter.
- Uniquement des VODs de **GTA 6 / GTA VI** (titre ou contenu). Pas d'anciens GTA.
- **Mode** (dans `tools/streamers.json`) :
  - `B` (départ) : tous les streamers de la liste.
  - `C` : seulement les campagnes Content Rewards actives + streamers qui autorisent publiquement le clipping.
  - Au premier avertissement / retrait signalé par Mathieu : passer `mode` à `C`, ajouter le streamer à `blocked`, commit.
- Toujours **créditer** le streamer dans la légende (nom + lien de sa chaîne).
- Ne jamais republier un moment déjà publié : vérifier `published.json`.
- Beaucoup de streamers FR (Squeezie, ZeratoR, Gotaga, AmineMaTué, Kameto, Locklear, Ponce, MisterMV, Domingo, JLTomy)
  ont des VODs réservées aux abonnés : pour eux, utiliser `python3 tools/clips.py LAST_DAY` (clips publics faits par
  les viewers, filtrés sur la catégorie GTA VI, triés par vues). Ces clips sont déjà des moments forts : en prendre
  3 (même streamer ou thème commun), télécharger chacun avec yt-dlp, et mettre `"src"` par moment dans le spec
  (`start` 0 / `end` = durée, `peak` = moment fort repéré à la transcription ou au volume).
- Sources possibles chaque jour : VODs (`discover.py`) ET clips (`clips.py`). Préférer les plus vus.

## Étapes (2 vidéos par jour)
1. `python3 tools/discover.py 36` → liste des VODs GTA des dernières 36 h.
2. Choisir 2 VODs (les plus vues / streamers différents si possible).
3. Pour chaque VOD :
   - Télécharger un segment de 15–30 min autour de la partie la plus active :
     `yt-dlp --download-sections "*HH:MM:SS-HH:MM:SS" -f "best[height<=720]/best" -o src.mp4 URL`
   - Twitch : `python3 tools/chat.py <id sans v> <start_s> <end_s> chat.json` → pics du chat.
     Kick : pas de chat → pics de volume audio (fenêtres de 20 s).
   - Transcrire (faster-whisper `small`, int8, audio passé en numpy float32, `language` = langue du stream, `word_timestamps=True`).
   - Choisir **3 moments** (pics), 22–26 s chacun → vidéo de 70–85 s (> 60 s obligatoire).
   - Écrire le `spec.json` : `hook` (court, percutant, FR, MAJUSCULES OK), et pour chaque moment
     `rank` (3,2,1), `start`, `end`, `peak`, `context` (1 phrase FR), `reaction` (1–3 mots, MAJ),
     `captions` = sous-titres **en français** (traduire si stream anglais, adoucir les insultes),
     `[start_abs, end_abs, "texte"]`.
   - `layout` : `split` si `cam` connu dans streamers.json (et `cam` dans le spec), sinon `classic`
     (image entière du stream, on ne cache jamais la webcam).
   - `avatar` : `tools/avatar.png`. Rendu : `python3 tools/make_compil.py spec.json`.
   - Vérifier 3 images extraites du rendu (texte lisible, rien coupé), corriger si besoin.
4. Copier les rendus dans `clips/AAAA-MM-JJ/`, commit + push (`git -c push.negotiate=true push`).
5. Buffer `create_post` × 2 chaînes × 2 vidéos, `schedulingType: automatic`, `mode: customScheduled`,
   `dueAt` heure de Paris (offset +01:00 en hiver), créneaux décalés par plateforme :
   vidéo A → TikTok 08:00 + Instagram 12:30 + YouTube 16:00 ; vidéo B → Instagram 18:00 + YouTube 19:00 + TikTok 21:00.
   Si la vidéo A n'est pas prête avant 07:55, TikTok au plus tôt possible.
   - YouTube : `metadata.youtube` = `{title (≤ 90 car., FR, accrocheur), categoryId "20", privacy "public", madeForKids false}`
   - Texte / légende (les deux) :
     ```
     <phrase d'accroche FR>
     🎥 <Streamer> en live sur <Twitch|Kick> : <lien chaîne>
     <les 5 hashtags donnés par tools/hashtags.py, voir HASHTAGS.md>
     ```
5. Ajouter les entrées à `published.json` (date, streamer, vod id, segments, post ids), commit + push.
6. Rapport final en français à Mathieu (court) : vidéos publiées / programmées, streamers, problèmes.
   Supprimer de `clips/` les vidéos de plus de 7 jours (Buffer les a déjà récupérées).

## Titres, légendes et hashtags
- **Titre** (YouTube) et **accroche** (1re ligne de légende TikTok) : en français, 40–70 caractères, nom du streamer +
  ce qui se passe + tension ou curiosité, 1 emoji max. Jamais de fausse promesse (« leak », « secret » inventé).
  Formats qui tournent : « <Streamer> découvre … 💀 », « <Streamer> se fait … dans GTA 6 », « TOP 3 des moments de
  <Streamer> sur GTA 6 », « Il pensait s'en sortir… », « Le moment où <Streamer> … ».
- Varier les formules d'un jour à l'autre (vérifier published.json).
- **Chaque publication a sa propre légende et son propre jeu de hashtags** : jamais le même texte sur YouTube et TikTok,
  ni d'un jour à l'autre. TikTok : finir par une question pour les commentaires. YouTube : phrase descriptive.
- TikTok : choisir la miniature avec `assets[].video.metadata.thumbnailOffset` (ms) sur l'image la plus forte
  (gros texte / pic d'action), différente de l'image de début. YouTube : pas de choix de miniature via Buffer.
- **Hashtags** (OBSOLÈTE depuis le 30/11 : voir HASHTAGS.md et tools/hashtags.py ; ancien texte : 4–5, pas de #fyp ni #pourtoi) : 2 larges `#gta6 #gtavi`, 1 FR `#gta6fr`, 1 streamer `#<login>`,
  1 lieu/thème du moment si pertinent (`#vicecity #leonida #police #course`…). YouTube : mêmes hashtags en fin de description.

## Musique de fond des clips (validé le 17/11/2026)
- `make_compil.py` ajoute automatiquement notre musique Outrun (tools/music_outrun.wav) à ~13 % du volume,
  baissée automatiquement quand le streamer parle (sidechain), et à plein volume sur l'écran de fin.
- Si le stream contient déjà de la musique (audible pendant les moments choisis) : mettre `"music": null` dans le spec.
- Option `"music": "tools/music_heist.wav"` pour varier. Jamais de musique sous droits.

## Publication TikTok
- Jusqu'au 18/11 inclus : TikTok en mode notification (publication manuelle par Mathieu). À partir du 19/11 : tout en automatique.

## Design (validé le 15/11/2026)
- Titre en bulle blanche, texte noir, en haut. Numéros #3 #2 #1 orange. Bulle de contexte violette.
- Sous-titres FR mot par mot (jaune). Zoom + flash + mot de réaction au pic.
- Filigrane `@partnersinvicefr` translucide avec contour, dans le dernier quart du gameplay.
- Barre de progression orange. Écran de fin 3 s : logo + « Abonne-toi pour la suite ».
- Marges : rien dans les ~150 px de droite (icônes TikTok/YouTube) ni en bas (légende).

## Montages de visuels officiels (template « edit »)
- `tools/make_montage.py` : visuels officiels Rockstar (rockstargames.com/VI), coupes calées sur le tempo,
  titre bulle blanche avec emojis (tools/title_png.py) qui pulse, filigrane, écran de fin. **Pas de barre de progression.**
- Musique 100 % originale : `tools/music.py outrun` (préférée de Mathieu, 118 bpm) ou `heist` (108 bpm). **Jamais de phonk.**
- Jamais de visuels non officiels (fan arts, edits d'autres créateurs).

## Rotation hebdomadaire (à partir du 19/11)

Chaque jour, par compte : clips A et B (horaires inchangés) + 1 carrousel (TikTok et Instagram) + une 3e vidéo certains jours.

| Jour | Carrousel (IG 10:00, TikTok 13:00) | 3e vidéo (YT 12:00, TikTok 18:00, IG 20:00) |
|---|---|---|
| Lundi | Sondage / débat | — |
| Mardi | Actu de la semaine | Montage de visuels officiels (make_montage.py) |
| Mercredi | Guide pratique | — |
| Jeudi | Vrai ou faux | Vrai ou faux en vidéo (montage 9:16, une affirmation par segment, réponse « VRAI »/« FAUX » au beat) |
| Vendredi | Nostalgie Vice City 2002 contre GTA 6 | — |
| Samedi | Sondage / débat | Montage de visuels officiels |
| Dimanche | Top de la semaine | — |

### Règles des formats
- Carrousels : make_carousel.py, 6 à 10 slides, 1080×1350. Instagram : `type: "post"`. TikTok : publication photo ; la musique originale est ajoutée seulement si l'API le permet.
- Sondage / débat : une question clivante sur le jeu (ex. : Jason ou Lucia ?). La dernière slide dit « Réponds en commentaire ».
- Actu, guide, vrai ou faux : recherche web obligatoire, uniquement des sources fiables (Rockstar Newswire, Take-Two, grands médias jeu vidéo). Chaque fait est vérifié et la source est citée en légende. Si une info n'est pas confirmée, elle est présentée comme « rumeur non confirmée », ou laissée de côté. Zéro fake, jamais.
- Nostalgie : visuels officiels de GTA 6 uniquement. Vice City 2002 est évoqué par le texte seulement : aucune image tierce.
- Top de la semaine : les 3 meilleurs moments des clips de la semaine (captures de nos propres rendus).
- Compilation longue YouTube : EN PAUSE (décision du 17/11, focus Shorts/TikTok). Ne pas produire.
- Toujours : uniquement des visuels officiels ou nos propres clips, uniquement notre musique originale (jamais de phonk). Chaque post a sa propre légende et ses propres hashtags.
- Limite Buffer : 10 posts programmés par canal. Ne programmer que J et J+1, jamais plus loin.

## (Section supprimée le 26/11 : publication TikTok 100 % automatique, voir la première ligne)

## TikTok via Zernio (décision du 17/11, remplace les sections TikTok précédentes)
TikTok ne passe PLUS par Buffer, il passe par Zernio, compte PIV `6afc525031be0a779a30b36e`. Buffer garde Instagram (`6afb16d7ece6dfde5fe51faf`) et YouTube PIV (`6afa0f34ece6dfde5fd78fb8`).
Publication automatique via `call_tool posts_create_post` :
- Vidéo : `media_items` contient 1 vidéo (URL raw GitHub). Mettre `scheduled_for` en heure locale avec `timezone` "Europe/Paris", et `platforms` = [{platform: "tiktok", accountId: "6afc525031be0a779a30b36e"}].
- `tiktok_settings` : `{"privacyLevel": "PUBLIC_TO_EVERYONE", "allowComment": true, "allowDuet": true, "allowStitch": true, "contentPreviewConfirmed": true, "expressConsentGiven": true, "videoCoverTimestampMs": <frame du grand J-x ou du pic>}`
- Carrousel : `media_items` contient les images, avec `tiktok_settings.mediaType` "photo", `autoAddMusic` true et `description` = la légende complète. `content` ≤ 90 caractères : c'est le titre.
- Limites : 15 vidéos et 15 photos par jour et par compte. Ne jamais mettre de `draft`.
- Le compte Tamko TikTok (`6af7635df038e4d78c1b8569`) est sur le même Zernio : ne JAMAIS publier dessus depuis cette tâche.

## Déjà programmé (ne pas refaire)
- Samedi 21/11 : la 3e vidéo est DÉJÀ programmée (montage « Bienvenue à Vice City », clips/2026-11-21/vc_welcome.mp4) sur YouTube 12:00, TikTok 18:00 et Instagram 20:00. Ce jour-là, ne pas produire de 3e vidéo.

## Règle de démarrage (17/11, remplace « ne rien faire avant le 19/11 »)
La rotation des formats (carrousels et 3e vidéo) tourne TOUS les jours, dès maintenant. Seuls les clips de streamers attendent la sortie du jeu, le 19/11. Chaque matin, la tâche programme les publications du lendemain. Elle n'attend jamais de validation.

## Zéro carrousel pour le moment (décision du 17/11, remplace tout ce qui concerne les carrousels)
Les carrousels font 0 vue sur Instagram comme sur TikTok, alors que les vidéos sont poussées. Tant que le compte a peu d'abonnés :
- Chaque « carrousel » de la rotation est produit en slides avec make_carousel.py, puis converti en VIDÉO diaporama 9:16 avec `tools/make_slideshow.py OUT.mp4 <musique outrun ou heist> <bpm> slides...` (6 temps par slide, environ 3 s).
- Il est publié en vidéo : en Reel sur Instagram à 10:00, en vidéo sur TikTok à 13:00 via Zernio, et en Short sur YouTube à 14:00.
- Ne JAMAIS publier en `type: "post"` ni en `mediaType: "photo"`.

## Rotation des musiques (17/11)
On a 2 musiques : Outrun (118 bpm) et Heist (108 bpm). Jamais de phonk.
- Alterner d'une vidéo à l'autre : si la dernière vidéo publiée (voir published.json, champ "music") était en Outrun, la suivante est en Heist, et inversement.
- Pour ne pas réutiliser exactement le même morceau, générer une variante avec `python3 tools/music.py outrun|heist OUT.wav <durée> <seed>`, avec seed = la date du jour au format AAAAMMJJ plus le numéro de la vidéo.
- Passer le bon bpm aux outils : 118 pour Outrun, 108 pour Heist.
- Noter le style utilisé dans published.json.

## Installation au démarrage de chaque exécution (OBLIGATOIRE, 18/11)
L'environnement de la tâche repart de zéro à chaque exécution. Avant toute chose, lancer :
`pip install --break-system-packages -q yt-dlp faster-whisper numpy pillow`
Vérifier ensuite que `ffmpeg` est présent (sinon : `apt-get install -y -q ffmpeg`). Ne JAMAIS sauter les clips parce qu'un outil manque : l'installer.

## Calendrier : clips du jour J, rotation du lendemain (18/11)
- Clips de streamers A et B : pour le JOUR MÊME (horaires du runbook, de TikTok 08:00 à TikTok 21:00). Ils sont faits à partir des streams GTA 6 des dernières 24 h. Si un créneau est déjà passé ou à moins de 20 min, le décaler au prochain créneau libre du jour.
- Rotation (diaporama et 3e vidéo) : programmée pour le LENDEMAIN.

## Stats
- TikTok PIV : `call_tool posts_list_posts` avec `account_id` "6afc525031be0a779a30b36e" et `status` "published", puis `analytics_get_analytics` pour chaque post. Ne pas filtrer sur le profil : les deux comptes TikTok partagent le même profil Zernio.
- Les stats Buffer peuvent avoir jusqu'à 24 h de retard : l'indiquer dans le récap si tout est à 0.

## Charte graphique v2 (18/11, à appliquer à toutes les vidéos)
- Police : Inter Display uniquement (Black pour les titres et chiffres, Bold ou SemiBold pour le reste). Aucune police script ou fantaisie.
- Couleurs (nouvel avatar) : violet profond #1B0A3C, violet #7B3FE4, magenta #E52E9E, rose #FF3DA8. Dégradé = violet → magenta → rose.
- Titre (hook) : pastille blanche arrondie avec une ombre douce, texte Inter Display Black.
- Fin de vidéo : fond violet profond, avatar `tools/avatar_v2.png` en rond au centre, puis une pastille blanche « Abonne-toi pour la suite ». Ne JAMAIS écrire « Partners in Vice » en texte.
- Choix V2 (18/11) : texte du titre en dégradé violet → rose dans la pastille blanche (géré par title_png.py), grand chiffre en blanc. Fin de vidéo générée par tools/endcard.py (utilisée automatiquement par make_montage et make_compil).

## (OBSOLÈTE depuis le 30/11 : voir HASHTAGS.md) Mots-clés et hashtags (VidIQ, 18/11) : rotation obligatoire
Source : VidIQ, recherches en France. Chaque post combine 1 tag CŒUR, 2 tags THÈME (selon le contenu), 1 tag FR et 1 tag NICHE, soit 5 au total, jamais le même assortiment deux fois de suite.
- CŒUR (gros volume, à alterner) : #gta6, #gtavi, #gta6gameplay, #grandtheftauto6
- FR (moins de concurrence, notre cible) : #gta6fr, #gta6français, #gta6infos, #gta6nouveautés
- THÈMES, selon le contenu :
  - Gameplay et clips : #gta6gameplay, #gta6online, #gaming
  - Carte et monde : #gta6map, #vicecity, #leonida, #gta6vicecity
  - Personnages : #gta6lucia, #jasonetlucia
  - Voitures : #gta6cars
  - Actu et infos : #gta6news, #gta6infos, #rockstargames
  - Consoles et tech : #gta6ps5, #ps5, #xboxseries, #gta630fps
- NICHE (génériques jeu vidéo, à alterner) : #gaming, #jeuxvidéo, #gamingfr, #ps5, #xboxseriesx, #easteregg (uniquement pour un vrai easter egg), #jeuxvideofr
  - JAMAIS #shorts, ni en hashtag ni dans les légendes ou les titres (inutile en 2026).
  - Tags YouTube génériques : « jeux vidéo », « gaming », « gameplay », « ps5 », « xbox series x », « easter egg » (si pertinent).
- Titres YouTube et légendes : placer naturellement un mot-clé fort (« GTA 6 », « GTA 6 gameplay », « Vice City », « Lucia », « carte de Leonida », « GTA 6 en français »), sans bourrage.
- YouTube : tags vidéo = les mêmes mots-clés sans #, plus « gta 6 fr » et « gta 6 français ».
- Hors sujet, à éviter : « gta 6 south park », « gta 6 edge », « gta 6 leaks » (risque d'infos non vérifiées).

## Emojis sur les clips (18/11)
Au moment fort, 2 emojis apparaissent de part et d'autre du mot-réaction : ils montent doucement en se balançant pendant environ 1,3 s. Dans spec.json, le champ optionnel `"emojis": ["🔥","😱"]` de chaque moment les choisit selon l'ambiance (🔥 action, 😱 surprise, 💀 échec, 😂 drôle, 🚨 police, 💥 crash, 😳 gênant). Sans ce champ, make_compil fait tourner des paires par défaut. Le rendu est local, donc gratuit.

## Priorité aux streamers FR (18/11)
Clips A et B : piocher d'abord parmi les streamers français de streamers.json (Squeezie, ZeratoR, Gotaga, Inoxtag, Michou, Kameto, Doigby, etc.). Les streamers US ne servent qu'en secours, si aucun moment FR assez fort n'est trouvé dans les dernières 24 h. Pour les VOD réservées aux abonnés, passer par clips.py (clips publics Twitch).
En cas d'échec d'une étape : ne jamais publier un clip à moitié fini, passer au moment ou au streamer suivant, et le signaler dans le récap.

## Musiques : 7 styles en rotation (18/11, remplace la règle des 2 musiques)
Styles validés par Mathieu, tous générés par `tools/music.py STYLE OUT.wav DURÉE SEED` (originaux, sans droits) :
- outrun (118 bpm) : synthwave pumping, polyvalent
- heist (108 bpm) : sombre, gros snare, braquages et tension
- sunset (104 bpm) : synthwave lumineuse en arpèges, le style préféré de Mathieu, à utiliser souvent
- miami (92 bpm) : planant, pour les montages et diaporamas
- drive (140 bpm) : rapide, pour l'action et les poursuites
- funk (112 bpm) : groove années 80, pour les moments drôles
- tension (88 bpm) : suspense, pour les vrai ou faux et les moments tendus
Règles : choisir selon l'ambiance, jamais le même style deux vidéos de suite (vérifier le champ "music" de published.json), toujours un seed unique (date + numéro de la vidéo), passer le bon bpm aux outils. phonk est INTERDIT.

## HUB (19/11) : écrire dans CE dépôt
La tâche n'a pas accès au dépôt studiomgi.github.io. Elle écrit donc le récap du HUB dans `hub/piv.json` de CE dépôt (shinkoco/piv-videos), puis commit et push avec le reste. La page https://studiomgi.github.io lit ce fichier en direct.
Format : {"updated": "AAAA-MM-JJTHH:MM:00+01:00", "date_label": "Jeudi 19 novembre", "alerts": ["Partners in Vice : …"], "channel": {...}}.
"channel" reprend le format décrit dans HUB.md : name, headline [début, fin en gras], summary, kpis, followers, today [{time, platform, title, status}], upcoming, trend, engagement, best_time. Partir du fichier existant et le mettre à jour. N'inventer aucun chiffre (null si inconnu).

## Clips C et D, TikTok uniquement (19/11 au 19/12/2026 minimum)
Pendant le mois de lancement : 4 clips de streamers par jour.
- Clips A et B : inchangés, sur les 3 plateformes.
- Clips C et D : TikTok seulement, via Zernio, à 15:00 et 23:00. Ce sont d'autres moments et d'autres streamers que A et B (priorité FR), avec la charte v2, les emojis, une musique différente du clip précédent et 5 hashtags de la rotation.
- Si les moments forts manquent, ne publier que ce qui est bon : mieux vaut 3 clips qu'un clip faible.
- Après le 19/12, réévaluer avec Mathieu selon les stats et la consommation d'usage.

## Rotation des visuels (19/11)
Objectif : ne presque jamais réutiliser les mêmes images.
- Tenir `visuals_used.json` à jour (nom du fichier, nombre d'utilisations, dernière date). Pour chaque diaporama ou montage, prendre en priorité les images jamais utilisées, puis les moins utilisées. Pas d'image déjà utilisée dans les 14 derniers jours.
- Sources autorisées, toutes gratuites et sans outil supplémentaire :
  1. Visuels officiels Rockstar : captures et artworks de la page GTA VI et du Newswire sur rockstargames.com. Vérifier régulièrement s'il y en a de nouveaux, et les ajouter dans `visuals/rockstar/`.
  2. Images tirées de nos propres clips : les meilleures frames 4K des streams déjà téléchargés (paysages, voitures, scènes fortes), sans webcam ni interface. Les ajouter dans `visuals/frames/`.
- Interdit : fan art, images d'autres créateurs, captures d'autres comptes de clipping, images IA.

## Limite YouTube via Buffer (19/11)
Buffer refuse au-delà d'environ 3 posts YouTube par jour et par chaîne (erreur « daily posting limit »). Règle : MAX 3 posts YouTube par jour (clips A et B + au plus 1 diaporama). Les vidéos en trop vont sur un autre jour. Chaque matin, vérifier les posts YouTube en erreur dans Buffer et les replanifier sur un jour qui a moins de 3 posts.

Buffer gratuit : 10 posts EN ATTENTE max par chaîne (place libérée à chaque publication). Ne jamais programmer au-delà.

## Chauffe TikTok dans le HUB (19/11)
Chaque matin, écrire dans hub/piv.json → channel.warmup une liste de 5 éléments {label, url, comment} : liens TikTok directs (pages hashtag tiktok.com/tag/…, recherche tiktok.com/search?q=…, profils de streamers FR du moment tiktok.com/@…), avec un commentaire court, naturel, en français, différent chaque jour. Mathieu les ouvre et agit lui-même : JAMAIS d'automatisation de likes, commentaires ou abonnements.
Chauffe : n'utiliser QUE des comptes TikTok vérifiés (handle trouvé dans une source fiable : description YouTube officielle, Social Blade). Comptes connus : @michouoff, @sniryt, @chris_klippel. JAMAIS deviner un handle (@michou est un faux compte).

## Réponses aux commentaires TikTok via Zernio (19/11)
Chaque matin : `comments_list_inbox_comments` (account_id 6afc525031be0a779a30b36e), puis pour chaque post avec commentCount > 0, lire les commentaires et répondre aux nouveaux avec `comments_reply_to_inbox_post` (post_id, account_id, comment_id).
- Réponses courtes, naturelles, en français, ton pote gamer, 1 emoji max, toujours différentes ; relancer avec une question quand c'est possible.
- Max 15 réponses par jour. Ignorer spam, insultes, liens, haine (ne pas répondre).
- Jamais de promesse, jamais de faux, jamais de demande d'abonnement agressive.
- Noter chaque comment_id traité dans replied_comments.json pour ne jamais répondre deux fois.
- Instagram et YouTube : pas d'outil de réponse gratuit (Buffer) → ne rien faire.

## YouTube : 2 posts par 24 h GLISSANTES (19/11, constaté)
Les faits : sur la chaîne PIV, YouTube refuse le 3e Short dans une fenêtre de 24 h glissantes. Règle (remplace « max 3 par jour ») :
- 2 créneaux YouTube fixes par jour : 14:30 et 20:00 (Paris). Jamais d'autre horaire.
- Priorité YouTube : clips de streamers (A puis B). Diaporamas sur YouTube seulement si un créneau est libre ; sinon diaporama TikTok + Instagram uniquement.
- Déjà programmés : 20/11 14:30 nos1 · 21/11 14:30 vc_welcome · 22/11 14:30 squeezie1 → le clip A du jour va à 20:00, le clip B ne va pas sur YouTube ces jours-là.
- Chaque matin, replanifier tout post YouTube en erreur sur le prochain créneau libre.
- Si la limite augmente (aucune erreur 7 jours de suite), tester 3 créneaux : 12:00, 16:30, 21:00.

## TikTok : pas d'URL dans les légendes (19/11)
Sur TikTok, ne JAMAIS mettre d'URL (twitch.tv/…) dans la légende : liens non cliquables et suspectés de freiner la diffusion. Crédit en texte seul : « 🎥 JLTomy en live sur Twitch ». MAJ 22/11 (Mathieu) : AUCUNE URL vers une autre plateforme sur AUCUNE plateforme (TikTok, YouTube, Instagram). Crédit texte seul : « 🎥 Issu du live Twitch de <Nom> ». Hashtags inchangés.

## (Section supprimée le 26/11 : publication TikTok 100 % automatique, voir la première ligne)

## (Section supprimée le 26/11 : publication TikTok 100 % automatique, voir la première ligne)

## (Section supprimée le 26/11 : publication TikTok 100 % automatique, voir la première ligne)

## Anyme (19/11)
Ajouté par Mathieu : TikTok @anyme023 (handle confirmé par lui) → à inclure dans la chauffe et dans les créateurs FR à surveiller pour les clips. Twitch NON vérifié : avant tout clip, vérifier si twitch.tv/anyme023 existe et diffuse GTA 6 ; sinon prendre ses vidéos YouTube publiques. Jamais d'URL dans la légende TikTok.
MAJ 19/11 19:25 : Twitch CONFIRMÉ — twitch.tv/anyme023 diffuse GTA VI (« 5 JOURS NON STOP GTA VI »), VODs accessibles avec yt-dlp. YouTube aussi accessible depuis l'environnement (yt-dlp OK) : les VODs YouTube publiques des streamers FR sont une source valable quand Twitch est en sub-only.

## Nouveaux templates de clip (20/11, validés en maquette, À TESTER avant usage quotidien)
Template 1 « Réaction PIV » (principal) : écran partagé, webcam du streamer en haut (~46 %), jeu en bas, filet rose #E52E9E entre les deux ; accroche courte (3-4 mots) dans la pastille blanche en haut ; sous-titres discrets façon TikTok, mot-clé en rose ; repères 1/3, 2/3, 3/3 ; ON GARDE les gros mots/emojis qui apparaissent sur les temps forts ; NOIR ET BLANC sur les moments de désolation (+ léger zoom). On SUPPRIME : gros titre 2 lignes, classement #1/#3, barre de progression.
Template 2 « Série » : jeu plein écran, webcam en bulle ronde cerclée de rose, étiquette « Épisode N · titre », fin « La suite au prochain clip ». Pour les histoires en plusieurs parties.
Tant que Mathieu n'a pas validé un clip test, garder l'ancien montage.
MAJ 20/11 (retours de Mathieu sur le test) : durée MINIMUM 60 s (enchaîner 2-3 clips Twitch du même streamer, même cadrage webcam) + outro endcard.py 3 s à la fin. Qualité webcam petite/floue = OK, ne pas écarter un streamer pour ça. Doubles sous-titres (stream + nos sous-titres) = acceptable. Référence : clips/tests/2026-11-20_anyme_reaction_piv_71s.mp4.

## 20/11 08:40 : diaporama « Bienvenue à Vice City » (clips/2026-11-21/vc_welcome.mp4)
Son envoi TikTok direct du 21/11 a été supprimé. Le 21/11 au matin, (obsolète : publication automatique) (légende : « Bienvenue à Vice City 🌴 Tu commences par quoi : la plage, les néons ou les grosses cylindrées ? 👇 📸 Visuels officiels Rockstar Games · 🎵 son original #gtavi #vicecity #leonida #gta6fr #gamingfr »). Attention : dans Zernio, un brouillon programmé à une heure n'arrive dans la boîte TikTok qu'à cette heure-là.
- Drapeaux emoji (🇺🇸…) NON supportés par title_png/emoji_png : ne pas en mettre.

## 22/11 : clip court DÉJÀ PRÊT
Le clip court de 17:00 du 22/11 est clips/2026-11-22/kai_short.mp4 (Kai Cenat, 20 s, validé par Mathieu). Ne pas en refaire un ; (obsolète : publication automatique). Légende : « Kai Cenat prend 6 étoiles en 20 secondes 😱 Tu fais mieux ? 👇 🎥 Kai Cenat en live sur Twitch #gta6 #kaicenat #gta6fr #gamingfr #gta6gameplay ». Comme c'est le clip US du jour, les 2 clips longs du 22/11 sont FRANÇAIS.

## 22/11 : test 3e Short YouTube = ÉCHEC
Buffer refuse à la programmation un 3e post YouTube sur la même journée calendaire (« maximum 2 »). Rester à 2 Shorts par jour calendaire ET par 24 h glissantes ; le reste va au lendemain (≥ sentAt de l'avant-dernier + 24 h 20).

## DIAPORAMA DE LA SEMAINE (validé par Mathieu le 22/11) — « 5 voitures rares de GTA 6 et où les trouver »
TikTok + Instagram uniquement (jamais YouTube). Format tips à enregistrer. Uniquement des emplacements confirmés par ≥ 2 guides (vérifié le 22/11) :
1. Pegassi Infernus (1996) — 7e étage du parking du commissariat de Crosstown, NE 9th St, à l'est de l'hôpital Rockridge (Vice-Dale). Entrer quand une voiture de police sort, sans se faire repérer.
2. Pegassi Vitello — garage de la villa de Flamingo Pkwy, Waning Sands, à l'est de Belville (Leonard County).
3. Bravado Gauntlet Hellfire — casse tenue par le gang M7, près du Boone Speedway, Hamlet. Ouvrir les grilles avant pour fuir vite.
4. Maibatsu '97 Penumbra FF — garage d'une maison sur Vespucci Island, ouverte et sans alarme : récupérable tôt dans l'histoire.
5. Supercar dorée — sous le balcon (pont couvert) des Crimson Palms Condominiums, près de la plage.
Sources : Push Square, Sportskeeda, showgamer, games.gg, ggwtb, detonated. Visuels : uniquement officiels Rockstar (visuals/rockstar) ou captures de lives de streamers ; jamais d'IA. Slide finale : « Enregistre pour ta prochaine session ». Le dire en légende : emplacements valables en solo (histoire), sans lien.

## CHOIX DES MOMENTS (22/11, validé par Mathieu)
Priorité aux réactions du streamer face au « monde vivant » de Leonida : PNJ improbables (plage, disputes, dialogues), animaux (alligators…), situations absurdes. Constat sur gta6.only (580 K) : ces moments font 150-200 K vues. Ne JAMAIS reprendre les vidéos de pages concurrentes (gta6.only etc.) : contenu dupliqué + risque de signalement.

## PÉPITES FR (23/11, repérées par Mathieu dans la catégorie GTA VI filtrée en français, 700-3 000 spectateurs)
Clips publics vérifiés le 23/11 : samueletienne (marathon 7/7 GTA VI), noahlunsi, theorus_, nikos, hctuan, altair, chowh1, skyrroztv, berlu (RP), jirayalecochon (speedrun), wisethug (tutos, peu de clips). pichotm : aucun clip public → ignorer. Moins clippés que les gros streamers = moins de concurrence. Les faire tourner avec la liste principale, 1 pépite par jour minimum quand les gros n'ont rien de mieux. Vérifier que le clip est bien sur GTA 6 avant de l'utiliser.

## RENDEZ-VOUS CHIFFRES (23/11, MODIFIÉ le 30/11)
- Chaque LUNDI : une entrée d'analyse dans l'onglet ANALYSES (voir « COMMUNICATION : TOUT PASSE PAR LE HUB »), plus un récap par mail ou message : JAMAIS. Les alertes ne servent qu'aux erreurs et gros blocages.
- Un Short YouTube à 0 vue après 6 h, 3 TikTok de suite sous 150 vues, ou une perte d'abonnés 2 jours de suite = une NOTE (channel.notes), pas une alerte.
- Prochain point : lundi 07/12 (bilan du format 3 courts, premiers résultats hashtags). Bilan hashtags exploitable vers le 14/12.

## COURBE DU HUB (24/11 — elle restait bloquée au 20/11)
À CHAQUE run : recalculer channel.trend dans hub/piv.json = 7 derniers jours glissants (labels jj/mm), série TikTok = vues par jour de publication via Zernio analytics_get_daily_metrics (account_id 6afc525031be0a779a30b36e, from = J-6, to = J). Ne jamais laisser une courbe figée.

## HUB v2 (25/11, style « beige + cartes sombres » validé par Mathieu)
Principe : PEU de stats, uniquement celles qui disent si la chaîne grandit et CE QUE LES GENS VEULENT VOIR. À chaque run, remplir dans hub/piv.json → channel :
- growth : followers (Zernio accounts_get_follower_stats), goal 1000, followers_delta (vs J-7), followers_note, views_7d / views_prev_7d (analytics_get_daily_metrics), avg_views + avg_watch (moyenne de igReelsAvgWatchTime/1000 des clips, analytics_get_analytics), avg_note.
- insights (clips de streamers uniquement, depuis le 19/11, via analytics_get_analytics + published.json) : streamers (vues moyennes, trié décroissant, detail « n clips »), formats (court < 30 s vs long, avec temps regardé / % vus en entier = completionRate), slots (créneaux heure de Paris, group:1), takeaways (3-4 phrases = DÉCISIONS, pas des constats vagues ; signaler quand l'échantillon est petit), top (3 meilleures vidéos).
- trend (7 jours glissants), today, drafts, warmup, upcoming, alerts comme avant. Ne plus remplir kpis / engagement / best_time (retirés).
- HUB v2 + YouTube (25/11) : remplir aussi growth.yt_views_7d / yt_views_prev_7d / yt_avg_views / yt_note via Buffer list_posts (channel YouTube 6afa0f34ece6dfde5fd78fb8, status sent, includeMetrics) ; ignorer un Short à 0 vue envoyé il y a < 24 h (stats Buffer en retard). Dans insights, ajouter « YouTube X » au detail des streamers et des formats, et au moins une phrase YouTube dans takeaways. INSTAGRAM : on n'affiche RIEN dans le HUB (décision de Mathieu).

## 26/11 : publication automatique TikTok refusée en session planifiée
- 07:27 : les 2 courts en publication directe (draft:false) ont été REFUSÉS par le contrôle de sécurité de la session. Non retentés : envoyés en brouillon (11:15 et 16:15), conformément à la consigne stockée de la tâche (« jamais de publication directe »).
- IShowSpeed 21:00 (consigne du 26/11, désormais retirée de l'en-tête) : programmé en automatique, accepté (Zernio 6b07d16b97060fe35f5e0ce3).
- TRANCHÉ le 26/11 : Mathieu confirme TOUT EN AUTOMATIQUE. La tâche planifiée est à jour ; les 2 brouillons du jour ont été convertis en publication automatique (12:00 et 17:00).

## ONGLET ANALYSES (26/11, demandé par Mathieu : « comme Zernio mais sur mon HUB »)
À chaque run, remplir dans hub/piv.json → channel :
- videos : TOUTES les publications PIV (TikTok via Zernio analytics_get_analytics account 6afc525031be0a779a30b36e, from_date 2026-11-15, limit 40 + pages ; YouTube via Buffer list_posts channel 6afa0f34ece6dfde5fd78fb8 status sent includeMetrics). Une entrée par post : {date (ISO UTC), platform ("TikTok"|"YouTube"), title (titre court lisible), views, likes, comments, shares, saves, watch (s, igReelsAvgWatchTime/1000, null si inconnu), duration (s), completion (completionRate 0-1, null si inconnu), type ("vidéo"|"carrousel")}. Jamais de chiffre inventé (null).
- followers_history : {"TikTok": [["AAAA-MM-JJ", n], …]} depuis Zernio accounts_get_follower_stats (from_date 2026-11-15). Pas d'Instagram.
- ANALYSES (MAJ 26/11) : accumulation ABANDONNÉE (ne plus la calculer). Les blocs « Évolution » et « Ce que les gens veulent voir » ne sont plus affichés dans l'onglet PIV : ils sont centralisés dans ANALYSES (garder growth/insights quand même, ils alimentent ANALYSES et la ligne directrice).

## 29/11 : bilan test court/long et test 3e Short
- TikTok (22-28/11) : courts 491 vues (13), longs 623 (7) ; vus en entier 18 % contre 0,7 %. YouTube : courts 1286, longs 716. On garde 2 courts + 1 long tant que Mathieu ne change rien.
- Test du 3e Short du 29/11 : ÉCHEC (Buffer, maximum 2 par jour). Rester à 2.

## TITRES ET LÉGENDES v2 (30/11, voir HASHTAGS.md)
- Titre YouTube (95 caractères max) : « GTA 6 » dans les 40 premiers caractères, puis streamer + moment (« GTA 6 : Skyrroz plonge du pont pour semer la police »). Description : 1re ligne naturelle avec « GTA 6 », le streamer et « extrait du live » ; « 🎥 Issu du live Twitch de <Nom> » (jamais de lien) ; une ligne d'au plus 2 expressions de recherche vraies pour le clip (chaos et drôle « GTA 6 funny moments », réaction « GTA 6 streamer reaction », découverte « GTA 6 Vice City ») ; puis les 3 hashtags de tools/hashtags.py (YouTube), jamais #Shorts.
- Légende TikTok : 1re phrase avec « GTA 6 », le streamer et ce qui se passe (100 premiers caractères), puis la question, « 🎥 Issu du live Twitch de <Nom> », puis les 5 hashtags de tools/hashtags.py (TikTok). Aucune URL.
- Pour chaque clip : classer le genre (chaos | drole | reaction | decouverte), lancer `python3 tools/hashtags.py --genre <genre> --streamer "<Nom affiché>" [--theme "#vicecity"] [--specific "#easteregg"]`, remplacer un hashtag qui ne colle pas au clip puis relancer. Enregistrer dans published.json : "genre" et "hashtags" ({"tiktok": "...", "youtube": "..."}).

## COMMUNICATION : TOUT PASSE PAR LE HUB (30/11, décision de Mathieu : « le moins, le mieux »)
Mathieu ne lit plus les récaps de la tâche. Tout est dans hub/piv.json, affiché dans le HUB :
- alerts (racine du fichier, préfixées « Partners in Vice : ») = UNIQUEMENT les erreurs et gros blocages non résolus : TikTok non programmé après réessai, publication refusée, compte Zernio ou Buffer déconnecté, impossible de faire 3 clips de streamers, push impossible. Liste VIDE sinon (le HUB affiche « TOUT EST OK »). Jamais de « rien à faire » ni de récap dans alerts.
- channel.notes = tout le reste, en phrases courtes (Short décalé par la règle des 24 h, Short à 0 vue, clip écarté, image ou logo visible, mots grossiers, test 3/24 h, places Buffer, actions modestes pour Mathieu). Remplacer les notes du jour à chaque passage.
- channel.analyses = les analyses pour Mathieu (onglet ANALYSES) : entrées {date "AAAA-MM-JJ", title, tag, summary, points [..], decisions [..]}. Ajouter une entrée chaque LUNDI (bilan des 7 derniers jours : vues et abonnés TikTok et YouTube, vues moyennes par genre, par hashtag de niche et d'identité et par streamer d'après published.json, décisions garder / retirer / tester, jamais de chiffre inventé ; ne conclure sur un groupe qu'à partir de 6 clips) et une entrée quand un échantillon devient exploitable ou qu'un changement net apparaît ; pas d'entrée les autres jours. Garder les 12 plus récentes et NE JAMAIS supprimer les entrées du 29/11 et du 30/11. Relire hub/piv.json avant d'écrire et ne remplacer que les clés à mettre à jour.
- Les deux dépôts : une fois le HUB écrit, commit + push de piv-videos. Rien d'autre à envoyer.


## SOURCES YOUTUBE EN COMPLÉMENT (décision de Mathieu du 05/12/2026)
Twitch reste la source principale. Cette étape ne doit JAMAIS bloquer la production : release vide ou source inutilisable = on continue avec Twitch, SANS alerte (une phrase dans les notes du HUB).
- Circuit : la tâche écrit des liens dans sources/todo.txt (« id | lien | début | fin » en secondes, ou « auto | auto » pour une vidéo entière de 25 min max) ; le Mac de Mathieu (REPLIK-sources.command, 2-3 fois par semaine) télécharge et dépose <id>.mp4 + <id>.info.json dans la release « sources » de shinkoco/piv-videos ; la tâche lit la release (gh api repos/shinkoco/piv-videos/releases ; téléchargement : curl -L -H "Accept: application/octet-stream" -H "Authorization: token $(gh auth token)" <asset.url>).
- Usage : une source YouTube peut fournir des clips du Classement ou une affaire du Tribunal (mêmes règles que Twitch : moment fort, streamer crédité, jamais deux fois le même passage). Champ heatmap de l'info.json = « Les plus revus » si présent. Légende : « 🎥 <Créateur> sur YouTube ». Noter "source": "youtube:<id>" dans published.json.
- Source épuisée ou écartée : ajouter son id dans sources/done.txt (on ne peut PAS supprimer un asset depuis le cloud ; le Mac fait le ménage).
- Alimenter todo.txt : si moins de 4 sources en attente, ajouter jusqu'à 4 lignes (10 en attente max). Vidéos HORIZONTALES de CRÉATEURS (best-of de streamers, réactions, sessions GTA 6 déjà montées), jamais de médias institutionnels, jamais de Shorts verticaux ; de préférence un EXTRAIT de 10 min max d'après les chapitres (la release est publique). Recherche sans téléchargement : yt-dlp --flat-playlist --print "%(id)s | %(duration)s | %(view_count)s | %(channel)s | %(title)s" "https://www.youtube.com/results?search_query=<requête>&sp=EgQIBBgD".
- Contexte et source toujours cités ; retrait immédiat si un créateur le demande (id dans done.txt + suppression des posts concernés).
