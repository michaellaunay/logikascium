---
titre: "CF Mise en place"
type: mise-en-place
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-26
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
│   ├── eprouver_verifier.py    fausse deux cent deux fois une copie : un contrôle doit refuser chacune ; la retouche vingt-huit fois : ils doivent l'accepter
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
| Une élicitation menée jusqu'à son critère d'arrêt, sans que l'analyste propose de solution | Deux séries, six questions, posées sous forme de choix ; puis neuf réponses écrites, le 22 décembre 2026 : aux huit questions étoilées, et à la neuvième ; puis quinze autres, le 23, aux questions 10 à 23 et 25 ; puis, le 24, une déclaration sur les statuts de ses notes, qui n'est pas une réponse, et cinq réponses de plus, aux questions 21, 24 et 26 à 28 ; puis une, le soir du 25, à la question 30 ; puis une, le 26, à la question 51, trois le même jour, aux questions 31 à 33, et une l'après-midi, à la question 54. Le reste est devenu 146 hypothèses, dont quarante et une ont reçu une réponse : deux, H40 et H80, sont gardées selon la lecture que l'agent fait de la leur, et six ont été rejetées le 24, en tout ou en partie, avec ce que l'analyse avait bâti sur elles | L'agent a préféré avancer sur des réponses par défaut plutôt que multiplier les questions. **À faire** : une suite à ces séries. Les questions 29, 34 à 50, 52, 53 et 55, qui soumettent au porteur du projet ce que l'agent a lu dans ses réponses, et ce que la neuvième, la dixième, la onzième et la douzième contre-lecture y ont trouvé d'ouvert : la dixième a fait reprendre les questions 36 et 37 avant qu'elles soient tranchées, et écrire la 38 ; les 39, 40 et 41 viennent des réponses du 23 ; la onzième les a fait reprendre, avec la 38, et écrire les 42 à 45, dont la 42 est due dans le lot 0 ; les 46, 47 et 48 viennent des réponses du 24, qui ont aussi fait reposer la 29 ; la douzième a fait reprendre ces quatre-là, avec les 38, 39 et 40, et écrire les 49 et 50 ; la réponse du 25 à la question 30 a fait compléter la 35, et écrire les 51 et 52 ; celle du 26 à la question 51 a fait compléter la 35 de nouveau, et écrire la 53 ; celles du même jour aux questions 32 et 33 ont fait réduire la 40, compléter la 35 une troisième fois, et écrire la 54 ; celle de l'après-midi à la question 54 a fait réduire la 40 de nouveau, reprendre la 35, et écrire la 55. Plus aucune ne verrouille la mise en service : la question 28, qui le faisait, a reçu sa réponse. Les quatorze questions que les rapports de Codex avaient ajoutées au [besoin](elicitation/besoin.md), de la 14 à la 27, ont toutes reçu la leur ([journal](elicitation/journal.md), entrées 7 à 23) |
| L'humain vérifie trois termes du glossaire à la main, et coche les fusions de synonymes avant que l'agent les applique | L'agent a dressé les listes et les a appliquées lui-même | Personne n'était là pour cocher. **À faire** : relire le tableau des synonymes et celui des mots à deux sens du [glossaire](analyse/glossaire.md), et trois termes au choix dans le [tableau de suivi](analyse/suivi.md) |
| Un contre-lecteur d'un autre modèle que l'auteur | Le 16 décembre 2026, trois contre-lecteurs de la même famille que l'auteur, en lecture seule. Le 17, un autre modèle, Codex, à qui le porteur du projet a confié la spécification enregistrée ; le soir même, le même, sur la reprise ; le 18 au soir, le même encore, sur la seconde reprise ; le 19 au matin, sur la troisième ; le 19 en fin de matinée, sur la quatrième ; le 21, sur la cinquième, puis sur la sixième ; le 22, sur la septième ; le 23, sur la huitième, et sur ce que les réponses du porteur du projet avaient fait reprendre ; le 23 encore, sur la neuvième ; puis sur ce que quinze réponses de plus avaient fait reprendre, dans un rapport remis le 24 ; le 25, sur la onzième, et sur ce que cinq réponses de plus avaient fait reprendre | Sa première lecture a trouvé ce que les trois autres n'avaient pas vu : deux enchaînements qui remettaient en ligne un texte retiré. Sa seconde en a trouvé deux autres, dans ce que la reprise venait d'écrire. Sa troisième a trouvé un état de départ que le modèle des ordres de passage ne regardait pas, et un intervalle dans la mise en service. Sa quatrième a trouvé, sur un seul poste, un envoi dit échoué qui pouvait aboutir après un retrait, et un site sans réglage du périmètre pris pour un site qui n'a pas encore ouvert. Sa cinquième a trouvé, dans la fermeture que la reprise venait d'écrire, un refus pris pour la preuve qu'un envoi ne pouvait plus aboutir, et un envoi parti d'un autre état que celui que le poste avait noté. Sa sixième a trouvé, dans les gestes de reprise que cette fermeture demandait à l'auteur, une mise de côté qui pouvait emporter un travail plus ancien, deux écritures dont l'ordre préparait le retour d'une copie retirée, et une branche des notes qui pouvait revenir à un état qu'elle avait déjà porté, où un envoi dit sans suite aboutissait. Sa septième a trouvé, dans les gestes qui remplaçaient ces mises de côté, une mise à jour de l'exemplaire qui changeait ce que l'auteur avait préparé pour son prochain enregistrement ; et, sans aucun envoi en suspens, une lecture en retard du dépôt public qui faisait refaire la copie d'une note retirée. Sa huitième a trouvé, dans la comparaison que cette reprise venait d'écrire, un fichier de l'auteur que Git ne suit pas et que la mise à jour de l'exemplaire effaçait quand même ; et, dans la mémoire que le poste venait de recevoir, une publication d'avant cette mémoire qui, relue en retard, était crue, ramenait la copie d'une note retirée, puis faisait refuser les lectures justes. Sa neuvième a trouvé, dans ce que l'agent avait tiré des réponses du porteur du projet : une règle de dossier que la réponse sur les brouillons ne dit pas, et qui laissait copier 57 notes au statut `brouillon` et leurs traductions ; un effacement que la chaîne de publication ne fait pas, quand la réponse sur la note sensible s'en remet à elle ; et une traduction corrigée à la main, comme le mode d'emploi du coffre le dit, que le poste ne croyait pas. Sa dixième a trouvé, dans cette neuvième reprise : un passage ôté d'une note qui reste publique, que sa traduction gardait en ligne après une mise à jour réussie, quand la question posée au porteur du projet le disait traité comme un retrait ; une correction de traduction que la mémoire de l'outillage pouvait remplacer par la version d'avant ; une seconde vérification du lecteur de notes qui relisait la publication qu'on venait de lui remettre ; une tentative d'envoi ancienne, relue en retard, qui passait avant une publication acceptée depuis ; et un conflit réglé à la main, dans un second exemplaire, où un réglage de Git écartait sans un mot ce que l'auteur avait enregistré. Sa onzième, faite avec la seizième demande, a trouvé, dans ce que les quinze réponses du 23 décembre 2026 avaient fait écrire : une adresse anglaise qui pouvait conduire à la traduction d'une autre note ; une image qu'une copie gardée montrait encore après le retrait de sa note ; un essai du site servi tel quel qui n'attendait pas la disparition des pages de cette spécification ; un lien d'une copie gardée qui menait à une autre note que celle qu'il annonçait ; et un bandeau qui taisait ce que la page savait. Sa douzième, faite avec la dix-septième et la dix-huitième demande, a trouvé, dans ce que son onzième rapport et les cinq réponses du 24 décembre 2026 avaient fait écrire : une commande qui pouvait supprimer un dépôt Git entier, rangé à la place d'un fichier suivi, et réussir ses vérifications ; une traduction qui faisait refaire la copie d'une note retirée, revenue au dépôt public ; deux postes à jour dont les publications se chevauchent, et qui annulent un retrait ; une note déjà publique qui repasse au statut `brouillon`, et reste publiée sans nouveau geste ; une adresse qui menait à deux notes selon la langue ; et une image qu'un renommage ne retire pas. **À faire** : faire contre-lire ce que le dixième rapport a fait réécrire, avec la quinzième demande ci-dessous, qui n'a pas servi ; puis ce que le douzième a fait reprendre, avec la dix-neuvième ; puis ce que les réponses du 25 et du 26 décembre 2026 ont fait reprendre, avec la vingtième ; puis ce que ses quatre réponses du 26, aux questions 31 à 33 puis à la question 54, ont fait reprendre, avec la vingt et unième, récrite l'après-midi |
| Des enregistrements petits, sur une branche, jamais sur la branche principale | La spécification a été enregistrée en une fois, le 17 décembre 2026, sur la branche `spec/copies-froides`, sans envoi. Les corrections de la seconde contre-lecture ont été enregistrées à part, le même jour et toujours sans envoi, en deux fois : le rapport du contre-lecteur, tel qu'il l'a rendu, puis la spécification reprise et ses programmes de contrôle. La règle vaut pour son second rapport et pour ce qu'il a fait reprendre, le 18, puis pour le troisième et le quatrième, traités le 19. Ce jour-là, la branche a été fusionnée dans la branche principale, et l'une et l'autre envoyées, par le porteur du projet ou à sa demande. La règle vaut encore pour le cinquième rapport, traité le 20, pour le sixième, traité le 21, pour le septième et pour le huitième, traités le 22, pour le neuvième et le dixième, traités le 23, pour le onzième, traité le 24, et pour le douzième, traité le 25, sur la même branche | L'enregistrement n'a été demandé qu'une fois le travail fini. Les étapes ne sont donc pas dans l'historique du dépôt : elles sont dans le [journal](elicitation/journal.md), dans les [contrôles](analyse/controles.md) et dans la [contre-lecture](contre-lecture/README.md). La branche principale est celle que l'hébergeur sert : la spécification est en ligne depuis le 19 décembre 2026 (« Ce que l'hébergeur fait de ce dossier », plus bas). **À faire** par le porteur du projet : relire |
| Chaque fichier écrit par un agent porte `metadata_verifiees: false` jusqu'à ce qu'un humain l'ait relu | C'est le cas de tous | Aucun n'a été relu : c'est l'état normal d'une proposition |
| Le gabarit des scénarios est dans `analyse.md` | Il y est | Il manquait dans la première version |

## Contrôler

Depuis le dossier `docs/` :

| Commande | Ce qu'elle fait | Quand |
| --- | --- | --- |
| `make suivi` | Refait le tableau glossaire × scénarios | Après toute retouche d'un scénario ou du glossaire |
| `make crud` | Refait la matrice objets × scénarios ; s'arrête en erreur si une lettre cite une étape absente | Après toute retouche d'un scénario ou des objets |
| `make croquis` | Retrace les images des croquis ; s'arrête en erreur si un texte déborde de son cadre | Après toute retouche d'un croquis |
| `make verifier` | En-têtes lisibles, liens entre fichiers, numéros d'hypothèses, de décisions, de scénarios et d'essais ; une recette qui n'est pas vide ; un essai par scénario et un scénario par essai, une fiche par scénario et un scénario par fiche ; une seule ligne par essai, entière, sans cellule vide, dans le tableau prévu pour elle ; pas d'hypothèse vidée de son texte, ni sortie de son tableau ; des numéros écrits d'une seule façon ; chaque essai dans un lot, et un seul ; un plan des lots qui se tient : un lot, une démonstration ; un scénario, un lot ; un essai dans le lot de son scénario, ou dans celui que nomme la colonne « Quand » de la recette ; pas de décision ni de scénario en double ; l'index des fiches QQOQCP, recompté dans les fiches, et dont chaque ligne mène à la fiche qu'elle nomme ; caractères que l'outil de l'hébergeur prendrait pour des instructions ; un type, un numéro, un titre et un nom de fichier qui s'accordent, pour chaque décision, chaque scénario, chaque fiche et chaque croquis, sous un seul titre de premier niveau ; un en-tête qui n'écrit aucune clé deux fois, et où un numéro est un nombre entier. **Depuis le 21 décembre 2026, le Markdown est lu par un lecteur de Markdown, et jugé sur ce qu'il affiche.** Un titre, un tableau, une cellule, un lien sont ceux qui s'affichent : un tableau mis dans un bloc de code, en retrait, ou sous une ligne de tirets qui n'a pas la largeur de ses titres, n'en est pas un ; une ligne a autant de cellules que son tableau a de colonnes, dans tous les fichiers ; une cellule ne compte que pour ce qu'elle montre, ni pour la cible ni pour le titre d'un lien. Un identifiant, lui, se lit tel qu'il est écrit, sans gras ni lien. Un lien mène à un fichier qui existe et, s'il vise un titre, à un titre que ce fichier porte ; il a une cible, et s'affiche en lien. Un renvoi se lit jusqu'au bout de ses chiffres, dans ce qui est écrit comme dans ce qui s'affiche. Rien n'est caché ni déguisé : ni balise ni commentaire HTML hors du code ; ni espace insécable, ni caractère qui ne se voit pas, ni lettre d'un autre alphabet, ni chiffre d'une autre écriture, écrits tels quels ou par leur code ; ni, hors du code, une écriture que GitHub ou le site lisent autrement que du texte, comme le tilde qui barre. Un tableau se reconnaît à ses titres : qui renomme une colonne la renomme aussi dans le programme. **Depuis le 22 décembre 2026**, une image ne tient lieu de texte ni dans une cellule ni dans un titre, et ce qu'elle nomme ne compte pas pour ce qui s'affiche ; une ligne de tableau ne s'écrit ni dans une citation ni dans une liste ; un lien du dépôt ne pose pas de question à un fichier, ne vise un titre que par un croisillon écrit tel quel, et ne se termine par une barre que s'il mène à un dossier ; les colonnes que les programmes interprètent, « Quand » et « Qui » de la recette, « Essais » et « Scénarios » des lots, ne s'écrivent qu'en texte seul, d'une des façons prévues ; et deux écritures de plus sont refusées hors du code, parce que GitHub les lit autrement que du texte : une case à cocher en tête de puce, et deux signes dollar dans un même paragraphe. **Depuis la huitième contre-lecture, le même jour**, le chemin d'un lien se lit segment par segment, comme une adresse : un point final annonce un dossier, comme une barre finale, et une barre oblique écrite par son code est refusée ; la cible d'une image est un fichier d'image ; un lot ne cite pas deux fois le même essai, ni le même scénario ; et une ligne qui s'affiche avec une barre verticale en tête est cherchée dans ce que le lecteur affiche, et plus seulement dans le fichier. **Depuis la neuvième contre-lecture, le 23 décembre 2026**, chaque entrée du journal a son empreinte dans `elicitation/journal.sha256` : une entrée changée après coup, une entrée retirée, une entrée sans empreinte sont trois fautes ; une réponse du porteur du projet, donnée après la création du fichier des hypothèses, est citée mot pour mot, après son jour, dans la colonne « Tranché » d'une hypothèse au moins ; et le chemin d'un lien n'écrit pas deux barres obliques de suite. **Depuis la dixième contre-lecture, le même jour**, le fichier des empreintes commence par celle du chapeau du journal, sous le numéro 0, et se suit sans trou ni désordre jusqu'à la dernière entrée ; chaque titre du journal est celui d'une entrée, et chaque morceau finit par sa dernière ligne de texte ; quand le dossier est dans un dépôt Git, aucune empreinte du dernier enregistrement n'a changé, disparu ou bougé ; une réponse se cite en entier, d'un guillemet à l'autre, sous le jour de l'entrée du journal qui la porte, et seulement dans les hypothèses que sa question nomme ; une adresse ne s'écrit pas nue hors du code ; un lien ne vise une partie que d'un fichier dont le contrôle lit les titres ; le chemin d'un lien ne porte aucun caractère de commande ; et ce que la ligne « Fonde » d'une fiche de décision cite est, dans les deux sens, ce que les hypothèses disent peser sur elle : c'est un contrôle né de cette reprise, la comparaison faite à la main ayant trouvé un écart deux fois de suite. **Depuis la onzième contre-lecture, le 24 décembre 2026**, le journal dit, dans un tableau, quelles hypothèses citent chaque réponse, et ce tableau est comparé aux colonnes « Tranché » dans les deux sens ; les mots « Réponse Q… » ne s'écrivent dans une colonne « Tranché » que pour citer, sous la forme lue ; une liste numérotée porte les numéros que le lecteur affiche ; une adresse de courriel ne s'écrit pas nue hors du code ; et un texte de bandeau, où qu'il soit cité, est l'un de ceux des deux tableaux d'états du croquis 02, à la date et à l'heure près. **Depuis la douzième, le 25** : un lien mène au fichier que ses mots nomment ; le mot « journal » d'une citation est un lien, lu tel qu'il est écrit ; aucun autre jour ne s'écrit entre le jour lu et la réponse qu'il date ; des mots qu'une ligne d'hypothèse prête à une réponse se lisent dans cette réponse ; un texte de bandeau se compare à ceux de sa langue, avec les mots de son lien et les deux écritures du gras ; chacun des deux tableaux d'états du croquis 02 porte ses six lignes, une fois chacune et dans l'ordre ; le premier scénario que ce croquis nomme pour un état en montre le texte ; et le nom d'une image écrit entre deux deux-points est refusé hors du code | Avant chaque enregistrement |
| `make eprouver` | Fausse deux cent deux fois une copie de la spécification, dans un dossier provisoire, et s'assure que `make verifier` refuse chacune, ou `make ordres` pour les huit qui touchent au tableau de la décision D04, ou `make langues` pour les onze qui touchent à l'hypothèse H121 ou à l'essai qui la joue, ou `make journal` pour celle qui retire une empreinte. Elle retouche aussi la copie de vingt-huit façons qui ne sont pas des fautes, et s'assure que les trois premiers programmes les acceptent : un contrôle qui refuserait tout ne prouverait rien non plus. Elle distingue un contrôle qui s'est trompé d'un cas qu'elle n'a pas su préparer, et le dit par deux codes de retour différents. Un contrôle qui ne refuse rien ne prouve rien : le contre-lecteur avait faussé la spécification de trois façons pour son premier rapport, de quatre autres pour le second, de cinq autres pour le troisième, de sept autres pour le quatrième, sans que les contrôles le voient ; de onze autres pour le cinquième, dont huit passaient encore ; de neuf autres pour le sixième, dont sept passaient encore ; de huit autres pour le septième : sept passaient encore, et la huitième n'était arrêtée que parce que le banc d'épreuve ne savait plus préparer deux de ses cas ; de huit autres pour le huitième, qui passaient toutes : sept sont refusées depuis, et la huitième, une alerte de GitHub écrite comme une citation, reste admise, et le banc d'épreuve s'en assure ; de sept autres pour le neuvième, qui passaient toutes : six sont refusées depuis, et la septième, une demande devenue deux dans ce qu'un essai constate, reste admise par les contrôles, c'est le programme de cet essai qui en fait une assertion ; de douze autres pour le dixième : onze passaient, et la douzième arrêtait le vérificateur sur une erreur de programme ; les douze sont refusées depuis, et son témoin, un nombre changé dans ce qu'un essai constate, reste admis pour la même raison. Cinq cas et une retouche admise s'y sont ajoutés le 23 décembre 2026, sans contre-lecture : ils éprouvent le contrôle des réponses citées, étendu ce jour-là aux colonnes « Tranché » qui citent plusieurs réponses. Le 24, pour son onzième rapport, le contre-lecteur l'a faussée de douze autres façons, qui passaient toutes : neuf sont refusées depuis ; trois restent admises, où deux phrases se contredisent d'un fichier à l'autre, ou un essai attend l'inverse de ce qu'il devrait, ce dont aucun programme ne juge. Quatre cas et cinq retouches admises ont été cherchés ensuite, sur les contrôles nouveaux. Le 25, pour son douzième rapport, il l'a faussée de douze autres façons, qui passaient toutes une à une : onze sont refusées depuis ; la douzième reste admise, un essai qui attend la copie que le scénario interdit, ce dont aucun programme ne juge avant que l'essai existe. Treize cas et sept retouches admises ont été cherchés ensuite, sur les contrôles resserrés et sur le nouveau. Le 26, sans contre-lecture, sept cas et une retouche admise s'y sont ajoutés, pour le contrôle des textes du bandeau, que les réponses du jour ont fait reprendre puis récrire : un cas le matin, six cas et la retouche l'après-midi | Après toute retouche du vérificateur ; avant chaque enregistrement |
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
est spécifié dans docs/fr/. Quarante et une hypothèses ont reçu la
réponse du porteur du projet, du 16 au 26 décembre 2026. Treize restent
à confirmer avant les autres : ce que l'agent a lu dans ses réponses
(H129, H132, H134 à H138, H140, H144 et H146), et ce que deux
contre-lectures ont fait écrire depuis (H139, H141 et H142) ; s'y
ajoutent deux clauses de H128, que soumet la question 52, et une de
H143, que soumet la question 53.
On ne réalise rien de ce qui dépend de l'une d'elles avant la réponse à
la question du besoin qui la soumet : les échéances sont dans
docs/fr/lots.md.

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

Le contre-lecteur n'a pas assisté à la conversation, et c'est voulu : il juge ce qui est écrit, pas ce qu'on voulait dire. La méthode recommande un autre modèle que celui qui a écrit. Une première contre-lecture a été faite par trois agents de la même famille que l'auteur, chacun sur une partie : leurs rapports, ce qui en a été fait et leurs limites sont dans [contre-lecture/](contre-lecture/README.md). Celle d'un autre modèle a été faite le 17 décembre 2026 : le porteur du projet l'a confiée à Codex, dont le rapport est dans le même dossier. Le soir même, Codex a relu la reprise avec la sixième demande ci-dessous ; son second rapport, traité le 18, est au même endroit. Le 18 au soir, il a relu cette seconde reprise avec la septième demande ; son troisième rapport, traité le 19, y est aussi. Le 19 au matin, il a relu cette troisième reprise avec la huitième demande ; son quatrième rapport, traité le même jour, y est aussi. Le même jour encore, il a relu cette quatrième reprise avec la neuvième demande ; son cinquième rapport, traité le 20, y est aussi. Le 21, il a relu cette cinquième reprise avec la dixième demande ; son sixième rapport, traité le même jour, y est aussi. Le même jour encore, il a relu cette sixième reprise avec la onzième demande ; son septième rapport, traité le 22, y est aussi. Le 22, il a relu cette septième reprise avec la douzième demande ; son huitième rapport, traité le même jour, y est aussi. Le 23, il a relu cette huitième reprise avec la treizième demande, et avec elle ce que les neuf réponses du porteur du projet avaient fait reprendre ; son neuvième rapport, traité le même jour, y est aussi. Le même jour encore, il a relu cette neuvième reprise avec la quatorzième demande ; son dixième rapport, traité le même jour, y est aussi. Le 24, il a relu avec la seizième demande ce que les quinze réponses du 23 décembre 2026 avaient fait reprendre ; son onzième rapport, traité le même jour, y est aussi. Le 25, il a relu avec la dix-septième et la dix-huitième demande ce que ce onzième rapport, puis les cinq réponses du 24 décembre 2026, avaient fait reprendre ; son douzième rapport, traité le même jour, y est aussi. **Ce que le dixième rapport a fait réécrire n'a pas été contre-lu pour lui-même : la quinzième demande n'a pas servi. Ce que le douzième a fait reprendre ne l'a pas été non plus, ni ce que la réponse du porteur du projet à la question 30, le 25 décembre 2026, a fait reprendre ensuite.**

Vingt et une demandes prêtes à l'emploi, à donner l'une après l'autre. La sixième a servi à faire relire les corrections de la première contre-lecture de Codex, la septième celles de la seconde, la huitième celles de la troisième, la neuvième celles de la quatrième, la dixième celles de la cinquième, la onzième celles de la sixième, la douzième celles de la septième, la treizième celles de la huitième, avec ce que les réponses du porteur du projet avaient fait reprendre le 22 décembre 2026 : celle sur les brouillons, les sept autres, puis celle sur la note sensible ; la quatorzième a servi pour celles de la neuvième ; la quinzième sert pour celles de la dixième, et n'a pas encore servi ; la seizième a servi pour ce que les quinze réponses du 23 décembre 2026 ont fait reprendre ; la dix-septième a servi pour celles de la onzième : ce qu'elle dit de la question 28 date d'avant sa réponse ; la dix-huitième a servi pour ce que les cinq réponses du 24 décembre 2026 ont fait reprendre ; la dix-neuvième sert pour celles de la douzième, et n'a pas encore servi ; la vingtième sert pour ce que les réponses du 25 et du 26 décembre 2026 ont fait reprendre, et n'a pas servi non plus : elle a été récrite le 26, la seconde réponse corrigeant une lecture de la première ; la vingt et unième sert pour ce que ses quatre réponses du 26, aux questions 31 à 33 le matin puis à la question 54 l'après-midi, ont fait reprendre, et n'a pas servi : elle a été récrite l'après-midi, la dernière réponse corrigeant une lecture de la précédente. La douzième annonce deux remarques non suivies, quand la section qu'elle fait lire en énumère cinq : le contre-lecteur l'a relevé. Elle a servi telle quelle, et reste telle quelle. La dix-septième annonce quatre propositions non suivies, quand la liste de la section qu'elle fait lire a six entrées : le contre-lecteur l'a relevé aussi. Elle reste telle quelle de même, et la dix-neuvième donne le compte de sa liste.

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

```text
Lis l'entrée 23 de docs/fr/elicitation/journal.md : cinq réponses du
porteur du projet, du 24 décembre 2026, aux questions 21, 24, 26, 27 et 28.
Puis les hypothèses H01, H107, H112, H114, H120, H122, H123, H125, H126,
H127 et H140, la décision D04 en entier, les décisions D03, D07 et D12, le
croquis 05, les questions 29 et 46 à 48 du besoin, l'état des lieux
(section 16), le tableau « Dans le coffre » et la section « Quand l'envoi
de l'auteur n'a pas abouti » de docs/fr/mise-en-place.md, docs/fr/lots.md,
et les essais T5, T27, T41, T42 et T43 de la recette.
Pour chaque réponse :
- la colonne « Tranché » la cite-t-elle mot pour mot, sous son jour ?
- ce que l'analyse en tire est-il dans les mots de la réponse ? Sinon,
  est-ce dit, et soumis par une question du besoin ?
- un fichier dit-il encore la règle d'avant ?
Trois réponses reposent sur un fait de l'outillage du coffre : il tiendrait
le tour de publication (Q31) ; on n'y publierait pas sans avoir envoyé, ni
envoyé sans avoir mis à jour (Q32) ; un brouillon rangé hors du dossier ne
serait publié que si l'auteur l'a forcé (Q35). L'analyse dit avoir retrouvé
le premier, et pas les deux autres (constats C54 à C56). Refais ces trois
vérifications sans lire les siennes, et dis ce que tu trouves.
Plus aucun envoi des notes n'est noté ni suivi (Q33). Cherche une suite de
gestes documentés, sur un poste puis sur deux, après laquelle une commande
dit que tout va bien alors que la copie d'une note retirée est en ligne ;
dis pour chacune si la spécification l'écrit comme une limite, et si
l'essai T41 la constate. Cherche aussi une phrase qui compte encore sur la
note d'un envoi des notes, sur un jeton, ou sur un envoi en force
conditionné.
L'état acquis du dépôt public ne vient plus que du nom que la chaîne remet
à la mise à jour qu'elle lance (H125). Cherche une commande, un arrêt ou
une reprise où il s'écrit autrement, où il recule, ou après lequel plus
aucune commande ne part sans un geste que la spécification ne donne pas.
Les commandes des copies prennent le tour du coffre (H107, D04, « Le
tour »). Lis ce que la spécification dit de son verrou, de sa trace, de
son attente et de son code de sortie, et compare-le à l'outillage du coffre
si tu y as accès. Cherche une façon de lancer la mise à jour depuis la
chaîne où le tour n'est pas reconnu tenu, ou est rendu trop tôt.
L'auteur met lui-même son exemplaire à jour, avec Git, et la commande
`make copies FUSIONNER=` est retirée (Q34, H122). Cherche un fichier qui la
nomme encore hors d'un passage daté ; un état de l'exemplaire, pendant ou
après ce geste, d'où `make copies POUSSER=1` part alors qu'elle devrait
refuser ; et ce que `make copies JETER=1` peut perdre.
Un brouillon est une note qui en porte le statut ; rangé ailleurs que sous
un dossier `brouillons` et publié, il a sa copie, qui dit son statut dans
sa fiche (Q35, H126, H140). Cherche un fichier vivant qui emploie encore
« brouillon » pour « rangé sous un dossier `brouillons` », une page qui
tait ce statut, et une règle qui écarte encore une note pour ce statut.
Lis enfin docs/scripts/lecture.py, verifier.py et eprouver_verifier.py.
Cherche une réponse citée de travers que `make controle` accepte, puis une
altération des fichiers qu'il accepte encore. Rends une liste, sans rien
corriger.
```

```text
Lis l'entrée 24 de docs/fr/elicitation/journal.md : ce que la douzième
contre-lecture a fait reprendre, le 25 décembre 2026. Puis la section
« Douzième rapport de Codex » de docs/fr/contre-lecture/README.md, les
hypothèses H11, H16, H49, H67, H70, H80, H112, H118, H120, H122, H125,
H128, H131, H136, H139, H140, H141 et H142, les décisions D02 à D07 et D10,
le tableau des moyens de docs/fr/decisions/README.md, les descriptions des
croquis 01, 02, 04, 05 et 06, les questions 1, 24, 28, 29, 38 à 40 et 46
à 50 du besoin, l'état des lieux (section 17), docs/fr/lots.md, le tableau
« Dans le coffre » et la section « Quand l'envoi de l'auteur n'a pas
abouti » de docs/fr/mise-en-place.md, et, dans la recette, les états du
dépôt public d'essai ajoutés ce jour-là et les essais T1, T5, T10, T11,
T12, T14, T18, T20, T27, T31, T32, T36, T40, T41, T42, T43, T45, T48, T49
et T50.
Pour chaque remarque du rapport :
- la correction annoncée est-elle écrite là où la section le dit ?
- règle-t-elle le cas, ou seulement l'exemple donné ?
- contredit-elle un scénario, une autre décision ou une réponse du journal ?
La liste de ce qui n'est pas suivi a huit entrées : sept propositions qui
ne sont pas suivies, ou pas d'office, et une variante que les contrôles
acceptent encore. Dis si les raisons données tiennent.
L'analyse dit avoir rejoué tes huit programmes, et en avoir écrit sept de
plus (état des lieux, section 17 ; constats C58 à C65 du journal). Refais
ceux que tu peux sans lire ses résultats, et dis ce qui diffère.
La commande qui jette les copies préparées examine l'exemplaire et la zone
avant d'écrire, et refuse de partir devant un dépôt Git, un dossier qui ne
se lit pas ou une opération de Git inachevée (H122, D04, essai T42).
Cherche ce qu'elle peut encore perdre : un dépôt que l'examen ne voit pas,
un état que Git ne signale par aucun témoin, ce qui change entre l'examen
et l'écriture. Un fichier suivi devenu simple dossier n'est pas refusé :
dis si la raison donnée tient devant un cas où l'auteur perd un travail.
Le nom que remet la chaîne de traduction n'est tenu pour acquis que s'il
descend de l'état acquis sans rien changer hors du dossier des traductions
(H141, question 49 ; les deux examens de Git sont au tableau des moyens ;
essai T41). Cherche une traduction ordinaire que la règle arrête, une
suite où elle laisse passer une note revenue, ce qu'elle fait dans un
clone sans historique, et un arrêt après lequel plus aucune commande ne
part sans un geste que la spécification ne donne pas.
Deux postes dont le coffre est à jour peuvent annuler un retrait si leurs
publications se chevauchent : le cas n'est pas fermé. La spécification
l'écrit comme une limite (D04, « Une quatrième »), suppose que l'auteur
mène chaque publication à son terme avant d'en commencer une autre, et le
lui fait confirmer (question 46). Dis si cette supposition est écrite
partout où une promesse en dépend, et cherche un enchaînement qu'elle ne
couvre pas.
L'essai T41 joue un envoi ancien de trois façons. Dis si chacune a la fin
que Git lui donne, et ce que le lot 0 doit constater chez GitHub pour que
l'essai tienne.
Une note déjà publique qui repasse au statut de brouillon reste publiée ;
le compte rendu la nomme à chaque mise à jour (croquis 05, ligne 12
quater ; H140), et la question 29 isole le cas. Dis si le porteur du
projet peut y répondre sans relire l'analyse, et cherche un endroit où un
brouillon publié est proposé aux moteurs de recherche sans qu'aucune ligne
le dise.
Une adresse n'a qu'un titulaire, dans les deux langues, et sa reprise est
définitive (H142, question 50 ; essais T20, T36 et T45). Cherche une suite
de renommages, de retraits et de retours après laquelle deux pages se
disent la même note, une page relais mène ailleurs qu'à son titulaire, ou
le lecteur de notes et la mise à jour ne choisissent pas la même note.
Renommer une image ne la retire pas : il faut supprimer son fichier, ou en
changer le contenu (H136, H118, essais T11 et T48). Cherche un geste
documenté après lequel l'auteur croit encore une image retirée.
« La source », dans le second texte d'une copie non vérifiée, est tout ce
dont la page est faite ; le sommaire a deux textes d'échec (croquis 02 et
04, D06, essais T12, T31, T32 et T36). Cherche un état où la page affiche
un texte quand l'autre est vrai.
Sept colonnes « Tranché » sont complétées après leur citation (H11, H16,
H80, H112, H118, H120 et H122). Dis si chacune sépare ce que la réponse
décide de ce qui reste posé, et si un complément change le sens des mots
cités.
Le générateur examine le tour qu'il hérite de la chaîne avant de s'en
servir (D04, « Le tour » ; essai T40). Cherche un héritage incohérent
qu'il accepte, et un héritage ordinaire qu'il refuse.
Lis enfin docs/scripts/lecture.py, verifier.py et eprouver_verifier.py. Le
contrôle 23 compare les mots d'un lien au fichier où il mène ; les
contrôles 17, 19 et 22 sont resserrés. Cherche un lien dont les mots
nomment un fichier et qui mène à un autre, une réponse citée de travers,
un texte de bandeau faux que le contrôle 22 ne lit pas, puis une
altération des fichiers que `make controle` accepte encore. Rends une
liste, sans rien corriger.
```

```text
Lis les entrées 25 et 26 de docs/fr/elicitation/journal.md : deux réponses
du porteur du projet, le 25 décembre 2026 à la question 30 du besoin, le 26
à la question 51, et ce qu'elles ont fait reprendre. Tu n'as pas les
conversations où il a répondu : ses réponses sont dans les tableaux de ces
entrées, aux lignes Q36 et Q37. La seconde corrige une lecture que l'agent
avait faite de la première : ne juge la spécification que dans son état
d'aujourd'hui. Lis ensuite les hypothèses H128, H129, H143 et H144, les
questions 30, 35 et 51 à 53 du besoin, les décisions D01, D02, D03, D06,
D09 et D10, le tableau des moyens de docs/fr/decisions/README.md, les
scénarios 6 et 23 et leurs fiches QQOQCP, la description du croquis 06,
l'état des lieux (sections 18 et 19), docs/fr/lots.md (lots 5 et 6), et,
dans la recette, la variante B35 et les essais R06, R23, T44 et T51.
Compare d'abord les mots des réponses à ce que la spécification leur fait
dire :
- la colonne « Tranché » de H128 sépare-t-elle ce que la réponse décide,
  ce que l'agent y lit et ce qui reste supposé ? Une clause dite décidée
  l'est-elle par les mots cités ? Mêmes questions pour celle de H143, que
  la réponse Q37 tranche clause par clause.
- la réponse Q37 n'écrit pas la lettre du troisième point de la question
  51. L'agent lit que les mots qui suivent le « oui » du deuxième point y
  répondent. Dis si cette lecture tient.
- elle nomme un numéro de commit de la note, plus récent que celui de la
  copie. L'agent ne l'applique pas à la lettre (H144, constats C67 à
  C69) : il garde la comparaison des empreintes. Refais ces trois constats
  sans lire leur résultat, sur le dépôt public et dans js/notes-viewer.js,
  et dis si la lettre pouvait être appliquée, et à quel prix. Dis si la
  question 53 permet au porteur du projet d'y répondre sans relire
  l'analyse.
- la réponse Q36 redit un parcours où la note est chargée à chaque
  ouverture, puis comparée. L'analyse ne l'a pas appliqué : elle compare
  d'abord des empreintes (D06), et laisse la question 35 posée. Dis si
  elle pouvait le faire sans contredire les deux réponses, et cherche une
  phrase de la spécification qui dit encore le contraire de ce qu'elles
  décident, ou qui attend encore les tracés avant de remplacer.
Cherche ensuite, dans la décision D06 :
- un état où la copie reste à l'écran sans fin, ou plus de huit secondes
  après que le texte de la note du jour est mis en forme ;
- un état où la page remplace avant que le texte, un passage inclus ou
  une formule soit prêt, sans que la borne soit atteinte ;
- ce que la page montre, à la borne, à la place d'un passage inclus qui
  manque encore, et ce qu'elle devient si sa lecture échoue ensuite ;
- un texte que le garde-fou de publication aurait refusé, affiché parce
  qu'un fichier inclus est lu après le remplacement ;
- un retrait établi qui attendrait quoi que ce soit avant d'être
  appliqué ;
- ce que devient la page quand la bibliothèque des diagrammes ou celle
  des formules ne se charge pas, quand un tracé échoue, quand le visiteur
  fait défiler la page ou suit un lien pendant l'attente, et quand les
  tracés changent la hauteur de la page après le remplacement ;
- un bandeau qui affirme, pendant l'attente ou après la borne, autre
  chose que ce que la page sait.
Le tableau des moyens dit que la page refaite se prépare dans un élément
qui n'est pas dans la page, formules comprises. Dis si cela tient avec la
bibliothèque que le site sert, et si l'essai T51 suffit à le constater.
Pour une note sans copie, le lecteur de notes garde son ordre
d'aujourd'hui : le texte d'abord, le reste à mesure (constat C66,
scénario 23, réponse Q37). Sur une copie, la page attend les passages
inclus et les formules. Dis si les deux règles se contredisent.
Le scénario 23 est nouveau. Dis s'il contredit les scénarios 3, 10, 12 et
16, la décision D10 ou l'essai T44, et si l'essai R23 constate ce que le
scénario raconte.
Refais le constat C66 sans lire son résultat : lis notes.html et
js/notes-viewer.js, et dis ce que le lecteur de notes montre pendant qu'il
charge une note, et dans quel ordre.
Lis enfin docs/scripts/verifier.py et eprouver_verifier.py. Le vérificateur
n'a pas changé pour ces deux reprises ; au banc d'épreuve, les cas 11 et
17, qui inventaient un scénario 23, inventent le 24. Cherche une réponse
citée de travers que le contrôle 19 accepte, puis une altération des
fichiers que `make controle` accepte encore. Rends une liste, sans rien
corriger.
```

```text
Lis les entrées 27 et 28 de docs/fr/elicitation/journal.md : quatre
réponses du porteur du projet, le 26 décembre 2026, aux questions 31, 32
et 33 du besoin le matin, puis à la question 54 l'après-midi, et ce
qu'elles ont fait reprendre. Tu n'as pas la conversation où il a répondu :
ses réponses sont dans les tableaux de ces entrées, aux lignes Q38, Q39,
Q40 et Q41. La dernière corrige une lecture que l'agent avait faite de la
troisième : la spécification est écrite dans l'état que donne la réponse
Q41, et l'entrée 27 décrit un état qui n'a duré que quelques heures. Lis
ensuite les hypothèses H130, H131, H133, H138, H145, H146, H53, H74, H14
et H15, les questions 17, 31 à 33, 35, 40, 54 et 55 du besoin, les
décisions D01, D06, D07, D08 et D09, le tableau des moyens de
docs/fr/decisions/README.md, la description et le dessin des croquis 01,
02 et 03, la description du croquis 04, les scénarios 1, 2, 4, 5, 6, 7, 9
et 11 et leurs fiches QQOQCP, le glossaire au terme « Bandeau de copie »
et aux mots « source », « original », « mise à jour » et « à jour »,
l'état des lieux (sections 20 et 21), et, dans la recette, la variante
B36 et les essais R01, R02, R04, R05, R06, R07, R08, R09, R11, T4, T12,
T23, T28, T44, T46, T48 et T51.
Compare d'abord les mots des réponses à ce que la spécification leur fait
dire :
- la réponse Q38 nomme le SVG, et non Excalidraw. L'agent lit qu'un dessin
  est couvert par son tracé. Dis si cette lecture tient, et si une règle
  de la spécification donne encore un SVG en texte, ou l'empêche d'être
  affiché sans JavaScript.
- la réponse Q39 donne des premiers mots, et garde ce qui suit les deux
  points. Dis si la phrase retenue garde bien tout ce qui suivait, si les
  deux retouches faites aux mots cités, que la réponse Q41 accepte, sont
  dites partout où la phrase est citée, et si la colonne « Tranché » de
  H130 sépare ce que la réponse décide de ce que l'agent y ajoute.
- la réponse Q41 répond à cinq points, en une ligne. La question 54 est
  citée dans l'entrée 28 telle qu'elle a été posée. Dis si chaque point de
  la réponse est rattaché au bon point de la question, et ce que « oui »,
  « parfait » et « on garde » acceptent au juste.
- au point c, la réponse demande « les deux infos sur le jour de copie et
  le moment de vérification ». L'agent en fait un texte à part pour une
  copie identique à l'original, et en écrit les mots, en français et en
  anglais (H146, question 55). Dis si ces mots disent autre chose que ce
  qui est demandé, si le texte d'une note remplacée devait recevoir ces
  deux informations lui aussi, et si l'heure affichée est bien celle que
  H53 décrit.
- au point d, la réponse dit que la source doit « toujours » être
  présente. L'agent l'écrit dans cinq textes sur six, sans les dates de la
  note tant que la page n'a rien vérifié, et ne l'écrit ni dans le texte
  d'une copie masquée ni sur les sommaires (H146, question 55). Dis si ces
  trois lectures tiennent devant le mot « toujours », et si la question 55
  laisse le porteur du projet choisir sans relire l'analyse.
- au point e, le porteur du projet garde l'adresse écrite en entier, sur
  une estimation que l'agent a trouvée trop basse ensuite (constat C74).
  Dis si la spécification le dit assez clairement là où il le lira, et si
  ce point devait lui être reposé.
- la réponse Q39 dit un but : que le lecteur et l'indexation de Google
  comprennent le lien entre la page et le dépôt. La phrase est désormais
  dans le fichier de chaque copie, dans un bandeau marqué pour ne pas
  servir d'extrait (H18). Dis si le but est tenu, et ce que D07 en promet
  de trop.
Refais ensuite les constats C70 à C75 sans lire leur résultat : les
consignes aux robots des trois services de GitHub que la page nomme ou
interroge, ce que les notes des deux dossiers portent de SVG, ce que le
lecteur de notes fait d'un SVG, le compte des chemins qui portent une
espace ou un caractère accentué, le nombre de lignes que chaque texte du
bandeau occupe à quarante puis à cent caractères par ligne, et ce que
Google écrit du marquage `data-nosnippet` et du texte d'un lien.
Cherche ensuite :
- un fichier vivant qui écrit encore un texte du bandeau tel qu'il était :
  le premier texte sans la source, les mots d'un lien à la suite d'un
  texte, une copie identique sans l'heure de sa vérification, ou cinq
  textes là où le bandeau en a six ;
- un texte du bandeau qui affirme ce que la page n'a pas constaté : une
  date de mise à jour avant toute vérification, une copie dite identique
  sur la foi d'une liste gardée (H20, question 35, essais R08, R11 et
  T28) ;
- ce que lit un visiteur dont la note a été remplacée : son bandeau ne
  dit ni le jour de la copie, ni qu'une vérification a eu lieu, quand
  celui d'une copie identique dit les deux. Dis si l'écart est voulu par
  les réponses, ou laissé par l'agent ;
- une adresse du dépôt public que la phrase écrirait de façon à ne plus
  mener à sa note : espace, accent, dièse, point d'interrogation, signe
  plus, pour cent ; et une adresse que le bandeau donnerait à une note
  qui n'y est plus, ou pas encore ;
- une date que la copie identique afficherait, et que la note du jour ne
  porte pas ;
- un état où le pied de page et le bandeau se contredisent, maintenant
  que tous deux mènent à la même adresse ;
- ce que le bandeau coûte à un lecteur : sa hauteur sur un téléphone, ce
  qu'un lecteur d'écran lit de l'adresse, ce qui se passe quand le texte
  change sous ses yeux. Dis ce que la recette en essaie, et ce qu'elle
  n'essaie pas.
Lis enfin docs/scripts/verifier.py et eprouver_verifier.py. Le contrôle 22
a été récrit : il compare chaque texte du bandeau, et la phrase qui donne
la source, à ceux des tableaux d'états du croquis 02, à la date, à l'heure
et à l'adresse près ; il veut la phrase dans chaque ligne de ces tableaux,
sauf celle d'une copie masquée, avec ou sans dates selon l'état ; il
refuse les mots d'un lien à la suite d'un texte. Le banc d'épreuve a sept
cas de plus qu'avant ces réponses, du 196 au 202, et des cas rebâtis, que
son en-tête nomme. Cherche un texte de bandeau faux que le contrôle 22 ne
lit pas, une réponse citée de travers que le contrôle 19 accepte, puis
une altération des fichiers que `make controle` accepte encore. Rends une
liste, sans rien corriger.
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
| Les brouillons | **Rien n'est demandé pour les copies ; une question reste, pour la chaîne.** Le porteur du projet a dit, le 24 décembre 2026, ce qui fait un brouillon : le statut ; rangé dans le dossier des brouillons, il n'est jamais publié ; rangé ailleurs, il ne l'est que si l'auteur a forcé sa publication, et il l'est alors avec son statut (réponse Q35 ; [journal](elicitation/journal.md), entrée 23). La première moitié est faite : depuis le 22 décembre 2026, la chaîne retire du dépôt qu'elle construit, et de tous ses enregistrements, ce qui est rangé sous un dossier `brouillons`, et s'arrête s'il en reste une trace dans le dernier, traductions comprises (`scripts/osia/perimetre.py` et `scripts/publier.sh`, lus le 22 décembre 2026, relus le 24 ; [état des lieux](etat-des-lieux.md), sections 11, 12 et 16). Pour la seconde, **la chaîne ne lit pas le statut** : elle publie toute note d'un dossier publié qui porte `confidentialite: publique` et `notes-publiques` dans sa propriété `publication`, hors d'un dossier `brouillons` ; son contrôle des en-têtes ne signale qu'une note rangée sous un tel dossier avec une cible de publication (`scripts/osia/publication.py` et `scripts/osia/validate.py`, lus le 24 décembre 2026 ; [journal](elicitation/journal.md), constat C56). Si écrire ces deux propriétés est bien forcer la publication, rien n'est à changer ; sinon il faut un geste de plus dans le coffre ([besoin](elicitation/besoin.md), question 29). Le générateur, lui, suit le dépôt public : un brouillon qui s'y trouve a sa copie, dont la fiche dit le statut (hypothèses H126 et H140). Le 24 décembre 2026, aucune note du dépôt public ne porte ce statut (constat C57). Une chose à tenir à la main dans tous les cas : le nom du dossier est recopié dans le programme des copies ; si le schéma du coffre en déclare un autre, il est à y ajouter |
| La commande de publication | Une dernière étape : lancer la mise à jour des copies, en lui donnant le dépôt public qui vient d'être construit, et en lui disant si elle a envoyé. Sans envoi des notes, pas d'envoi des copies. Le dernier enregistrement de ce dépôt construit, une fois l'envoi accepté, est ce que le poste tient pour l'état acquis du dépôt public (hypothèse H125) : la commande en remet le nom à la mise à jour qu'elle lance. **C'est la seule façon d'établir cet état** : depuis la huitième contre-lecture, le poste ne croit, du dépôt public, que ce qu'il y a publié, et sans cette étape aucune commande des copies ne part avec envoi, la reprise lancée à la main comprise. **L'étape se place dans le programme qui tient le tour, après l'envoi accepté et avant sa fin** (`scripts/publier.sh`, après la ligne 403, lue le 24 décembre 2026) : le tour n'est rendu qu'à la sortie de ce programme, et la mise à jour le reconnaît tenu à ce qu'il lui laisse, le fichier du verrou resté ouvert et son chemin (`scripts/tour.sh` ; hypothèse H107). Lancée d'ailleurs, par une ligne du `Makefile` qui suivrait celle du programme par exemple, elle prendrait son propre tour, et une autre publication pourrait passer entre les deux. **Rien d'autre n'est demandé à la chaîne pour ses envois** : elle ne les note pas, et un envoi refusé ou resté sans réponse l'arrête avant cette étape (réponse Q33) |
| L'option `POUSSER` | **À corriger, que ce projet se fasse ou non.** Les deux commandes envoient aujourd'hui dès que `POUSSER` n'est pas vide, `POUSSER=0` compris (`scripts/publier.sh`, lignes 321, 333 et 392 ; `scripts/traduire.sh`, ligne 99 ; relus le 24 décembre 2026). Seule la valeur `1` doit faire envoyer. À essayer sur des dépôts factices, pour chacune des deux commandes : sans l'option, avec `0`, avec `1`, avec une valeur qui n'en est pas une. L'essai R13 de la [recette](recette.md) ne joue que la commande des copies |
| La commande de traduction | La même étape, quand elle publie (`POUSSER=1`) : c'est ainsi qu'une traduction livrée reçoit sa copie (scénarios 18 et 22). Elle se place juste après l'envoi réussi, avant que la commande rende son résultat : quand une traduction est incomplète, la commande se termine aujourd'hui en erreur après avoir envoyé (`scripts/traduire.sh`, lignes 110 à 112, lues le 24 décembre 2026 ; hypothèse H24). Comme pour la publication, elle se place dans le programme qui tient le tour, avant sa fin. **Depuis le 25 décembre 2026, cette mise à jour ne refait les copies que si la traduction est partie de ce que ce poste a publié en dernier** (hypothèse H141 ; douzième contre-lecture, rejoué avec Git). La chaîne de traduction ne repart pas du coffre : elle clone le dépôt public tel qu'il est, sans son historique (`scripts/traduire.sh`, ligne 63), n'y enregistre que ce qui est sous `locale` (ligne 90), et l'envoie sans forcer (ligne 110 ; lues le 25 décembre 2026). Si un envoi ancien y a ramené une note retirée, ou si un autre poste a publié depuis, l'enregistrement qu'elle envoie les porte. La mise à jour ne tient donc le nom qu'elle reçoit pour acquis que s'il descend du dernier état acquis sans rien changer hors de `locale` ; sinon elle dit que la traduction est publiée, que les copies n'ont pas suivi, et de publier d'abord. **Rien n'est demandé au coffre pour cela** : la vérification est faite par la mise à jour, sur le nom qu'elle reçoit. Une traduction qui n'a rien à publier s'arrête avant l'envoi (lignes 91 à 94) : elle ne lance aucune mise à jour, et ne reprend pas une mise à jour des copies restée en erreur ([besoin](elicitation/besoin.md), question 49) |
| Chacune son tour | **Fait dans le coffre depuis le 24 décembre 2026** (réponse Q31 ; [journal](elicitation/journal.md), constat C54). `make publier` et `make traduire` prennent le tour avant de rien construire ni cloner (`scripts/tour.sh`, que lisent `scripts/publier.sh`, lignes 90 à 101, et `scripts/traduire.sh`, lignes 50 à 60 ; lus le 24 décembre 2026). Le moyen : un verrou `flock` sur un fichier du poste, hors du coffre et du dépôt public, `tour-de-publication.verrou`, rangé dans le dossier d'état de l'utilisateur, ou à l'emplacement que donne la variable `OSIA_TOUR`. Le programme garde ce fichier ouvert, et ce qu'il lance en hérite : le tour tient tant que vit la commande ou l'un des programmes qu'elle a lancés, le client Git d'un envoi compris, et tombe de lui-même à leur mort. Une commande qui le trouve pris le dit, attend dix minutes au plus (`ATTENTE_TOUR`, en secondes), puis s'arrête, sans avoir rien construit ni envoyé, en donnant la commande à relancer : le programme rend le code 75, et `make`, par lequel l'auteur l'a lancé, une erreur de code 2 dont le message cite ce 75 (rejoué le 25 décembre 2026). À côté du verrou, un fichier porte le nom et l'heure de la commande qui tient le tour ; elle l'efface en le rendant, et le laisse quand un signal l'interrompt : la suivante dit alors que le tour précédent ne s'est pas terminé. Une commande lancée par celle qui tient le tour ne le reprend pas. **Les commandes des copies prennent ce tour-là**, par le même fichier et de la même façon : la documentation du coffre l'ouvre aux autres chaînes du poste (`scripts/README.md`, ligne 481, lue le 24 décembre 2026 ; hypothèse H107). **Ce qui reste à ce projet** : un programme Node ou Python ne passe pas de lui-même un fichier ouvert à ce qu'il lance, et une autre commande prendrait alors le tour pendant que le client Git d'un envoi vit encore (huitième contre-lecture, rejoué avec un vrai envoi de Git retenu avant son échange ; l'outillage du coffre le dit aussi) ; le générateur passe donc ce fichier à chaque client Git qu'il lance, et l'essai T40 de la [recette](recette.md) le joue depuis chaque point d'entrée des essais. **Ce que le générateur vérifie en entrant** (douzième contre-lecture, rejoué le 25 décembre 2026) : avant de se servir d'un tour qu'on lui laisse, il s'assure que le chemin reçu est absolu, que c'est celui du verrou du poste, que le fichier resté ouvert est ce fichier-là, et que le verrou est tenu par cette ouverture même ; sinon il le dit, et se termine en erreur sans rien lire ni fabriquer ([décision D04](decisions/D04-mise-a-jour-a-la-publication.md), « Le tour » ; essai T40). **Deux observations sur l'outillage du coffre, pour information** : elles ne demandent rien à ce projet, qui ne modifie pas le coffre. L'examen de `scripts/tour.sh`, ligne 80, tient le tour pour hérité dès que la variable porte le nom du verrou et que le descripteur 9 s'écrit : il ne regarde pas quel fichier ce descripteur ouvre, et un programme qui l'aurait rouvert ailleurs croirait tenir le tour. Et un emplacement donné par `OSIA_TOUR` sous un chemin relatif ne désigne plus le même fichier après un changement de dossier : la trace du tour reste alors après une commande réussie (contre-lecteur, sur une copie de ce script ; rejoué). **Ce qui reste au coffre** : lancer la mise à jour des copies depuis le programme qui tient le tour, ligne « La commande de publication ». Le tour vaut pour un poste : deux postes qui publient ne s'attendent pas (ligne « Plusieurs postes de publication ») |
| La liste des envois du poste | **Rien n'est demandé** (réponse Q33). La version d'avant demandait à la chaîne de noter chaque envoi des notes avant qu'il parte, puis sa réponse, dans la liste que les commandes des copies tiennent pour leurs propres envois. Le porteur du projet laisse au coffre le cas que cette liste fermait. La chaîne écrit seulement, à côté du verrou, son nom et l'heure, qu'elle efface en rendant le tour (ligne « Chacune son tour ») ; la liste des envois du poste ne porte que les envois au dépôt du site, que les commandes des copies écrivent elles-mêmes (hypothèses H114 et H116). **Ce que cela laisse** : une publication arrêtée entre l'envoi des notes et la mise à jour des copies laisse le poste sur son ancien état acquis ; la commande suivante ne croit pas ce qu'elle lit du dépôt public, s'arrête, et dit de publier de nouveau (hypothèse H125) |
| Un envoi des notes resté sans réponse | **Rien n'est demandé, et ce projet ne le suit plus** (réponse Q33 ; hypothèse H120). Il n'est ni fait ni refusé : il peut aboutir ensuite. La chaîne s'arrête en erreur avant de lancer la mise à jour des copies, et la reprise est de relancer la publication. S'il aboutit entre-temps, le dépôt public porte un état que le poste ne tient pas pour acquis : une commande des copies lancée seule ne le croit pas, s'arrête, et dit de publier d'abord ; les copies restent celles de la publication d'avant. **Ce que le porteur du projet accepte ainsi** : un écart entre le dépôt public et les copies, jusqu'à la publication suivante ; une note retirée que le dépôt public porte de nouveau, quand c'est un envoi ancien qui aboutit ; et, si GitHub rend en retard l'état d'avant, une copie créée après le retrait de sa note, quand elle manquait encore au site ([décision D04](decisions/D04-mise-a-jour-a-la-publication.md) ; essai T41 de la [recette](recette.md)). **Précisé le 25 décembre 2026** (douzième contre-lecture, rejoué avec Git) : un envoi ancien n'aboutit pas toujours. Retenu par le dépôt distant après l'échange, il est refusé si la branche a changé d'enregistrement depuis ; il aboutit si elle porte encore, ou de nouveau, l'enregistrement qu'il avait lu. Et quand il aboutit, la traduction d'une autre note, lancée avant toute nouvelle publication, repart du dépôt public où la note est revenue : la mise à jour qui la suit ne refait alors aucune copie, et dit de publier d'abord (hypothèse H141 ; ligne « La commande de traduction ») |
| Un enregistrement que la branche publique n'a jamais porté | **Rien n'est demandé** (réponse Q33 ; hypothèse H123). La version d'avant demandait que chaque publication se termine par un enregistrement fait à l'instant, marqué d'un jeton tiré au hasard, pour que la branche publique ne revienne jamais à un enregistrement qu'elle a déjà porté. Elle peut y revenir : dans le réglage par défaut, deux publications d'un même état du coffre donnent le même enregistrement dès qu'aucune traduction n'est à joindre (`scripts/publier.sh`, lu le 20 décembre 2026 et non essayé ; rejoué avec Git, hors du coffre, le 21). Pour le poste, un tel retour est une lecture qu'il ne croit pas, sauf si elle rend son état acquis (hypothèse H125) |
| Plusieurs postes de publication | **Aucun verrou commun n'est construit ni demandé** (réponse Q32 ; hypothèse H112). **Ce que la réponse dit** : le coffre est un dépôt Git, et le porteur du projet ne publie pas sans l'avoir envoyé, ni ne l'envoie sans l'avoir mis à jour. **Ce que l'analyse suppose, et que la réponse ne dit pas** : il publie de plusieurs postes, l'un après l'autre, et mène chaque publication à son terme, traductions et copies comprises, avant d'en commencer une autre, sur quelque poste que ce soit ([besoin](elicitation/besoin.md), question 46). Le tour ne vaut que sur un poste. Chaque poste ne croit, du dépôt public, que ce qu'il a publié lui-même (hypothèse H125) : la publication enchaîne sur la mise à jour, qui part de ce qu'elle vient d'envoyer, et il n'y a rien à faire de plus ; une commande des copies lancée seule sur un poste qui n'a pas publié en dernier s'arrête, et dit de publier d'abord, tant que la branche porte un autre enregistrement que celui qu'il tient pour acquis ; `make copies EN_LIGNE=1` se lance du poste qui a publié en dernier. **Ce que l'outillage ne vérifie pas** (lu le 24 décembre 2026 ; [journal](elicitation/journal.md), constat C55) : `scripts/publier.sh` refuse un coffre qui porte des modifications non enregistrées, et veut des index à jour ; il ne regarde pas si le coffre a été envoyé à son dépôt distant, ni s'il en a reçu ce qu'un autre poste y a mis, et il envoie le dépôt public en force (ligne 403). Un coffre en retard peut donc publier : la note qu'un autre poste venait de retirer revient au dépôt public, et sa copie est refaite par la même commande. Faire refuser `make publier` dans ce cas est une modification du coffre, que la question 46 du [besoin](elicitation/besoin.md) soumet. Deux publications lancées en même temps de deux postes restent une limite écrite ([décision D04](decisions/D04-mise-a-jour-a-la-publication.md), « Le tour »). **Deux publications qui se chevauchent sur deux postes à jour** (douzième contre-lecture, rejoué avec Git) : le poste qui avait commencé à construire avant le retrait envoie en force après lui ; la note retirée revient au dépôt public et sur le site, ce poste tient cet état pour acquis, et aucune commande ne le dit. Le refus que soumet la question 46, fait au départ, ne l'empêcherait pas ; la supposition écrite plus haut l'exclut. Ce qui le fermerait sans elle, un envoi en force qui ne part que si la branche est encore dans l'état lu avant de construire, est laissé au coffre par la réponse Q33 : ce projet ne le redemande pas |
| L'envoi en force du dépôt public | **Rien n'est demandé** (réponse Q33). La version d'avant demandait de ne l'envoyer que si la branche publique était encore à l'enregistrement lu avant de construire, pour qu'un envoi retardé ne remplace pas une publication plus récente. Aujourd'hui, l'envoi de `make publier` remplace ce que la branche porte, quoi que ce soit (`scripts/publier.sh`, ligne 403, lue le 24 décembre 2026) ; celui de `make traduire` n'est pas forcé, et il est refusé si le dépôt a été republié entre-temps (`scripts/traduire.sh`, lignes 107 à 110). **Deux ordres, deux issues** (cinquième contre-lecture, rejoué avec Git) : un envoi en force déjà engagé quand un autre fait avancer la branche est refusé, puisque GitHub n'écrit que sur l'état qu'il a annoncé ; engagé après, il remplace l'autre publication. Sur un poste, le tour empêche le second tant que vit le client Git de l'envoi ; un envoi que GitHub écrirait après la mort de ce client lui échappe (essai T41 de la [recette](recette.md)). Entre deux postes, c'est l'usage que le porteur du projet fait de Git dans le coffre qui doit l'empêcher, et il ne suffit pas quand deux publications se chevauchent (ligne « Plusieurs postes de publication »). **Ce que la douzième contre-lecture a ajouté** : l'envoi de `make traduire`, qui n'est pas forcé, repart de ce que le dépôt public porte, quoi que ce soit ; ce projet y répond de son côté, sans rien demander au coffre (ligne « La commande de traduction »). L'envoi au dépôt du site, lui, n'est jamais forcé (hypothèse H95) |
| Le programme de publication, quand il ne peut pas relire ce qui est publié | **À corriger, que ce projet se fasse ou non.** Si le dépôt public répond, puis que la lecture de sa branche échoue, le programme écrit « aucune traduction publiée jusqu'ici » et continue : l'envoi en force qui suit peut retirer du dépôt public les traductions qui s'y trouvaient (`scripts/publier.sh`, lignes 311 à 318, relues le 24 décembre 2026). Depuis le 22 décembre, un dépôt public qui ne répond pas du tout arrête bien la publication quand elle doit envoyer (lignes 319 à 325) : c'est le second cas, la branche trouvée puis mal lue, qui reste. Il faut distinguer une branche absente, qui se constate, d'une lecture qui échoue. À essayer sur un dépôt factice : une découverte réussie, puis une lecture en échec ; aucun envoi ne doit partir. Relevé par les deux contre-lectures de Codex, vérifié en lisant le programme les 17 et 18 décembre 2026 ; la panne n'a pas été provoquée. **Et quand il la lit deux fois** (dixième contre-lecture ; lu le 23 décembre 2026, relu le 24, non essayé) : le programme demande d'abord à GitHub où en est la branche, puis la reçoit par une seconde demande, sans comparer les deux réponses (lignes 311 à 314). Une publication venue entre les deux, ou une réponse en retard, lui fait annoncer un état et reprendre le dossier `locale` d'un autre ; l'envoi en force qui suit remplace ce que la branche porte alors (ligne 403). **Une seule révision doit servir** : celle qui est annoncée, et celle dont le dossier `locale` est repris ; si deux lectures diffèrent, la commande s'arrête. La version d'avant y ajoutait celle que la liste des envois notait pour départ, et celle à laquelle l'envoi était conditionné : ni l'une ni l'autre n'est plus demandée (réponse Q33) |
| Un dossier que l'on renomme | Le déclarer d'abord dans la liste des dossiers que la chaîne publie (`perimetre_public`, dans `scripts/osia/schema.yaml`), puis dans le périmètre du site : dans cet ordre (scénario 21) |
| Les réglages de la publication | L'emplacement de l'exemplaire du dépôt du site réservé à la mise à jour (scénario 19, étape 8). Cet exemplaire est une copie entière du dépôt, qui n'emprunte rien à un autre dépôt du poste et ne porte ni remplacement ni greffe de Git : la commande le vérifie avant de s'en servir, et le refuse sinon (hypothèse H125). Il se règle **avant** le premier envoi des copies : tant que le site que l'hébergeur sert n'a pas de périmètre, la mise à jour enchaînée n'écrit rien, le dit en une ligne, et réussit (hypothèse H113). La version du 18 décembre le réglait en dernier : une note retirée entre le premier envoi et ce réglage aurait gardé sa copie en ligne |
| Une traduction corrigée à la main | **Une question, deux corrections, et peut-être une commande de plus.** Le mode d'emploi du coffre dit de corriger une traduction directement dans le dossier `locale` du dépôt public (`scripts/README.md`, ligne 500, lue le 23 décembre 2026). `make traduire=anglais MEMORISER=1` la garde ensuite, entière, en-tête compris, sous l'empreinte de sa note source : elle revient telle quelle tant que la note française ne change pas, et elle est refaite quand elle change (`scripts/osia/traduction.py`, fonctions `memoriser` et `_revue`, lues le 22 décembre 2026). **La dixième contre-lecture a essayé ces fonctions, sur des notes fictives et une mémoire provisoire ; rejoué pour cette reprise** ([journal](elicitation/journal.md), constats C36 et C37). L'écriture dans la mémoire peut échouer sans que rien le dise : la fonction qui écrit absorbe l'erreur, et `memoriser` compte la traduction comme rangée (lignes 485 à 494 et 883 à 902, lues le 23 décembre 2026). La version gardée se retrouve par l'empreinte de la note source : quand la note française revient, à l'octet près, à un état déjà traduit, c'est la version gardée pour cet état qui est remise en place, corrigée ou non, et le journal de l'outillage dit seulement `REFAITE` (lignes 908 à 921, 1004 et 1020). Et une traduction à jour est retouchée sans être refaite : à chaque passage, ses renvois vers un titre sont remis d'accord avec ses titres traduits, sous une marque `true` inchangée (`reparer_ancres`, lignes 862 et 974 à 976). Or une correction envoyée à la main au dépôt public n'est pas une publication de ce poste : la mise à jour des copies ne croit pas l'état qu'elle laisse (hypothèse H125), et la copie anglaise garde l'ancien texte ; la mémorisation, qui peut se terminer sans rien envoyer, n'y change rien (`scripts/traduire.sh`, lignes 62 à 112, relues le 24 décembre 2026). **Ce que l'analyse retient, à confirmer** : après une correction, l'auteur la range en mémoire, par `make traduire=anglais MEMORISER=1`, puis publie, par `make publier POUSSER=1`. La publication, que le poste croit, met la copie à jour ; la mémorisation met la correction à l'abri du jour où la note française revient à un état déjà traduit (hypothèse H135 ; [besoin](elicitation/besoin.md), question 37). L'autre voie est une commande du coffre qui livre les corrections d'un seul geste : elle prend le tour, range chaque correction en mémoire et vérifie qu'elle y est, envoie, et enchaîne sur les copies en leur remettant le nom de ce qu'elle vient d'envoyer, comme la traduction automatique ; le contre-lecteur la préfère. **Deux corrections sont demandées, que ce projet se fasse ou non.** Que la mémorisation relise ce qu'elle vient d'écrire, et se termine en erreur quand l'écriture a échoué. Et que le mode d'emploi dise une seule chose : sa ligne 492 dit qu'une traduction ne se corrige pas à la main, sa ligne 500 prescrit de la corriger à la main puis de la mémoriser (`scripts/README.md`, lues le 23 décembre 2026). **À essayer dans le coffre, sur des dépôts factices, que ce projet se fasse ou non** : qu'une publication garde une traduction corrigée dans le dépôt public depuis la précédente ; ce que devient une correction qui arrive pendant une publication, entre la lecture de la branche et l'envoi en force, qui la remplace (`scripts/publier.sh`, lignes 311 à 325 et 403, relues le 24 décembre 2026) ; et une lecture de la branche qui échoue à ce moment-là, ligne « Le programme de publication, quand il ne peut pas relire ce qui est publié » ; **et les trois fins d'une correction suivie d'un aller et retour de la note française** : sans mémorisation, la version d'avant revient ; avec une mémorisation dont l'écriture échoue, de même, alors que la commande annonce une traduction rangée ; avec une mémorisation réussie, la correction revient, avec sa marque. Pour l'avis de traduction : le traducteur automatique écrit `metadata_verifiees: false` dans chaque traduction qu'il refait, et y recopie les dates de la note française ; ce que la valeur `true` attesterait est une convention nouvelle, que la question 34 soumet (hypothèse H132). La rédaction d'avant la neuvième contre-lecture disait ici « Rien à modifier dans la chaîne », et plaçait les corrections dans le coffre |
| Ce que l'historique du dépôt public garde | **À regarder, que ce projet se fasse ou non.** La réponse Q15 compte sur la chaîne pour tenir une note sensible hors du dépôt public. Lu dans le programme le 23 décembre 2026, puis rejoué sur un dépôt factice ([état des lieux](etat-des-lieux.md), section 12 ; [journal](elicitation/journal.md), constat C30) : en mode `miroir`, la chaîne retire de tous les enregistrements les chemins exclus ce jour-là et les chemins sous un dossier `brouillons` (`scripts/osia/publication.py`, lignes 54 à 106 ; `scripts/publier.sh`, lignes 172 à 193 ce jour-là, 193 à 214 depuis le 24). Elle n'en retire ni l'ancien chemin d'une note renommée, déplacée ou supprimée, ni les versions passées d'une note restée au même chemin ; et son contrôle de fuite ne regarde que le dernier enregistrement. **Trois choses sont demandées.** Essayer six cas sur un dépôt factice, chacun avec un témoin qui ne figure nulle part ailleurs : une note rendue privée au même chemin ; une note déjà sous `brouillons`, image comprise ; une note renommée dont seul le nouveau chemin est exclu ; une note supprimée du coffre ; une note passée d'un dossier public sous `brouillons` ; un passage ôté d'une note restée publique. Rejoués pour cette reprise : les deux premiers témoins disparaissent de l'historique reconstruit, les quatre autres y restent. Contrôler l'historique reconstruit avant l'envoi, et pas seulement son dernier enregistrement. Évaluer le mode `instantane`, que le programme prévoit déjà et qui ne publie qu'un enregistrement : il ne garde rien du passé, au prix de l'historique public des notes. **La mémoire des traductions garde aussi d'anciennes versions anglaises** (dixième contre-lecture) : rangées sous l'empreinte de leur note source, elles ne suivent pas le retrait de cette note, et l'une d'elles peut être remise en place le jour où un fichier de mêmes octets revient ; l'en ôter après un retrait est une quatrième chose à regarder. Aucune des quatre n'efface ce qui a déjà été publié, ni les exemplaires pris entre-temps. Ce projet n'y peut rien : il le signale, et la question 36 du [besoin](elicitation/besoin.md) le soumet (hypothèses H87 et H134) |
| La règle de calcul de l'empreinte d'une note source | À reprendre telle quelle du programme de traduction, au lot 9 : les 32 premiers caractères du SHA-256 du fichier français entier. La page et le générateur doivent calculer la même ([décision D08](decisions/D08-anglais.md)) |
| Deux notes pour une adresse | **Rien n'est demandé.** Le porteur du projet a choisi, le 23 décembre 2026, de ne pas s'occuper du cas : ni renommage, ni exception (réponse Q21). La mise à jour ne s'arrête pas ; `KR Analyse.md` reçoit l'adresse, et `KR _Analyse.md`, la note d'index de cette analyse, n'a pas de copie, ni sa traduction ([décision D02](decisions/D02-adresses.md), hypothèse H137 ; à confirmer : [besoin](elicitation/besoin.md), question 39). Renommer la seconde reste possible à tout moment : la mise à jour suivante donne alors sa page à chacune. **Depuis la publication du 24 décembre 2026**, ces deux notes ne portent plus le statut `brouillon` ; depuis la réponse Q35, ce statut ne les écarterait d'ailleurs pas : le cas se présente dès la première mise à jour |
| La liste des notes publiques | **Rien n'est demandé non plus.** Faire publier par la chaîne la liste des notes publiques, avec leur identifiant et leurs autres noms, aurait permis à la page de reconnaître une note renommée ([décision D06](decisions/D06-verification-et-remplacement.md)). Le porteur du projet a répondu que c'est le travail du coffre (réponse Q24) : ce projet ne la construit pas. Que le site s'en passe pour de bon est une lecture de l'agent, que la onzième contre-lecture a fait soumettre : la question 45 du [besoin](elicitation/besoin.md) demande s'il faut la demander au coffre, et dit ce que cette demande serait. Les notes d'index que le coffre publie déjà n'en tiennent pas lieu : elles ne portent ni les chemins, ni les identifiants, ni les autres noms (constat C44) |

Sur le poste de l'auteur : Node, déjà installé, et ce que le générateur demande à Node, à installer une fois.

## Quand l'envoi de l'auteur n'a pas abouti

`make copies POUSSER=1`, lancée dans l'exemplaire de l'auteur, ne remet jamais cet exemplaire dans l'état de GitHub (hypothèse H106). Quand son envoi est refusé, ne part pas ou reste sans réponse, elle retire l'enregistrement qu'elle a fabriqué et laisse le reste comme il est : les enregistrements de l'auteur, ce qu'il avait préparé, ses fichiers de travail, et, dans la zone, les copies fabriquées, qui ne sont pas enregistrées. **Mettre l'exemplaire à jour est le geste de l'auteur, et il le fait avec Git** : il replace ses enregistrements après ce que la branche porte, et règle les conflits à mesure qu'ils se présentent. Il l'a choisi le 24 décembre 2026 (réponse Q34, hypothèse H122) ; ce que l'analyse en tire au-delà de ses mots lui est soumis ([besoin](elicitation/besoin.md), question 47).

**Si un envoi est en suspens, il commence par la reprise, lancée depuis le coffre** : `make copies POUSSER=1`. C'est elle qui le ferme, et la commande de l'exemplaire refuse de partir tant que ce n'est pas fait (hypothèse H116).

| Geste, dans l'exemplaire de l'auteur | Pourquoi |
| --- | --- |
| Jeter les copies fabriquées de la zone : `make copies JETER=1` | Elles ne sont pas à l'auteur, et la commande les refera. Laissées en place, elles arrêtent la mise à jour : Git refuse de replacer des enregistrements tant qu'un fichier qu'il suit est retouché. La commande ne touche qu'à la zone, dossiers écartés par le fichier d'exclusions compris (hypothèse H85), ne met rien de côté, et ne lit rien sur GitHub. **Elle examine l'exemplaire avant d'écrire** : aucune opération de Git n'y est inachevée, et la zone ne porte aucun dépôt Git, à quelque profondeur que ce soit ; sinon elle s'arrête sans avoir rien jeté, et nomme ce qu'elle a trouvé. Rejoué pour la douzième contre-lecture : un dépôt posé à la place d'un fichier suivi était supprimé avec son historique par ses propres commandes, sans que sa vérification le voie. Puis elle vérifie son résultat : la zone est, fichier pour fichier, celle du dernier enregistrement de l'exemplaire. Enfin elle rappelle les gestes qui suivent. **Elle ne dit plus d'avance ce que la mise à jour trouvera sur son chemin** : la version d'avant le calculait, pour une mise à jour qu'elle faisait elle-même |
| Enregistrer, ou mettre de côté, ce qui est en cours hors de la zone | Git refuse de replacer des enregistrements tant qu'un fichier qu'il suit est retouché, ou préparé pour le prochain enregistrement : il le dit, et ne change rien (rejoué avec Git 2.53.0). Ce que l'auteur met de côté, c'est lui qui le reprend ensuite |
| Mettre l'exemplaire à jour : `git pull --rebase` | Git demande à GitHub ce que la branche porte, puis replace après cet état les enregistrements que l'auteur n'a pas envoyés : une autre mise à jour, l'enregistrement sans changement, ou l'envoi qui a fini par aboutir passent avant eux. L'historique reste en ligne droite, sans enregistrement de fusion (rejoué). Quand l'auteur n'a aucun enregistrement à lui, ce n'est qu'une avance. **Sur un conflit, Git s'arrête** : l'auteur le règle, puis reprend par `git rebase --continue` ; ou il renonce par `git rebase --abort`, qui remet l'exemplaire dans son état d'avant (rejoué) |
| `make copies`, relire, puis `make copies POUSSER=1` | La commande refait tout à partir du dépôt public du moment, et n'envoie que si sa passe de contrôle n'a rien changé |

**Ce que les commandes refusent tant que ce geste n'est pas fini** ([décision D04](decisions/D04-mise-a-jour-a-la-publication.md), « Quand c'est l'auteur qui envoie », pas 2). Pendant qu'un replacement est arrêté sur un conflit, l'exemplaire n'est sur aucune branche, et un conflit y reste à résoudre (rejoué avec Git 2.53.0) : `make copies POUSSER=1` et `make copies JETER=1` refusent de partir, et le disent. **Un geste inachevé peut ne laisser aucun conflit à lire** (douzième contre-lecture, rejoué le 25 décembre 2026) : pendant une fusion ouverte qui n'en rencontre aucun, ou dont le dernier vient d'être réglé, l'exemplaire est sur sa branche et à jour, et seul un témoin de Git, `MERGE_HEAD`, dit que le geste n'est pas fini ; un report, une annulation, une suite de correctifs et une recherche par moitiés laissent chacun le leur. Les deux commandes refusent tant que l'un de ces témoins existe, et nomment l'opération. Après un abandon, l'exemplaire est en retard sur GitHub : `make copies POUSSER=1` refuse de même. Et tant qu'un enregistrement de l'auteur touche à la zone des copies, les commandes des copies refusent de partir et le nomment (plus bas).

**Ce que ce geste peut coûter, et que ce projet ne garde plus.** C'est Git qui travaille, sous les réglages de l'auteur, et aucune commande des copies ne le surveille. Trois choses ont été rejouées pour les contre-lectures, du temps où cette page donnait elle-même ce geste :

- un fichier de travail que le fichier d'exclusions écarte est, pour Git, jetable : quand un enregistrement replacé écrit à son chemin, Git le remplace sans un mot, et se termine par le code de la réussite (huitième contre-lecture) ;
- après un arrêt sur un conflit, la reprise que Git propose peut en perdre un de la même façon (huitième contre-lecture) ;
- si les réglages de l'auteur font mettre de côté le travail en cours (`rebase.autoStash`, ou l'option `--autostash`), Git ne refuse plus de partir : il met de côté, replace, puis rend les fichiers, et non ce qui était préparé ; une version préparée, puis retouchée, ne revient qu'avec la retouche (septième contre-lecture).

Qui garde dans cet exemplaire des fichiers que Git ne suit pas les met donc à l'abri, hors du dossier, avant le geste. La version d'avant la réponse Q34 faisait la mise à jour par une commande des copies, `make copies FUSIONNER=`, qui fusionnait l'état reçu par un calcul fait à part, disait d'avance ce qui se trouvait sur son chemin, et renvoyait à un second exemplaire du dépôt du site le jour d'un conflit. Elle est retirée : le porteur du projet préfère un historique en ligne droite, et régler lui-même ce qui se présente. Ce que les contre-lectures avaient fait écrire pour elle reste dans la colonne « Pourquoi » de l'hypothèse H122, et dans la [contre-lecture](contre-lecture/README.md) ; c'est de là qu'il faudrait repartir si une commande devait replacer les enregistrements à la place de l'auteur.

**Aucun de ces gestes ne touche à un travail que l'auteur a mis de côté auparavant** avec `git stash` : ni `make copies JETER=1`, ni le replacement de Git, tant que ses réglages ne lui font rien mettre de côté (rejoué).

**Quand l'auteur a enregistré lui-même des fichiers de la zone.** Les copies n'entrent dans l'historique que par un enregistrement fabriqué (hypothèse H106). Si l'un des enregistrements de l'auteur, que la branche reçue ne porte pas, touche à la zone, les commandes des copies refusent de partir et le nomment. Sans cela, la mise à jour de l'exemplaire garderait la copie que cet enregistrement apporte, par-dessus un retrait fait entre-temps, et la copie retirée reviendrait avec le prochain envoi de l'auteur (septième contre-lecture, rejoué). **Chaque enregistrement est jugé à part**, contre celui qui le précède, et une fusion contre chacun de ceux qu'elle réunit. Cherché par les chemins de la zone, comme dans la version d'avant, un enregistrement fait sur une branche que la fusion n'a pas suivie passait inaperçu (huitième contre-lecture, rejoué). Quand c'est son dernier enregistrement, et que rien n'est préparé, trois gestes l'en sortent : `git reset --soft HEAD~1`, qui le défait en gardant préparé tout ce qu'il contenait ; `make copies JETER=1`, qui remet la zone dans l'état de l'enregistrement d'avant, et laisse préparé ce qui est hors d'elle ; `git commit`, qui enregistre ce reste, c'est-à-dire ses fichiers sans la zone. Rejoué avec les commandes de Git que le [tableau des moyens](decisions/README.md) donne à la commande : la copie ne revient pas. **Si quelque chose est préparé, il cesse d'abord de le préparer** (`git restore --staged :/`, qui ne touche à aucun fichier) : sinon ce fichier partirait, avec les autres, dans l'enregistrement refait (huitième contre-lecture, rejoué). La commande ne donne les trois gestes que si rien n'est préparé ; et avant `git commit`, l'auteur lit dans `git status` ce qui va partir. Quand ce n'est pas le dernier, ou quand une fusion le recouvre, il le refait sans la zone avec les outils de Git qu'il préfère : la commande ne réécrit pas ses enregistrements à sa place.

**Après un envoi réussi dont l'exemplaire n'a pas été remis en accord.** `make copies POUSSER=1` constate ce qu'elle a laissé, et le dit quand l'auteur a changé de branche ou enregistré pendant la commande (hypothèse H106). L'envoi est fait : il n'y a rien à renvoyer. L'auteur revient sur la branche que l'hébergeur sert, puis reprend les gestes du tableau. Ce constat est celui d'un état final : un aller et retour entre deux branches pendant la commande, qui ne laisse aucune différence, ne s'y voit pas.

**Limites.** `make copies JETER=1` ne garde que la zone des copies. Ce que le replacement fait du reste de l'exemplaire dépend de Git et des réglages de l'auteur : c'est dit plus haut, et la [recette](recette.md) ne l'essaie pas (essai T42). Les refus des commandes portent sur l'état où elles trouvent l'exemplaire : elles ne savent pas ce qui s'y est passé avant.

**Ce qui a été rejoué, et quand**, avec Git 2.53.0, sur des dépôts provisoires. Du 21 au 23 décembre 2026, pour les contre-lectures : les gestes des versions d'avant, une mise de côté, un replacement, une fusion de Git, puis une fusion calculée à part, dans les cas que chaque rapport apportait ; la liste en est dans la [contre-lecture](contre-lecture/README.md). Le 24, pour la réponse Q34 : le replacement tapé par l'auteur, arrêté sur un conflit, puis repris, puis abandonné ; refusé devant un fichier retouché, puis devant un fichier préparé ; et mené à son terme derrière un enregistrement sans changement, où la branche finit en ligne droite, les enregistrements de l'auteur après lui, un fichier que Git ne suit pas et un travail mis de côté restés en place. Le 25, pour la douzième contre-lecture : ces trois commandes devant un dépôt Git posé à cinq endroits de la zone, un dépôt sans dossier de travail, un dossier qui ne se lit pas et deux liens vers le dehors ; l'examen qui les précède désormais, sur les mêmes cas et sur une zone ordinaire ; et les témoins que laissent, inachevés, une fusion, un replacement, un report, une annulation, une suite de correctifs et une recherche par moitiés. `make copies JETER=1` n'existe pas encore : ce sont les commandes de Git que le [tableau des moyens](decisions/README.md) lui donne qui ont été rejouées.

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
