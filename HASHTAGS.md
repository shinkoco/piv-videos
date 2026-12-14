# ⚠️ HASHTAGS v3.1 (14/12, Mathieu) : REMPLACE v3 et v2. On ne garde que les hashtags VUS dans sa recherche TikTok (publications : #gta6clips 611 K, #twitchmoments 901 K, #twitchstream 266 K, #twitchstreamers 182 K, #gta6cars 24,5 K, #gta6memes 17 K, #gta6graphics 7,4 K). TikTok = #gta6 #gta6clips #twitchmoments #twitchstreamers + 1 tag de genre (#gta6memes | #gta6cars pour moto/course/police | #gta6graphics pour découverte). YouTube = LES MÊMES 5 qu'en TikTok en CamelCase (#GTA6 #GTA6Clips #TwitchMoments #TwitchStreamers + genre), décision du 14/12. Plus de tag streamer, plus de #gta6fr, #gta6funnymoments (TikTok), #gta6fails, #gta6reaction, #gta6police, #gta6gameplay. Toujours via tools/hashtags.py, sans retouche. JAMAIS #gtavi, #gta6news, #gta6leaks, #twitchfr #streamerfr #clipsfr #gamingfr #fourire #momentculte #gamingmoments #fyp #pourtoi #viral #shorts.
# (ancien bloc v3 du 13/12, OBSOLÈTE) ⚠️ HASHTAGS v3 (13/12, Mathieu) : REMPLACE la v2. TikTok = #gta6 #gta6clips #gta6funnymoments + 1 tag de genre (#gta6fails | #gta6reaction | #gta6police | #gta6gameplay) + #<streamer> SEULEMENT s'il est très connu (liste dans tools/hashtags.py), sinon #gta6fr. YouTube = #GTA6 #GTA6FunnyMoments + le tag de genre. Toujours via tools/hashtags.py, sans retouche. JAMAIS #gtavi, petits pseudos, #twitchfr #streamerfr #clipsfr #gamingfr #fourire #momentculte #gamingmoments. La règle « pas deux hashtags de la même famille » est ABANDONNÉE pour la famille gta6.
# Mots-clés et hashtags Partners in Vice : stratégie v2 (30/11/2026, FAIT FOI)
Remplace la rotation VidIQ du 18/11 (section « Mots-clés et hashtags » du RUNBOOK, devenue obsolète). Sources : l'étude de Mathieu du 30/11 (hashtags_source.txt), recoupée avec vidIQ en version France (30/11) et nos propres stats TikTok / YouTube.

## Principes
1. LES MOTS-CLÉS D'ABORD. TikTok lit la légende (surtout les 100 premiers caractères), le texte à l'écran et les paroles ; YouTube lit le titre et la description. Les hashtags décrivent la vidéo, ils ne la distribuent pas. Donc :
   - Légende TikTok : la 1re phrase contient « GTA 6 », le nom du streamer et ce qui se passe (« Skyrroz plonge du pont pour semer la police dans GTA 6 »), écrite naturellement.
   - Titre YouTube (95 caractères max) : « GTA 6 » dans les 40 premiers caractères, puis streamer + moment (« GTA 6 : Skyrroz plonge du pont pour semer la police »).
   - Description YouTube : 1re ligne = phrase naturelle avec « GTA 6 », le streamer et « extrait du live » ; ligne « 🎥 Issu du live Twitch de <Nom> » (jamais de lien) ; puis UNE ligne de 2 expressions de recherche au maximum, vraies pour ce clip (voir Anglais ci-dessous) ; puis les 3 hashtags.
2. LES FRANÇAIS CHERCHENT EN ANGLAIS (vidIQ, volumes mensuels en France, 30/11). « gta 6 funny moments » 27 905, « gta 6 clips » 16 674, « gta 6 reaction » 14 168, « gta 6 streamer clips » 2 757. L'équivalent français « gta 6 réaction » est sous 750 par mois. Nos titres et légendes restent 100 % français (notre audience, notre voix) ; seuls la ligne d'expressions de la description YouTube et quelques hashtags sont en anglais. « gta 6 moments drôles », « gta 6 insolite », « gta 6 humour » n'ont pas de volume vérifiable : on ne les met pas en avant.
3. 5 hashtags TikTok, 3 hashtags YouTube (YouTube n'affiche que les 3 premiers au-dessus du titre et ignore tous les hashtags au-delà de 15). Jamais #FYP #PourToi #Viral. JAMAIS #Shorts.
4. RÈGLE ABSOLUE : jamais deux hashtags de la même famille de mots dans une publication (Twitch, Stream, Clip, Fail, Funny/Drôle/Rire, Reaction, Gaming/Gameplay, Moment, Vice City, Police/Chase…). Seule exception : « GTA 6 » peut apparaître 2 fois (1 hashtag cœur + 1 hashtag de niche : #gta6 + #gta6clips). Le script tools/hashtags.py applique la règle.
5. TAILLE. Le compte compte environ 60 abonnés. Un seul géant par publication (#gta6 : 451 k publications sur 30 jours, #gtavi : 121 k), le reste en niche. Repères TokConnect (non officiels, fin novembre) : #gta6clips 16 184 publications et 78,5 M de vues sur 7 jours, #gta6gameplay 7 950 / 33,6 M, #gta6fr 5 993 / 21,2 M, #vicecity 33,6 k sur 30 jours (103,6 M).
6. PERTINENCE. Un hashtag de thème n'est utilisé que si le sujet est réellement dans la vidéo (#vicecity et #leonida pour un clip qui explore la carte, #easteregg uniquement pour un vrai easter egg, #gtapolice pour une poursuite).
7. EXCLUSIONS ÉDITORIALES. Nous sommes une chaîne de clips de streamers, pas un média d'actu ni un compte officiel : JAMAIS #gta6news #gta6infos #gta6leaks #rockstargames #gta6nouveautés ni les mots « actualités », « nouveautés », « leak » dans les légendes et titres (promesse que le clip ne tient pas).
8. FORMAT. Sans espace, sans accent, sans tiret ; CamelCase en YouTube (#GTA6FunnyMoments), minuscules en TikTok. L'étude contenait « #fou rire » (espace, invalide) et des doublons à ne pas reproduire.
9. Les hashtags dont le volume n'est pas vérifié sont des TESTS, pas des acquis. La mesure tranche (voir plus bas).
10. LE HASHTAG DU STREAMER RESTE (ex. #michou, #kaicenat, #skyrroz) : l'étude le retire, mais c'est ce que cherchent les fans du streamer. Il est testé comme les autres.

## Ce qu'on retient / écarte de l'étude du 30/11
- Retenu : l'axe « GTA 6 + streamers + moments cultes » (c'est exactement notre positionnement) ; la méthode (mots-clés d'abord, 3 à 5 hashtags pertinents, rotation) ; #gta6clips et #gta6fr comme niche ; la mise en garde « les vues d'un hashtag ne sont pas un volume de recherche ».
- Corrigé : volumes vidIQ mondiaux (et non France) ; « GTA 6 réaction » en français quasi inexistant (anglais : 14 k par mois en France) ; banque TikTok à 40 hashtags avec doublons (#vicecity ×2, #gamingmoments ×2, #gta6gameplay ×2, #gtamoment / #gtamoments) et « #fou rire » invalide ; deux tableaux TokConnect qui se contredisent (#gta6clips : 22 313 publications sur 30 jours contre 16 184 sur 7 jours) : on ne s'appuie que sur l'ordre de grandeur.
- Écarté : « GTA 6 actualités / nouveautés », #rockstargames, #gta6infos (nos clips ne sont ni de l'actu ni du contenu officiel) ; les 4 rotations A-D de l'étude, remplacées par un choix par genre de clip avec le script.
- Chiffre à garder en tête : vues moyennes par publication = vues du hashtag ÷ publications. #gta6 ≈ 5 500, #gtavi ≈ 4 600, #gta6clips ≈ 4 000 à 4 900, #gta6fr ≈ 3 500, #vicecity ≈ 3 100. Les hashtags de niche ne donnent donc pas plus de vues par publication que les géants : ce sont les 3 premières secondes et le temps regardé qui décident.

## Les bases (tools/hashtags.py contient les mêmes listes)
- Cœur (1 par publication, en alternance) : #gta6 #gtavi
- Niche GTA (1, en rotation) : #gta6clips #gta6fr #gta6gameplay
- Identité streaming FR (1, en rotation) : #twitchfr #streamerfr #twitchclips #clipsfr #gamingfr (seuls #twitchfr et #twitchclips ont un repère chiffré)
- Streamer (1) : #<nom du streamer> (tiré du nom affiché ; jamais un handle deviné)
- Genre (1 à 2) :
  - chaos (poursuite, police, accident, chute) : #gamingfails #gtapolice #gtachase #gtacrash #gtacars
  - drole : #funnygaming #gamingmoments #momentculte #funnyclips #fourire
  - reaction (le streamer découvre, réagit) : #streamerreaction #gamingreaction #reaction #reactionfr
  - decouverte (monde vivant, détails, carte) : #vicecity #leonida #gamingmoments #openworld
- Sujet précis (optionnel, seulement s'il est dans la vidéo) : --specific "#easteregg" ou --theme "#vicecity".
- YouTube (3) : #GTA6 + hashtag anglais du genre (#GTA6FunnyMoments, #GTA6Reaction, #ViceCity) + #<Streamer>.

## Anglais : où et quoi
Ligne d'expressions de la description YouTube, 2 maximum, selon le genre : chaos et drôle « GTA 6 funny moments » ; réaction « GTA 6 streamer reaction » ; découverte « GTA 6 Vice City ». « GTA 6 clips » peut s'ajouter à tous. Jamais plus de 2 expressions, jamais une expression fausse pour le clip.

## Comment choisir (à chaque clip)
1. Classer le clip : chaos | drole | reaction | decouverte.
2. Lancer : `python3 tools/hashtags.py --genre <genre> --streamer "<Nom affiché>" [--theme "#vicecity"] [--specific "#easteregg"]`. La sortie donne les 5 hashtags TikTok et les 3 hashtags YouTube, déjà contrôlés. Le décalage de rotation = nombre de clips de published.json.
3. Relire : remplacer un hashtag qui ne colle pas au clip, puis relancer.
4. Enregistrer dans published.json, pour chaque clip : "genre" et "hashtags" ({"tiktok": "...", "youtube": "..."}).

## Mesure (pour recentrer et percer dans la niche)
- Bilan dans l'onglet ANALYSES du HUB, chaque LUNDI : vues moyennes par genre, par hashtag de niche (#gta6clips / #gta6fr / #gta6gameplay), par hashtag d'identité et par streamer, TikTok et YouTube séparés. Conclure seulement à partir de 6 clips par groupe. Retirer un hashtag servi au moins 6 fois et resté sous 60 % de la moyenne générale ; le garder plus souvent s'il reste au-dessus de 130 %. Écrire la décision (garder / retirer / tester) dans l'analyse, jamais de chiffre inventé. Un seul changement à la fois.
- Premier vrai bilan attendu vers le 14/12 (avec 6 publications par groupe).
- À faire UNE FOIS par Mathieu dans les applis (les tâches n'y ont pas accès) : mettre « GTA 6 » et « clips de streamers » dans la description de la chaîne YouTube et la bio TikTok ; le nom TikTok « Partners in Vice | GTA 6 🌴 » est déjà bien placé.
