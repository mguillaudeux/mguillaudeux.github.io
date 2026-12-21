# Carnet de terrain

> La direction artistique du carnet de Morgan Guillaudeux (`mguillaudeux.github.io`) et de la bannière de son profil GitHub : un carnet d'explorateur qui a beaucoup voyagé, tenu proprement par quelqu'un qui aime expliquer ce qu'il a trouvé.

![Planche de la DA Carnet de terrain](planche-carnet-de-terrain.png)

## Le manifeste

**L'idée.** Un explorateur rentre d'expédition et pose son carnet sur la table à cartes. Le carnet a pris la pluie, le sel et la poussière : ses coins sont patinés, quelques fiches tiennent au scotch, le papier a jauni. Mais ce qui est écrit dedans est net, parce que son auteur veut qu'on le comprenne. La DA tient entre ces deux pôles : **l'objet a vécu, le contenu est soigné**. L'usure appartient au support, jamais au texte.

**L'espace.** La page est un papier quadrillé (une grille de 24 px, très pâle) avec une marge tracée à l'encre rouille. Tout se range de part et d'autre de cette ligne. À gauche, dans la marge, ce que l'explorateur note en passant : l'étiquette de la section, une année, une date, un lieu. À droite, le contenu. Les sections respirent beaucoup (de 56 à 96 px entre elles). La densité ne vient que des listes : publications, escales, expéditions, posées en lignes régulières comme les entrées d'un journal de bord.

**La matière.** Le papier a du grain (un bruit fractal très léger) et ses bords brunissent un peu (un vignetage chaud). Le collage est rare et réservé à deux endroits : **la couverture** (le polaroid scotché) et **les spécimens** (les fiches de croquis). Tout le reste est écrit directement sur la page. Les fiches et le scotch sont légèrement de travers, comme posés à la main. Les illustrations sont des croquis à l'encre, en noir et blanc, sur papier ancien. Les courbes de niveau de la couverture rappellent une carte marine.

**La couleur.** Elle est rare et chaque couleur garde le même sens partout. *L'encre bleu-noir* porte le texte. *Le bleu marine* est la main de l'explorateur : ce qu'il écrit à la plume (notes manuscrites, devise, signature, années) et ce qu'on peut suivre (les liens). *La rouille* est le registre : ce qui est tracé, daté, consigné (la ligne de marge, les dates des escales, les intitulés des faits, les tampons « co-auteur »). *Le crayon* sert aux annotations secondaires : étiquettes de marge, noms latins, revues, lieux. Il n'y a pas de couleur d'alerte : le carnet ne signale aucun danger.

**L'échelle et le rythme.** Beaucoup de petites marques régulières (les carreaux, les losanges des escales, les entrées alignées) et quelques gestes amples : le nom en très grand sur la couverture, le polaroid, une lettrine, une signature en bas de page. Les inclinaisons restent petites et variées, pour qu'on sente la main sans que la page penche.

**La typographie.** Quatre polices Google Fonts sous licence OFL, chacune avec un seul rôle (voir le tableau plus bas). Le titrage à l'ancienne d'IM Fell English donne l'âge du carnet. Alegreya reste lisible pour le texte courant. Les petites capitales d'Alegreya SC font les étiquettes. Caveat est l'écriture de l'explorateur, et il ne l'utilise que pour des notes brèves.

**La hiérarchie.** D'abord la forme d'ensemble : un carnet sur une table, un nom, un visage. Puis les relations : ce qui est dans la marge et ce qui est dans la page, les expéditions avant la présentation, les publications et les escales comme un journal daté. Enfin le détail : une revue, une date, une blague dans un nom latin.

## Application

### Couleurs (variables CSS sur `:root`, dans `index.html`)

| Variable | Clair | Sombre (à appliquer) | Sens |
| --- | --- | --- | --- |
| `--desk` table à cartes | `#1c2427` | `#0f1416` | le fond hors du carnet |
| `--desk-ink` | `#d8cdb4` | `#cfc4ab` | texte posé sur la table (barre du haut, colophon) |
| `--paper` page | `#efe5cf` | `#232a2c` | la page du carnet |
| `--card` fiche | `#f7f0df` | `#2b3336` | fiches collées, un ton plus clair |
| `--ink` encre bleu-noir | `#1d2b30` | `#ece3cf` | texte courant et titres |
| `--pencil` crayon | `#6a6253` | `#a99f8b` | annotations secondaires |
| `--sea` bleu marine | `#1f5566` | `#86b9c9` | la main de l'explorateur, les liens |
| `--rust` rouille | `#a4461f` | `#e3946c` | le registre : marge, dates, tampons |
| `--grid` carreaux | `rgba(31, 85, 102, 0.075)` | `rgba(134, 185, 201, 0.07)` | la grille de 24 px |
| `--margin-line` | `rgba(164, 70, 31, 0.55)` | `rgba(227, 148, 108, 0.45)` | la ligne de marge |
| `--tape` scotch | `rgba(222, 206, 160, 0.78)` | `rgba(200, 184, 140, 0.55)` | scotch des fiches et du polaroid |

Contraste (WCAG) sur la page, au plus bas : crayon 4,8:1 et rouille 4,8:1 en clair, crayon 4,9:1 sur fiche en sombre. Tout passe le niveau AA.

Le mode sombre est une **nuit de bivouac** : la page devient ardoise, les encres s'éclaircissent sans changer de sens. Il n'est pas encore appliqué (voir « Écarts connus »).

### Polices

| Police | Rôle | Où |
| --- | --- | --- |
| IM Fell English | titrage d'époque | nom de couverture, titres de section, noms des expéditions et des spécimens, années, lettrine, noms latins (en italique) |
| Alegreya | texte courant | paragraphes, titres d'articles et de conférences (en gras), revues et lieux (en italique) |
| Alegreya SC | étiquettes | choix de langue, coordonnées, intitulés des faits, dates des escales, tampons, boutons |
| Caveat | l'écriture de l'explorateur | étiquettes de marge, devise, légende du polaroid, lieux des expéditions, notes, signature |

Les chiffres sont en style ancien (`font-variant-numeric: oldstyle-nums`).

### Composants

- **L'étiquette de marge** : Caveat, crayon, inclinée de −3°, alignée à droite contre la ligne de marge. Une par section, deux ou trois mots.
- **Le titre de section** : IM Fell English, souligné d'un trait de plume bleu marine (une courbe SVG, jamais un trait droit).
- **La ligne de journal** (expéditions, publications, escales) : dans la marge, l'année, la date ou le lieu ; dans la page, le titre, une ligne de méta en italique crayon, une ou deux phrases.
- **Le tampon** : petites capitales rouille, cadre de 1,4 px, incliné de −2°, posé à la suite de la méta. Il ne dit qu'un statut (« premier auteur », « co-auteur »).
- **Le jalon d'escale** : un losange bleu marine sur la ligne de marge, plein pour la plus récente, vide pour les autres.
- **La fiche de spécimen** : carton clair, croquis à l'encre, scotch en haut, un lieu manuscrit, un nom, un nom latin inventé, deux phrases. Inclinaisons de −0,8° à +0,9°.
- **Le polaroid** : seule photo du carnet, carrée, légèrement sépia, inclinée de 3°, avec une légende manuscrite.
- **La carte des expéditions** : une carte marine à la plume, dessinée directement sur la page (fond transparent, pas de fiche). Rennes est le port d'attache, chaque projet est une île dont la forme raconte le sujet. La rouille n'y marque que l'exception (le phoque démasqué, le trajet des antipodes). Masquée sous 600 px, où elle deviendrait illisible. Elle est générée par `docs/da/carte/carte.py` (version page : `fr transparent <sortie> web`), qui suit la philosophie `docs/da/carte/hydrographie-tendre.md`. Un nouveau projet publié devient une nouvelle île.

### Échelle des inclinaisons

| Élément | Angle |
| --- | --- |
| fiches de spécimen | de −0,8° à +0,9° |
| tampons | −2° |
| étiquettes de marge | −3° |
| scotch | de −4° à +4° |
| polaroid | 3° |
| signature | −4° |

## Règles

- **L'usure reste au support.** Grain, vignetage, scotch, inclinaisons : oui. Taches de café, déchirures, bords brûlés, texte effacé ou « vieilli » : non. On doit pouvoir tout lire du premier coup.
- **Le collage reste à deux endroits**, la couverture et les spécimens. Une nouvelle section s'écrit sur la page, en lignes de journal.
- **Une couleur, un sens.** Le bleu marine n'annonce jamais une date, la rouille n'est jamais un lien.
- **Les notes manuscrites sont brèves** : quelques mots dans la marge, deux lignes au plus sur ordinateur dans la page.
- **Les noms latins restent aux spécimens**, où ils sont des blagues. On n'en met pas sur le travail sérieux.
- **Pas d'emoji décoratif.** Seule exception : les deux de la devise (🔭 🥷), repris du profil GitHub.
- **Les croquis sont originaux ou sous licence libre**, sans personnage protégé ni logo. Un sujet sous licence (un Pokémon, un film) se nomme dans le texte, il ne se dessine pas.
- **Mobile d'abord** : sous 820 px, la ligne de marge se rapproche du bord et les étiquettes de marge passent au-dessus du contenu. Jamais de défilement horizontal.

## Écarts connus

- **Pas de mode sombre.** Les valeurs sont prêtes ci-dessus ; il faut aussi adapter le grain, le vignetage et le scotch.
- **La phrase d'intro des expéditions** tient en deux lignes sur ordinateur mais en cinq sur mobile, ce qui dépasse la règle des notes brèves.
- **Les polices se chargent depuis Google Fonts.** C'est accepté pour ce carnet, qui ne traite pas de vie privée. Le jour où on veut s'en passer, on les auto-héberge comme sur *Re-identify me!*.
