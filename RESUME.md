# Partners in Vice : résumé opérationnel (RUNBOOK.md reste la référence ; réécrit le 14/12/2026)
## Priorités
- ⚠️ ACCROCHES CURIOSITÉ (13/12, PRIORITÉ) : "hook" = QUESTION ou CHUTE annoncée sans la révéler, 6 mots max, français parlé (« Il pensait sauter le pont… ») ; jamais le résultat ni « nom + action ». "tease" = la TENSION, jamais le résultat. Tribunal : « Coupable ou innocent ? ». Classement : hook curiosité par item (n°1 le plus fort). 1re phrase de légende = question/suspense + « GTA 6 ». Noter chaque jour les 3 hooks dans les notes du HUB ; bilan du lundi avant/après 14/12.
- ⚠️ HASHTAGS v3 (13/12, remplace v2) : TikTok = #gta6 #gta6clips #gta6funnymoments + 1 tag genre + #streamer si très connu sinon #gta6fr ; YouTube = #GTA6 #GTA6FunnyMoments + tag genre ; via tools/hashtags.py sans retouche ; jamais #gtavi ni génériques.
- ACCROCHE (06/12) : la bulle d'accroche ne couvre jamais la tête du streamer (split : au milieu y=790), réglé dans make_reaction.py, ne pas forcer "hook_y". Cam = crop au ratio ~1,42 (vérifier sur image).
- TOUT EN AUTOMATIQUE, jamais de brouillon ni de rappel manuel. Refus : ne pas contourner, réessayer, puis alerts. channel.drafts = [].
- SILENCE : réponse finale d'une ligne « PIV : OK » (2-3 phrases seulement si erreur ou gros blocage). Pas de Slack ni de mail.
- AUCUNE lecture ni réponse aux commentaires. INSTAGRAM SUPPRIMÉ : ne jamais l'utiliser ni le mentionner.
- Aucune URL nulle part. Crédit « 🎥 Issu du live Twitch de <Nom> ». Tout en français. Zéro dépense.
## Comptes
- TikTok : Zernio 6afc525031be0a779a30b36e (jamais Tamko 6af7635df038e4d78c1b8569). YouTube : Buffer 6afa0f34ece6dfde5fd78fb8 (org 6afa0ec6b734c24f5af94d04). Ne pas toucher aux autres chaînes.
- Vidéos : clips/AAAA-MM-JJ/*.mp4, servies par https://raw.githubusercontent.com/shinkoco/piv-videos/main/<chemin> ; supprimer celles de plus de 7 jours.
- Installation : pip install --break-system-packages -q yt-dlp faster-whisper numpy pillow ; vérifier ffmpeg.
## NOUVEL ANGLE « SÉRIES » (05/12 + 07/12) : 3 TikTok/jour, 6 créateurs distincts/jour, 1 US max
- 12:00 COURT standard (07/12) : 15-25 s, beau clip de préférence d'un YOUTUBEUR (release « sources »), "tease", make_reaction "short": true + "streamer" (étiquette « GTA 6 · <créateur> ») ; part aussi en Short YouTube.
- CHARTE v3 (07/12) : carte d'accroche alignée à gauche avec étiquette de série (violet Classement, magenta Tribunal), sous-titres encart blanc mot violet ; géré par make_reaction.py ("serie", "label", "streamer"). Vérifier la résolution de la source (certains clips Twitch sont en 2560x1440 : cam en pixels de la source).
- 21:00 « CLASSEMENT DE VICE CITY » : thème libre choisi d'après les meilleurs clips (jamais imposé, jamais répété dans la semaine) ; 3 clips de 3 streamers de 19-21 s (n°3, n°2, n°1 le meilleur en dernier) ; spec {theme, next "Demain : …", items[rank 3,2,1 = spec make_reaction avec hook, cam, parts[1 src+cut 19-21 s, subs, emojis, pops], PAS de tease]} ; python3 tools/make_classement.py spec.json out.mp4 (erreur si hors 61-70 s). Légende : « Classement de Vice City : <thème> dans GTA 6 (n°3 X, n°2 Y, n°1 Z). Ton n°1 ? 👇 ».
- 18:00 « TRIBUNAL DE VICE CITY » : 2 affaires de 2 streamers différents ; spec {next, affaires[2]{hook "Coupable ou innocent ? ⚖️", cam, src, cut ~20-22 s avant la chute, verdict_cut 6-7 s, verdict "COUPABLE 🔨"|"INNOCENT ✅", subs, emojis, pops}} ; python3 tools/make_tribunal.py spec.json out.mp4. Légende : « Tribunal de Vice City : 2 affaires, 2 verdicts dans GTA 6. Ton verdict ? 👇 ».
- BONUS « Ce que tu n'as pas vu dans GTA 6 » : max 1/semaine, à la place du Tribunal, seulement si un détail est vérifié.
- YouTube : 2 Shorts courts/24 h = le court de 12:00 + le n°1 du classement ("serie": "classement", "label": "Classement · N°1"). Les longs restent TikTok.
- Sources : `python3 tools/clips.py LAST_WEEK` (+ LAST_DAY ; Twitch publics, tools/streamers.json ; l'erreur d'enum vient d'un argument invalide). Choisir les thèmes d'après les clips. cam = crop dans la source 1280x720 (vérifier sur une image). FR d'abord, 1 US/jour max (sous-titres FR). Jamais un moment de published.json. "serie" dans published.json = classement|tribunal|backup|extrait.
- Sources YouTube en complément (jamais bloquant, sans alerte) : release « sources » (gh api repos/shinkoco/piv-videos/releases), ignorer ids de sources/done.txt ; légende « 🎥 <Créateur> sur YouTube », "source": "youtube:<id>" ; ajouter jusqu'à 4 lignes « id | lien | début | fin » à sources/todo.txt si < 4 en attente (10 max ; vidéos horizontales de créateurs, extrait ≤ 10 min ; recherche : yt-dlp --flat-playlist --print ...) ; épuisée = id dans done.txt ; une phrase dans les notes.
- OBJECTIF > 1 000 vues de moyenne, bilan mi-janvier ; VERDICT FERME le 19/12 (abonnés vs 61 du 23/11).
## RÉTENTION
- TOUS les clips commencent par le meilleur moment : option "tease" (2-3 s du pic). Longs serrés 61-70 s, couper les temps morts ("cut").
## ANTI-BANNISSEMENT (PRIORITÉ ABSOLUE)
1. YouTube : UNIQUEMENT des clips de streamers, ZÉRO diaporama.
2. TikTok : clips d'abord ; diaporama max 1/semaine et seulement avec vraie info sourcée.
3. FINI LE MODÈLE FIXE : style tiré au hasard (charte violet/magenta/rose/blanc, jamais jaune ni cyan), jamais forcé. Varier accroches, emojis, effets, légendes. make_cover.py abandonné.
4. Layouts : "split" = action ; "double" = moments parlés ("zoom" = cadre serré sur le visage).
5. 1 à 2 « réactions de la chaîne » (pops), jamais 2 fois la même phrase dans la semaine.
6. Écarter scène suggestive ou musique de fond protégée.
## Montage
- Zones sûres : texte dans x 130-950, y 230-1500 ; rien à droite de x=930 entre y 1000 et 1700. Vérifier : tools/safezone_check.py video.mp4 <s> check.jpg. Accroche ≤ 20 caractères.
- Police Inter Display ; sous-titres mot-clé rose ; noir et blanc sur la désolation. Musique originale (tools/music.py), jamais de phonk ; "music": null si le stream a déjà de la musique ; noter "music" dans published.json.
## TITRES ET LÉGENDES v2 (HASHTAGS.md)
- Genre : chaos|drole|reaction|decouverte ; tools/hashtags.py --genre G --streamer "Nom" [--theme police].
- TikTok : 1re phrase avec « GTA 6 », streamer, action ; question ; crédit ; hashtags.
- YouTube (95 car. max) : « GTA 6 » dans les 40 premiers ; description : phrase avec « GTA 6 », streamer, « extrait du live » ; crédit ; ligne ≤ 2 expressions vraies (chaos/drôle « GTA 6 funny moments », réaction « GTA 6 streamer reaction », découverte « GTA 6 Vice City ») ; 3 hashtags.
- Jamais #Shorts #FYP #PourToi #Viral ; ni « actualités », « nouveautés », « leak ». « GTA 6 » jamais absent.
## Publication
- Lister les posts Zernio avant d'envoyer. posts_create_post : platforms [{platform:"tiktok",accountId}], media_items 1 vidéo, scheduled_for heure locale, timezone "Europe/Paris", tiktok_settings {privacyLevel:"PUBLIC_TO_EVERYONE", allowComment, allowDuet, allowStitch, contentPreviewConfirmed, expressConsentGiven: true, videoCoverTimestampMs, draft:false}. Vérifier statut scheduled.
- Buffer YouTube : schedulingType automatic, mode customScheduled, dueAt +01:00, metadata.youtube {title, categoryId "20", privacy "public", madeForKids false}.
- YouTube : 2 Shorts courts par 24 h GLISSANTES : dueAt ≥ sentAt de l'avant-dernier envoyé + 24 h 20 ; relister et vérifier chaque programmé (vs le post 2 rangs avant) ; max 2 par jour calendaire. Viser 14:30-16:00 et 20:00-22:00 ; au-delà de 22:30, lendemain. 3e Short testé le dimanche (résultat dans notes). 10 posts en attente max, ne programmer que J et J+1.
- Chaque matin : replanifier les posts en erreur. Short à 0 vue après 24 h : noter, jamais republier.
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
