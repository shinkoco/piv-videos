# Pilote v7 (26/12/2026) — PAS encore en production
DA étiquettes validée par Mathieu + voix off adoptée. La tâche de 6 h reste sur la v5 tant qu'il n'a pas validé les vrais tests.
- gen.py / takes.py : voix Supertonic 3 (sherpa-onnx, lang fr, vitesse 1.12), 7 prises par phrase, garde la mieux relue par whisper. VOIX : LA VOIX CLONÉE DE MATHIEU (Qwen3-TTS, réf. tellr-videos/tools/voix_ref/ref_energique), tools/v7/qvoice.py. Supertonic abandonné (26/12, « voix vraiment bof »).
- « GTA 6 » s'écrit phonétiquement « Gé, té, a, six ».
- build.py <voix> : minutage, fond, son. ov.py : habillage animé -> pilote_gta6.mp4.
- Images provisoires (compilation) : à remplacer par les trailers officiels nocheck_* de sources/todo.txt.
- Axe confirmé par Mathieu le 26/12 : PIV devient une chaîne d actu gaming EXPRESS, centrée sur les trailers et les jeux attendus (PAS de fun facts). Le pilote GTA 6 n'était qu'un test de style.
- 27/12 VALIDÉ PAR MATHIEU — VOIX DÉFINITIVE PIXEL FRAIS : voix clonée de TRAME (trame-videos/assets/ref/ref10, Qwen3-TTS 0.6B bfloat16, tools/v7/qvoice_trame.py) + spec {"veq":"trame","vspeed":1.07,"vpitch":1.03,"vgain":1.0,"bed":0.20}. « Until Dawn » s'écrit « Euntil Down » ; « plus que » s'écrit « Plu que ».
- 27/12 NOM : PIXEL FRAIS (logo de Mathieu, brand/pf_blanc.png en haut à droite, logo noir + slogan sur l'écran de fin, PAS de bandeau). Typo : Archivo élargi partout (brand/fonts). Fondus 0,3 s, respirations trailer sans voix (lignes "silent"), pas de bruitage sur l'écran de fin.
- 27/12 IDÉE EN ATTENTE (Mathieu) : site web PIXEL FRAIS avec pub (piste retenue : calendrier des sorties + vitrine), à lancer SEULEMENT si la chaîne prend au bilan de mi-janvier. Ne rien construire avant.
- 28/12 CARROUSELS IMAGES : style A VALIDÉ (photo plein cadre du trailer, titre géant Archivo blanc ferré à gauche, phrase d'info, date + plateformes, logo blanc en haut, dernière image « Tu prends lequel ? » blanche + logo noir), format 4:5 (1080×1350) pour Instagram + TikTok. Exemple : tools/carrousel/. PAS ENCORE PUBLIÉ : Mathieu doit choisir les comptes/plateformes (Instagram via Zernio ou Buffer) avant de l'ajouter à la tâche.
