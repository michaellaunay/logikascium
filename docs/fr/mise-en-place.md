---
titre: "CF Mise en place"
type: mise-en-place
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-19
metadata_verifiees: false
---
# Mise en place

Ce fichier dit comment cette spécification est rangée, comment on la contrôle, comment on la fait contre-lire, et ce qu'il faudra installer pour réaliser. Rien de ce qu'il propose pour la suite n'a été créé.

## Ce qui existe

```text
docs/
├── Makefile                    make controle : les six contrôles
├── scripts/
│   ├── suivi_glossaire.py      fabrique fr/analyse/suivi.md
│   ├── crud.py                 fabrique fr/analyse/crud.md
│   ├── croquis_svg.js          trace les croquis, vérifie qu'aucun texte ne déborde
│   ├── verifier.py             en-têtes, liens, numéros, tableaux, caractères réservés
│   ├── eprouver_verifier.py    fausse cinquante-quatre fois une copie : un contrôle doit refuser chacune
│   └── ordres_de_passage.py    deux commandes qui se croisent : recalcule le tableau de la décision D04
└── fr/
    ├── README.md               par où commencer
    ├── brief.md                la demande, mot pour mot ; ne se modifie pas
    ├── etat-des-lieux.md       ce qui a été mesuré dans l'existant
    ├── elicitation/
    │   ├── journal.md          questions, réponses, dates ; on y ajoute, on n'y réécrit pas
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
| Une élicitation menée jusqu'à son critère d'arrêt, sans que l'analyste propose de solution | Deux séries, six questions, posées sous forme de choix. Le reste est devenu 118 hypothèses | L'agent a préféré avancer sur des réponses par défaut plutôt que multiplier les questions. **À faire** : une troisième série, sur les huit hypothèses étoilées et les douze questions que les quatre rapports de Codex ont ajoutées au [besoin](elicitation/besoin.md), de la 14 à la 25 ([journal](elicitation/journal.md), entrées 7 à 11) |
| L'humain vérifie trois termes du glossaire à la main, et coche les fusions de synonymes avant que l'agent les applique | L'agent a dressé les listes et les a appliquées lui-même | Personne n'était là pour cocher. **À faire** : relire le tableau des synonymes et celui des mots à deux sens du [glossaire](analyse/glossaire.md), et trois termes au choix dans le [tableau de suivi](analyse/suivi.md) |
| Un contre-lecteur d'un autre modèle que l'auteur | Le 16 décembre 2026, trois contre-lecteurs de la même famille que l'auteur, en lecture seule. Le 17, un autre modèle, Codex, à qui le porteur du projet a confié la spécification enregistrée ; le soir même, le même, sur la reprise ; le 18 au soir, le même encore, sur la seconde reprise ; le 19 au matin, sur la troisième | Sa première lecture a trouvé ce que les trois autres n'avaient pas vu : deux enchaînements qui remettaient en ligne un texte retiré. Sa seconde en a trouvé deux autres, dans ce que la reprise venait d'écrire. Sa troisième a trouvé un état de départ que le modèle des ordres de passage ne regardait pas, et un intervalle dans la mise en service. Sa quatrième a trouvé, sur un seul poste, un envoi dit échoué qui pouvait aboutir après un retrait, et un site sans réglage du périmètre pris pour un site qui n'a pas encore ouvert. **À faire** : faire contre-lire ce que ce quatrième rapport a fait réécrire, avec la neuvième demande ci-dessous |
| Des enregistrements petits, sur une branche, jamais sur la branche principale | La spécification a été enregistrée en une fois, le 17 décembre 2026, sur la branche `spec/copies-froides`, sans envoi. Les corrections de la seconde contre-lecture ont été enregistrées à part, le même jour et toujours sans envoi, en deux fois : le rapport du contre-lecteur, tel qu'il l'a rendu, puis la spécification reprise et ses programmes de contrôle. La règle vaut pour son second rapport et pour ce qu'il a fait reprendre, le 18, puis pour le troisième, traité le 19 | L'enregistrement n'a été demandé qu'une fois le travail fini. Les étapes ne sont donc pas dans l'historique du dépôt : elles sont dans le [journal](elicitation/journal.md), dans les [contrôles](analyse/controles.md) et dans la [contre-lecture](contre-lecture/README.md). **À faire** par le porteur du projet : relire, envoyer la branche, la fusionner |
| Chaque fichier écrit par un agent porte `metadata_verifiees: false` jusqu'à ce qu'un humain l'ait relu | C'est le cas de tous | Aucun n'a été relu : c'est l'état normal d'une proposition |
| Le gabarit des scénarios est dans `analyse.md` | Il y est | Il manquait dans la première version |

## Contrôler

Depuis le dossier `docs/` :

| Commande | Ce qu'elle fait | Quand |
| --- | --- | --- |
| `make suivi` | Refait le tableau glossaire × scénarios | Après toute retouche d'un scénario ou du glossaire |
| `make crud` | Refait la matrice objets × scénarios ; s'arrête en erreur si une lettre cite une étape absente | Après toute retouche d'un scénario ou des objets |
| `make croquis` | Retrace les images des croquis ; s'arrête en erreur si un texte déborde de son cadre | Après toute retouche d'un croquis |
| `make verifier` | En-têtes lisibles, liens entre fichiers, numéros d'hypothèses, de décisions, de scénarios et d'essais ; une recette qui n'est pas vide ; un essai par scénario et un scénario par essai, une fiche par scénario et un scénario par fiche ; une seule ligne par essai, entière, sans cellule vide, dans le tableau prévu pour elle ; pas d'hypothèse vidée de son texte, ni sortie de son tableau ; des numéros écrits d'une seule façon ; chaque essai dans un lot, et un seul ; un plan des lots qui se tient : un lot, une démonstration ; un scénario, un lot ; un essai dans le lot de son scénario, ou dans celui que nomme la colonne « Quand » de la recette ; pas de décision ni de scénario en double ; l'index des fiches QQOQCP, recompté dans les fiches, et dont chaque ligne mène à la fiche qu'elle nomme ; caractères que l'outil de l'hébergeur prendrait pour des instructions ; une ligne de tirets de la largeur de ses titres ; un type, un numéro, un titre et un nom de fichier qui s'accordent, pour chaque décision, chaque scénario, chaque fiche et chaque croquis ; ni balise ni commentaire HTML hors du code ; un identifiant lisible à chaque ligne des tableaux d'hypothèses, d'essais et de fiches. Les tableaux se lisent cellule par cellule : le nombre d'espaces n'y change rien, et une cellule ne compte que pour ce qu'elle affiche. Un tableau se reconnaît à ses titres : qui renomme une colonne la renomme aussi dans le programme | Avant chaque enregistrement |
| `make eprouver` | Fausse cinquante-quatre fois une copie de la spécification, dans un dossier provisoire, et s'assure que `make verifier` refuse chacune, ou `make ordres` pour les cinq qui touchent au tableau de la décision D04. Un contrôle qui ne refuse rien ne prouve rien : le contre-lecteur avait faussé la spécification de trois façons pour son premier rapport, de quatre autres pour le second, de cinq autres pour le troisième, de sept autres pour le quatrième, sans que les contrôles le voient | Après toute retouche du vérificateur ; avant chaque enregistrement |
| `make ordres` | Recalcule, sur un modèle réduit, ce qui arrive quand deux commandes se croisent, et s'arrête en erreur si le tableau de la [décision D04](decisions/D04-mise-a-jour-a-la-publication.md) cite d'autres nombres, d'autres règles ou d'autres titres de colonnes | Après toute retouche de cette décision ou du modèle ; avant chaque enregistrement |
| `make controle` | Les six | Avant chaque enregistrement |

Il faut Python 3 avec PyYAML, et Node pour les croquis.

Un tableau fabriqué ne se corrige pas : on corrige le scénario, le glossaire ou le programme, puis on le refait. Ce qu'un tableau a fait changer s'écrit à la main dans [controles.md](analyse/controles.md).

## Consignes proposées pour les agents

À placer à la racine du dépôt si le porteur du projet les retient : `AGENTS.md`, lu par Codex, et `CLAUDE.md`, qui tient en une ligne (`@AGENTS.md`) et que lit Claude Code.

```md
# Consignes pour les agents

Ce dépôt est le site www.logikascium.com. Le projet des copies froides
est spécifié dans docs/fr/. Tant que le porteur du projet n'a pas tranché
les huit hypothèses marquées d'une étoile, on ne réalise rien.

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

Le contre-lecteur n'a pas assisté à la conversation, et c'est voulu : il juge ce qui est écrit, pas ce qu'on voulait dire. La méthode recommande un autre modèle que celui qui a écrit. Une première contre-lecture a été faite par trois agents de la même famille que l'auteur, chacun sur une partie : leurs rapports, ce qui en a été fait et leurs limites sont dans [contre-lecture/](contre-lecture/README.md). Celle d'un autre modèle a été faite le 17 décembre 2026 : le porteur du projet l'a confiée à Codex, dont le rapport est dans le même dossier. Le soir même, Codex a relu la reprise avec la sixième demande ci-dessous ; son second rapport, traité le 18, est au même endroit. Le 18 au soir, il a relu cette seconde reprise avec la septième demande ; son troisième rapport, traité le 19, y est aussi. Le 19 au matin, il a relu cette troisième reprise avec la huitième demande ; son quatrième rapport, traité le même jour, y est aussi. **Ce que ce quatrième rapport a fait réécrire n'a pas été contre-lu à son tour.**

Neuf demandes prêtes à l'emploi, à donner l'une après l'autre. La sixième a servi à faire relire les corrections de la première contre-lecture de Codex, la septième celles de la seconde, la huitième celles de la troisième ; la neuvième sert pour celles de la quatrième.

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
| La commande de publication | Une dernière étape : lancer la mise à jour des copies, en lui donnant le dépôt public qui vient d'être construit, et en lui disant si elle a envoyé. Sans envoi des notes, pas d'envoi des copies |
| L'option `POUSSER` | **À corriger, que ce projet se fasse ou non.** Les deux commandes envoient aujourd'hui dès que `POUSSER` n'est pas vide, `POUSSER=0` compris (`scripts/publier.sh`, lignes 270 et 323 ; `scripts/traduire.sh`, ligne 75). Seule la valeur `1` doit faire envoyer. À essayer sur des dépôts factices, pour chacune des deux commandes : sans l'option, avec `0`, avec `1`, avec une valeur qui n'en est pas une. L'essai R13 de la [recette](recette.md) ne joue que la commande des copies |
| La commande de traduction | La même étape, quand elle publie (`POUSSER=1`) : c'est ainsi qu'une traduction livrée reçoit sa copie (scénarios 18 et 22). Elle se place juste après l'envoi réussi, avant que la commande rende son résultat : quand une traduction est incomplète, la commande se termine aujourd'hui en erreur après avoir envoyé (`scripts/traduire.sh`, hypothèse H24) |
| Chacune son tour | Un verrou du poste, le même pour `make publier`, `make traduire` et `make copies POUSSER=1` (hypothèse H107). Les deux commandes du coffre le prennent **avant de construire** ce qu'elles vont envoyer, et le gardent jusqu'au compte rendu des copies. Une commande qui le trouve pris attend, en le disant, dix minutes au plus ; il tombe de lui-même si la commande meurt. Aujourd'hui, rien dans le coffre ne fait passer deux commandes l'une après l'autre. Tant que ce n'est pas fait, la mise à jour des copies attend quand même son tour : le site finit par suivre, mais un envoi peut porter des pages déjà dépassées (`make ordres`) |
| La trace du tour | En prenant le tour, chacune des deux commandes écrit à côté du verrou son nom et l'heure. **Avant** d'envoyer les notes, elle y note le dépôt, l'enregistrement que GitHub portait et celui qu'elle envoie ; après la réponse, que l'envoi est accepté. Elle efface le tout en rendant le tour (hypothèse H114). Sans cela, une publication arrêtée entre l'envoi des notes et la mise à jour des copies ne laisse rien : le retard dure, sans un mot, jusqu'à la commande suivante. La rédaction d'avant la quatrième contre-lecture ne notait l'envoi qu'après coup : une commande arrêtée entre l'envoi et cette note aurait fait dire « aucun envoi » d'un envoi parti (quatrième contre-lecture). Un envoi de notes resté sans réponse n'est pas un échec non plus : il peut aboutir ensuite. La trace le garde, et la commande suivante dit ce que le dépôt public en porte |
| Un seul poste de publication | La spécification suppose que l'auteur publie d'un seul poste (hypothèse H112 ; [besoin](elicitation/besoin.md), question 24). Le tour ne vaut que sur son poste. S'il publie de plusieurs, il faut un verrou commun, que ce projet ne construit pas : d'ici là, la mise à jour repose la question à GitHub après son envoi, ce qui rattrape l'état final du site, pas l'envoi de pages déjà dépassées (hypothèse H111) |
| L'envoi en force du dépôt public | Le conditionner à ce que la commande a lu de GitHub avant de construire : l'envoi n'aboutit que si la branche publique est encore à cet enregistrement (`git push --force-with-lease=<branche>:<enregistrement lu>`), et la commande s'arrête sinon. Aujourd'hui, l'envoi écrase ce qu'un autre poste a publié entre-temps (`scripts/publier.sh`, ligne 334). Le tour ne protège qu'un poste : ceci protège le dépôt public quand deux postes publient en même temps. Cela ne protège pas le site d'un envoi de copies préparé avant un retrait : la troisième contre-lecture l'a montré, et c'est le constat après l'envoi qui le rattrape (hypothèse H111). Rien ne protège d'un coffre en retard sur l'autre, qui publie de bonne foi ce qu'il a. Proposé par la contre-lecture de la reprise ; l'envoi au dépôt du site, lui, n'est jamais forcé (hypothèse H95). Relu le 19 décembre 2026 pour la quatrième contre-lecture (`scripts/publier.sh`, lignes 236 à 345) : chaque publication construit un dépôt neuf, donc un enregistrement neuf. Un envoi de notes resté sans réponse ne peut donc plus aboutir une fois la publication suivante acceptée, que l'envoi soit conditionné ou non : c'est la règle sur laquelle repose l'envoi en suspens (hypothèse H116). La règle a été rejouée avec Git, pour un envoi en force aussi ; ce que fait le programme a été lu, pas essayé |
| Le programme de publication, quand il ne peut pas relire ce qui est publié | **À corriger, que ce projet se fasse ou non.** Si le dépôt public répond, puis que la lecture de sa branche échoue, le programme écrit « aucune traduction publiée jusqu'ici » et continue : l'envoi en force qui suit peut retirer du dépôt public les traductions qui s'y trouvaient (`scripts/publier.sh`, vers la ligne 250). Il faut distinguer une branche absente, qui se constate, d'une lecture qui échoue. À essayer sur un dépôt factice : une découverte réussie, puis une lecture en échec ; aucun envoi ne doit partir. Relevé par les deux contre-lectures de Codex, vérifié en lisant le programme les 17 et 18 décembre 2026 ; la panne n'a pas été provoquée |
| Un dossier que l'on renomme | Le déclarer d'abord dans la liste des dossiers que la chaîne publie (`perimetre_public`, dans `scripts/osia/schema.yaml`), puis dans le périmètre du site : dans cet ordre (scénario 21) |
| Les réglages de la publication | L'emplacement de l'exemplaire du dépôt du site réservé à la mise à jour (scénario 19, étape 8). Il se règle **avant** le premier envoi des copies : tant que le site que l'hébergeur sert n'a pas de périmètre, la mise à jour enchaînée n'écrit rien, le dit en une ligne, et réussit (hypothèse H113). La version du 18 décembre le réglait en dernier : une note retirée entre le premier envoi et ce réglage aurait gardé sa copie en ligne |
| La règle de calcul de l'empreinte d'une note source | À reprendre telle quelle du programme de traduction, au lot 9 : les 32 premiers caractères du SHA-256 du fichier français entier. La page et le générateur doivent calculer la même ([décision D08](decisions/D08-anglais.md)) |
| La note en double | Renommer l'une des deux notes qui recevraient la même adresse, ou déclarer une exception dans les réglages du générateur : à trancher ([décision D02](decisions/D02-adresses.md), hypothèse H11) |

Sur le poste de l'auteur : Node, déjà installé, et ce que le générateur demande à Node, à installer une fois.

## Quand l'hébergeur ne suit pas

`make copies EN_LIGNE=1` dit si le site sert ce que la dernière mise à jour a envoyé (hypothèse H96). Elle dit aussi, sur une ligne à part, si le dépôt public a changé depuis la dernière mise à jour menée à son terme sur ce poste : que le site serve le dernier envoi ne dit pas que cet envoi est d'accord avec les notes. Quand ce n'est pas le cas au bout de dix minutes, la commande ne répare rien : c'est chez l'hébergeur que cela se passe. Ce qui suit vient de sa documentation, relevée le 17 décembre 2026 (« Configuring a publishing source for your GitHub Pages site ») ; rien n'en a été essayé.

| Ce que dit la documentation | Ce que cela veut dire ici |
| --- | --- |
| Un site publié depuis une branche est toujours mis en ligne par une exécution que l'on retrouve dans l'historique des exécutions du dépôt | C'est là que se lit la raison d'un échec |
| Relancer cette exécution met en ligne le dernier enregistrement de la branche servie, et non celui de l'exécution d'origine | **On relance sans rien changer aux fichiers** : pas besoin d'un enregistrement vide |
| Un envoi ne déclenche la mise en ligne que s'il est fait par un compte qui administre le dépôt et dont l'adresse de courriel est vérifiée | L'exemplaire réservé à la mise à jour des copies doit envoyer au nom d'un tel compte. À constater à la mise en service (essai R19) |
| Un enregistrement envoyé par une fabrique de GitHub avec le jeton qui lui est prêté ne déclenche pas la mise en ligne | Une raison de plus de ne pas confier la mise à jour à une telle fabrique ([décision D04](decisions/D04-mise-a-jour-a-la-publication.md)) |
| Un dépôt qui contient des liens symboliques doit être publié par une fabrique | Les deux CV du site sont de tels liens ([décision D11](decisions/D11-servir-le-site-tel-quel.md)) |

## Ce que l'hébergeur fait de ce dossier

Aujourd'hui, rien : `docs/` n'est enregistré que sur la branche `spec/copies-froides`, que l'hébergeur ne sert pas. Il n'est donc pas en ligne.

Le jour où cette branche sera fusionnée dans celle que l'hébergeur sert, tout dépend de la [décision D11](decisions/D11-servir-le-site-tel-quel.md) :

| Si | Alors |
| --- | --- |
| Le site est servi tel quel (`.nojekyll`, hypothèse H91) | Les fichiers de `docs/` sont servis comme des fichiers de texte, à leur adresse. Ils ne deviennent pas des pages |
| L'outil de l'hébergeur reste en place | Chaque fichier Markdown de `docs/` devient une page sous `/docs/fr/` (hypothèse H45). Une suite de caractères réservée dans l'un d'eux ferait échouer la mise en ligne de tout le site |

Pour le second cas, deux précautions ont été prises, et une limite demeure :

- aucun fichier de `docs/` ne contient les suites de caractères réservées ; `make verifier` le contrôle ;
- les fichiers d'essai et les programmes ne sont pas des pages : ils sont servis tels quels ;
- les liens entre fichiers sont écrits pour être suivis sur GitHub. Qu'ils fonctionnent aussi sur le site publié dépend de l'outil de l'hébergeur, et n'a pas été vérifié.

Le dépôt est public : le texte de la spécification l'est de toute façon. Le montrer ou non sous le nom du site est une décision de son propriétaire.
