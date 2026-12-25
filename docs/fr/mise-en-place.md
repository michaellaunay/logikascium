---
titre: "CF Mise en place"
type: mise-en-place
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-24
metadata_verifiees: false
---
# Mise en place

Ce fichier dit comment cette spécification est rangée, comment on la contrôle, comment on la fait contre-lire, et ce qu'il faudra installer pour réaliser. Rien de ce qu'il propose pour la suite n'a été créé.

## Ce qui existe

```text
docs/
├── Makefile                    make controle : les sept contrôles
├── scripts/
│   ├── suivi_glossaire.py      fabrique fr/analyse/suivi.md
│   ├── crud.py                 fabrique fr/analyse/crud.md
│   ├── croquis_svg.js          trace les croquis, vérifie qu'aucun texte ne déborde
│   ├── verifier.py             en-têtes, liens, numéros, tableaux, caractères : ce qui est écrit, et ce qui s'affiche
│   ├── eprouver_verifier.py    fausse cent soixante et onze fois une copie : un contrôle doit refuser chacune ; la retouche vingt fois : ils doivent l'accepter
│   ├── lecture.py              fait lire le Markdown par un lecteur de Markdown, pour verifier.py, ordres_de_passage.py et deux_langues.py
│   ├── ordres_de_passage.py    deux commandes qui se croisent : recalcule le tableau de la décision D04
│   ├── sceller_journal.py      make journal : garde l'empreinte du chapeau et des entrées du journal qui n'en ont pas encore, à la suite, sans combler un trou
│   └── deux_langues.py         les deux copies d'une note, française et anglaise : recompte les nombres de l'hypothèse H121, et refait son choix
└── fr/
    ├── README.md               par où commencer
    ├── brief.md                la demande, mot pour mot ; ne se modifie pas
    ├── etat-des-lieux.md       ce qui a été mesuré dans l'existant
    ├── elicitation/
    │   ├── journal.md          questions, réponses, dates ; on y ajoute, on n'y réécrit pas
    │   ├── journal.sha256      l'empreinte du chapeau du journal, puis de chaque entrée ; une ligne s'ajoute à la fin, aucune ne change
    │   ├── besoin.md           le besoin reformulé
    │   └── hypotheses.md       ce qui a été supposé, à trancher
    ├── analyse/
    │   ├── analyse.md          acteurs, cas d'utilisation, liste des scénarios
    │   ├── glossaire.md
    │   ├── scenarios/          un fichier par scénario
    │   ├── mots-courants.txt   mots relus et jugés ordinaires
    │   ├── suivi.md            FABRIQUÉ : glossaire × scénarios
    │   ├── qqoqcp/             une fiche par scénario
    │   ├── objets.md           les objets et ce qu'ils portent
    │   ├── crud.md             FABRIQUÉ : objets × scénarios
    │   ├── controles.md        ce que les tableaux ont montré, et ce qui en a été fait
    │   └── croquis/            une description, un dessin et une image par écran
    ├── decisions/              une fiche courte par décision proposée
    ├── recette.md              un essai par scénario
    ├── lots.md                 l'ordre de réalisation
    ├── mise-en-place.md        ce fichier
    └── contre-lecture/         les rapports des contre-lecteurs
```

## Ce qui s'écarte de la méthode, et pourquoi

La première version de ce tableau avait trois lignes, toutes de rangement. La [contre-lecture](contre-lecture/README.md) en a trouvé d'autres, moins flatteuses. Les voici toutes.

| La méthode prévoit | Ici | Pourquoi, et ce qu'il reste à faire |
| --- | --- | --- |
| `docs/brief.md`, `docs/analyse/…` | `docs/fr/brief.md`, `docs/fr/analyse/…` | La demande était de ranger la spécification dans `docs/fr/`. Un dossier `docs/en/` pourra suivre : les programmes prennent le dossier de langue en paramètre. Leurs mots-clés (« Étapes du scénario », « Variantes », « Se reconnaît à ») et les textes qu'ils fabriquent sont en français : ils seront à traduire ce jour-là |
| `scripts/` et `Makefile` à la racine | `docs/scripts/` et `docs/Makefile` | La racine de ce dépôt est le site publié (hypothèse H46) |
| `AGENTS.md` et `CLAUDE.md` à la racine | Proposés ci-dessous, pas créés | Ce sont des consignes, donc une décision du porteur du projet |
| Une élicitation menée jusqu'à son critère d'arrêt, sans que l'analyste propose de solution | Deux séries, six questions, posées sous forme de choix ; puis neuf réponses écrites, le 22 décembre 2026 : aux huit questions étoilées, et à la neuvième ; puis quinze autres, le 23, aux questions 10 à 23 et 25 ; puis, le 24, une déclaration sur les statuts de ses notes, qui n'est pas une réponse. Le reste est devenu 139 hypothèses, dont vingt-neuf ont reçu une réponse : la portée de l'une, H01, attend la question 28 ; une autre, H107, a reçu une réponse que le coffre contredit ; et deux, H40 et H80, sont gardées selon la lecture que l'agent fait de la leur | L'agent a préféré avancer sur des réponses par défaut plutôt que multiplier les questions. **À faire** : une suite à ces séries. D'abord la question 28, sur ce qui fait un brouillon : rien n'est mis en service avant sa réponse, même si les deux lectures donnent les mêmes copies depuis la publication du 24 décembre 2026. Puis les questions 29 à 45, qui soumettent au porteur du projet ce que l'agent a lu dans ses réponses, et ce que la neuvième, la dixième et la onzième contre-lecture y ont trouvé d'ouvert : la dixième a fait reprendre les questions 36 et 37 avant qu'elles soient tranchées, et écrire la 38 ; les 39, 40 et 41 viennent des réponses du 23 ; la onzième les a fait reprendre, avec la 38, et écrire les 42 à 45, dont la 42 est due dans le lot 0. Ensuite celles qui attendent encore parmi les quatorze que les rapports de Codex ont ajoutées au [besoin](elicitation/besoin.md), de la 14 à la 27 : la 21, toujours posée, la 24, la 26 et la 27 ; la question 26 a été complétée après le sixième, puis après le septième, et reprise après le huitième, qui a aussi fait naître la 27 ; la 24 a été réécrite après le neuvième, et complétée après le dixième ([journal](elicitation/journal.md), entrées 7 à 22) |
| L'humain vérifie trois termes du glossaire à la main, et coche les fusions de synonymes avant que l'agent les applique | L'agent a dressé les listes et les a appliquées lui-même | Personne n'était là pour cocher. **À faire** : relire le tableau des synonymes et celui des mots à deux sens du [glossaire](analyse/glossaire.md), et trois termes au choix dans le [tableau de suivi](analyse/suivi.md) |
| Un contre-lecteur d'un autre modèle que l'auteur | Le 16 décembre 2026, trois contre-lecteurs de la même famille que l'auteur, en lecture seule. Le 17, un autre modèle, Codex, à qui le porteur du projet a confié la spécification enregistrée ; le soir même, le même, sur la reprise ; le 18 au soir, le même encore, sur la seconde reprise ; le 19 au matin, sur la troisième ; le 19 en fin de matinée, sur la quatrième ; le 21, sur la cinquième, puis sur la sixième ; le 22, sur la septième ; le 23, sur la huitième, et sur ce que les réponses du porteur du projet avaient fait reprendre ; le 23 encore, sur la neuvième | Sa première lecture a trouvé ce que les trois autres n'avaient pas vu : deux enchaînements qui remettaient en ligne un texte retiré. Sa seconde en a trouvé deux autres, dans ce que la reprise venait d'écrire. Sa troisième a trouvé un état de départ que le modèle des ordres de passage ne regardait pas, et un intervalle dans la mise en service. Sa quatrième a trouvé, sur un seul poste, un envoi dit échoué qui pouvait aboutir après un retrait, et un site sans réglage du périmètre pris pour un site qui n'a pas encore ouvert. Sa cinquième a trouvé, dans la fermeture que la reprise venait d'écrire, un refus pris pour la preuve qu'un envoi ne pouvait plus aboutir, et un envoi parti d'un autre état que celui que le poste avait noté. Sa sixième a trouvé, dans les gestes de reprise que cette fermeture demandait à l'auteur, une mise de côté qui pouvait emporter un travail plus ancien, deux écritures dont l'ordre préparait le retour d'une copie retirée, et une branche des notes qui pouvait revenir à un état qu'elle avait déjà porté, où un envoi dit sans suite aboutissait. Sa septième a trouvé, dans les gestes qui remplaçaient ces mises de côté, une mise à jour de l'exemplaire qui changeait ce que l'auteur avait préparé pour son prochain enregistrement ; et, sans aucun envoi en suspens, une lecture en retard du dépôt public qui faisait refaire la copie d'une note retirée. Sa huitième a trouvé, dans la comparaison que cette reprise venait d'écrire, un fichier de l'auteur que Git ne suit pas et que la mise à jour de l'exemplaire effaçait quand même ; et, dans la mémoire que le poste venait de recevoir, une publication d'avant cette mémoire qui, relue en retard, était crue, ramenait la copie d'une note retirée, puis faisait refuser les lectures justes. Sa neuvième a trouvé, dans ce que l'agent avait tiré des réponses du porteur du projet : une règle de dossier que la réponse sur les brouillons ne dit pas, et qui laissait copier 57 notes au statut `brouillon` et leurs traductions ; un effacement que la chaîne de publication ne fait pas, quand la réponse sur la note sensible s'en remet à elle ; et une traduction corrigée à la main, comme le mode d'emploi du coffre le dit, que le poste ne croyait pas. Sa dixième a trouvé, dans cette neuvième reprise : un passage ôté d'une note qui reste publique, que sa traduction gardait en ligne après une mise à jour réussie, quand la question posée au porteur du projet le disait traité comme un retrait ; une correction de traduction que la mémoire de l'outillage pouvait remplacer par la version d'avant ; une seconde vérification du lecteur de notes qui relisait la publication qu'on venait de lui remettre ; une tentative d'envoi ancienne, relue en retard, qui passait avant une publication acceptée depuis ; et un conflit réglé à la main, dans un second exemplaire, où un réglage de Git écartait sans un mot ce que l'auteur avait enregistré. Sa onzième, faite avec la seizième demande, a trouvé, dans ce que les quinze réponses du 23 décembre 2026 avaient fait écrire : une adresse anglaise qui pouvait conduire à la traduction d'une autre note ; une image qu'une copie gardée montrait encore après le retrait de sa note ; un essai du site servi tel quel qui n'attendait pas la disparition des pages de cette spécification ; un lien d'une copie gardée qui menait à une autre note que celle qu'il annonçait ; et un bandeau qui taisait ce que la page savait. **À faire** : faire contre-lire ce que le dixième rapport a fait réécrire, avec la quinzième demande ci-dessous, qui n'a pas servi ; puis ce que le onzième a fait reprendre, avec la dix-septième |
| Des enregistrements petits, sur une branche, jamais sur la branche principale | La spécification a été enregistrée en une fois, le 17 décembre 2026, sur la branche `spec/copies-froides`, sans envoi. Les corrections de la seconde contre-lecture ont été enregistrées à part, le même jour et toujours sans envoi, en deux fois : le rapport du contre-lecteur, tel qu'il l'a rendu, puis la spécification reprise et ses programmes de contrôle. La règle vaut pour son second rapport et pour ce qu'il a fait reprendre, le 18, puis pour le troisième et le quatrième, traités le 19. Ce jour-là, la branche a été fusionnée dans la branche principale, et l'une et l'autre envoyées, par le porteur du projet ou à sa demande. La règle vaut encore pour le cinquième rapport, traité le 20, pour le sixième, traité le 21, pour le septième et pour le huitième, traités le 22, pour le neuvième et le dixième, traités le 23, et pour le onzième, traité le 24, sur la même branche | L'enregistrement n'a été demandé qu'une fois le travail fini. Les étapes ne sont donc pas dans l'historique du dépôt : elles sont dans le [journal](elicitation/journal.md), dans les [contrôles](analyse/controles.md) et dans la [contre-lecture](contre-lecture/README.md). La branche principale est celle que l'hébergeur sert : la spécification est en ligne depuis le 19 décembre 2026 (« Ce que l'hébergeur fait de ce dossier », plus bas). **À faire** par le porteur du projet : relire |
| Chaque fichier écrit par un agent porte `metadata_verifiees: false` jusqu'à ce qu'un humain l'ait relu | C'est le cas de tous | Aucun n'a été relu : c'est l'état normal d'une proposition |
| Le gabarit des scénarios est dans `analyse.md` | Il y est | Il manquait dans la première version |

## Contrôler

Depuis le dossier `docs/` :

| Commande | Ce qu'elle fait | Quand |
| --- | --- | --- |
| `make suivi` | Refait le tableau glossaire × scénarios | Après toute retouche d'un scénario ou du glossaire |
| `make crud` | Refait la matrice objets × scénarios ; s'arrête en erreur si une lettre cite une étape absente | Après toute retouche d'un scénario ou des objets |
| `make croquis` | Retrace les images des croquis ; s'arrête en erreur si un texte déborde de son cadre | Après toute retouche d'un croquis |
| `make verifier` | En-têtes lisibles, liens entre fichiers, numéros d'hypothèses, de décisions, de scénarios et d'essais ; une recette qui n'est pas vide ; un essai par scénario et un scénario par essai, une fiche par scénario et un scénario par fiche ; une seule ligne par essai, entière, sans cellule vide, dans le tableau prévu pour elle ; pas d'hypothèse vidée de son texte, ni sortie de son tableau ; des numéros écrits d'une seule façon ; chaque essai dans un lot, et un seul ; un plan des lots qui se tient : un lot, une démonstration ; un scénario, un lot ; un essai dans le lot de son scénario, ou dans celui que nomme la colonne « Quand » de la recette ; pas de décision ni de scénario en double ; l'index des fiches QQOQCP, recompté dans les fiches, et dont chaque ligne mène à la fiche qu'elle nomme ; caractères que l'outil de l'hébergeur prendrait pour des instructions ; un type, un numéro, un titre et un nom de fichier qui s'accordent, pour chaque décision, chaque scénario, chaque fiche et chaque croquis, sous un seul titre de premier niveau ; un en-tête qui n'écrit aucune clé deux fois, et où un numéro est un nombre entier. **Depuis le 21 décembre 2026, le Markdown est lu par un lecteur de Markdown, et jugé sur ce qu'il affiche.** Un titre, un tableau, une cellule, un lien sont ceux qui s'affichent : un tableau mis dans un bloc de code, en retrait, ou sous une ligne de tirets qui n'a pas la largeur de ses titres, n'en est pas un ; une ligne a autant de cellules que son tableau a de colonnes, dans tous les fichiers ; une cellule ne compte que pour ce qu'elle montre, ni pour la cible ni pour le titre d'un lien. Un identifiant, lui, se lit tel qu'il est écrit, sans gras ni lien. Un lien mène à un fichier qui existe et, s'il vise un titre, à un titre que ce fichier porte ; il a une cible, et s'affiche en lien. Un renvoi se lit jusqu'au bout de ses chiffres, dans ce qui est écrit comme dans ce qui s'affiche. Rien n'est caché ni déguisé : ni balise ni commentaire HTML hors du code ; ni espace insécable, ni caractère qui ne se voit pas, ni lettre d'un autre alphabet, ni chiffre d'une autre écriture, écrits tels quels ou par leur code ; ni, hors du code, une écriture que GitHub ou le site lisent autrement que du texte, comme le tilde qui barre. Un tableau se reconnaît à ses titres : qui renomme une colonne la renomme aussi dans le programme. **Depuis le 22 décembre 2026**, une image ne tient lieu de texte ni dans une cellule ni dans un titre, et ce qu'elle nomme ne compte pas pour ce qui s'affiche ; une ligne de tableau ne s'écrit ni dans une citation ni dans une liste ; un lien du dépôt ne pose pas de question à un fichier, ne vise un titre que par un croisillon écrit tel quel, et ne se termine par une barre que s'il mène à un dossier ; les colonnes que les programmes interprètent, « Quand » et « Qui » de la recette, « Essais » et « Scénarios » des lots, ne s'écrivent qu'en texte seul, d'une des façons prévues ; et deux écritures de plus sont refusées hors du code, parce que GitHub les lit autrement que du texte : une case à cocher en tête de puce, et deux signes dollar dans un même paragraphe. **Depuis la huitième contre-lecture, le même jour**, le chemin d'un lien se lit segment par segment, comme une adresse : un point final annonce un dossier, comme une barre finale, et une barre oblique écrite par son code est refusée ; la cible d'une image est un fichier d'image ; un lot ne cite pas deux fois le même essai, ni le même scénario ; et une ligne qui s'affiche avec une barre verticale en tête est cherchée dans ce que le lecteur affiche, et plus seulement dans le fichier. **Depuis la neuvième contre-lecture, le 23 décembre 2026**, chaque entrée du journal a son empreinte dans `elicitation/journal.sha256` : une entrée changée après coup, une entrée retirée, une entrée sans empreinte sont trois fautes ; une réponse du porteur du projet, donnée après la création du fichier des hypothèses, est citée mot pour mot, après son jour, dans la colonne « Tranché » d'une hypothèse au moins ; et le chemin d'un lien n'écrit pas deux barres obliques de suite. **Depuis la dixième contre-lecture, le même jour**, le fichier des empreintes commence par celle du chapeau du journal, sous le numéro 0, et se suit sans trou ni désordre jusqu'à la dernière entrée ; chaque titre du journal est celui d'une entrée, et chaque morceau finit par sa dernière ligne de texte ; quand le dossier est dans un dépôt Git, aucune empreinte du dernier enregistrement n'a changé, disparu ou bougé ; une réponse se cite en entier, d'un guillemet à l'autre, sous le jour de l'entrée du journal qui la porte, et seulement dans les hypothèses que sa question nomme ; une adresse ne s'écrit pas nue hors du code ; un lien ne vise une partie que d'un fichier dont le contrôle lit les titres ; le chemin d'un lien ne porte aucun caractère de commande ; et ce que la ligne « Fonde » d'une fiche de décision cite est, dans les deux sens, ce que les hypothèses disent peser sur elle : c'est un contrôle né de cette reprise, la comparaison faite à la main ayant trouvé un écart deux fois de suite. **Depuis la onzième contre-lecture, le 24 décembre 2026**, le journal dit, dans un tableau, quelles hypothèses citent chaque réponse, et ce tableau est comparé aux colonnes « Tranché » dans les deux sens ; les mots « Réponse Q… » ne s'écrivent dans une colonne « Tranché » que pour citer, sous la forme lue ; une liste numérotée porte les numéros que le lecteur affiche ; une adresse de courriel ne s'écrit pas nue hors du code ; et un texte de bandeau, où qu'il soit cité, est l'un de ceux des deux tableaux d'états du croquis 02, à la date et à l'heure près | Avant chaque enregistrement |
| `make eprouver` | Fausse cent soixante et onze fois une copie de la spécification, dans un dossier provisoire, et s'assure que `make verifier` refuse chacune, ou `make ordres` pour les huit qui touchent au tableau de la décision D04, ou `make langues` pour les onze qui touchent à l'hypothèse H121 ou à l'essai qui la joue, ou `make journal` pour celle qui retire une empreinte. Elle retouche aussi la copie de vingt façons qui ne sont pas des fautes, et s'assure que les trois premiers programmes les acceptent : un contrôle qui refuserait tout ne prouverait rien non plus. Elle distingue un contrôle qui s'est trompé d'un cas qu'elle n'a pas su préparer, et le dit par deux codes de retour différents. Un contrôle qui ne refuse rien ne prouve rien : le contre-lecteur avait faussé la spécification de trois façons pour son premier rapport, de quatre autres pour le second, de cinq autres pour le troisième, de sept autres pour le quatrième, sans que les contrôles le voient ; de onze autres pour le cinquième, dont huit passaient encore ; de neuf autres pour le sixième, dont sept passaient encore ; de huit autres pour le septième : sept passaient encore, et la huitième n'était arrêtée que parce que le banc d'épreuve ne savait plus préparer deux de ses cas ; de huit autres pour le huitième, qui passaient toutes : sept sont refusées depuis, et la huitième, une alerte de GitHub écrite comme une citation, reste admise, et le banc d'épreuve s'en assure ; de sept autres pour le neuvième, qui passaient toutes : six sont refusées depuis, et la septième, une demande devenue deux dans ce qu'un essai constate, reste admise par les contrôles, c'est le programme de cet essai qui en fait une assertion ; de douze autres pour le dixième : onze passaient, et la douzième arrêtait le vérificateur sur une erreur de programme ; les douze sont refusées depuis, et son témoin, un nombre changé dans ce qu'un essai constate, reste admis pour la même raison. Cinq cas et une retouche admise s'y sont ajoutés le 23 décembre 2026, sans contre-lecture : ils éprouvent le contrôle des réponses citées, étendu ce jour-là aux colonnes « Tranché » qui citent plusieurs réponses. Le 24, pour son onzième rapport, le contre-lecteur l'a faussée de douze autres façons, qui passaient toutes : neuf sont refusées depuis ; trois restent admises, où deux phrases se contredisent d'un fichier à l'autre, ou un essai attend l'inverse de ce qu'il devrait, ce dont aucun programme ne juge. Quatre cas et cinq retouches admises ont été cherchés ensuite, sur les contrôles nouveaux | Après toute retouche du vérificateur ; avant chaque enregistrement |
| `make ordres` | Recalcule, sur un modèle réduit, ce qui arrive quand deux commandes se croisent, et s'arrête en erreur si le tableau de la [décision D04](decisions/D04-mise-a-jour-a-la-publication.md) cite d'autres nombres, d'autres règles ou d'autres titres de colonnes, ou si ce tableau ne s'affiche plus en tableau | Après toute retouche de cette décision ou du modèle ; avant chaque enregistrement |
| `make langues` | Recompte, cas par cas, ce que deviennent les deux copies d'une note, la française et l'anglaise, quand l'une ou l'autre ne peut pas être refaite ; refait le choix final, la paire lue dans un ordre puis dans l'autre ; et s'arrête en erreur si l'hypothèse H121 cite d'autres nombres, les cite ailleurs que dans sa justification, ou garde à égalité une autre copie que celle que l'essai T36 attend ; ou si l'hypothèse dit ce choix deux fois, ou le fait suivre d'autre chose que deux-points, un point ou un point-virgule, ou si l'essai dit son résultat deux fois, ou ailleurs que dans ce que l'on constate | Après toute retouche de cette hypothèse ou de la règle qui départage les deux langues ; avant chaque enregistrement |
| `make controle` | Les sept | Avant chaque enregistrement |
| `make journal` | Garde l'empreinte du chapeau du journal et des entrées qui n'en ont pas encore, dans `fr/elicitation/journal.sha256`. **Elle n'ajoute qu'à la fin** : si une ligne manque au milieu, a changé ou n'est pas à sa place, elle le dit, n'écrit rien, et se termine en erreur (dixième contre-lecture : elle comblait un trou sans rien dire, ce qui laissait retoucher une entrée ancienne et refaire son empreinte). Elle ne change jamais une ligne déjà écrite : une entrée dont l'empreinte est gardée ne se retouche plus sans que `make verifier` le dise, et retirer une ligne à la main se voit dans l'historique du dépôt. Ce n'est pas un contrôle, et `make controle` ne la lance pas : il ne doit rien écrire dans l'élicitation | Quand une entrée du journal est arrêtée, relue en entier, et avant de l'enregistrer |

Il faut Python 3 avec PyYAML et markdown-it-py (paquets `python3-yaml` et `python3-markdown-it`), et Node pour les croquis. markdown-it-py est le lecteur de Markdown auquel `make verifier` et `make ordres` confient la lecture des fichiers depuis le 21 décembre 2026 : sans lui, ils s'arrêtent en le disant. **Cette dépendance est nouvelle, et proposée comme le reste** : la sixième contre-lecture l'a recommandée, après avoir trouvé sept écritures que les programmes d'avant, qui devinaient le Markdown par des motifs, ne prévoyaient pas. La septième en a trouvé sept de plus, que ce lecteur affiche autrement que GitHub, ou que les programmes lisaient là où rien ne s'affiche : le texte de remplacement d'une image, par exemple, tenait lieu de numéro d'essai. Il propose aussi de desserrer les règles sur les caractères, pour permettre une espace typographique dans la prose et une lettre grecque dans un bloc de code. **Ce n'est pas suivi** : la spécification n'emploie ni l'une ni l'autre, et une règle sans exception se vérifie plus sûrement qu'une règle qui en a ; les retouches à accepter que le banc d'épreuve joue désormais sont celles dont la spécification se sert. La huitième laisse ce choix à l'auteur, et montre huit altérations de plus que les sept contrôles acceptaient. Sept tenaient à ce que les programmes lisaient un lien comme un chemin du poste et non comme une adresse, comptaient les essais d'un lot après en avoir ôté les doublons, cherchaient une ligne égarée dans le fichier et non dans ce qui s'affiche, ne regardaient pas ce qu'une image vise, et comparaient les nombres de H121 sans regarder sa décision. La huitième est une alerte de GitHub : elle reste admise, parce que le fichier d'accueil de cette spécification en porte une, que le porteur du projet y a mise. La neuvième en montre sept de plus, et deux d'entre elles touchaient à ce que les contrôles ne regardaient pas du tout : les mots du porteur du projet, dans le journal, et ce que les hypothèses en retiennent. Deux contrôles en sont nés, et une commande, `make journal`. La dixième en montre douze de plus, dont sept touchaient à ces deux contrôles tout neufs : une réponse réduite à un mot, un jour impossible, deux réponses échangées entre deux hypothèses, une empreinte au numéro écrit autrement, des lignes ajoutées sous une entrée, un faux titre d'entrée placé avant la première, et une empreinte retirée puis refaite par `make journal`. Les deux contrôles ont été resserrés, et la commande n'ajoute plus qu'à la fin. **Une ligne a été ajoutée à la main ce jour-là, une fois, en tête du fichier des empreintes** : celle du chapeau, sous le numéro 0, que rien ne gardait ; les dix-neuf autres n'ont pas changé, et `make verifier` le compare désormais au dernier enregistrement du dépôt.

Un tableau fabriqué ne se corrige pas : on corrige le scénario, le glossaire ou le programme, puis on le refait. Ce qu'un tableau a fait changer s'écrit à la main dans [controles.md](analyse/controles.md).

## Consignes proposées pour les agents

À placer à la racine du dépôt si le porteur du projet les retient : `AGENTS.md`, lu par Codex, et `CLAUDE.md`, qui tient en une ligne (`@AGENTS.md`) et que lit Claude Code.

```md
# Consignes pour les agents

Ce dépôt est le site www.logikascium.com. Le projet des copies froides
est spécifié dans docs/fr/. Les huit hypothèses marquées d'une étoile
ont reçu leur réponse le 22 décembre 2026, et vingt autres le 23. Douze
lectures de ces réponses restent à confirmer (H126, puis H128 à H138),
et une hypothèse née depuis (H139) : on ne réalise rien de ce qui en
dépend avant, et aucune copie n'est mise en service avant la réponse à
la question 28.

## Où sont les choses
- Le besoin : docs/fr/elicitation/besoin.md. Le brief ne fait plus foi.
- Les mots : docs/fr/analyse/glossaire.md.
- Les scénarios : docs/fr/analyse/scenarios/, gabarit dans analyse.md.
- Ce qui est proposé pour réaliser : docs/fr/decisions/, docs/fr/lots.md.

## Règles
- N'emploie dans un scénario que des termes du glossaire. Si un terme
  manque, propose-le au glossaire ; ne l'invente pas en passant.
- Quand tu dois supposer quelque chose, écris-le dans
  docs/fr/elicitation/hypotheses.md, avec ce qu'il faudra reprendre
  si l'hypothèse est fausse. Seul le porteur du projet tranche.
- Ne modifie jamais brief.md. Dans journal.md, on ajoute, on ne réécrit pas.
- Quand tu rappelles des questions au porteur du projet, écris le numéro
  de chacune dans son texte (« Question 25 : … »), jamais par une liste
  numérotée, que l'affichage renumérote. Dis lesquelles tu laisses de côté.
- Une réponse du porteur du projet se consigne mot pour mot dans
  journal.md, avec, dans la même entrée, la ligne du tableau qui dit
  quelles hypothèses la citent. Ce que tu en tires au-delà de ses mots se
  dit comme tel, et se soumet par une question du besoin.
- Un texte du bandeau de copie ne s'écrit qu'à un endroit : les tableaux
  du croquis 02. Partout ailleurs, on le cite tel quel.
- suivi.md et crud.md sont fabriqués : modifie le scénario, le glossaire
  ou le programme, pas le tableau.
- Tout fichier que tu écris porte metadata_verifiees: false.
  Seul un humain le passe à true.
- Un scénario, une hypothèse ou une décision qui se révèle faux se
  corrige d'abord dans docs/fr/, ensuite dans le programme.
- Tant que le site n'est pas servi tel quel (fichier .nojekyll, décision
  D11) : dans docs/, n'écris jamais deux accolades ouvrantes de suite, ni
  une accolade ouvrante suivie d'un signe pour cent. L'hébergeur les prend
  pour des instructions, et la mise en ligne de tout le site échoue.
- N'écris rien à la main sous note/ : ce dossier est fabriqué.
- N'enregistre ni n'envoie toi-même le dossier note/ : seule la commande
  make copies POUSSER=1 le fait, après avoir refait les copies (H106).
- Ne lis aucune note du coffre privé. Son outillage (Makefile, programmes,
  schéma des en-têtes) se lit quand une décision en dépend : dis alors
  quel fichier tu as lu. Tout le reste est dans le dépôt public des notes.
- N'envoie rien de ce dépôt à un service extérieur sans qu'on te le demande.
- Écris en français, phrases courtes, sans jargon dans les scénarios.

## Vérifier
- make -C docs controle doit passer sans erreur.
- Une fois le générateur réalisé : make recette.

## Enregistrements
- Messages en français : type(sujet): description à l'infinitif.
- Un lot, une branche. Ne pousse jamais sur main. Laisse un diff à relire.
- Le message d'un enregistrement fait par le générateur de copies ne
  contient que des nombres : jamais le nom ni le chemin d'une note.
```

| Agent | Mode au départ | Écrit dans | Commandes |
| --- | --- | --- | --- |
| Auteur (Claude Code) | Plan, puis écriture avec confirmation | `docs/` pendant l'analyse ; le lot en cours pendant la réalisation | `git status`, `git diff`, `make -C docs controle` |
| Contre-lecteur (Codex) | Lecture seule | Rien : il rend un rapport | Aucune |

## Faire contre-lire

Le contre-lecteur n'a pas assisté à la conversation, et c'est voulu : il juge ce qui est écrit, pas ce qu'on voulait dire. La méthode recommande un autre modèle que celui qui a écrit. Une première contre-lecture a été faite par trois agents de la même famille que l'auteur, chacun sur une partie : leurs rapports, ce qui en a été fait et leurs limites sont dans [contre-lecture/](contre-lecture/README.md). Celle d'un autre modèle a été faite le 17 décembre 2026 : le porteur du projet l'a confiée à Codex, dont le rapport est dans le même dossier. Le soir même, Codex a relu la reprise avec la sixième demande ci-dessous ; son second rapport, traité le 18, est au même endroit. Le 18 au soir, il a relu cette seconde reprise avec la septième demande ; son troisième rapport, traité le 19, y est aussi. Le 19 au matin, il a relu cette troisième reprise avec la huitième demande ; son quatrième rapport, traité le même jour, y est aussi. Le même jour encore, il a relu cette quatrième reprise avec la neuvième demande ; son cinquième rapport, traité le 20, y est aussi. Le 21, il a relu cette cinquième reprise avec la dixième demande ; son sixième rapport, traité le même jour, y est aussi. Le même jour encore, il a relu cette sixième reprise avec la onzième demande ; son septième rapport, traité le 22, y est aussi. Le 22, il a relu cette septième reprise avec la douzième demande ; son huitième rapport, traité le même jour, y est aussi. Le 23, il a relu cette huitième reprise avec la treizième demande, et avec elle ce que les neuf réponses du porteur du projet avaient fait reprendre ; son neuvième rapport, traité le même jour, y est aussi. Le même jour encore, il a relu cette neuvième reprise avec la quatorzième demande ; son dixième rapport, traité le même jour, y est aussi. Le 24, il a relu avec la seizième demande ce que les quinze réponses du 23 décembre 2026 avaient fait reprendre ; son onzième rapport, traité le même jour, y est aussi. **Ce que le dixième rapport a fait réécrire n'a pas été contre-lu pour lui-même : la quinzième demande n'a pas servi. Ce que le onzième a fait reprendre ne l'a pas été non plus.**

Dix-sept demandes prêtes à l'emploi, à donner l'une après l'autre. La sixième a servi à faire relire les corrections de la première contre-lecture de Codex, la septième celles de la seconde, la huitième celles de la troisième, la neuvième celles de la quatrième, la dixième celles de la cinquième, la onzième celles de la sixième, la douzième celles de la septième, la treizième celles de la huitième, avec ce que les réponses du porteur du projet avaient fait reprendre le 22 décembre 2026 : celle sur les brouillons, les sept autres, puis celle sur la note sensible ; la quatorzième a servi pour celles de la neuvième ; la quinzième sert pour celles de la dixième, et n'a pas encore servi ; la seizième a servi pour ce que les quinze réponses du 23 décembre 2026 ont fait reprendre ; la dix-septième sert pour celles de la onzième. La douzième annonce deux remarques non suivies, quand la section qu'elle fait lire en énumère cinq : le contre-lecteur l'a relevé. Elle a servi telle quelle, et reste telle quelle.

```text
Lis docs/fr/brief.md, docs/fr/elicitation/journal.md et besoin.md.
Tu n'as pas assisté à la conversation et c'est voulu.
1. Y a-t-il dans besoin.md une affirmation que le journal ne justifie pas ?
2. Y a-t-il deux réponses du journal qui se contredisent ?
3. Quelles questions aurait posées un référenceur, un juriste soucieux
   de vie privée, un visiteur qui ne lit pas le français ?
Rends une liste, sans rien corriger.
```

```text
Lis docs/fr/analyse/glossaire.md, puis docs/fr/elicitation/journal.md.
Pour chaque entrée, réponds à trois questions :
- la définition emploie-t-elle un terme qui n'est pas lui-même défini ?
- contredit-elle une réponse du journal ?
- deux entrées disent-elles la même chose ?
Rends un tableau : entrée, problème, passage du journal.
```

```text
Lis docs/fr/analyse/. Tu es tour à tour :
- un auteur étourdi, qui publie une note qu'il croyait privée ;
- un visiteur de mauvaise foi, qui veut faire passer une copie périmée
  pour la parole actuelle de l'auteur ;
- un concurrent, qui veut que les moteurs de recherche retiennent autre
  chose que le site.
Pour chaque rôle, cherche comment y parvenir en respectant la lettre des
scénarios. Rends une liste : ce que tu fais, le scénario qui le permet,
le scénario qui devrait l'empêcher et ne le fait pas.
```

```text
Lis docs/fr/decisions/ et docs/fr/etat-des-lieux.md.
Pour chaque fiche :
- quelle option écartée l'a été pour une raison fausse ou non vérifiée ?
- quelle option n'a pas été examinée du tout ?
- quelle conséquence n'est pas écrite ?
- quelle affirmation sur un tiers (GitHub, Google, Bing) faut-il revérifier ?
Rends une liste, fiche par fiche, sans rien corriger.
```

```text
Lis docs/fr/recette.md et docs/fr/analyse/scenarios/.
Pour chaque scénario, cite les étapes qu'aucun essai ne constate.
Pour chaque essai, dis ce qu'un programme faux pourrait faire tout en
le faisant passer. Rends une liste.
```

```text
Lis docs/fr/contre-lecture/rapport-codex.md, puis le tableau « Rapport de
Codex » de docs/fr/contre-lecture/README.md, puis les hypothèses H94 à H105,
les décisions D04, D06 et D12 et les essais T26 à T32 de la recette.
Pour chaque remarque du rapport :
- la correction annoncée est-elle écrite là où le tableau le dit ?
- règle-t-elle le cas, ou seulement l'exemple donné ?
- contredit-elle un scénario, une autre décision ou une réponse du journal ?
Cherche ensuite un troisième enchaînement qui remettrait en ligne un texte
retiré. Rends une liste, sans rien corriger.
```

```text
Lis docs/fr/contre-lecture/rapport-codex-reprise.md, puis la section « Second
rapport de Codex » de docs/fr/contre-lecture/README.md, puis les hypothèses
H106 à H110, la décision D04 (« Le tour », « Quand c'est l'auteur qui
envoie ») et les essais T27, T33 et T34 de la recette.
Pour chaque remarque du rapport :
- la correction annoncée est-elle écrite là où la section le dit ?
- règle-t-elle le cas, ou seulement l'exemple donné ?
- contredit-elle un scénario, une autre décision ou une réponse du journal ?
Lis ensuite docs/scripts/ordres_de_passage.py : le modèle oublie-t-il un pas,
une panne, un troisième acteur ? Cherche enfin un enchaînement qui mette en
ligne une page que le dépôt public ne donne plus, ou qui laisse le site en
retard sans que rien le dise. Rends une liste, sans rien corriger.
```

```text
Lis docs/fr/contre-lecture/rapport-codex-troisieme.md, puis la section
« Troisième rapport de Codex » de docs/fr/contre-lecture/README.md, puis les
hypothèses H111 à H115, la décision D04 (étapes 6 à 8, « Le tour », le tableau
des règles), le scénario 19 et les essais T27, T35 et T36 de la recette.
Pour chaque remarque du rapport :
- la correction annoncée est-elle écrite là où la section le dit ?
- règle-t-elle le cas, ou seulement l'exemple donné ?
- contredit-elle un scénario, une autre décision ou une réponse du journal ?
Lis ensuite docs/scripts/ordres_de_passage.py : le constat fait après l'envoi
tient-il si la commande meurt, si GitHub ne répond pas, si un troisième poste
publie ? Cherche un état de départ, ou un acteur, que le modèle ne regarde pas.
Cherche enfin ce qu'une copie gardée, ou la trace d'un tour interrompu,
laisserait en ligne ou sous silence. Rends une liste, sans rien corriger.
```

```text
Lis docs/fr/contre-lecture/rapport-codex-quatrieme.md, puis la section
« Quatrième rapport de Codex » de docs/fr/contre-lecture/README.md, puis les
hypothèses H116 à H118, la décision D04 (étapes 3, 7, 7 bis et 8, la liste
de ce qui échoue), le croquis 05 (lignes 3, 5, 6 et 13, exemples M et N) et
les essais T37 et T38 de la recette.
Pour chaque remarque du rapport :
- la correction annoncée est-elle écrite là où la section le dit ?
- règle-t-elle le cas, ou seulement l'exemple donné ?
- contredit-elle un scénario, une autre décision ou une réponse du journal ?
L'envoi en suspens repose sur une règle de Git : un envoi non forcé ne vaut
que pour la branche telle que le poste l'a lue. Cherche un enchaînement où
elle ne suffit pas : deux envois en suspens, une trace perdue, une branche
ramenée en arrière, un enregistrement sans changement lui-même sans réponse,
un envoi parti de l'exemplaire de l'auteur et fermé depuis le coffre.
Cherche ce que les quatre conditions d'une copie gardée laissent encore
passer, et ce qu'elles suppriment à tort. Cherche enfin une altération des
fichiers que `make controle` accepte encore. Rends une liste, sans rien
corriger.
```

```text
Lis docs/fr/contre-lecture/rapport-codex-cinquieme.md, puis la section
« Cinquième rapport de Codex » de docs/fr/contre-lecture/README.md, puis les
hypothèses H114 à H121, la décision D04 (la section « Un envoi resté sans
réponse », les étapes 3, 7, 7 bis et 8, « Quand c'est l'auteur qui
envoie »), le croquis 05 (lignes 2, 3, 5, 6 et 13, et les exemples qui les
illustrent) et les essais T33, T36, T37 et T39 à T41 de la recette.
Pour chaque remarque du rapport :
- la correction annoncée est-elle écrite là où la section le dit ?
- règle-t-elle le cas, ou seulement l'exemple donné ?
- contredit-elle un scénario, une autre décision ou une réponse du journal ?
Un envoi n'est plus fermé que par une relecture de la branche, et ne part
que si GitHub annonce l'état que le poste a noté. Cherche un enchaînement où
cela ne suffit pas : une relecture qui dit faux, deux envois partis de deux
états, un contrôle fait au moment d'envoyer que l'on contourne, un auteur
qui reprend son exemplaire autrement que la mise en place le dit.
Rejoue les gestes Git de la section « Quand l'envoi de l'auteur n'a pas
abouti » de docs/fr/mise-en-place.md.
Cherche ce que les cinq conditions d'une copie gardée, et le choix fait pour
les deux langues d'une note, laissent encore passer ou suppriment à tort.
Cherche enfin une altération des fichiers que `make controle` accepte
encore. Rends une liste, sans rien corriger.
```

```text
Lis docs/fr/contre-lecture/rapport-codex-sixieme.md, puis la section
« Sixième rapport de Codex » de docs/fr/contre-lecture/README.md, puis les
hypothèses H106, H115, H116 et H119 à H124, la décision D04 (la section « Un
envoi resté sans réponse », les étapes 3 et 7, « Quand c'est l'auteur qui
envoie »), les décisions D05 et D06, le croquis 05 (lignes 3, 5, 6, 7 et 13)
et les essais T33, T36, T37 et T39 à T42 de la recette.
Pour chaque remarque du rapport :
- la correction annoncée est-elle écrite là où la section le dit ?
- règle-t-elle le cas, ou seulement l'exemple donné ?
- contredit-elle un scénario, une autre décision ou une réponse du journal ?
Rejoue les gestes de la section « Quand l'envoi de l'auteur n'a pas abouti »
de docs/fr/mise-en-place.md. La commande `make copies JETER=1` n'existe pas
encore : ses trois commandes Git sont dans docs/fr/decisions/README.md, à la
ligne « Jeter les copies préparées ». Cherche un état de l'exemplaire où ces
gestes perdent un travail de l'auteur, ou laissent partir une copie retirée.
Un envoi n'est dit sans suite que sur une avance prouvée de la branche, et
aucune des deux branches ne revient à un enregistrement qu'elle a déjà
porté. Cherche un enchaînement où cela ne suffit pas : une preuve lue trop
tôt, un enregistrement refait à l'identique, une réécriture de l'historique
faite à la main, un contrôle de départ qui n'a pas tourné.
Cherche ce qu'une copie retient de ce qu'elle inclut, et ce que le
navigateur en fait quand une lecture échoue.
Lis enfin docs/scripts/lecture.py : les contrôles jugent désormais ce qu'un
lecteur de Markdown affiche. Cherche une écriture qu'il affiche autrement
que GitHub ou que le site, puis une altération des fichiers que
`make controle` accepte encore. Rends une liste, sans rien corriger.
```

```text
Lis docs/fr/contre-lecture/rapport-codex-septieme.md, puis la section
« Septième rapport de Codex » de docs/fr/contre-lecture/README.md, puis les
hypothèses H87, H106, H107, H115, H116, H119, H122, H124 et H125, la
décision D04 (les étapes 3, 7 et 8, « Un envoi resté sans réponse », « Une
lecture en retard », « Quand c'est l'auteur qui envoie »), les décisions
D05, D06 et D08, le croquis 05 (lignes 3, 6 et 13) et les essais T26, T33,
T36, T37 et T40 à T43 de la recette.
Pour chaque remarque du rapport :
- la correction annoncée est-elle écrite là où la section le dit ?
- règle-t-elle le cas, ou seulement l'exemple donné ?
- contredit-elle un scénario, une autre décision ou une réponse du journal ?
Deux remarques ne sont pas suivies : dis si les raisons données tiennent.
Rejoue les gestes de la section « Quand l'envoi de l'auteur n'a pas abouti »
de docs/fr/mise-en-place.md, avec rien de préparé hors de la zone, puis en
enfreignant cette règle. La commande `make copies JETER=1` n'existe pas
encore : ses commandes Git sont dans docs/fr/decisions/README.md. Cherche
un état de l'exemplaire que ses vérifications laissent passer, et où le
geste qu'elle donne perd un travail de l'auteur.
Le poste ne croit plus une lecture qui le ferait revenir en arrière (H125).
Cherche une lecture en retard qu'il croit quand même, une lecture juste
qu'il refuse sans issue, et ce que devient sa mémoire quand une commande
est interrompue entre un envoi accepté et l'écriture qui le retient.
Cherche un envoi que l'ordre de décision de D04 classe de deux façons, et
une fermeture qui ne ferme pas.
Cherche ce que la page montre encore d'une source retirée : un passage
oublié, une réponse arrivée après coup, une traduction écartée.
Lis enfin docs/scripts/lecture.py, verifier.py et deux_langues.py. Cherche
une écriture que le lecteur affiche autrement que GitHub ou que le site, un
cas que deux_langues.py ne compte pas, puis une altération des fichiers que
`make controle` accepte encore. Rends une liste, sans rien corriger.
```

```text
Lis docs/fr/contre-lecture/rapport-codex-huitieme.md, puis la section
« Huitième rapport de Codex » de docs/fr/contre-lecture/README.md, puis les
hypothèses H87, H93, H94, H97, H106, H107, H114, H115, H116, H120, H121,
H122, H124 et H125, la décision D04 (« Un envoi resté sans réponse », « Une
lecture en retard », « Le tour », « Quand c'est l'auteur qui envoie », et
ses options écartées), les décisions D05, D06, D08 et D12, le scénario 19
(étape 8), le croquis 05 (lignes 3, 5 et 6, « La commande qui jette ce qui
a été préparé ») et les essais T12, T26, T33, T36, T37 et T40 à T43 de la
recette.
Pour chaque remarque du rapport :
- la correction annoncée est-elle écrite là où la section le dit ?
- règle-t-elle le cas, ou seulement l'exemple donné ?
- contredit-elle un scénario, une autre décision ou une réponse du journal ?
Cinq propositions ne sont pas suivies telles quelles : dis si les raisons
données tiennent.
Le geste de mise à jour de l'exemplaire de l'auteur a changé : c'est une
fusion, sans mise de côté (H122, section « Quand l'envoi de l'auteur n'a
pas abouti » de docs/fr/mise-en-place.md). La commande `make copies
JETER=1` n'existe pas encore : ses commandes Git sont dans
docs/fr/decisions/README.md. Rejoue-les. Cherche un état de l'exemplaire
que ses vérifications laissent passer, et où le geste qu'elle donne perd
un travail de l'auteur, que Git le suive ou non, ou change ce qu'il avait
préparé. Cherche un réglage de Git, chez l'auteur, qui change l'effet du
geste. Dis ce que la fusion coûte que la spécification ne dit pas
(docs/fr/elicitation/besoin.md, question 27).
Pour le dépôt public, le poste ne croit plus que ce qu'il a publié (H125).
Cherche une lecture qu'il croit à tort, une suite de commandes après
laquelle il ne peut plus rien publier ni mettre à jour, et ce que devient
sa mémoire quand une commande est interrompue à n'importe quel endroit.
Cherche une réécriture du site qu'il admet deux fois, ou qu'il refuse
d'admettre sans issue.
Cherche une copie créée, refaite ou supprimée pendant qu'un envoi des
notes attend sa réponse.
Cherche un envoi que l'ordre de décision de D04 classe de deux façons, et
un programme lancé par la commande qui ne tient pas le verrou.
Cherche ce que la page montre encore d'une source retirée, déplacée ou
remplacée, et deux vérifications qui écrivent dans la même page.
Depuis ce rapport, le porteur du projet a répondu à la première question
ouverte : un brouillon ne doit jamais être publié (journal, entrées 16 et
18 ; H01, H98, H126 et H127 ; décisions D03, D07 et D12 ; scénarios 14 et
19 ; essais T5, T18, R08, R14, R19 et T44 ; état des lieux, sections 9 et
11). L'analyse a d'abord lu « brouillon » comme un statut ; le même jour,
elle l'a relu comme un fichier rangé sous un dossier brouillons, d'après ce
que fait la chaîne de publication. Cherche un endroit resté à la première
lecture : une note au statut de brouillon dite sans copie, un statut à
revoir, une demande faite au coffre. Cherche un endroit où le garde-fou de
publication est écrit sans la condition du dossier, un nombre de notes ou
de copies que l'une des deux lectures a rendu faux, et ce que la lecture
faite de la réponse lui fait dire qu'elle ne dit pas.
Le même jour, il a répondu aux sept autres questions étoilées (journal,
entrée 17 ; H04, H09, H15, H16, H26, H28 et H35, puis H128 à H133 ;
décisions D01, D02, D04, D06, D08, D09, D10 et D12 ; scénarios 6, 10 et
16 ; croquis 02 et 06 ; essais T44, T36, R06, R08, R09 et R11 ; état des
lieux, section 10). Pour chaque réponse, compare ses mots à ce que
l'hypothèse lui fait dire : cherche ce qui y est ajouté, et ce qui en
est laissé de côté. Cherche une adresse bâtie comme celle d'une copie
qui n'aboutit ni à la copie ni à la note, un aller et retour entre la
page introuvable et le lecteur de notes, et un nom de fichier non
vérifié écrit dans une page ou dans une adresse. Cherche un endroit où
le bandeau d'une note remplacée donne encore la date de copie, et ce
que devient son texte pour une note sans date, une note déplacée, une
traduction. Cherche une phrase qui dit encore qu'une traduction ne se
corrige pas à la main, ou qu'une hypothèse étoilée reste à trancher.
Le même jour encore, il a répondu à la question 9 : effacer le texte d'une
note sensible est fait par make publier (journal, entrée 18 ; H87 et H134 ;
décisions D04 et D12 ; scénario 16 ; état des lieux, section 11). Compare
ses mots à ce que H87 et H134 lui font dire. Cherche un endroit qui dit, ou
laisse entendre, que le texte d'une copie supprimée quitte l'historique du
dépôt du site ; un effacement promis que GitHub ne garantit pas ; et ce que
la question 36 du besoin oublie de demander.
Lis enfin docs/scripts/lecture.py, verifier.py et deux_langues.py. Cherche
une écriture que le lecteur affiche autrement que GitHub ou que le site, un
cas que deux_langues.py ne compte pas, puis une altération des fichiers que
`make controle` accepte encore. Rends une liste, sans rien corriger.
```

```text
Lis docs/fr/contre-lecture/rapport-codex-neuvieme.md, puis la section
« Neuvième rapport de Codex » de docs/fr/contre-lecture/README.md, puis les
hypothèses H01, H20, H28, H64, H66, H69, H87, H97, H100, H104, H111, H112,
H116, H120, H122 et H125 à H135, les décisions D02, D04 (« Un envoi resté
sans réponse », « Une lecture en retard », « Le tour »), D06, D08, D09, D10
et D12, les croquis 02, 03, 05 et 06, les questions 24 et 28 à 37 du
besoin, l'état des lieux (section 12), le tableau « Dans le coffre » de
docs/fr/mise-en-place.md et les essais T26, T27, T36, T37 et T41 à T47 de
la recette.
Pour chaque remarque du rapport :
- la correction annoncée est-elle écrite là où la section le dit ?
- règle-t-elle le cas, ou seulement l'exemple donné ?
- contredit-elle un scénario, une autre décision ou une réponse du journal ?
Des propositions ne sont pas suivies telles quelles : dis si les raisons
données tiennent.
Rien n'est mis en service avant la réponse à la question 28 (H126). Cherche
un endroit qui tient encore 316 fichiers ou 314 adresses pour acquis, une
copie promise à une note au statut de brouillon, et un lot qui pourrait
ouvrir le site sans cette réponse.
Le journal (constat C30) dit ce que la chaîne de publication retire de
l'historique du dépôt public, et ce qu'elle y laisse. Cherche une phrase
qui promet encore un effacement, pour le dépôt public ou pour le site, et
ce que la question 36 oublie de demander.
Une traduction corrigée à la main n'atteint sa copie que par une
publication (H135, question 37). Cherche une suite de gestes documentés
après laquelle la copie anglaise garde l'ancien texte sans qu'aucune
commande le dise, et un avis de traduction qui affirme une relecture que
rien n'atteste (H132, question 34).
La page introuvable passe au lecteur de notes ce qu'elle a vérifié (H128).
Cherche ce qu'il affiche sans l'avoir vérifié à son tour, une adresse qui
mène à une autre note que celle qu'elle nomme, et un refus qui nomme la
note.
Le poste garde dans l'exemplaire réservé les états qu'il tient pour acquis
(H125). Cherche un état acquis qu'il ne peut pas comparer, une absence
conclue d'un historique lu en partie, et une première publication qui ne
peut ni aboutir ni être reprise.
Le modèle des ordres de passage a deux règles de plus
(docs/scripts/ordres_de_passage.py, tableau de D04). Refais-les sans lire
le programme, et dis si une fin en retard peut encore n'être dite par
aucune commande.
Le journal est scellé (docs/scripts/sceller_journal.py,
docs/fr/elicitation/journal.sha256). Cherche une retouche d'une entrée
passée, ou de son empreinte, que `make controle` accepte.
Lis enfin docs/scripts/lecture.py, verifier.py et deux_langues.py. Cherche
une écriture que le lecteur affiche autrement que GitHub ou que le site, un
cas que deux_langues.py ne compte pas, puis une altération des fichiers que
`make controle` accepte encore. Rends une liste, sans rien corriger.
```

```text
Lis docs/fr/contre-lecture/rapport-codex-dixieme.md, puis la section
« Dixième rapport de Codex » de docs/fr/contre-lecture/README.md, puis les
hypothèses H09, H20, H103, H111, H114, H120, H122, H125 à H128, H132, H135
et H136, les décisions D02, D04 (« Un envoi resté sans réponse », « Une
lecture en retard », « Le tour »), D05, D08, D10 et D12, le croquis 06, les
questions 24, 27, 30, 34 et 36 à 38 du besoin, le tableau « Dans le coffre »
et la section « Quand l'envoi de l'auteur n'a pas abouti » de
docs/fr/mise-en-place.md, docs/fr/lots.md, et les essais R09, T27, T36,
T37 et T41 à T48 de la recette.
Pour chaque remarque du rapport :
- la correction annoncée est-elle écrite là où la section le dit ?
- règle-t-elle le cas, ou seulement l'exemple donné ?
- contredit-elle un scénario, une autre décision ou une réponse du journal ?
Des propositions ne sont pas suivies telles quelles : dis si les raisons
données tiennent.
Un passage ôté d'une note qui reste publique est traité comme une
correction (H136, question 38). Cherche une page, un fichier ou une
déclaration qui le montre encore après le retrait d'un tour, et une phrase
qui promet qu'une commande constate sa disparition.
Livrer une correction de traduction n'est pas la conserver (H135,
question 37). Cherche une suite de gestes documentés après laquelle une
copie se dit relue sans l'être, ou perd une correction sans qu'aucune
commande le dise.
Le lecteur de notes vérifie de nouveau, sur la publication du moment, ce
que la page introuvable lui remet, et l'adresse qu'elle fabrique garde ce
qu'elle a vérifié (H128, H103). Cherche une adresse rouverte qui mène à
une autre note, un aller et retour sans fin entre les deux pages, et un
compte de demandes qui ne tombe pas juste.
L'ordre de la liste des envois décide (H114, H120, D04). Cherche un arrêt
après lequel l'état acquis recule, une tentative ancienne qui ferme ou
rouvre quelque chose, et ce que devient la règle tant que la chaîne ne
tient pas la liste.
L'exemplaire réservé tient lui-même ses enregistrements ; les comparaisons
ignorent les remplacements de Git, et un fichier de greffes le fait
refuser (H125). Cherche une autre façon, locale au poste, de fausser une
comparaison d'historique.
Le règlement d'un conflit se fait dans un second exemplaire, par un geste
donné (mise en place). Rejoue-le sous d'autres réglages de Git, et cherche
celui qui le fait réussir en écartant un côté.
Le journal est scellé depuis son chapeau, et ses empreintes sont comparées
au dernier enregistrement du dépôt (docs/scripts/sceller_journal.py,
verifier.py). Cherche une retouche du journal ou de ses empreintes que
`make controle` accepte, avant comme après un enregistrement.
Lis enfin docs/scripts/lecture.py, verifier.py et deux_langues.py. Cherche
une écriture que le lecteur affiche autrement que GitHub ou que le site, un
cas que deux_langues.py ne compte pas, puis une altération des fichiers que
`make controle` accepte encore. Rends une liste, sans rien corriger.
```

```text
Lis l'entrée 21 de docs/fr/elicitation/journal.md : quinze réponses du
porteur du projet, du 23 décembre 2026. Puis les hypothèses H08, H11, H14,
H16, H40, H66, H80, H91, H98, H104, H107, H118, H137 et H138, les décisions
D02 (« Un cas réel, que le porteur du projet a choisi de ne pas régler »),
D06, D07, D10 et D11, les croquis 02, 05 et 06, les questions 10 à 25 et
39 à 41 du besoin, l'état des lieux (section 14), le tableau « Dans le
coffre » de docs/fr/mise-en-place.md, docs/fr/lots.md, et les essais T10,
T14, T36, T44 et T45 de la recette.
Pour chaque réponse :
- la colonne « Tranché » la cite-t-elle mot pour mot, sous son jour ?
- ce que l'analyse en tire est-il dans les mots de la réponse ? Sinon,
  est-ce dit, et soumis par une question du besoin ?
- un fichier dit-il encore la règle d'avant ?
Trois réponses reposent sur un fait que l'analyse n'a pas retrouvé : GitHub
réglerait la visite des robots (Q16), choisirait entre deux notes de même
adresse (Q21), et le Makefile du coffre ferait déjà passer les commandes
une par une (Q27). Refais ces trois vérifications sans lire celles de
l'analyse, et dis ce que tu trouves.
Deux notes pour une adresse : une seule la reçoit, celle dont le chemin
vient le premier (H137). Cherche un programme, une page ou un essai qui en
retient une autre ; un choix qui change sans qu'aucune des deux notes ait
changé ; un lien, un sommaire ou une déclaration qui mène à la mauvaise
note ; et ce que devient la traduction de chacune.
Le bandeau a pris une rédaction courte (H138). Cherche un texte de
l'ancienne rédaction resté dans un fichier vivant ou dans un dessin, un
état du bandeau que la nouvelle ne couvre pas, et une phrase de la
spécification qui s'appuie encore sur ce que le bandeau ne dit plus.
Les deux CV restent des liens (Q29), et le site est servi tel quel (Q19).
Dis ce que l'essai T10 ne permettrait pas de voir avant que le site réel
change.
Une colonne « Tranché » peut citer plusieurs réponses, chacune sous son
jour (docs/scripts/verifier.py, contrôle 19). Cherche une réponse citée de
travers, sous un autre jour, ou par une hypothèse que sa question ne nomme
pas, que `make controle` accepte.
Lis enfin docs/scripts/lecture.py, verifier.py et deux_langues.py. Cherche
une écriture que le lecteur affiche autrement que GitHub ou que le site, un
cas que deux_langues.py ne compte pas, puis une altération des fichiers que
`make controle` accepte encore. Rends une liste, sans rien corriger.
```

```text
Lis l'entrée 22 de docs/fr/elicitation/journal.md : une déclaration du
porteur du projet, du 24 décembre 2026, et ce que la onzième contre-lecture
a fait reprendre. Puis la section « Onzième rapport de Codex » de
docs/fr/contre-lecture/README.md, les hypothèses H45, H54, H109, H115,
H128, H136, H137, H138 et H139, les décisions D02, D03, D06, D10 et D11,
les croquis 02, 04, 05 et 06, les questions 28 et 38 à 45 du besoin, l'état
des lieux (section 15), docs/fr/lots.md, et, dans la recette, les états du
dépôt public d'essai ajoutés ce jour-là et les essais T10, T11, T12, T14,
T36, T44, T45, T48, T49 et T50.
Pour chaque remarque du rapport :
- la correction annoncée est-elle écrite là où la section le dit ?
- règle-t-elle le cas, ou seulement l'exemple donné ?
- contredit-elle un scénario, une autre décision ou une réponse du journal ?
Quatre propositions ne sont pas suivies, ou pas d'office : dis si les
raisons données tiennent.
Le porteur du projet a dit avoir mis à jour les notes encore marquées comme
brouillons hors du dossier. L'analyse dit l'avoir vérifié sur le dépôt
public, et n'en tire pas la réponse à la question 28. Refais ce relevé sans
lire le sien, et cherche une phrase de la spécification qui donne encore,
au présent, les nombres d'avant.
Quand plusieurs notes donnent la même adresse, elle va au plus petit des
chemins candidats, comparés octet par octet, et le choix fait entre les
notes françaises vaut pour l'anglais (H137, essai T49). Cherche un
programme, une page, un sommaire ou une déclaration qui choisit autrement ;
une suite de publications après laquelle deux pages se disent la même
note ; et un cas où la fonction commune et le lecteur de notes ne
s'accordent pas.
Un lien d'une copie gardée peut mener à une autre note que celle qu'il
annonce : la copie est gardée, et le compte rendu le signale (H139,
essai T50). Cherche un tel lien que la mise à jour ne voit pas : par une
page relais, par une inclusion, dans un dessin, dans l'autre langue.
Une image ne quitte le site que si plus aucune copie ne la montre (H136,
essais T11 et T48). Cherche une suite de gestes documentés après laquelle
l'auteur croit une image retirée alors qu'elle est encore servie.
Le bandeau d'une copie non vérifiée a deux textes (croquis 02, D06).
Cherche un état où la page affiche l'un quand l'autre est vrai, et un texte
de bandeau qui n'est pas dans les tableaux du croquis 02.
L'essai T10 se fait d'abord sur une copie du dépôt sans le fichier CNAME.
Dis ce qu'il ne permet toujours pas de voir avant que le site réel change,
et si la question 42 dit bien ce qui disparaît.
Le journal dit quelles hypothèses citent chaque réponse (entrée 22), et le
vérificateur compare dans les deux sens (docs/scripts/verifier.py,
contrôle 19). Cherche une réponse citée de travers que `make controle`
accepte, et une ligne de ce tableau qui rattache une réponse à une
hypothèse qu'elle ne tranche pas.
Lis enfin docs/scripts/lecture.py, verifier.py et deux_langues.py. Cherche
une écriture que le lecteur affiche autrement que GitHub ou que le site, un
texte de bandeau que le contrôle 22 ne lit pas, puis une altération des
fichiers que `make controle` accepte encore. Rends une liste, sans rien
corriger.
```

## Ce qu'il faudra installer pour réaliser

Proposition, cohérente avec les [décisions](decisions/README.md). Rien n'existe encore.

```text
logikascium/
├── .nojekyll                   NOUVEAU, vide : le site est servi tel quel (décision D11)
├── index.html                  existant ; liens vers les copies, message sans JavaScript
├── notes.html                  existant ; message sans JavaScript, bibliothèques servies par le site
├── 404.html                    NOUVEAU, écrit à la main : la page introuvable
├── robots.txt                  NOUVEAU, écrit à la main : les consignes aux robots
├── sitemap.xml                 FABRIQUÉ : le plan du site
├── js/
│   ├── notes-rendu.js          NOUVEAU : la mise en forme, commune au lecteur et au générateur
│   ├── notes-viewer.js         existant, allégé : réseau, vérification, remplacement
│   ├── excalidraw-svg.js       existant
│   └── bibliotheques/          NOUVEAU : les bibliothèques du lecteur, aux versions d'aujourd'hui
├── note/                       FABRIQUÉ : ne rien y écrire à la main
│   ├── registre.json           le registre des copies
│   ├── fichiers/               les images, les dessins tracés seuls
│   ├── fr/                     sommaires et copies françaises
│   └── en/                     sommaires et copies anglaises
├── copies/                     NOUVEAU : le générateur de copies
│   ├── generer.js
│   ├── modele.html             le modèle de page
│   ├── reglages.json           le périmètre
│   ├── package.json            ce qu'il faut à Node pour simuler une page
│   └── essais/                 les dépôts d'essai, le faux GitHub, la publication d'essai
├── Makefile                    NOUVEAU : make copies, make recette
└── docs/                       cette spécification
```

Trois précisions :

- le dossier des bibliothèques ne s'appelle pas `lib` : le fichier d'exclusions du dépôt écarte ce nom, comme `build`, `dist`, `var`, `env` et `target`, à n'importe quelle profondeur ([état des lieux](etat-des-lieux.md), hypothèse H85) ;
- ce que Node installe pour le générateur n'est pas enregistré dans le dépôt ;
- le dossier du générateur est servi comme le reste, puisque le site est servi tel quel. Si la décision D11 n'est pas retenue, il prend un nom que l'outil de l'hébergeur ignore.

Dans le coffre, ce que le projet demande à l'auteur :

| Dans le coffre | Ce qu'il faut |
| --- | --- |
| Les brouillons | **Une question d'abord, et peut-être une demande.** Le porteur du projet a décidé le 22 décembre 2026 qu'un brouillon ne doit jamais être publié ([journal](elicitation/journal.md), entrée 16), et la chaîne l'applique depuis le même jour à ce qui est rangé sous un dossier `brouillons` : ces chemins sont retirés du dépôt qu'elle construit et de tous ses enregistrements, et la publication s'arrête s'il en reste un dans le dernier, traductions comprises (`scripts/osia/perimetre.py` et `scripts/publier.sh`, lus le 22 décembre 2026 et relus le 23 ; [état des lieux](etat-des-lieux.md), sections 11 et 12). Elle publie en revanche une note dont l'en-tête dit `statut: brouillon` : 57 notes du périmètre et leurs 57 traductions, le 23 décembre 2026. **L'analyse avait d'abord écrit ici une demande**, faire écarter ces notes après avoir revu leur statut ; elle l'a retirée le 22 décembre, en lisant la réponse comme une règle de dossier. La neuvième contre-lecture a montré que la réponse ne dit pas cela : elle ne dit ni « dossier » ni « statut ». **Rien n'est mis en service avant la réponse à la question 28** (hypothèse H126 ; [besoin](elicitation/besoin.md), question 28 ; [lots](lots.md)). Si le statut compte aussi, la demande revient : que la chaîne écarte une note au statut `brouillon`, ou que l'auteur revoie ce statut note par note. **Il l'a revu** : il l'a dit le 24 décembre 2026, et la publication du même jour ne porte plus ce statut sur aucune note ([journal](elicitation/journal.md), entrée 22). Il ne reste donc, si le statut compte, qu'à faire écarter par la chaîne une note qui le reprendrait. Une chose à tenir à la main dans tous les cas : le nom du dossier est recopié dans le programme des copies ; si le schéma du coffre en déclare un autre, il est à y ajouter |
| La commande de publication | Une dernière étape : lancer la mise à jour des copies, en lui donnant le dépôt public qui vient d'être construit, et en lui disant si elle a envoyé. Sans envoi des notes, pas d'envoi des copies. Le dernier enregistrement de ce dépôt construit, une fois l'envoi accepté, est ce que le poste tient pour l'état acquis du dépôt public (hypothèse H125) : la commande en remet le nom à la mise à jour qu'elle lance. **C'est la seule façon d'établir cet état** : depuis la huitième contre-lecture, le poste ne croit, du dépôt public, que ce qu'il y a publié, et sans cette étape aucune commande des copies ne part avec envoi, la reprise lancée à la main comprise |
| L'option `POUSSER` | **À corriger, que ce projet se fasse ou non.** Les deux commandes envoient aujourd'hui dès que `POUSSER` n'est pas vide, `POUSSER=0` compris (`scripts/publier.sh`, lignes 300, 312 et 371 ; `scripts/traduire.sh`, ligne 77 ; relus le 23 décembre 2026). Seule la valeur `1` doit faire envoyer. À essayer sur des dépôts factices, pour chacune des deux commandes : sans l'option, avec `0`, avec `1`, avec une valeur qui n'en est pas une. L'essai R13 de la [recette](recette.md) ne joue que la commande des copies |
| La commande de traduction | La même étape, quand elle publie (`POUSSER=1`) : c'est ainsi qu'une traduction livrée reçoit sa copie (scénarios 18 et 22). Elle se place juste après l'envoi réussi, avant que la commande rende son résultat : quand une traduction est incomplète, la commande se termine aujourd'hui en erreur après avoir envoyé (`scripts/traduire.sh`, hypothèse H24) |
| Chacune son tour | Un verrou du poste, le même pour `make publier`, `make traduire` et `make copies POUSSER=1` (hypothèse H107). Les deux commandes du coffre le prennent **avant de construire** ce qu'elles vont envoyer, et le gardent jusqu'au compte rendu des copies. Une commande qui le trouve pris attend, en le disant, dix minutes au plus ; il tombe de lui-même quand la commande est morte, et avec elle tout programme qu'elle a lancé : le client Git d'un envoi garde le tour tant qu'il vit (septième contre-lecture ; essayé avec `flock`, qu'un programme lancé garde s'il a reçu le fichier ouvert). **Il ne le reçoit pas toujours** (huitième contre-lecture, rejoué avec un vrai envoi de Git retenu avant son échange) : un interpréteur de commandes le laisse à ce qu'il lance ; un programme Node ou Python, de la façon ordinaire, ne le passe pas, et une autre commande prend alors le tour pendant que le client vit encore. Chaque programme de la chaîne qui lance un client Git lui passe donc ce fichier, et cela s'essaie dans le coffre, depuis `make publier` et `make traduire` telles qu'elles sont : l'essai T40 de la [recette](recette.md) ne joue que les points d'entrée des essais. Aujourd'hui, rien dans le coffre ne fait passer deux commandes l'une après l'autre. **Le porteur du projet pensait, le 23 décembre 2026, que son Makefile le faisait déjà** (réponse Q27). Relu le même jour : `make publier` enchaîne ses propres étapes, et ni le `Makefile` ni les programmes de `scripts/` ne posent de verrou qui retienne une seconde commande ([journal](elicitation/journal.md), constat C45). La demande reste donc posée, et c'est à lui de la décider ([besoin](elicitation/besoin.md), question 21). Tant que ce n'est pas fait, la mise à jour des copies attend quand même son tour : la mise à jour de la publication la plus récente a le dernier mot si elle va à son terme, mais un envoi peut porter des pages déjà dépassées (`make ordres`), et deux publications lancées ensemble peuvent remettre leurs preuves dans le désordre ([décision D04](decisions/D04-mise-a-jour-a-la-publication.md), dixième contre-lecture) |
| La liste des envois du poste | En prenant le tour, chacune des deux commandes écrit à côté du verrou son nom et l'heure, et les efface en le rendant. **Avant** d'envoyer les notes, elle ajoute à la liste des envois du poste le dépôt, la branche, l'enregistrement que GitHub annonce pour elle au moment de l'envoi, et celui qu'elle envoie ; après la réponse, que l'envoi est accepté, **et, du même geste, que l'enregistrement envoyé est l'état acquis du dépôt public** : la liste et les états acquis sont un seul fichier, remplacé d'un coup (hypothèses H114 et H125). **Du même geste encore, elle écrit que tout envoi des notes plus ancien resté sans réponse est sans suite** : sans cela, une tentative ancienne, relue en retard, pouvait passer avant cette acceptation, ramener l'état acquis en arrière, et faire créer la copie d'une note retirée (dixième contre-lecture ; [décision D04](decisions/D04-mise-a-jour-a-la-publication.md)). **La note d'un envoi ne sort de la liste que lorsqu'il est fermé** : prendre le tour n'en retire rien. Sans cela, une publication arrêtée entre l'envoi des notes et la mise à jour des copies laisse le poste sur son ancien état acquis : la commande suivante ne croit pas ce qu'elle lit du dépôt public, s'arrête, et dit de publier de nouveau ; avec la liste, elle retrouve l'envoi, le relit, et repart d'elle-même. La rédaction d'avant la huitième contre-lecture faisait écrire l'état acquis à part : une commande arrêtée entre les deux écritures laissait un envoi noté accepté sous un état acquis resté en arrière, et la reprise croyait alors une lecture en retard de cet état (rejoué sur un modèle réduit). La rédaction d'avant la quatrième contre-lecture ne notait l'envoi qu'après coup : une commande arrêtée entre l'envoi et cette note aurait fait dire « aucun envoi » d'un envoi parti. Celle d'avant la cinquième effaçait le tout en rendant le tour, et le remplaçait en le prenant : une commande arrêtée juste après avoir écrit son nom aurait fait oublier des envois encore en suspens |
| Un envoi des notes resté sans réponse | Il n'est ni fait ni refusé : il peut aboutir ensuite. La commande relit la branche publique avant de conclure. Elle porte l'enregistrement envoyé : la publication est acquise. Sinon l'envoi reste noté, et la commande se termine en erreur : relancer la publication est la reprise. **Ce qui ferme un tel envoi est une publication acceptée ensuite** : la branche a quitté l'état dont il partait, et n'y revient pas (ligne suivante). La mise à jour des copies ne le ferme pas à sa place : elle n'écrit pas dans le dépôt public. Elle relit, retire de la liste la note d'un envoi qu'elle trouve acquis, ou que suit un envoi des notes accepté, et se termine en erreur dans tous les autres cas (hypothèse H120). La rédaction d'avant la sixième contre-lecture laissait conclure « à relancer », note effacée, dès que la branche avait quitté l'état de départ : une lecture en retard se présente ainsi, et rien ne l'en distingue sur la branche, puisqu'elle est reconstruite à chaque publication. Depuis la septième contre-lecture, le poste s'en distingue lui-même ; depuis la huitième, il ne croit, du dépôt public, que l'état qu'il y a publié en dernier, et aucune lecture n'écrit cet état (hypothèse H125). Cela ne ferme pas l'envoi ; cela empêche de refaire des copies d'après un autre état. **Et tant que la note d'un tel envoi reste, la mise à jour ne change rien aux copies** : elle dit ce qui attend, et renvoie à la publication (huitième contre-lecture, rejoué : une lecture en retard de l'état d'avant faisait créer la copie d'une note que cet envoi retirait) |
| Un enregistrement que la branche publique n'a jamais porté | **Chaque publication se termine par un enregistrement fait à l'instant, qui porte un jeton tiré au hasard**, même quand rien n'a changé dans le coffre, et pour toute commande qui écrit la branche publique (hypothèse H123). Seize octets lus de la source d'aléa du système, écrits dans le message du dernier enregistrement, y suffisent : le jeton ne dit rien des notes. Sans cela, une publication peut ramener la branche publique à un enregistrement qu'elle a déjà porté, et un envoi resté sans réponse, parti de cet état, aboutit alors, même après que sa note a quitté le poste. Lu dans le programme le 20 décembre 2026 (`scripts/publier.sh`, lignes 28 à 62 et 263 à 340), relu le 21 (lignes 241 à 340), et non essayé : dans le réglage par défaut, deux publications d'un même état du coffre donnent le même enregistrement dès qu'aucune traduction n'est à joindre. Aujourd'hui les traductions font dater chaque publication : c'est un état de fait, pas une règle. Rejoué avec Git, hors du coffre, le 21 décembre 2026 : la branche passe d'un état A à un état B, puis une publication reconstruit A, et l'envoi retenu, parti de A, est accepté ; avec les mêmes fichiers sous un enregistrement neuf, il est refusé. La rédaction d'avant la sixième contre-lecture ne demandait un enregistrement daté qu'à la publication qui suit un envoi resté sans réponse : c'est une publication plus tardive qui ramène la branche en arrière. **À trancher** : [besoin](elicitation/besoin.md), question 26 |
| Un seul poste de publication | La spécification suppose que l'auteur publie d'un seul poste (hypothèse H112 ; [besoin](elicitation/besoin.md), question 24). Le tour ne vaut que sur son poste. S'il publie de plusieurs, il faut un verrou commun, que ce projet ne construit pas. D'ici là, chaque poste ne croit, du dépôt public, que ce qu'il a publié lui-même (hypothèse H125) : après la publication d'un autre, ses commandes s'arrêtent en le disant, jusqu'à ce qu'il ait publié à son tour. La question reposée à GitHub après l'envoi dit alors le retard, et ne le corrige plus : la copie d'une note retirée peut rester en ligne jusqu'à ce que le poste qui a publié le retrait relance la mise à jour (hypothèse H111 ; neuvième contre-lecture ; tableau des règles de la [décision D04](decisions/D04-mise-a-jour-a-la-publication.md)). La rédaction d'avant disait que cette question rattrapait l'état final du site : c'était la règle d'avant H125 |
| L'envoi en force du dépôt public | Le conditionner à ce que la commande a lu de GitHub avant de construire : l'envoi n'aboutit que si la branche publique est encore à cet enregistrement (`git push --force-with-lease=<branche>:<enregistrement lu>`), et la commande s'arrête sinon. Aujourd'hui, l'envoi écrase ce qu'un autre poste a publié entre-temps (`scripts/publier.sh`, ligne 382, relue le 23 décembre 2026). Le tour ne protège qu'un poste : ceci protège le dépôt public quand deux postes publient en même temps. Cela ne protège pas le site d'un envoi de copies préparé avant un retrait : la troisième contre-lecture l'a montré, et c'est le constat après l'envoi qui le dit (hypothèse H111). Rien ne protège d'un coffre en retard sur l'autre, qui publie de bonne foi ce qu'il a. Proposé par la contre-lecture de la reprise ; l'envoi au dépôt du site, lui, n'est jamais forcé (hypothèse H95). **Deux ordres, deux issues** (cinquième contre-lecture, rejoué avec Git) : un envoi en force déjà engagé quand un autre fait avancer la branche est refusé, puisque GitHub n'écrit que sur l'état qu'il a annoncé ; engagé après, il écrase l'autre publication. La condition ci-dessus empêche le second cas : elle est à garder. **Elle compte autant que le jeton** (septième contre-lecture, rejoué pour cette reprise sur la branche des notes) : un envoi en force retenu avant son échange avec GitHub, puis relâché après une autre publication, la remplace s'il est sans condition, et il est refusé avec elle. La [question 26](elicitation/besoin.md) la demande désormais avec les trois autres. La rédaction d'avant disait qu'un envoi de notes resté sans réponse ne pouvait plus aboutir une fois la publication suivante acceptée, « que l'envoi soit conditionné ou non », parce que chaque publication construirait un enregistrement neuf : cela ne vaut que dans le premier ordre, et un enregistrement n'est pas toujours neuf : c'est ce que demande la ligne « Un enregistrement que la branche publique n'a jamais porté ». Ici, l'envoi est déjà un envoi en force, et la condition le restreint. Pour le dépôt du site, dont l'envoi n'est pas forcé, la même option en ferait un envoi en force : ce projet ne l'emploie pas, et contrôle autrement l'état de départ (hypothèse H119) |
| Le programme de publication, quand il ne peut pas relire ce qui est publié | **À corriger, que ce projet se fasse ou non.** Si le dépôt public répond, puis que la lecture de sa branche échoue, le programme écrit « aucune traduction publiée jusqu'ici » et continue : l'envoi en force qui suit peut retirer du dépôt public les traductions qui s'y trouvaient (`scripts/publier.sh`, lignes 290 à 297, relues le 23 décembre 2026). Depuis le 22 décembre, un dépôt public qui ne répond pas du tout arrête bien la publication quand elle doit envoyer (lignes 298 à 303) : c'est le second cas, la branche trouvée puis mal lue, qui reste. Il faut distinguer une branche absente, qui se constate, d'une lecture qui échoue. À essayer sur un dépôt factice : une découverte réussie, puis une lecture en échec ; aucun envoi ne doit partir. Relevé par les deux contre-lectures de Codex, vérifié en lisant le programme les 17 et 18 décembre 2026 ; la panne n'a pas été provoquée. **Et quand il la lit deux fois** (dixième contre-lecture ; lu le 23 décembre 2026, non essayé) : le programme demande d'abord à GitHub où en est la branche, puis la reçoit par une seconde demande, sans comparer les deux réponses (lignes 290 à 293). Une publication venue entre les deux, ou une réponse en retard, lui fait annoncer un état et reprendre le dossier `locale` d'un autre ; l'envoi en force qui suit remplace ce que la branche porte alors (ligne 382). **Une seule révision doit servir à tout** : celle qui est annoncée, celle dont le dossier `locale` est repris, celle que la liste des envois note pour départ, et celle à laquelle l'envoi est conditionné ; si deux lectures diffèrent, la commande s'arrête. **Pour une branche qui n'existe pas encore**, la condition d'envoi est qu'elle n'existe toujours pas (`--force-with-lease=<branche>:`, sans rien après les deux-points) : sans elle, deux premières publications lancées ensemble se remplacent (rejoué avec Git 2.53.0, sur un dépôt provisoire : la seconde création est refusée sous cette condition, et remplace la première sans elle) |
| Un dossier que l'on renomme | Le déclarer d'abord dans la liste des dossiers que la chaîne publie (`perimetre_public`, dans `scripts/osia/schema.yaml`), puis dans le périmètre du site : dans cet ordre (scénario 21) |
| Les réglages de la publication | L'emplacement de l'exemplaire du dépôt du site réservé à la mise à jour (scénario 19, étape 8). Cet exemplaire est une copie entière du dépôt, qui n'emprunte rien à un autre dépôt du poste et ne porte ni remplacement ni greffe de Git : la commande le vérifie avant de s'en servir, et le refuse sinon (hypothèse H125). Il se règle **avant** le premier envoi des copies : tant que le site que l'hébergeur sert n'a pas de périmètre, la mise à jour enchaînée n'écrit rien, le dit en une ligne, et réussit (hypothèse H113). La version du 18 décembre le réglait en dernier : une note retirée entre le premier envoi et ce réglage aurait gardé sa copie en ligne |
| Une traduction corrigée à la main | **Une question, deux corrections, et peut-être une commande de plus.** Le mode d'emploi du coffre dit de corriger une traduction directement dans le dossier `locale` du dépôt public (`scripts/README.md`, ligne 500, lue le 23 décembre 2026). `make traduire=anglais MEMORISER=1` la garde ensuite, entière, en-tête compris, sous l'empreinte de sa note source : elle revient telle quelle tant que la note française ne change pas, et elle est refaite quand elle change (`scripts/osia/traduction.py`, fonctions `memoriser` et `_revue`, lues le 22 décembre 2026). **La dixième contre-lecture a essayé ces fonctions, sur des notes fictives et une mémoire provisoire ; rejoué pour cette reprise** ([journal](elicitation/journal.md), constats C36 et C37). L'écriture dans la mémoire peut échouer sans que rien le dise : la fonction qui écrit absorbe l'erreur, et `memoriser` compte la traduction comme rangée (lignes 485 à 494 et 883 à 902, lues le 23 décembre 2026). La version gardée se retrouve par l'empreinte de la note source : quand la note française revient, à l'octet près, à un état déjà traduit, c'est la version gardée pour cet état qui est remise en place, corrigée ou non, et le journal de l'outillage dit seulement `REFAITE` (lignes 908 à 921, 1004 et 1020). Et une traduction à jour est retouchée sans être refaite : à chaque passage, ses renvois vers un titre sont remis d'accord avec ses titres traduits, sous une marque `true` inchangée (`reparer_ancres`, lignes 862 et 974 à 976). Or une correction envoyée à la main au dépôt public n'est pas une publication de ce poste : la mise à jour des copies ne croit pas l'état qu'elle laisse (hypothèse H125), et la copie anglaise garde l'ancien texte ; la mémorisation, qui peut se terminer sans rien envoyer, n'y change rien (`scripts/traduire.sh`, lignes 36 à 92). **Ce que l'analyse retient, à confirmer** : après une correction, l'auteur la range en mémoire, par `make traduire=anglais MEMORISER=1`, puis publie, par `make publier POUSSER=1`. La publication, que le poste croit, met la copie à jour ; la mémorisation met la correction à l'abri du jour où la note française revient à un état déjà traduit (hypothèse H135 ; [besoin](elicitation/besoin.md), question 37). L'autre voie est une commande du coffre qui livre les corrections d'un seul geste : elle prend le tour, range chaque correction en mémoire et vérifie qu'elle y est, note son envoi, et enchaîne sur les copies, comme la traduction automatique ; le contre-lecteur la préfère. **Deux corrections sont demandées, que ce projet se fasse ou non.** Que la mémorisation relise ce qu'elle vient d'écrire, et se termine en erreur quand l'écriture a échoué. Et que le mode d'emploi dise une seule chose : sa ligne 492 dit qu'une traduction ne se corrige pas à la main, sa ligne 500 prescrit de la corriger à la main puis de la mémoriser (`scripts/README.md`, lues le 23 décembre 2026). **À essayer dans le coffre, sur des dépôts factices, que ce projet se fasse ou non** : qu'une publication garde une traduction corrigée dans le dépôt public depuis la précédente ; ce que devient une correction qui arrive pendant une publication, entre la lecture de la branche et l'envoi en force, qui la remplace (`scripts/publier.sh`, lignes 290 à 303 et 382) ; et une lecture de la branche qui échoue à ce moment-là, ligne « Le programme de publication, quand il ne peut pas relire ce qui est publié » ; **et les trois fins d'une correction suivie d'un aller et retour de la note française** : sans mémorisation, la version d'avant revient ; avec une mémorisation dont l'écriture échoue, de même, alors que la commande annonce une traduction rangée ; avec une mémorisation réussie, la correction revient, avec sa marque. Pour l'avis de traduction : le traducteur automatique écrit `metadata_verifiees: false` dans chaque traduction qu'il refait, et y recopie les dates de la note française ; ce que la valeur `true` attesterait est une convention nouvelle, que la question 34 soumet (hypothèse H132). La rédaction d'avant la neuvième contre-lecture disait ici « Rien à modifier dans la chaîne », et plaçait les corrections dans le coffre |
| Ce que l'historique du dépôt public garde | **À regarder, que ce projet se fasse ou non.** La réponse Q15 compte sur la chaîne pour tenir une note sensible hors du dépôt public. Lu dans le programme le 23 décembre 2026, puis rejoué sur un dépôt factice ([état des lieux](etat-des-lieux.md), section 12 ; [journal](elicitation/journal.md), constat C30) : en mode `miroir`, la chaîne retire de tous les enregistrements les chemins exclus ce jour-là et les chemins sous un dossier `brouillons` (`scripts/osia/publication.py`, lignes 54 à 106 ; `scripts/publier.sh`, lignes 172 à 193). Elle n'en retire ni l'ancien chemin d'une note renommée, déplacée ou supprimée, ni les versions passées d'une note restée au même chemin ; et son contrôle de fuite ne regarde que le dernier enregistrement. **Trois choses sont demandées.** Essayer six cas sur un dépôt factice, chacun avec un témoin qui ne figure nulle part ailleurs : une note rendue privée au même chemin ; une note déjà sous `brouillons`, image comprise ; une note renommée dont seul le nouveau chemin est exclu ; une note supprimée du coffre ; une note passée d'un dossier public sous `brouillons` ; un passage ôté d'une note restée publique. Rejoués pour cette reprise : les deux premiers témoins disparaissent de l'historique reconstruit, les quatre autres y restent. Contrôler l'historique reconstruit avant l'envoi, et pas seulement son dernier enregistrement. Évaluer le mode `instantane`, que le programme prévoit déjà et qui ne publie qu'un enregistrement : il ne garde rien du passé, au prix de l'historique public des notes. **La mémoire des traductions garde aussi d'anciennes versions anglaises** (dixième contre-lecture) : rangées sous l'empreinte de leur note source, elles ne suivent pas le retrait de cette note, et l'une d'elles peut être remise en place le jour où un fichier de mêmes octets revient ; l'en ôter après un retrait est une quatrième chose à regarder. Aucune des quatre n'efface ce qui a déjà été publié, ni les exemplaires pris entre-temps. Ce projet n'y peut rien : il le signale, et la question 36 du [besoin](elicitation/besoin.md) le soumet (hypothèses H87 et H134) |
| La règle de calcul de l'empreinte d'une note source | À reprendre telle quelle du programme de traduction, au lot 9 : les 32 premiers caractères du SHA-256 du fichier français entier. La page et le générateur doivent calculer la même ([décision D08](decisions/D08-anglais.md)) |
| Deux notes pour une adresse | **Rien n'est demandé.** Le porteur du projet a choisi, le 23 décembre 2026, de ne pas s'occuper du cas : ni renommage, ni exception (réponse Q21). La mise à jour ne s'arrête pas ; `KR Analyse.md` reçoit l'adresse, et `KR _Analyse.md`, la note d'index de cette analyse, n'a pas de copie, ni sa traduction ([décision D02](decisions/D02-adresses.md), hypothèse H137 ; à confirmer : [besoin](elicitation/besoin.md), question 39). Renommer la seconde reste possible à tout moment : la mise à jour suivante donne alors sa page à chacune. **Depuis la publication du 24 décembre 2026**, ces deux notes ne portent plus le statut `brouillon` : les deux lectures de la question 28 les admettent, et le cas se présente dès la première mise à jour (onzième reprise) |
| La liste des notes publiques | **Rien n'est demandé non plus.** Faire publier par la chaîne la liste des notes publiques, avec leur identifiant et leurs autres noms, aurait permis à la page de reconnaître une note renommée ([décision D06](decisions/D06-verification-et-remplacement.md)). Le porteur du projet a répondu que c'est le travail du coffre (réponse Q24) : ce projet ne la construit pas. Que le site s'en passe pour de bon est une lecture de l'agent, que la onzième contre-lecture a fait soumettre : la question 45 du [besoin](elicitation/besoin.md) demande s'il faut la demander au coffre, et dit ce que cette demande serait. Les notes d'index que le coffre publie déjà n'en tiennent pas lieu : elles ne portent ni les chemins, ni les identifiants, ni les autres noms (constat C44) |

Sur le poste de l'auteur : Node, déjà installé, et ce que le générateur demande à Node, à installer une fois.

## Quand l'envoi de l'auteur n'a pas abouti

`make copies POUSSER=1`, lancée dans l'exemplaire de l'auteur, ne remet jamais cet exemplaire dans l'état de GitHub (hypothèse H106). Quand son envoi est refusé, ne part pas ou reste sans réponse, elle retire l'enregistrement qu'elle a fabriqué et laisse le reste comme il est : les enregistrements de l'auteur, ce qu'il avait préparé, ses fichiers de travail, et, dans la zone, les copies fabriquées, qui ne sont pas enregistrées. Mettre l'exemplaire à jour est le geste de l'auteur.

**Si un envoi est en suspens, il commence par la reprise, lancée depuis le coffre** : `make copies POUSSER=1`. C'est elle qui le ferme, et la commande de l'exemplaire refuse de partir tant que ce n'est pas fait (hypothèse H116).

**Une règle avant tout geste : rien n'est préparé hors de la zone des copies au moment de mettre l'exemplaire à jour.** Ce que l'auteur avait préparé pour son prochain enregistrement, il l'enregistre d'abord. S'il préfère ne pas l'enregistrer, il cesse de le préparer (`git restore --staged`, qui laisse chaque fichier tel qu'il est sur le disque), en sachant que la version préparée d'un fichier retouché depuis n'est alors gardée nulle part. Ce qu'il a seulement retouché peut rester, et reste en place : le geste ne met rien de côté. `make copies JETER=1` vérifie la règle, et s'arrête si elle n'est pas tenue (hypothèse H122). **Un fichier seulement annoncé à Git compte comme préparé** : `git add -N` n'en prépare aucun octet, et la lecture ordinaire de ce qui est préparé ne le montre pas ; le geste le rendrait pourtant à l'état de fichier que Git ne suit pas, octets intacts (dixième contre-lecture, rejoué avec Git 2.53.0). La commande le cherche à part, le nomme, et s'arrête. L'auteur l'enregistre, ou cesse de l'annoncer (`git rm --cached`, qui laisse le fichier sur le disque ; rejoué).

| Geste, dans l'exemplaire de l'auteur | Pourquoi |
| --- | --- |
| Demander à Git ce que GitHub porte : `git fetch` | L'exemplaire reçoit l'état de la branche, sans que rien y change. Les deux gestes suivants portent sur cet état-là, et sur aucun autre |
| Jeter les copies fabriquées de la zone : `make copies JETER=1` | Elles ne sont pas à l'auteur, et la commande les refera. Laissées en place, elles empêchent la mise à jour dès que la branche a reçu d'autres copies. La commande ne touche qu'à la zone, dossiers écartés par le fichier d'exclusions compris (hypothèse H85), ne met rien de côté, et vérifie son résultat. **Puis elle dit si la mise à jour trouverait quelque chose sur son chemin**, et s'arrête en erreur si c'est le cas, en nommant ce qui l'arrête : un fichier préparé hors de la zone, ou seulement annoncé à Git ; un enregistrement de l'auteur qui touche à la zone ; un conflit entre ses enregistrements et ce que la branche a reçu ; un chemin que la mise à jour écrirait là où l'exemplaire tient un fichier ou un dossier que Git ne suit pas, ignoré ou non ; un chemin qu'elle écrirait et que l'auteur a retouché sans l'enregistrer. **Elle le sait par un calcul** : elle demande à Git le résultat de la fusion, sans toucher à l'exemplaire, et prend les chemins qui diffèrent entre ce que l'exemplaire porte et ce résultat (hypothèse H122). La version d'avant la neuvième contre-lecture prenait ce que l'état reçu avait changé depuis l'état commun, et disait de ces chemins que la mise à jour n'en écrivait pas d'autres : c'était faux, Git fabriquant un chemin de plus pour ranger un fichier en conflit avec un dossier (rejoué) |
| Mettre l'exemplaire à jour, par la commande que la précédente donne : `make copies FUSIONNER=4c1d9e2`, où `4c1d9e2` tient la place du nom de l'état reçu, qu'elle écrit en entier | La commande refait les lectures de la précédente, sur cet état et sur aucun autre, enregistre le résultat calculé, puis y amène la branche et les fichiers. L'état reçu est fusionné à ce que l'exemplaire porte : une autre mise à jour, l'enregistrement sans changement, ou l'envoi qui a fini par aboutir. Rien n'est rejoué, l'exemplaire ne passe par aucun état intermédiaire, et aucune fusion n'y reste en cours. Quand l'auteur n'a aucun enregistrement que la branche ne porte pas, ce n'est qu'une avance ; sinon, la commande fait un enregistrement de fusion, dont les parents sont ce que l'exemplaire portait et l'état reçu. Elle vise l'état que la commande précédente a comparé : `git pull` redemanderait à GitHub où en est la branche, et pourrait intégrer autre chose. **Elle ne suit aucun des réglages par lesquels l'auteur choisit une stratégie ou des options de fusion** : le résultat est celui du calcul, enregistré tel quel. Le calcul en lit encore deux, dits dans les limites : la façon de reconnaître un renommage, et un outil de fusion déclaré pour certains fichiers. La rédaction d'avant la dixième contre-lecture écrivait ici « aucun des réglages », ce que les limites de cette page démentaient. La version d'avant donnait ici une commande de Git, `git merge`, avec cinq mots pour écarter cinq réglages. Rejoué pour la neuvième contre-lecture : sous un sixième, que l'auteur donne à sa branche, elle rend le code de la réussite pour une fusion qui n'est pas enregistrée, ou qui garde l'ancienne copie ; celui-là écarté à son tour, un septième fait de même. **Elle constate enfin ce qu'elle a fait**, et le dit : la branche est à l'enregistrement préparé, elle a quitté l'état lu, aucune fusion n'est en cours, l'état reçu est intégré, et la zone est la sienne. Ce que l'auteur a retouché reste en place, comme ses fichiers de travail, que le dépôt ne suit pas |
| `make copies`, relire, puis `make copies POUSSER=1` | La commande refait tout à partir du dépôt public du moment, et n'envoie que si sa passe de contrôle n'a rien changé |

**Aucun de ces gestes ne touche à un travail que l'auteur a mis de côté auparavant** avec `git stash`. Les cinq gestes de la version d'avant la sixième contre-lecture le pouvaient : ils mettaient de côté, puis retiraient ou reprenaient « la dernière mise de côté » sans regarder laquelle. Quand il n'y avait rien à mettre de côté, Git ne créait rien, et c'est un travail plus ancien de l'auteur qui était retiré, ou appliqué à l'exemplaire (sixième contre-lecture, rejoué).

**Pourquoi rien ne doit être préparé.** Le geste qui amène la branche à l'enregistrement de la fusion remet ce qui est préparé à l'état de cet enregistrement : une version préparée, puis retouchée, ne serait plus nulle part (rejoué pour la neuvième contre-lecture). Les deux commandes vérifient donc la règle avant d'écrire, et s'arrêtent. Elle vient de plus loin. La version d'avant la septième contre-lecture donnait un seul geste, `git pull --rebase --autostash`, qui demandait à Git de mettre de côté le travail en cours, puis de le rendre, et disait qu'une retouche préparée revenait avec son contenu, sans plus être préparée. C'était en dessous de la vérité : Git rend les fichiers, pas ce qui était préparé. Rejoué par le contre-lecteur, puis pour cette reprise. Un fichier préparé dans une version, puis retouché, revient avec la seule retouche. Préparé, puis remis sur le disque à son état d'avant, il revient sans la version préparée, et Git ne montre plus aucune différence. Nouveau, préparé puis retouché, il revient avec la retouche prête à partir dans le prochain enregistrement. Et la perte a lieu aussi quand Git refuse la mise à jour : la version d'avant écrivait « Git refuse, et ne touche à rien », ce qui était faux. Avec la fusion de Git, geste de la huitième reprise, la règle non tenue ne faisait rien perdre : Git refusait une vraie fusion, ou faisait une simple avance, et dans les deux cas la version préparée et la retouche étaient encore là (rejoué).

Le contre-lecteur propose un réglage de Git qui fait rendre aussi ce qui était préparé (`stash.index`). **Il n'est pas retenu.** Essayé avec Git 2.53.0, il tient dans le cas rejoué, pas partout : les commandes que Git propose après un arrêt, `git rebase --continue` et `git rebase --abort`, ne reprennent pas le réglage, et perdent de nouveau ce qui était préparé ; et le réglage n'existe que depuis Git 2.52, un Git plus ancien l'ignorant sans rien dire. Avec `git pull`, la commande que le contre-lecteur proposait alors, et quand l'auteur n'a aucun enregistrement à replacer, Git rend tout, mais laisse une mise de côté de trop en tête de liste, avec un message d'erreur et un code de réussite. La version d'avant la huitième contre-lecture le disait du réglage en général : c'est le fait de `git pull` ; `git rebase` ne le fait pas (rejoué par le contre-lecteur, puis pour cette reprise). Le contre-lecteur retient désormais la règle de cette page. Depuis la huitième contre-lecture, le geste ne met plus rien de côté : il n'y a plus rien à rendre, de travers ou non. Rejoué : ce qui est retouché sans être préparé reste en place, que l'auteur ait ou non des enregistrements à lui, après un refus de Git, après un arrêt suivi d'un abandon ou d'une reprise ; et la liste des mises de côté ne bouge pas.

Quatre choses peuvent arrêter la mise à jour de l'exemplaire, et aucune des trois premières ne le laisse à moitié fait :

| Ce que la commande dit | Ce que l'auteur fait |
| --- | --- |
| L'un de ses enregistrements entre en conflit avec ce que la branche porte. Elle le sait par le calcul, s'arrête, et nomme les chemins : rien n'a changé dans l'exemplaire, et aucune fusion n'y est en cours | Il règle le conflit **dans un autre exemplaire du dépôt du site**, où il n'a aucun fichier de travail. Il y reçoit ses enregistrements, par `git fetch` suivi du chemin de son exemplaire de travail et du nom de la branche ; il les fusionne à ce que la branche porte, par le geste que la commande lui a donné en s'arrêtant : `git -c branch.main.mergeOptions= merge --no-ff --no-commit -s ort FETCH_HEAD`, où `main` tient la place du nom de la branche. **Tapée telle quelle, `git merge FETCH_HEAD` suit ses réglages** : sous deux d'entre eux, `pull.twohead` valant `ours` ou les options de fusion de la branche valant `-s ours`, elle rend le code de la réussite sans s'arrêter sur aucun conflit, et l'enregistrement, qui a bien deux parents, ne garde rien de ce qu'il avait enregistré ; sa version ne se retrouve plus que par le nom de son enregistrement (dixième contre-lecture, rejoué). Le geste donné écarte ces deux réglages, s'arrête avant d'enregistrer, et laisse le conflit à régler : rejoué sous l'un, sous l'autre et sous les deux. **S'il ne s'arrête sur aucun conflit alors que la commande en nommait**, un réglage a choisi à sa place : il abandonne (`git merge --abort`), et ne continue pas. Le conflit réglé, et avant d'enregistrer, il lit ce que la fusion change à la branche (`git diff --cached --stat HEAD`) : chacun de ses chemins y est, et rien sous la zone des copies. Puis il enregistre et envoie. Il reprend alors dans son exemplaire de travail, à `git fetch` : la mise à jour n'y est plus qu'une avance (rejoué). Faite dans l'exemplaire de travail, la même fusion peut remplacer un fichier qu'il garde pour lui, et son abandon le supprimer (neuvième contre-lecture, rejoué). S'il tient à la faire là, il met d'abord à l'abri, hors du dossier, tout ce que Git ne suit pas. Tant qu'une fusion est en cours, `make copies` refuse de partir, avec ou sans option |
| Un fichier qu'il a retouché sans l'enregistrer est sur le chemin | Il enregistre sa retouche, puis reprend à `make copies JETER=1`. La commande le sait par les noms, sans lire aucun contenu. Si la retouche est faite après la comparaison, c'est Git qui refuse d'amener la branche, sans rien changer (rejoué) |
| Un fichier que Git ne suit pas est sur le chemin | Il déplace son fichier, puis reprend à `make copies JETER=1`. Si le fichier est créé après la comparaison, Git refuse de lui-même quand le fichier d'exclusions ne l'écarte pas, et l'exemplaire reste comme il était (rejoué) ; l'autre cas est dans les limites |
| Après avoir écrit, le constat ne trouve pas ce qu'il attend | La commande dit ce qui manque, et nomme les enregistrements en cause. Deux cas ont été rejoués. Un contrôle que l'auteur a posé sur son dépôt refuse qu'une branche bouge : les fichiers ont avancé, la branche non ; il retire ce contrôle, puis tape le geste que la commande donne, `git reset --soft` suivi du nom de l'enregistrement préparé, et l'exemplaire est dans l'état d'une mise à jour réussie. Un enregistrement fait pendant la commande est sorti de la branche : il le reprend par `git merge` suivi du nom que la commande donne |

**Quand l'auteur a enregistré lui-même des fichiers de la zone.** Les copies n'entrent dans l'historique que par un enregistrement fabriqué (hypothèse H106). Si l'un des enregistrements de l'auteur, que la branche reçue ne porte pas, touche à la zone, les commandes des copies refusent de partir et le nomment. Sans cela, la mise à jour de l'exemplaire garderait la copie que cet enregistrement apporte, par-dessus un retrait fait entre-temps, et la copie retirée reviendrait avec le prochain envoi de l'auteur (septième contre-lecture ; rejoué sous le geste d'alors, puis sous la fusion). **Chaque enregistrement est jugé à part**, contre celui qui le précède, et une fusion contre chacun de ceux qu'elle réunit. Cherché par les chemins de la zone, comme dans la version d'avant, un enregistrement fait sur une branche que la fusion n'a pas suivie passait inaperçu (huitième contre-lecture, rejoué). Quand c'est son dernier enregistrement, et que rien n'est préparé, quatre gestes l'en sortent : `git reset --soft HEAD~1`, qui le défait en gardant préparé tout ce qu'il contenait ; `make copies JETER=1`, qui remet la zone, puis s'arrête sur ce qui reste préparé hors d'elle ; `git commit`, qui enregistre ce reste, c'est-à-dire ses fichiers sans la zone ; puis `make copies JETER=1` de nouveau. Rejoué : la copie ne revient pas. **Si quelque chose est préparé, il cesse d'abord de le préparer** (`git restore --staged :/`, qui ne touche à aucun fichier) : sinon ce fichier partirait, avec les autres, dans l'enregistrement refait (huitième contre-lecture, rejoué). La commande ne donne les quatre gestes que si rien n'est préparé ; et avant `git commit`, l'auteur lit dans `git status` ce qui va partir. Quand ce n'est pas le dernier, ou quand une fusion le recouvre, il le refait sans la zone avec les outils de Git qu'il préfère : la commande ne réécrit pas ses enregistrements à sa place.

**Après un envoi réussi dont l'exemplaire n'a pas été remis en accord.** `make copies POUSSER=1` constate ce qu'elle a laissé, et le dit quand l'auteur a changé de branche ou enregistré pendant la commande (hypothèse H106). L'envoi est fait : il n'y a rien à renvoyer. L'auteur revient sur la branche que l'hébergeur sert, puis reprend les gestes du tableau, de `git fetch` au geste que la commande donne. Ce constat est celui d'un état final : un aller et retour entre deux branches pendant la commande, qui ne laisse aucune différence, ne s'y voit pas.

**Limites.** La comparaison vaut pour le moment où la commande la fait ; `make copies FUSIONNER=` la refait, et l'avance la suit aussitôt. Un fichier créé dans cet intervalle n'est pas vu. S'il n'est pas écarté par le fichier d'exclusions, Git refuse de lui-même. S'il l'est, Git le tient pour jetable, et le remplace (rejoué). **Ce que la comparaison prend** : les chemins qui diffèrent entre ce que l'exemplaire porte et le résultat calculé, par les noms, un renommage comptant pour une suppression et un ajout ; un chemin en heurte un autre s'il lui est égal, ou s'il en est un dossier parent. Hors de la zone, elle ne lit que des noms et des états, jamais un contenu. **Un nom que Git fabrique** n'est plus une limite : quand un côté a un fichier là où l'autre a un dossier, le calcul le dit, et la commande s'arrête. La huitième reprise l'écrivait ici comme une limite, et le fichier écarté qui portait ce nom était remplacé (neuvième contre-lecture, rejoué). **Ce que le calcul lit des réglages de l'auteur** : la façon dont Git reconnaît un renommage, et l'outil de fusion que l'auteur a pu déclarer pour certains fichiers. **Ce que la promesse ne couvre pas** : le règlement d'un conflit, qui est une fusion de Git faite par l'auteur dans un second exemplaire ; le geste donné en écarte deux réglages connus, pas ceux qu'une version future de Git ajouterait, et c'est la lecture faite avant d'enregistrer qui le protège alors (dixième contre-lecture). C'est le même calcul qui prévoit et qui est enregistré : il n'y a pas d'écart possible entre les deux. Dans la zone, son résultat est comparé à l'état reçu ; hors de la zone, c'est la fusion de l'auteur. **Un Git trop ancien** ne sait pas faire ce calcul : il faut la version 2.38, de 2022, ou une plus récente ; la commande le vérifie, et s'arrête sinon (lu dans les notes de version de Git, non essayé). La version d'avant donnait à l'auteur une commande à taper pour voir d'avance ces fichiers : elle ne voyait ni un renommage, ni un fichier qui prend la place d'un dossier, ni une règle d'exclusion retirée sans être enregistrée (septième contre-lecture, rejoué). Celle de la septième reprise ne comparait que ce que l'état reçu ajoute, pour un geste qui replaçait un par un les enregistrements de l'auteur : un chemin que l'état commun portait déjà, ou que seul un enregistrement intermédiaire de l'auteur porte, lui échappait (huitième contre-lecture, rejoué). Celle de la huitième prenait ce que l'état reçu avait changé depuis l'état commun : le chemin que Git fabrique lors d'un conflit lui échappait (neuvième contre-lecture, rejoué).

Ces gestes ont été rejoués avec Git 2.53.0, sur des dépôts provisoires. Le 21 décembre 2026 : dans les deux issues, l'envoi fermé par un enregistrement sans changement et l'envoi qui a fini par aboutir ; le premier jour, quand le dernier enregistrement ne connaît pas la zone ; et dans les cinq variantes de la sixième contre-lecture, chacune avec un travail plus ancien mis de côté, que rien n'a touché. Dans la première issue, la branche a fini par porter l'enregistrement sans changement, ceux de l'auteur, puis un seul enregistrement fabriqué, le nouveau ; celui qui était parti la première fois n'était dans aucun historique. Le 22 : les trois cas de la septième contre-lecture, où un même fichier est préparé puis retouché ; le geste retenu, rien n'étant préparé, dans les suites dites plus haut ; un renommage, un fichier à la place d'un dossier, une règle d'exclusion retirée ; un dépôt Git créé dans la zone, que la suppression de Git laisse en place sans erreur ; un enregistrement de l'auteur qui emporte une copie, puis sa sortie ; et une restitution en conflit, avec d'autres retouches que Git rend préparées. Le 22 encore, pour la huitième contre-lecture : les deux cas du fichier de travail perdu et celui du fichier qui cesse d'être suivi, sous le geste qui replaçait, puis sous la fusion ; un dossier renommé par l'état reçu, sous trois réglages de Git, puis après un arrêt sur un conflit, repris avec et sans le réglage ; un fichier d'un côté et un dossier de l'autre ; une fusion qui écarte une copie, replacée, puis fusionnée ; la sortie du dernier enregistrement, un autre fichier étant préparé ; et le réglage `stash.index`, donné à `git pull`, puis à `git rebase`. Puis le geste retenu, la fusion sans mise de côté : une fusion propre, et une simple avance ; un conflit suivi d'un abandon ou d'une reprise ; une retouche que l'état reçu contredit ; la règle non tenue ; un fichier ou un dossier que Git ne suit pas sur le chemin, écarté ou non ; les réglages contraires chez l'auteur ; une fusion de l'auteur parmi ses enregistrements ; un exemplaire sans enregistrement commun avec l'état reçu, et un exemplaire qui le porte déjà ; un enregistrement de l'auteur qui apporte une copie retirée entre-temps ; et les deux issues d'un envoi resté sans réponse, où la branche finit par porter un seul enregistrement fabriqué. Le 23, pour la neuvième contre-lecture : les quatre variantes d'un fichier d'un côté et d'un dossier de l'autre, sous la fusion de Git, puis sous le calcul fait à part ; la fusion de Git sous quatre réglages qui la faussent ; puis le geste retenu, sous ces réglages et trois autres, avec des contrôles posés par l'auteur, dans une simple avance, dans un conflit de contenu réglé dans un autre exemplaire, avec un outil de fusion déclaré, avec un fichier ou une retouche sur le chemin, avec une version préparée puis retouchée, et dans les limites dites plus haut. Le 23 encore, pour la dixième contre-lecture : le règlement d'un conflit dans un second exemplaire, par la fusion de Git tapée telle quelle, puis par le geste donné, sans réglage, sous chacun des deux réglages qui la faussent, et sous les deux ; un fichier seulement annoncé à Git, avant et après le geste, et les deux façons de cesser de l'annoncer ; un exemplaire qui emprunte ses enregistrements à un autre dépôt, avant et après le ménage de celui-ci ; un remplacement posé par Git sur le parent d'un enregistrement, avec et sans la variable qui le fait ignorer ; et un fichier de greffes qui dit la même chose, que cette variable n'écarte pas. `make copies JETER=1` et `make copies FUSIONNER=` n'existent pas encore : ce sont les commandes de Git que le [tableau des moyens](decisions/README.md) leur donne qui ont été rejouées.

Sept autres façons de faire ont été essayées, et écartées. Mettre l'exemplaire à jour sans rien jeter : Git le refuse. Mettre de côté les copies fabriquées avec le reste : leur reprise échoue quand la branche les porte déjà. Jeter les copies par `git restore` : la commande échoue le premier jour, quand le dépôt ne connaît pas encore la zone. Les mettre de côté, puis retirer la dernière mise de côté : c'était la version d'avant la sixième contre-lecture. Désigner chaque mise de côté par son identité, comme le contre-lecteur le proposait alors : cela tient, et rend préparé ce qui l'était, mais ce sont cinq gestes sous condition, que l'auteur ferait rarement. Faire rendre par Git ce qui était préparé, par le réglage que la septième propose : voir plus haut. Replacer les enregistrements de l'auteur après ce que la branche porte, en comparant aussi les états par lesquels ce geste passe, comme la huitième le propose : la comparaison arrête alors l'auteur pour un fichier que Git n'aurait pas touché, une fusion parmi ses enregistrements demande un second geste, et après un arrêt sur un conflit, la reprise que Git propose ne porte plus le réglage qui protégeait ses fichiers (rejoué). Une huitième est écartée sans avoir été essayée : préparer la mise à jour à part, et en vérifier le résultat avant de l'introduire chez l'auteur, comme la huitième contre-lecture le propose pour une garantie plus forte. Une répétition ne vaut le geste que faite avec les réglages de cet exemplaire, donc chez l'auteur. Reste une question, posée à l'auteur : replacer quand même, pour garder à son site un historique en ligne droite ([besoin](elicitation/besoin.md), question 27).

**Ce qui n'a pas été rejoué** : la commande elle-même, puisque le générateur n'existe pas. C'est le chemin Git qui a été essayé ; l'essai T42 de la [recette](recette.md) le joue avec elle.

## Quand l'hébergeur ne suit pas

`make copies EN_LIGNE=1` dit si le site sert ce que la dernière mise à jour a envoyé (hypothèse H96). Elle dit aussi, sur une ligne à part, si le dépôt public a changé depuis la dernière mise à jour menée à son terme sur ce poste : que le site serve le dernier envoi ne dit pas que cet envoi est d'accord avec les notes. Quand ce n'est pas le cas au bout de dix minutes, la commande ne répare rien : c'est chez l'hébergeur que cela se passe. Ce qui suit vient de sa documentation, relevée le 17 décembre 2026 (« Configuring a publishing source for your GitHub Pages site ») ; rien n'en a été essayé.

| Ce que dit la documentation | Ce que cela veut dire ici |
| --- | --- |
| Un site publié depuis une branche est toujours mis en ligne par une exécution que l'on retrouve dans l'historique des exécutions du dépôt | C'est là que se lit la raison d'un échec |
| Relancer cette exécution met en ligne le dernier enregistrement de la branche servie, et non celui de l'exécution d'origine | **On relance sans rien changer aux fichiers** : pas besoin d'un enregistrement vide |
| Un envoi ne déclenche la mise en ligne que s'il est fait par un compte qui administre le dépôt et dont l'adresse de courriel est vérifiée | L'exemplaire réservé à la mise à jour des copies doit envoyer au nom d'un tel compte. À constater à la mise en service (essai R19) |
| Un enregistrement envoyé par une fabrique de GitHub avec le jeton qui lui est prêté ne déclenche pas la mise en ligne | Une raison de plus de ne pas confier la mise à jour à une telle fabrique ([décision D04](decisions/D04-mise-a-jour-a-la-publication.md)) |
| Un dépôt qui contient des liens symboliques doit être publié par une fabrique | Les deux CV du site sont de tels liens ([décision D11](decisions/D11-servir-le-site-tel-quel.md)). Ils sont servis aujourd'hui, en entier, et le porteur du projet les garde tels quels (réponse Q29) : l'essai T10 dit, sur une copie du dépôt, s'ils le sont encore sans l'outil de l'hébergeur |

## Ce que l'hébergeur fait de ce dossier

Depuis le 19 décembre 2026, `docs/` est sur la branche que l'hébergeur sert : il est en ligne. L'outil de l'hébergeur est toujours en place, la [décision D11](decisions/D11-servir-le-site-tel-quel.md) n'étant pas appliquée : chaque fichier Markdown de `docs/` est devenu une page, à l'adresse de son fichier, où `.md` est remplacé par `.html`. Constaté le 20 décembre 2026 : `/docs/fr/README.html` répond ; ses liens vers les autres fichiers ont été réécrits de même, et celui de l'analyse mène à une page qui répond ; `/docs/fr/`, sans nom de fichier, répond « introuvable ». Relevé le 24 décembre 2026 : les 122 fichiers Markdown de `docs/` répondent chacun à son adresse en `.html`, et aucun à son adresse en `.md` ([état des lieux](etat-des-lieux.md), section 15).

La rédaction du 19 décembre disait encore que ce dossier n'était pas en ligne : ce n'était plus vrai depuis la mi-journée.

Ce que ce dossier deviendra dépend de la décision D11 :

| Si | Alors |
| --- | --- |
| Le site est servi tel quel (`.nojekyll`, hypothèse H91) | Les fichiers de `docs/` seront servis comme des fichiers de texte, à leur adresse. Ils ne seront plus des pages : les adresses en `.html` d'aujourd'hui cesseront de répondre, celle par où l'on entre dans cette spécification comprise. La question 42 du [besoin](elicitation/besoin.md) demande si c'est accepté, avant que le fichier soit posé ; l'essai T10 l'attend, et le constate |
| L'outil de l'hébergeur reste en place | C'est le cas aujourd'hui : chaque fichier Markdown de `docs/` est une page (hypothèse H45). Une suite de caractères réservée dans l'un d'eux ferait échouer la mise en ligne de tout le site |

Pour le second cas, deux précautions ont été prises, et une limite demeure :

- aucun fichier de `docs/` ne contient les suites de caractères réservées ; `make verifier` le contrôle ;
- les fichiers d'essai et les programmes ne sont pas des pages : ils sont servis tels quels ;
- les liens entre fichiers sont écrits pour être suivis sur GitHub. L'outil de l'hébergeur les réécrit pour le site : c'est constaté pour ceux du fichier d'entrée, pas pour chaque lien.

Le dépôt est public : le texte de la spécification l'est de toute façon. Le montrer sous le nom du site était une décision de son propriétaire : il l'a prise le 19 décembre 2026.
