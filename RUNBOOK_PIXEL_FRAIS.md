# RUNBOOK PIXEL FRAIS (ex-Partners in Vice) — FAIT FOI depuis le 28/12/2026

Ce fichier remplace RUNBOOK.md et RESUME.md (format GTA 6, abandonné). En cas de doute, ce fichier gagne.

## 1. La chaîne
- **PIXEL FRAIS** — « Le gaming vient de sortir. » Actu gaming EXPRESS, tous jeux : trailers officiels et jeux attendus. Univers : la supérette du jeu vidéo (emballages imprimés). Ton : précis, rapide, pince-sans-rire. Les faits sont exacts, l'humour est dans la façon de les dire. Pas de jeu de mots alimentaire dans chaque phrase.
- **PLATEFORMES** (décision de Mathieu du 27/12, 22:24) : TikTok via Zernio (compte `6afc525031be0a779a30b36e`) + YouTube via **BUFFER uniquement** (chaîne `6afa0f34ece6dfde5fd78fb8`, organisation `6afa0ec6b734c24f5af94d04`). Jamais Zernio pour YouTube.
- Tout en automatique : posts PROGRAMMÉS, jamais de brouillon. Jamais d'Instagram. Ne touche à aucune autre chaîne, aucun autre compte Zernio/Buffer, aucun autre dépôt.

## 2. Les formats (pas de fun facts)
| Format | Durée | Emballage d'accroche (spec `label`) | Quand |
|---|---|---|---|
| **Nouveau trailer** (court) | 20-30 s | Étiquette nutritionnelle « Valeurs pour 1 trailer (X min) » | trailer officiel sorti il y a ≤ 7 jours |
| **Compte à rebours** (court) | 20-30 s | Blister imprimé à points « À CONSOMMER À PARTIR DU JJ.MM.AA / LOT J-N PLATEFORMES » (tools/v7/dots.py), `label_fixed: 1` | jeu daté qui sort dans ≤ 60 jours |
| **Prochaines sorties** (long) | 65-85 s (jamais < 62 s) | Ticket de caisse « Ça sort bientôt » (3 jeux + dates) | lundi et jeudi |
| Rumeur | — | colis « FRAGILE » (pas encore construit) | **PAS pour l'instant** |

Construction (validée) : 1) accroche 0-3 s = emballage + mot(s) géant(s) (type `big`) ; 2) corps : bandeau du jeu `minis` (jeu | date | plateformes) + sous-titres `sub` (a fin / b gras) ; 3) chute : un `big` juste avant la fin ; 4) écran de fin papier (`end`) : question (« T'y joues ou pas ? », « Tu le prends ou pas ? », « Tu prends lequel ? ») + lignes d'infos. Respirations trailer sans voix : 3-4 lignes `{"silent": 1.6-1.8, "shot": [...], "ov": {}}` par court (après l'accroche, au milieu, avant la chute) et 1 après chaque jeu dans le long. Fondus 0,3 s automatiques.

Exemples VALIDÉS par Mathieu (à copier) : `tools/v7/exemples/court_nouveau_trailer.json`, `court_compte_a_rebours.json`, `long_prochaines_sorties.json`.

## 3. Identité visuelle (validée, ne pas modifier)
- Logo de Mathieu : blanc en haut à droite (`brand/pf_blanc.png`, automatique), noir + slogan sur l'écran de fin (automatique). PAS de bandeau de logo.
- Typo : Archivo élargi partout (automatique dans eng.py). Noir et blanc, tout ferré à gauche, jamais centré. Pas de jaune.
- Pas de bruitage sur l'écran de fin.

## 4. Sources (images) = TRAILERS OFFICIELS UNIQUEMENT
- Release GitHub « sources » de shinkoco/piv-videos : fichiers `nocheck_<slug>.mp4` + `.info.json` (déposés par le script Mac de Mathieu). Télécharge : `gh api repos/shinkoco/piv-videos/releases` puis `curl -L -H "Accept: application/octet-stream" -H "Authorization: token $(gh auth token)" <asset.url> -o sources/<slug>.mp4` (sans le préfixe nocheck_).
- **Jamais la vidéo d'un autre créateur** (réaction, réupload, compilation). Vérifie la chaîne : `curl -s "https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=<id>&format=json"` → `author_name` doit être l'éditeur, la console (PlayStation, Xbox, Nintendo, IGN pour une première, The Game Awards) ou la chaîne officielle du jeu.
- Garnir : chaque jour, cherche les nouveaux trailers officiels (WebSearch « trailer officiel <date> », sites PlayStation Blog, Xbox Wire, Nintendo, chaînes officielles) et ajoute jusqu'à 4 lignes à la fin de `sources/todo.txt` : `nocheck_<slug> | https://www.youtube.com/watch?v=<id> | 0 | 240`. Le Mac les télécharge au prochain lancement. Commit + push.
- Ne monte jamais une vidéo sans source disponible dans la Release ce jour-là.

## 5. Les faits
- Chaque info (date, plateformes, acteur, contenu) : au moins 1 source sérieuse (site officiel, description du trailer, presse jeu vidéo) — 2 pour une info surprenante. Sinon on ne la dit pas. Aucune date inventée : « sortie prévue en 2028 » si seule l'année est connue.
- Compte à rebours : nombre de jours calculé le jour même (date de sortie − date de PUBLICATION).
- Jamais « leak », jamais de rumeur présentée comme un fait.

## 6. La voix (validée) = voix clonée de Mathieu (référence TRAME)
- Installation (en arrière-plan dès le début) : `uv venv /tmp/qw && uv pip install --python /tmp/qw/bin/python qwen-tts soundfile numpy` (sans uv : `python3 -m venv /tmp/qw && /tmp/qw/bin/pip install -q qwen-tts soundfile`).
- `lignes.json` = une phrase par plan (lignes non `silent` uniquement, dans l'ordre). Génère TOUTES les voix du jour en un appel par vidéo : `/tmp/qw/bin/python tools/v7/voix.py lignes.json voix/`. Contrôle : `python3 tools/v7/verif_voix.py lignes.json voix/` ; score < 0,85 ou mot clé mal lu → `--seed 11 --only i` (puis 19, 23). Si le chargement du modèle échoue (429) : attendre 2 min et réessayer 3 fois. **Jamais une autre voix** : sans voix, pas de vidéo ce jour-là (note dans le HUB).
- Écriture : phrases courtes avec « ! » pour l'énergie ; nombres en lettres ; « Until Dawn » → « Euntil Down » ; « plus que » → « Plu que » ; noms anglais écrits comme ils se prononcent si la vérification échoue.
- Spec : `"vdir": "voix", "veq": "trame", "vspeed": 1.07, "vpitch": 1.03, "vgain": 1.0, "bed": 0.20` (déjà dans les exemples).

## 7. Montage
- `pip install --break-system-packages -q faster-whisper playwright scipy opencv-python-headless pillow` puis `python3 -m playwright install chromium` si chromium manque.
- Dossier de travail : `sources/` (trailers), `voix/`, images du blister (`python3 tools/v7/dots.py "UNTIL DAWN 2" b1.png 8` ; `"A CONSOMMER" b2.png 6 14` ; `"A PARTIR DU" b3.png 6 14` ; `"28.01.27" b4.png 13` ; `"LOT J-32  PS5" b5.png 5 12`), `spec.json` copié d'un exemple. Les chemins `ASSETS/...` sont remplacés automatiquement.
- Choix des plans : planche d'images du trailer (`ffmpeg -i src.mp4 -vf "fps=1/3,scale=256:-1,tile=10x6" planche.png`), regarde-la. Chaque plan : `[source, début_s, x_recadrage(0-1312)]` (608 px de large dans 1920). Évite cartes de titre, logos, textes anglais incrustés, plans noirs. Écran de fin : `[source, t, x, y]` (bande 1080×660).
- Rendu : `python3 tools/v7/eng.py spec.json`. CONTRÔLE avant publication : ffprobe (durées du §2), 6 images (texte lisible, rien sur un visage, pas de carte de titre), écran de fin propre. Vidéo hors règle = pas publiée.
- Pousse la vidéo dans `clips/AAAA-MM-JJ/pf_NNN.mp4` (git pull --rebase ; push), attends 200 sur son URL raw GitHub.

## 8. Publication TikTok (Zernio, compte 6afc525031be0a779a30b36e UNIQUEMENT)
- Cadence : **2 courts par jour** (12:00 et 18:30, Paris) + **1 long le lundi et le jeudi à 20:30**. Priorité des courts : nouveau trailer ≤ 72 h > nouveau trailer ≤ 7 j > compte à rebours (jeu le plus attendu, jours ronds de préférence : J-30, J-14, J-7, J-1). Jamais 2 vidéos sur le même jeu le même jour, jamais le même sujet deux fois (published.json).
- Liste d'abord les posts Zernio du compte (pas de doublon). `call_tool posts_create_post`, `scheduled_for` + `timezone Europe/Paris`, vidéo = URL raw. `tiktok_settings {"draft": false, "privacyLevel": "PUBLIC_TO_EVERYONE", "allowComment": true, "allowDuet": true, "allowStitch": true, "contentPreviewConfirmed": true, "expressConsentGiven": true, "videoMadeWithAi": true}` (voix synthétique). Vérifie « scheduled » et draft false ; refus → réessaie une fois puis alerte.
- Légende (3 lignes, différente à chaque vidéo, sans lien ni URL ni mention d'une autre plateforme, sans appel à s'abonner) : (1) accroche pince-sans-rire avec le nom du jeu ; (2) question d'engagement variée ; (3) « 🎥 Trailer officiel <Éditeur> » ; puis 5 hashtags : `#jeuxvideo #actugaming` + `#<NomDuJeuSansEspace>` + 2 parmi `#ps5 #xboxseriesx #nintendoswitch2 #pcgaming #trailer #gaming` selon les plateformes. Jamais #fyp #pourtoi #viral #shorts.

## 8 bis. Publication YouTube (BUFFER, chaîne 6afa0f34ece6dfde5fd78fb8 UNIQUEMENT)
- **2 vidéos maximum par jour calendaire ET par 24 h glissantes** (limite Buffer/YouTube) : les 2 courts du jour, sauf lundi et jeudi : le long + 1 court. Envoi **le soir** : 19:30 et 21:15 (Paris) — l'après-midi provoque l'erreur « daily posting limit ». Chaque `dueAt` ≥ envoi de l'avant-dernière vidéo YouTube + 24 h 20 ; sinon reporte au lendemain soir. Buffer gratuit : 10 posts en attente max.
- Chaque matin : `list_posts` (status error) sur cette chaîne → replanifie selon ces règles.
- `create_post` : `schedulingType: automatic`, `mode: customScheduled`, `dueAt` (heure de Paris avec décalage), vidéo = URL raw GitHub, métadonnées YouTube : titre, catégorie Jeux vidéo (20), public, pas pour enfants.
- **Titre** (≤ 70 car.) : nom du jeu en tête, direct et informatif. Modèles : « <JEU> : le nouveau trailer dévoile <info> », « <JEU> sortira le <date> : voici ce qu'on sait », « Plus que <N> jours avant <JEU> ! », « 3 jeux à ne pas manquer cette semaine ». Jamais « Incroyable », « Vous n'êtes pas prêts », « leak ».
- **Description** (modèles de Mathieu, adaptée à chaque vidéo, jamais copiée) :
  - Nouveau trailer : « Un nouveau trailer vient de tomber ! / Voici ce qu'il faut retenir de <JEU> : <info>. / 📅 Sortie : <date> / 🎮 Plateformes : <plateformes> / 🎥 Trailer officiel <Éditeur> / PIXEL FRAIS — Le gaming vient de sortir. / #Trailer #ActuGaming #JeuxVideo »
  - Compte à rebours : « Plus que <N> jours avant <JEU> ! / <1 phrase> / 📅 Sortie prévue : <date> / 🎮 Disponible sur : <plateformes> / … / #SortieJeu #Gaming #JeuxVideo »
  - Prochaines sorties : « Au programme : / 🎮 <JEU 1> — <date> / 🎮 <JEU 2> — <date> / 🎮 <JEU 3> — <date> / Lequel mérite une place dans ton calendrier ? / … / #SortiesGaming #Gaming #JeuxVideo »
- **3 hashtags maximum**, jamais #Shorts #FYP. Aucune URL, aucun lien, aucun appel à s'abonner.

## 9. Suivi
- `published.json` : ajoute {date, heure, format, jeu, source (id officiel), file, legende, hashtags, zernio_id, buffer_youtube_id, youtube_titre, "serie": "pixel_frais"}.
- HUB `hub/piv.json` : relis-le, ne remplace que headline, summary, today, upcoming, notes (état des sources, vidéos du jour), alerts (racine, préfixe « PIXEL FRAIS : », UNIQUEMENT gros blocages). Jamais de chiffre inventé.
- Commit + push. Réponse finale : UNE ligne « PIXEL FRAIS : OK » ; seulement en cas de gros blocage : 2-3 phrases (quoi, et ce que Mathieu doit faire, ex. lancer le script Mac).

## §11 Question de fin : ROTATION obligatoire (vocabulaire supermarché)
Ne jamais réutiliser la même question deux vidéos de suite. Piocher dans cette liste, en tournant (regarder la dernière utilisée dans published.json, champ "question_fin") :
- Tu le mets dans ton panier ?
- Tu l'achètes ou tu le reposes ?
- Rayon coup de cœur ou rayon soldes ?
- Tu passes en caisse ?
- Tu le prends ou pas ?
- Tu fais le plein ou tu passes ton tour ?
- Ticket de caisse ou retour en rayon ?
- Tu le gardes ou tu le rends ?
- Tu attends la promo ?
- Il finit dans ton caddie ?
Pour une vidéo à plusieurs jeux : « Tu prends lequel ? », « Lequel finit dans ton panier ? », « Tu remplis ton caddie avec lequel ? », « Un seul en caisse : lequel ? ».

## §12 NOUVELLE RÉPARTITION DES OUTILS (28/12/2026, FAIT FOI, remplace les ID des §8 et §8 bis)
- TikTok PIXEL FRAIS -> BUFFER, chaîne 6b329fe6ff36e1dda215ef35 (organisation 6afa0ec6b734c24f5af94d04). create_post schedulingType automatic, mode customScheduled, metadata.tiktok.isAiGenerated = true. Vidéo : upload_asset avec l'URL raw (de préférence l'URL au commit). Limites Buffer gratuit : 10 posts en attente par chaîne.
- YouTube PIXEL FRAIS -> ZERNIO, compte 6b32a06794d42f4c03f34b7a. call_tool posts_create_post : scheduledFor + timezone Europe/Paris, platforms [{platform youtube, accountId, platformSpecificData {title, visibility public, madeForKids false, containsSyntheticMedia true, categoryId "20"}}], mediaItems [{type video, url raw}]. Plus de limite Buffer de 2 vidéos/jour.
- Instagram PIXEL FRAIS -> BUFFER, chaîne 6b329fbfff36e1dda215ed41 (business). PAS ENCORE utilisé par la tâche : attendre le feu vert de Mathieu (carrousels style A 4:5 + Reels).
- Anciens ID HORS SERVICE : Zernio TikTok 6afc525031be0a779a30b36e et Buffer YouTube 6afa0f34ece6dfde5fd78fb8. Ne plus jamais les utiliser.
- Ne jamais publier sur les autres comptes (TELLR TikTok Buffer 6b32a021ff36e1dda215f23a, Zernio TELLR/EN BOUCLE).

## §13 EMBALLAGES (validés par Mathieu, 28/12/2026) — 5 styles, jamais l'étiquette de vêtement
| Emballage | Vidéo (spec exemple tools/v7/exemples/) | Carrousel (kind de couverture) |
|---|---|---|
| 1 Papier (valeurs nutritionnelles) | V1 Nouveau trailer : court_nouveau_trailer.json | C1 Fiche produit : couv_papier |
| 2 Autocollant de fruit | V4 Tout frais (jeu ANNONCÉ dans les 48 h) : court_tout_frais_autocollant.json, label = etiquettes.py autocollant TITRE "PRODUIT DE <ÉDITEUR>" "<mention>" | C6 Tout frais : couv_autocollant |
| 3 Film plastique + points | V2 Compte à rebours : court_compte_a_rebours.json + dots.py | C2 Arrivages : couv_film |
| 4 Ticket de caisse | V3 Prochaines sorties : long_prochaines_sorties.json | C3 Ticket de la semaine : couv_ticket + ticket ; C5 Rayon du mois : couv_rayon + calendrier |
| 5 Scotch FRAGILE | V5 Annonce floue : court_annonce_floue_scotch.json, label = etiquettes.py scotch "date à confirmer" (ou "reporté") | C4 Annonce floue / report : couv_scotch |
RÈGLE SCOTCH (Mathieu) : uniquement les ANNONCES OFFICIELLES FLOUES (jeu annoncé sans date, « prévu en 2028 », fenêtre vague) et les REPORTS officiels. JAMAIS une rumeur, jamais une fuite (« leak »), jamais une info dont on n'est pas sûr. Mentions : « date à confirmer », « reporté », « sans date ».
Les exemples V4/V5 reprennent la structure d'Until Dawn 2 : n'en copie que la construction et le label, jamais le texte.

## §14 CARROUSELS (format UNIQUE 4:5, 1080x1350, TikTok mode photo + Instagram)
- Générateur : python3 tools/carrousel/carrousel.py spec.json dossier/ (doc en tête du fichier). Exemples : tools/carrousel/exemples/*.json (remplace IMG/ par tes images).
- Images = captures de trailers officiels (ffmpeg -ss T -i trailer.mp4 -frames:v 1), choisies sur planche, nettes, sans texte incrusté.
- 4 à 7 images : couverture (emballage) → 1 à 5 images intérieures « photo » / « ticket » / « calendrier » → « fin » (question en rotation §11).
- ZONE SÛRE déjà dans le générateur (droite 170 px, bas 260 px) : ne pas la modifier. Regarde CHAQUE image avant envoi (texte coupé, chevauchement = refaire).
- Faits vérifiés comme pour les vidéos (§5). Rien d'inventé ; les % pince-sans-rire de l'étiquette papier sont de l'humour évident (comme dans les vidéos).
- Publication : BUFFER, mêmes images aux deux endroits.
  · TikTok 6b329fe6ff36e1dda215ef35 : upload_asset de chaque PNG (URL raw au commit) puis create_post avec assets [{image:{id}}...] (max 35), metadata.tiktok.isAiGenerated true.
  · Instagram 6b329fbfff36e1dda215ed41 : même assets (max 10 images), metadata.instagram {type:"post", shouldShareToFeed:true}, schedulingType automatic.
  · Légende : 3 lignes + 5 hashtags (TikTok) / mêmes lignes + 5 hashtags (Instagram), sans lien.

## §15 CALENDRIER ÉDITORIAL (validé 28/12/2026) — chaque contenu fait une fois, publié partout
Vidéos (9:16) : TikTok (Buffer) + Instagram Reels (Buffer 6b329fbfff36e1dda215ed41, metadata.instagram {type:"reel", shouldShareToFeed:true}) + YouTube (Zernio).
Carrousels (4:5) : TikTok + Instagram (Buffer). Jamais sur YouTube.
| Jour | 12:00 vidéo | 18:30 vidéo | 17:00 carrousel | Soir |
|---|---|---|---|---|
| Lundi | V1/V2/V4 | V1/V2/V4 | C2 Arrivages de la semaine | 20:30 V3 Catalogue |
| Mardi | V1/V2/V4 | V1/V2/V4 | C1 Fiche produit | – |
| Mercredi | V1/V2/V4 | V5 Annonce floue (scotch) si une annonce floue/report réel, sinon V1/V2 | C4 Annonce floue / report (si matière, sinon C1) | – |
| Jeudi | V1/V2/V4 | V1/V2/V4 | C1 Fiche produit | 20:30 V3 Catalogue |
| Vendredi | V1/V2/V4 | V1/V2/V4 | C1 Fiche produit (jeu qui sort ce jour ou le week-end) | – |
| Samedi | V1/V2/V4 | – | – | – |
| Dimanche | – | – | C3 Ticket de la semaine | – |
Dernier jour du mois : C5 Rayon du mois remplace le carrousel du jour. Jeu annoncé dans les 48 h : V4 Tout frais (autocollant) prioritaire, et C6 Tout frais peut remplacer un C1.
Priorités vidéo : V4 (annonce fraîche) > V1 (nouveau trailer) > V2 (compte à rebours, J-30, J-7, J-1 en priorité). Jamais le même jeu deux fois le même jour, tous formats confondus.
Créneaux YouTube (Zernio) : VOIR §19 (horaires d'après les statistiques, remplacent les anciens 19:30 / 21:15 / 20:15). Instagram Reels : mêmes heures que TikTok.

## §16 PREMIER COMMENTAIRE (Mathieu, 28/12/2026)
- YouTube (Zernio) : TOUJOURS platformSpecificData.firstComment = une vraie question liée au jeu (sans lien, sans « abonne-toi »), ex. « Tu l'attends depuis combien de temps ? ». Zernio le publie depuis la chaîne juste après la vidéo.
- Instagram (Buffer) : metadata.instagram.firstComment avec la même question. Si Buffer refuse (option payante), publie sans et note-le dans published.json.
- TikTok : pas de premier commentaire possible par l'API → rien.
- Épingler : l'API YouTube ne permet pas d'épingler ; le commentaire reste le premier de la chaîne. (Mathieu peut l'épingler à la main s'il veut.)

## §17 ROTATION DE LA GRILLE (Mathieu, 29/12/2026, FAIT FOI, prime sur §8 et §15 en cas de conflit)
Constat : la grille TikTok ne montrait que des comptes à rebours (film « À CONSOMMER À PARTIR DU »). Interdit désormais.
1. JAMAIS le même emballage deux fois de suite sur la grille TikTok (vidéos ET carrousels, dans l'ordre de publication). Avant de choisir, liste les 6 derniers posts TikTok (Buffer + published.json) et leur emballage.
2. COMPTE À REBOURS (V2, film plastique) : 1 MAXIMUM par jour, et jamais deux jours de suite au même créneau. Seulement aux paliers J-30, J-14, J-7, J-3, J-1 (sinon pas de V2).
3. VRAIES BANDES-ANNONCES EN PRIORITÉ : au moins 1 vidéo par jour est un V1 « Nouveau trailer » (papier) qui montre la bande-annonce elle-même (plans du trailer, ce qu'on y voit, ce qu'on apprend). Tout trailer officiel de moins de 30 jours compte comme « nouveau ». Sinon V4 (autocollant, annonce < 48 h) ou V5 (scotch, annonce floue / report).
4. DIVERSITÉ DES JEUX : un même jeu au maximum 2 fois sur les 7 derniers jours (tous formats). Varie les éditeurs et les consoles (Nintendo, PlayStation, Xbox, PC, indés).
5. RÉSERVE DE TRAILERS : ajoute CHAQUE JOUR jusqu'à 8 lignes à sources/todo.txt (trailers officiels de moins de 30 jours, chaînes vérifiées par oembed : éditeurs, PlayStation, Xbox, Nintendo, IGN/GameSpot officiels de l'éditeur), en priorité des jeux PAS encore dans la Release. Moins de 3 trailers non utilisés dans la Release → réponse finale : demander à Mathieu de lancer le script Mac.
6. Ordre type d'une semaine sur la grille (à adapter selon l'actu) : V1 → C1 → V4/V5 → C2 → V1 → V3 → C3… jamais deux films ou deux papiers côte à côte.

## §18 FORMAT LONG « BANDE-ANNONCE » V6 (Mathieu, 29/12/2026) — plus de 60 s, pour la monétisation
But : donner envie de jouer. La bande-annonce TOURNE, avec son propre son ; la voix ne fait que l'encadrer.
- Durée 70 à 150 s (jamais moins de 61 s : seuil des programmes de rémunération TikTok/YouTube).
- Construction (spec copiée de court_nouveau_trailer.json, emballage papier, ou autocollant si annonce < 48 h) :
  1. Accroche voix (1-2 phrases) + étiquette, 6-8 s.
  2. LE TRAILER : longues lignes "silent" (respirations) de 5 à 10 s chacune, plans dans l'ordre du trailer, son du trailer bien ouvert hors voix : mettre "ouvert": 3.5 dans la spec (bed 0.20 × 4.5 ≈ 0.9 quand la voix se tait ; défaut 0.6) pour entendre musique et dialogues du trailer ; au maximum 3 courtes phrases de voix glissées entre les moments forts (ce qu'on vient de voir, ce qu'on apprend), jamais par-dessus un dialogue du trailer.
  3. Fiche finale (date, plateformes, question en rotation), 6-8 s.
- Gros titres et sous-titres rares pendant le trailer (laisser respirer l'image) ; plans choisis sur planche : les plus beaux, variés (paysages, combat, personnages, gameplay), jamais un logo ou un écran de texte du trailer en plein cadre.
- CALENDRIER : 1 V6 par jour, en alternance avec les courts (créneau 18:30 un jour, 12:00 le lendemain), compte comme la « vraie bande-annonce » du jour (§17.3). Lundi et jeudi, le V3 Catalogue reste aussi (>60 s, 3 jeux).
- FORMAT : VERTICAL 9:16 comme tout le reste (jamais d'horizontal), le même fichier sur TikTok, Instagram et YouTube. « Long » = plus de 60 s, pas horizontal. YouTube le classe en Short tant qu'il fait ≤ 3 min (donc V6 ≤ 150 s) ; heures YouTube : §19 ; titre « <Jeu> : la bande-annonce en français (date, plateformes) » + description §8 bis.
- CONTRÔLE §10 inchangé + ffprobe ≥ 61 s.

## §19 HORAIRES YOUTUBE D'APRÈS LES DONNÉES (statistiques YouTube, 28 derniers jours, relevé du 29/12/2026) — remplace les heures YouTube du §15 et du §18
Constat : public très actif de 18:00 à 23:00 tous les jours (pic 19:00-22:00, surtout jeudi, vendredi, dimanche) ; le week-end, activité forte dès 11:00-12:00 ; mercredi petit pic vers 13:00 ; matin et nuit quasi vides. 15 % des vues sur TV (formats longs regardés en salon).
Règle : publier ~1 h avant le pic pour que YouTube teste la vidéo quand le public arrive.
- Lundi à vendredi : courts à 17:45 et 19:15 ; V6 / V3 (longs) à 18:30. Mercredi : un court peut passer à 12:15.
- Samedi et dimanche : courts à 11:30 et 17:45 ; V6 / V3 à 19:00 (week-end = moment TV).
- Jamais entre 00:00 et 10:00.
TikTok et Instagram : garder les heures du §15 jusqu'au relevé de leurs statistiques par Mathieu.


## RÉCAP FORMAT (29/12/2026) : TOUT est VERTICAL 9:16 (vidéos) ou 4:5 (carrousels). « Court » < 60 s, « long » 61-150 s. Aucune vidéo horizontale.

## §20 VIDÉO HORIZONTALE HEBDOMADAIRE « LE RÉCAP PIXEL FRAIS » (validée 29/12/2026) — YouTube uniquement, dimanche 19:00
- Outil : python3 tools/h16/recap.py spec.json sortie.mp4 (16:9, 1920x1080). Modèle VALIDÉ : tools/h16/exemples/recap_semaine.json (v3 du 29/12).
- Contenu : 5 jeux de l'actu (sorties à venir, trailers des 30 derniers jours), ~6-10 min. Par jeu : chapitre (étiquette papier) → 5-6 phrases de voix (studio, épisode précédent, ce que montre la bande-annonce, nouveauté, date/plateformes) → fiche « Ce qu'on sait » (4 lignes) → verdict panier (tampon). Voix ≈ 60 % du temps (anti « contenu réutilisé ») ; bande-annonce seule ≤ 10 s ("d": 10) ; "dmin_trailer": 14.
- Fondus enchaînés et volume homogène : intégrés au moteur, ne pas désactiver.
- Faits vérifiés en sources (WebSearch), prononciation (dictionnaire + transcription, phrases refaites si déformées), contrôle des images (fiche, verdict, fin).
- Fichier publié < 95 Mo (GitHub) : ffmpeg -c:v libx264 -preset medium -crf 25 -maxrate 1800k -bufsize 3600k -c:a copy, + miniature JPG (image à 4 s), dans clips/recap/AAAA-MM-JJ_recap.mp4.
- Publication : ZERNIO YouTube 6b32a06794d42f4c03f34b7a, vidéo classique (pas Short), public, categoryId 20, containsSyntheticMedia true, firstComment (question), description avec chapitres, 3 hashtags, aucune URL. Dimanche 19:00 Paris.
- Premier récap programmé : dimanche 03/01/2027 19:00 (post Zernio 6b343dcb158721c616435b5b).

## §19 bis HORAIRES TIKTOK + INSTAGRAM D'APRÈS LES DONNÉES (statistiques TikTok du 23 au 29/12/2026, relevé du 30/12) — remplace les heures TikTok/Instagram du §15
Constat : public actif de 12:00 à 23:00 avec un plateau, pics 13:00 (vendredi, samedi), 18:00-21:00 (lundi 19:00 = 1,2 k, jeudi 18:00, mercredi 20:00, dimanche 21:00). Quasi vide de 2:00 à 8:00. ATTENTION : période de vacances scolaires (midi gonflé) → À REVÉRIFIER mi-janvier avec Mathieu.
Créneaux (publier un peu avant le pic) :
- Court n°1 : 12:30 tous les jours.
- Carrousel : 17:00.
- Vidéo longue V6 / court n°2 : 18:30 (lundi : 18:15, pic de 19:00).
- V3 catalogue (lundi, jeudi) : 20:30.
- Samedi : court 12:30 seulement (+ carrousel éventuel 17:00). Dimanche : carrousel C3 à 20:00 (pic de 21:00).
Instagram Reels et carrousels : mêmes heures que TikTok.

## §21 MINIATURE YOUTUBE OBLIGATOIRE (Mathieu, 30/12/2026) — YouTube choisit toujours mal l'image
- Chaque vidéo envoyée sur YouTube (verticale ET récap horizontal) part avec une miniature choisie : une capture JPG prise AU MOMENT OÙ LE TITRE EST LISIBLE (gros titre du jeu, étiquette papier / autocollant / film avec le nom, ou écran d'intro du récap), image nette, sans fondu, sans sous-titre coupé.
- Méthode : repérer l'instant du titre (planche d'images des 3 premières secondes ou du chapitre), puis ffmpeg -ss T -i video.mp4 -frames:v 1 -q:v 2 clips/AAAA-MM-JJ/<nom>.jpg ; regarder l'image avant envoi.
- Envoi : Zernio mediaItems [{type video, url <mp4 raw>, thumbnail <jpg raw>}] (URL raw au hash du commit, 200 vérifié). Si YouTube refuse la miniature (Shorts), publier quand même et le noter dans published.json.

## §22 PRONONCIATION — RÈGLE RENFORCÉE (Mathieu, 01/01/2027 : « c'est une catastrophe »)
Constat : l'outil de transcription (whisper) transcrit MAL les mots anglais, donc le contrôle §10 laissait passer des titres mal dits (« Another »).
1. ZÉRO MOT ANGLAIS NON TRAITÉ : avant de générer la voix, liste TOUS les mots non français du script (titres, studios, personnages, termes). Chacun DOIT être dans tools/v7/prononciation.json ; sinon ajoute-le en phonétique française (ex. Another → Anozeur, Takes → Tèïkse, Witcher → Ouitcheur). Le script voix.py l'applique automatiquement.
2. Préfère toujours le mot français : « bande-annonce » (jamais trailer), « nouveau départ » (jamais reboot), « monde ouvert », « accès anticipé ».
3. CONTRÔLE : pour chaque phrase qui contient un nom anglais, compare la transcription avec la version PHONÉTIQUE attendue (pas l'orthographe anglaise). Au moindre doute (syllabe manquante, mot français substitué), refais la phrase avec une autre graine (--seed), jusqu'à 3 essais ; sinon reformule en évitant le mot (« le nouveau jeu de Hazelight »), sinon ne publie pas.
4. Tiens une liste des titres du jour dans published.json (champ noms_prononces) pour que Mathieu puisse signaler un raté ; tout mot signalé est ajouté au dictionnaire le jour même.

## §23 NE JAMAIS MANQUER DE MATIÈRE — ROTATION ÉLARGIE (Mathieu, 02/01/2027) — PRIME sur §15/§17 en cas de conflit
Constat : pas 3 nouvelles bandes-annonces officielles par jour. On ne force JAMAIS un compte à rebours de plus pour combler.
Rythme quotidien (3 publications TikTok + Instagram, inchangé en nombre) :
- 1 vidéo ACTU (bande-annonce/annonce du jour si elle existe ; sinon un format de la rotation).
- 1 vidéo ROTATION (formats ci-dessous, jamais le même 2 jours de suite).
- 1 CARROUSEL 4:5 (§14).
YouTube : les 2 vidéos (Shorts), miniature §21.

Formats de rotation :
1. GAMEPLAY (« En rayon, manette en main ») : images de GAMEPLAY OFFICIEL uniquement, publiées par l'éditeur/studio/constructeur (vidéos « gameplay reveal », « gameplay overview », démos des showcases : State of Play, Nintendo Direct, Xbox Showcase, Game Awards). Vérifier la chaîne (oembed) comme pour les trailers. JAMAIS de gameplay de youtubeurs/streamers. Angle : ce qu'on voit (mécanique, monde, combat), voix off, faits vérifiés. Réservoir quasi illimité (anciens showcases OK si le jeu n'est pas encore sorti ou vient de sortir).
   Plus tard : gameplay enregistré par Mathieu lui-même = bienvenu (dossier sources/mathieu/), prioritaire s'il existe.
2. GRATUIT EN RAYON : jeux offerts de la semaine (Epic Games Store, PS Plus, Prime Gaming, Game Pass ajouts) — sources officielles uniquement, dates de fin exactes.
3. ARRIVAGES DE LA SEMAINE : le lundi, sorties des 7 jours suivants (dates vérifiées), images des trailers officiels.
4. DATE LIMITE : un jeu qui sort sous 48 h.
5. RAYON DU MOIS : top 3 des attendus du mois, format long 61-150 s.
Réserve : garder en permanence 2-3 vidéos prêtes d'avance (clips/reserve/), tirées des sources déjà téléchargées ; les publier quand l'actu est vide, puis reconstituer la réserve.
Si les sources manquent : ajouter les URLs officielles à sources/todo.txt (gameplay inclus) et demander à Mathieu de lancer le script Mac.

### §23 bis HABILLAGES DES NOUVEAUX FORMATS (validés par Mathieu sur rendu, 02/01/2027) — modèles dans tools/v7/exemples/formats23/ (HTML + PNG)
- GAMEPLAY = CODE-BARRES SCANNÉ : etiquettes.codebarres() en haut à gauche (« SCANNÉ EN JEU / GAMEPLAY »), nom du jeu en gros en bas, sous-titre « images officielles du studio ». Le gameplay tourne avec son propre son, voix courte. (Le papier kraft a été REFUSÉ.)
- GRATUIT EN RAYON = autocollant promo rouge etiquettes.autocollant('0 €','GRATUIT EN RAYON','jusqu’au <jour de fin>').
- ARRIVAGES DE LA SEMAINE = ticket de caisse blanc (une ligne par jeu + date, TOTAL).
- DATE LIMITE = reflet film plastique + tampon rouge « À CONSOMMER AVANT / <date> ».
- RAYON DU MOIS = étiquettes de rayon rouges numérotées 3, 2, 1.
Tout aligné à gauche, police Archivo, zone sûre respectée.
