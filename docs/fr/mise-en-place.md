---
titre: "CF Mise en place"
type: mise-en-place
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-17
metadata_verifiees: false
---
# Mise en place

Ce fichier dit comment cette spécification est rangée, comment on la contrôle, comment on la fait contre-lire, et ce qu'il faudra installer pour réaliser. Rien de ce qu'il propose pour la suite n'a été créé.

## Ce qui existe

```text
docs/
├── Makefile                    make controle : les quatre contrôles
├── scripts/
│   ├── suivi_glossaire.py      fabrique fr/analyse/suivi.md
│   ├── crud.py                 fabrique fr/analyse/crud.md
│   ├── croquis_svg.js          trace les croquis, vérifie qu'aucun texte ne déborde
│   └── verifier.py             en-têtes, liens, numéros, caractères réservés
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
| Une élicitation menée jusqu'à son critère d'arrêt, sans que l'analyste propose de solution | Deux séries, six questions, posées sous forme de choix. Le reste est devenu 93 hypothèses | L'agent a préféré avancer sur des réponses par défaut plutôt que multiplier les questions. **À faire** : une troisième série, sur les huit hypothèses étoilées ([journal](elicitation/journal.md), entrée 7) |
| L'humain vérifie trois termes du glossaire à la main, et coche les fusions de synonymes avant que l'agent les applique | L'agent a dressé les listes et les a appliquées lui-même | Personne n'était là pour cocher. **À faire** : relire le tableau des synonymes et celui des mots à deux sens du [glossaire](analyse/glossaire.md), et trois termes au choix dans le [tableau de suivi](analyse/suivi.md) |
| Un contre-lecteur d'un autre modèle que l'auteur | Trois contre-lecteurs de la même famille que l'auteur, en lecture seule | Envoyer la spécification à un autre service n'a pas été demandé. **À faire** : la contre-lecture par un autre modèle, avec les demandes ci-dessous |
| Des enregistrements petits, sur une branche, jamais sur la branche principale | **Un seul enregistrement**, fait à la fin, le 17 décembre 2026, sur la branche `spec/copies-froides`, sans envoi | L'enregistrement n'a été demandé qu'une fois le travail fini. Les étapes ne sont donc pas dans l'historique du dépôt : elles sont dans le [journal](elicitation/journal.md), dans les [contrôles](analyse/controles.md) et dans la [contre-lecture](contre-lecture/README.md). **À faire** par le porteur du projet : relire, envoyer la branche, la fusionner |
| Chaque fichier écrit par un agent porte `metadata_verifiees: false` jusqu'à ce qu'un humain l'ait relu | C'est le cas de tous | Aucun n'a été relu : c'est l'état normal d'une proposition |
| Le gabarit des scénarios est dans `analyse.md` | Il y est | Il manquait dans la première version |

## Contrôler

Depuis le dossier `docs/` :

| Commande | Ce qu'elle fait | Quand |
| --- | --- | --- |
| `make suivi` | Refait le tableau glossaire × scénarios | Après toute retouche d'un scénario ou du glossaire |
| `make crud` | Refait la matrice objets × scénarios ; s'arrête en erreur si une lettre cite une étape absente | Après toute retouche d'un scénario ou des objets |
| `make croquis` | Retrace les images des croquis ; s'arrête en erreur si un texte déborde de son cadre | Après toute retouche d'un croquis |
| `make verifier` | En-têtes lisibles, liens entre fichiers, numéros d'hypothèses, de décisions, de scénarios et d'essais ; un essai par scénario ; chaque essai dans un lot, et un seul ; caractères que l'outil de l'hébergeur prendrait pour des instructions | Avant chaque enregistrement |
| `make controle` | Les quatre | Avant chaque enregistrement |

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

Le contre-lecteur n'a pas assisté à la conversation, et c'est voulu : il juge ce qui est écrit, pas ce qu'on voulait dire. La méthode recommande un autre modèle que celui qui a écrit. Une première contre-lecture a été faite par trois agents de la même famille que l'auteur, chacun sur une partie : leurs rapports, ce qui en a été fait et leurs limites sont dans [contre-lecture/](contre-lecture/README.md). **Celle d'un autre modèle reste à faire.**

Cinq demandes prêtes à l'emploi, à donner l'une après l'autre.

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
| La commande de publication | Une dernière étape : lancer la mise à jour des copies, en lui donnant le dépôt public qui vient d'être construit. Sans `POUSSER`, la mise à jour se fait sans envoi |
| La commande de traduction | La même étape, quand elle publie (`POUSSER=1`) : c'est ainsi qu'une traduction livrée reçoit sa copie (scénarios 18 et 22) |
| Les réglages de la publication | L'emplacement de l'exemplaire du dépôt du site réservé à la mise à jour (scénario 19, étape 12) |
| La règle de calcul de l'empreinte d'une note source | À reprendre telle quelle du programme de traduction, au lot 9 : la page et le générateur doivent calculer la même ([décision D08](decisions/D08-anglais.md)) |
| La note en double | Renommer l'une des deux notes qui recevraient la même adresse ([décision D02](decisions/D02-adresses.md)) |

Sur le poste de l'auteur : Node, déjà installé, et ce que le générateur demande à Node, à installer une fois.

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
