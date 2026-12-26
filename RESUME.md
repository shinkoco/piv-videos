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

# Partners in Vice : résumé opérationnel (RUNBOOK.md reste la référence ; réécrit le 14/12/2026 à 10:20, FORMAT v4)
## Priorités
- ⚠️⚠️ FORMAT v4 « REPOST AMÉLIORÉ » (14/12, PRIME sur tout) : 3 TikTok/jour = 12:00 COURT, 18:00 COURT, 21:00 LONG (61-70 s, jamais sous 61). Outil UNIQUE : python3 tools/make_v4.py spec.json out.mp4 (docstring = spec). Plus de Tribunal, plus de cartes de série, plus de charte v3, plus de make_reaction/make_classement/make_tribunal.
- CHARTE C2 : jeu plein écran 9:16 (« focus » = centre horizontal), bulle blanche « post » 3 s seulement (photo du streamer via « cam » = zone webcam de la SOURCE, nom, « en live sur GTA 6 », CITATION EXACTE de 4-8 mots réellement prononcée, 1 mot clé coloré « key »), sous-titres encart blanc mot violet (si la source a déjà ses sous-titres : « source_subs »: true, jamais les deux). Contrôler sur 4 images : action dans le cadre, bulle qui ne cache pas l'essentiel, photo = bien la webcam.
- COURT 12-25 s : « tease » (chute en ouverture) puis « cut » entier puis REPLAY ×0,5 zoomé de « chute » (auto) + bruitages auto, fin nette = boucle. LONG 21:00 : « mode »: « classement » (3 moments n°3→n°1, thème libre d'après les meilleurs de la semaine) ou « extrait » ; chaque item « score » (« NOTE PIV : x/10 », honnête) + « chat » = 2-3 VRAIS messages du tchat (tools/chat.py) sinon rien, jamais inventés. Outil en erreur hors 61-70 s : ajuster les cuts.
- Que des moments FORTS (chute nette, réaction énorme, fail, phrase culte), jamais un moment qui demande du contexte. FR d'abord, 1 US max/jour (sous-titres FR). Jamais un moment déjà dans published.json.
- ⚠️ ACCROCHES CURIOSITÉ (13/12) : « quote »/hook = QUESTION ou CHUTE annoncée sans la révéler, 6 mots max, français parlé (« Il pensait sauter le pont… »), jamais le résultat. Noter chaque jour les 3 hooks dans les notes du HUB ; bilan du lundi avant/après le 15/12.
- ⚠️ HASHTAGS v3.1 (14/12) : MÊMES 5 sur TikTok et YouTube (YouTube en CamelCase), via python3 tools/hashtags.py --genre <chaos|drole|reaction|decouverte> --streamer "Nom" [--theme police|course|moto], TELS QUELS : #gta6 #gta6clips #twitchmoments #twitchstreamers + genre (#gta6memes | #gta6cars | #gta6graphics). Plus de tag streamer, #gta6fr, #gta6funnymoments, #gta6fails, #gta6reaction, #gta6police.
- ⚠️ LÉGENDES v4 (14/12, option B) : COURT TikTok = ligne 1 accroche curiosité + « GTA 6 » (ex. « Il pensait sauter le pont… GTA 6 😳 »), ligne 2 question d'engagement (« Tu l'aurais vu venir ? 👇 », variée), ligne 3 « 🎥 Issu du live Twitch de <Nom> » (YouTube/source : « 🎥 <Créateur> sur YouTube »), ligne 4 les 5 hashtags. LONG : « <Thème> dans GTA 6 (n°3 X, n°2 Y, n°1 Z). Ton n°1 ? 👇 » + « 🎥 Issus des lives Twitch de X, Y et Z » + 5 hashtags. Short YouTube : titre ≤ 95 car. avec « GTA 6 » dans les 40 premiers, description = la même légende (aucune ligne de mots-clés).
- TOUT EN AUTOMATIQUE, jamais de brouillon ni de rappel manuel. Refus : ne pas contourner, réessayer, puis alerts. channel.drafts = [].
- SILENCE : réponse finale d'une ligne « PIV : OK » (2-3 phrases seulement si erreur ou gros blocage). Pas de Slack ni de mail. AUCUNE lecture ni réponse aux commentaires. INSTAGRAM SUPPRIMÉ. Tout en français. Zéro dépense.
- Sources YouTube (jamais bloquant, sans alerte) : release « sources » (gh api repos/shinkoco/piv-videos/releases), ignorer ids de sources/done.txt ; « source »: « youtube:<id> » dans published.json ; ajouter jusqu'à 4 lignes « id | lien | début | fin » à sources/todo.txt si < 4 en attente (10 max ; vidéos horizontales de créateurs, extrait ≤ 10 min) ; épuisée = id dans done.txt ; une phrase dans les notes. Twitch : python3 tools/clips.py LAST_WEEK (+ LAST_DAY).
- OBJECTIF > 1 000 vues de moyenne ; v4 lancé le 15/12 ; bilan le lundi dans analyses, bilan mi-janvier.
## Comptes
- TikTok : Zernio 6afc525031be0a779a30b36e (jamais Tamko 6af7635df038e4d78c1b8569). YouTube : Buffer 6afa0f34ece6dfde5fd78fb8 (org 6afa0ec6b734c24f5af94d04). Ne pas toucher aux autres chaînes.
- Vidéos : clips/AAAA-MM-JJ/*.mp4, servies par https://raw.githubusercontent.com/shinkoco/piv-videos/main/<chemin> ; supprimer celles de plus de 7 jours.
- Installation : pip install --break-system-packages -q yt-dlp faster-whisper numpy pillow ; vérifier ffmpeg.
## RÉTENTION
- TOUS les clips commencent par le meilleur moment (« tease » : 1,5-2,5 s de la chute en ouverture, puis le moment entier). Long serré 61-70 s, temps morts coupés.
## ANTI-BANNISSEMENT (PRIORITÉ ABSOLUE)
1. Aucune URL ni lien nulle part ; crédit en texte seul ; aucune mention d'une autre plateforme ; jamais #Shorts #FYP #PourToi #Viral ni #gta6news #gta6leaks ni les mots « leak », « actualités », « nouveautés ».
2. L'accroche ne ment jamais (la chute annoncée existe dans la vidéo) ; légende DIFFÉRENTE à chaque vidéo (varier la question d'engagement) ; pas d'appel à s'abonner/liker, pas de promesse de gain.
3. YouTube : uniquement des clips de streamers/créateurs, zéro diaporama. Écarter scène suggestive ou musique de fond protégée.
4. Varier accroches, emojis, citations, streamers (3 créateurs différents par jour au minimum). Jamais deux fois la même phrase dans la semaine.
## Montage
- Zones sûres : texte dans x 130-950, y 230-1500 ; rien à droite de x=930 entre y 1000 et 1700. Vérifier : tools/safezone_check.py video.mp4 <s> check.jpg. Police Inter Display. Pas de musique de fond protégée (« music »: null si le stream en a).
## Publication
- Lister les posts Zernio avant d'envoyer. posts_create_post : platforms [{platform:"tiktok",accountId}], media_items 1 vidéo, scheduled_for heure locale, timezone "Europe/Paris", tiktok_settings {privacyLevel:"PUBLIC_TO_EVERYONE", allowComment, allowDuet, allowStitch, contentPreviewConfirmed, expressConsentGiven: true, videoCoverTimestampMs, draft:false}. Vérifier statut scheduled.
- Buffer YouTube : schedulingType automatic, mode customScheduled, dueAt +01:00, metadata.youtube {title, categoryId "20", privacy "public", madeForKids false}.
- Chaque matin : replanifier les posts en erreur. Short à 0 vue après 24 h : noter, jamais republier.
- YouTube (Buffer) : les 2 COURTS du jour en Shorts ; le long reste TikTok. Constat du 16/12 : Buffer refuse plus d'1 Short programmé par jour calendaire (ne pas contourner, noter). 2 par 24 h GLISSANTES : dueAt ≥ sentAt de l'avant-dernier envoyé + 24 h 20 ; max 2 par jour calendaire ; ne programmer que J et J+1 (10 en attente max).
## COMMUNICATION : TOUT PASSE PAR LE HUB (hub/piv.json, relire avant d'écrire)
- alerts (racine, « Partners in Vice : … ») : seulement erreurs/gros blocages non résolus ; vide sinon.
- channel.notes : le reste, phrases courtes, remplacées à chaque passage (Short décalé, 0 vue, clip écarté, 3 TikTok de suite < 150 vues, perte d'abonnés 2 jours, actions pour Mathieu).
- channel.analyses : {date,title,tag,summary,points[],decisions[]} le LUNDI (7 jours : vues, abonnés, long vs courts, genre/hashtag/streamer ; conclure à ≥ 6 clips ; retirer un hashtag < 60 % de la moyenne après 6 usages, favoriser > 130 %) ou si changement net ; 12 max ; ne JAMAIS supprimer celles du 29/11 et 30/11.
## HUB v2
- channel : headline [début, fin en gras], summary, today (statut TikTok « programmé »), upcoming, drafts [], trend (7 jours glissants, Zernio analytics_get_daily_metrics), warmup (5 {label,url,comment}, comptes vérifiés seulement : @michouoff, @anyme023, @sniryt, @chris_klippel, ou pages tag/recherche).
- growth : followers (accounts_get_follower_stats), goal 1000, followers_delta, followers_note, views_7d, views_prev_7d, avg_views, avg_watch, avg_note, yt_views_7d, yt_views_prev_7d, yt_avg_views, yt_note (Buffer list_posts sent includeMetrics ; ignorer 0 vue < 24 h).
- insights : streamers, formats (court < 30 s vs long), slots, takeaways (3-4 décisions, ≥ 1 YouTube), top 3.
- videos : tous les posts (analytics_get_analytics from_date 2026-11-15 + Buffer) {date,platform,title,views,likes,comments,shares,saves,watch,duration,completion,type}, jamais inventé (null). followers_history {"TikTok":[[date,n]]}. updated, date_label.
## Fin
- published.json (genre, hashtags, music, ids), visuals_used.json ; commit + push.

