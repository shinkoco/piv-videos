# Sources — nouvel axe « actu & trailers jeux vidéo » (projet, 26/12/2026)
Statut : TEST. La tâche de 6 h n'est PAS encore passée sur cet axe (nom de chaîne à choisir en dernier).

## Où trouver les sujets (la tâche, chaque matin, WebSearch)
- Nouveaux trailers et annonces des dernières 48 h : chaînes YouTube officielles des éditeurs et des événements (PlayStation, Xbox, Nintendo, The Game Awards, IGN, Rockstar, Ubisoft, CD PROJEKT RED, Capcom, Square Enix, Bandai Namco…).
- Calendrier des sorties (comptes à rebours, « ça sort cette semaine ») : jeuxvideo.com/jeux/attendus, Dexerto (calendrier 2027), Millenium.
- Rendez-vous à suivre : Nintendo Direct, State of Play, Xbox Showcase, Summer Game Fest, Gamescom, The Game Awards.

## Téléchargement (Mac, REPLIK-sources.command)
- La tâche écrit dans sources/todo.txt : `id | lien YouTube du trailer officiel | début | fin` (ou `ytsearch1:<titre exact>` si le lien n'est pas trouvé).
- Contrôle des vues (check_views.py) : trailer de moins de 48 h et déjà très vu ; préfixe `nocheck_` = test sans contrôle.
- Uniquement des trailers OFFICIELS (éditeur / événement), jamais la vidéo d'un autre créateur.

## Formats
1. Trailer (turquoise) : dès qu'un trailer sort, 20-40 s, infos sortie/plateformes en texte.
2. Compte à rebours (orange/rose) : jeux très attendus, « IL RESTE X JOURS ».
3. Prochaines sorties (violet) : récap hebdo de 3 jeux.
Habillage : visuals/v6/options_levelup.png (centré, pixel art, halos, dégradés).
