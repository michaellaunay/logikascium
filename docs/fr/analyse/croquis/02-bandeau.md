---
titre: "CF Croquis 02 : les cinq textes du bandeau de copie"
type: croquis
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-23
metadata_verifiees: false
---
# Croquis 02 : les cinq textes du bandeau de copie

![Croquis des cinq textes que peut prendre le bandeau de copie](02-bandeau.svg)

Source du dessin : [02-bandeau.excalidraw.md](02-bandeau.excalidraw.md). L'image est refaite par `make croquis`.

## Ce que montre l'écran

Le bandeau de copie est la zone de la page qui dit ce qu'elle est. Il est dessiné ici seul, dans ses cinq états. Le reste de la page est celui du [croquis 01](01-copie-froide.md).

Règles communes aux cinq états :

- le bandeau ne disparaît jamais (hypothèse H15) ;
- il ne dit que ce que la page a pu constater. Il ne dit la copie « conforme » qu'après une vérification réussie, et il dit de quand elle date ;
- tant que la page montre le texte de la copie, le bandeau garde le jour de la copie : les états 1, 2 et 4 commencent par les mêmes mots, et sont suivis du même lien. Quand elle ne le montre plus, il n'en parle plus : l'état 3 ne dit rien de la copie (réponse Q10) ;
- ses textes sont courts : une phrase après la date, puis un lien. C'est la rédaction que le porteur du projet a retenue le 23 décembre 2026 (réponse Q23) ; ce qu'elle laissait à écrire est une proposition de l'agent (hypothèse H138) ;
- le jour et l'heure d'une vérification sont ceux du poste du visiteur, écrits selon la langue de la page (hypothèse H53). Ce sont ceux du moment où GitHub a répondu : une page qui s'en tient à une liste gardée donne l'heure de cette liste, pas celle où elle s'ouvre ;
- le changement de texte est annoncé à un lecteur d'écran, sans déplacer ce que le visiteur est en train de lire ; sur un téléphone, le bandeau passe à la ligne sans rien couper ; l'adresse de l'état 3, plus longue qu'une ligne, est la seule chose qui se coupe d'une ligne à l'autre, comme sur le dessin ;
- le bandeau est écrit dans le fichier de la page, avant le titre de la note : il ne dépend d'aucun programme ;
- sans JavaScript, seul le premier état existe. Un robot qui exécute JavaScript voit les mêmes états qu'un visiteur : rien n'est fait pour le traiter à part (hypothèse H74).

## Les cinq états

| N° | Quand | Texte exact, en français | Ce que devient le texte de la page |
| --- | --- | --- | --- |
| 1 | À l'arrivée, avant toute vérification. C'est ce que lit tout programme qui n'exécute pas JavaScript | « **Copie du 1er décembre 2026.** Elle peut être périmée. », puis le lien « Consulter l'original sur GitHub » | C'est celui de la copie froide |
| 2 | La vérification a réussi, et la copie est identique à l'original (scénario 5) | « **Copie du 1er décembre 2026.** Conforme à la version GitHub vérifiée le 8 décembre 2026 à 15 h 32. », puis le même lien | Il n'est pas retouché ; la page ne saute pas |
| 3 | La vérification a réussi, et l'original a changé : remplacement (scénario 6). Ou bien l'original n'est plus à sa place, mais la page l'a retrouvé ailleurs par son nom de fichier, sous le même identifiant (scénario 21, étape 6) | « Source de cette note sur github.com : `https://github.com/michaellaunay/NotesPubliques/blob/master/cours/Docker.md`, créée le 27 janvier 2023 et mise à jour le 14 décembre 2026. » | Il est remplacé par la note à jour. La page reste sur la partie que le visiteur lisait, repérée par son titre et par son rang quand ce titre se répète (hypothèse H99). La fiche de la note est refaite elle aussi, comme le pied de page, qui ne rappelle plus la date de copie, et ce que la page déclare aux moteurs de recherche |
| 4 | La vérification n'a pas abouti : GitHub n'a pas répondu au bout de huit secondes, a refusé de répondre, ou a donné une liste incomplète ; ou bien la note à jour n'a pas pu être mise en forme (scénario 7, hypothèse H54) | « **Copie du 1er décembre 2026.** Elle n'a pas pu être vérifiée. », puis le même lien | C'est toujours celui de la copie froide. La page ne réessaie pas tant qu'elle reste ouverte (hypothèse H55) |
| 5 | L'original n'est plus dans le dépôt public et la page ne l'a pas retrouvé (scénario 8) ; ou bien il y est encore, mais n'y est plus déclaré public (hypothèse H82) ; ou bien c'est une autre note, d'un autre identifiant, qui a pris sa place (hypothèse H97) ; ou bien, sur une copie anglaise, c'est la note française qui n'est plus dans le dépôt public, n'y est plus déclarée publique, ou n'est plus celle que la traduction désigne (hypothèse H110) | « **Cette note n'est plus publiée à cette adresse.** Son auteur l'a retirée ou renommée ; la copie qui se trouvait ici a été masquée. », puis le lien « Sommaire des projets » | Le titre, la fiche de la note, la table des matières et le texte sont masqués. Rien d'autre ne nomme plus la note : ni le titre de l'onglet, ni le dernier niveau du fil d'Ariane, ni le lien du pied de page vers l'original, ni ce que la page déclare aux moteurs de recherche, ni, sur une copie anglaise, l'avis de traduction ([décision D06](../../decisions/D06-verification-et-remplacement.md)). Le lien mène au sommaire du dossier de la note |

Dans les états 1, 2 et 4, le lien « Consulter l'original sur GitHub » suit le texte et mène à la note sur GitHub : il ne change ni de mots ni de place quand le texte change. Dans l'état 3, c'est l'adresse elle-même, écrite en entier, qui est le lien.

Dans le reste de la spécification, les états gardent le nom de ce que la page a constaté : copie « identique » pour l'état 2, « remplacée » pour l'état 3, « non vérifiée » pour l'état 4. Ce sont des noms d'état, pas les mots affichés : le bandeau de l'état 4 n'écrit pas « non vérifiée ».

**Le texte de l'état 3 est celui que le porteur du projet a donné le 22 décembre 2026** (réponse Q10 du [journal](../../elicitation/journal.md)) : `"Source de cette note sur github.com $SOURCE_URL crée $CREATION_DATE et mise à jour le $UPDATE_DATE"`. Ce croquis le lit ainsi (hypothèse H130) :

- la première variable est l'adresse de l'original dans le dépôt public ; les deux autres sont la date de création et la date de modification que l'en-tête de la note du jour déclare, écrites en clair comme dans la fiche de la note (hypothèse H79) ;
- une date que l'en-tête ne porte pas est omise, avec les mots qui l'introduisent, et la phrase reste une phrase. La copie d'un croquis de Kunereti, qui n'en déclare aucune, dit seulement « Source de cette note sur github.com : », suivi de l'adresse et d'un point. Avec la seule date de création, la phrase finit par « , créée le 27 janvier 2023. » ; avec la seule date de modification, par « , mise à jour le 14 décembre 2026. », sans « et » (neuvième contre-lecture) ;
- quatre retouches sont de l'agent, et à confirmer : « créée », accordé avec « note » ; « le » devant la date de création ; un deux-points avant l'adresse et une virgule après elle ; un point final ([besoin](../../elicitation/besoin.md), question 32) ;
- la date de mise à jour est celle que la note déclare elle-même, comme dans sa fiche : une note qui en inclut une autre, modifiée plus récemment, garde la sienne ;
- le texte ne commence pas par des mots en gras, à la différence des quatre autres : la réponse n'en demande pas.

Jusqu'à cette réponse, l'état 3 disait : « **Note à jour.** Vous lisez la note relue sur GitHub le 15 décembre 2026 à 9 h 12. La copie de cette page datait du 1er décembre 2026. » L'hypothèse H15 y gardait la date de copie ; elle est rejetée sur ce point.

L'état 4 ne donne pas la raison de l'échec : la page ne sait pas toujours la distinguer, et le visiteur n'y peut rien. Il la trouve en suivant le lien vers l'original (scénario 7, étape 7).

## Les mêmes textes sur une copie anglaise

| N° | Texte exact, en anglais |
| --- | --- |
| 1 | "**Copy made on 20 December 2026.** It may be out of date.", puis le lien "View the published translation on GitHub" |
| 2 | "**Copy made on 20 December 2026.** Matches the GitHub version checked on 22 December 2026 at 3:32 pm.", puis le même lien |
| 3 | "Source of this note on github.com: `https://github.com/michaellaunay/NotesPubliques/blob/master/locale/en/cours/Docker.md`, created on 27 January 2023 and updated on 7 January 2027." |
| 4 | "**Copy made on 20 December 2026.** It could not be checked.", puis le même lien |
| 5 | "**This note is no longer published at this address.** Its author has withdrawn or renamed it; the copy that was here has been hidden.", puis le lien "Courses index" ou, à défaut de sommaire anglais, "Courses (in French)" |

Le texte anglais ne dit ni « original » ni « reference » : ces deux mots sont pris, sur la même page, par l'avis de traduction ([croquis 03](03-copie-anglaise.md)). Sur une copie anglaise, « the GitHub version » et « the published translation » désignent la traduction rangée dans le dépôt public. Le bandeau y dit seulement si la copie est fidèle à cette traduction ; c'est l'avis de traduction qui dit si la traduction est en retard sur la note française (hypothèse H83).

Le texte anglais de l'état 3 est une proposition de l'agent : la réponse Q10 ne le donne pas. « Source » y désigne le fichier de la traduction, dans le dépôt public, et l'adresse est la sienne ; les deux dates sont celles que son en-tête déclare. Le traducteur automatique les recopie de la note française : elles ne disent ni le jour de la traduction, ni celui d'une relecture. Avec une seule date, la phrase finit par ", created on 27 January 2023." ou par ", updated on 7 January 2027.", sans "and" ; sans aucune, elle s'arrête après l'adresse. La note française, que le [glossaire](../glossaire.md) appelle « note source », reste désignée par l'avis de traduction, et par lui seul.

## D'où vient cette rédaction

Jusqu'au 23 décembre 2026, ce croquis portait une rédaction plus longue, et la question était ouverte ([besoin](../../elicitation/besoin.md), question 17). Le contre-lecteur du 17 décembre 2026 en proposait une plus courte, où le lien est une action. **Le porteur du projet a retenu la courte** (réponse Q23 du [journal](../../elicitation/journal.md), entrée 21 ; hypothèse H14, rejetée). Elle n'écrivait que trois des six textes qui parlent de la copie : les trois autres sont de l'agent (hypothèse H138). Le dessin montre la rédaction retenue.

| État | Rédaction d'avant | Rédaction retenue | D'où elle vient |
| --- | --- | --- | --- |
| 1 | « **Copie du 1er décembre 2026.** Cette page est une copie de la note « Docker » que son auteur publie sur GitHub. Elle n'est pas forcément à jour : l'original sur GitHub fait foi. » | « **Copie du 1er décembre 2026.** Elle peut être périmée. », puis le lien « Consulter l'original sur GitHub » | La contre-lecture, mot pour mot |
| 2 | « **Copie du 1er décembre 2026, à jour.** Vérifié le 8 décembre 2026 à 15 h 32 : cette page est identique à l'original sur GitHub. » | « **Copie du 1er décembre 2026.** Conforme à la version GitHub vérifiée le 8 décembre 2026 à 15 h 32. », puis le même lien | La contre-lecture, qui écrivait « **Copie du 1er décembre.** Conforme à la version GitHub vérifiée le 8 décembre à 15 h 32. » L'année et le lien sont de l'agent |
| 4 | « **Copie du 1er décembre 2026, non vérifiée.** Cette page n'a pas pu vérifier qu'elle est à jour. L'original sur GitHub fait foi. » | « **Copie du 1er décembre 2026.** Elle n'a pas pu être vérifiée. », puis le même lien | L'agent |
| 1, en anglais | "**Copy made on 20 December 2026.** This page is a copy of the note “Docker”, which its author publishes on GitHub. It may be out of date: the latest version is on GitHub." | "**Copy made on 20 December 2026.** It may be out of date.", puis le lien "View the published translation on GitHub" | La contre-lecture, mot pour mot |
| 2, en anglais | "**Copy made on 20 December 2026, up to date.** Checked on 22 December 2026 at 3:32 pm: this page is identical to the note on GitHub." | "**Copy made on 20 December 2026.** Matches the GitHub version checked on 22 December 2026 at 3:32 pm.", puis le même lien | L'agent |
| 4, en anglais | "**Copy made on 20 December 2026, not checked.** This page could not check that it is up to date. The latest version is on GitHub." | "**Copy made on 20 December 2026.** It could not be checked.", puis le même lien | L'agent |

**Quatre points sont de l'agent, et à confirmer** ([besoin](../../elicitation/besoin.md), question 40) :

- l'année dans le texte de l'état 2 : sans elle, une copie lue un an plus tard se dirait du 1er décembre, sans dire lequel ;
- le lien, répété sous les mêmes mots à la suite des états 2 et 4 : la rédaction proposée ne le plaçait qu'après l'état 1. Il ne change pas de place quand le texte change, et l'état 4 est celui où le visiteur en a le plus besoin (scénario 7, étape 7) ;
- le texte de l'état 4, que personne n'avait écrit ;
- les textes anglais des états 2 et 4.

Ce que la rédaction courte gagne : elle se lit d'un coup d'œil, et tient sur un téléphone. Ce qu'elle perd : le bandeau ne dit plus de quelle note la page est la copie, ni que l'original fait foi. Le titre de la note, juste en dessous, dit de laquelle ; le lien mène à l'original ; et ce que la page déclare aux moteurs de recherche dit d'où elle vient ([décision D07](../../decisions/D07-moteurs-de-recherche.md)). Le brief demande que ce soit « très clair » : c'est au porteur du projet d'en juger, et il a choisi.

Le texte d'une note remplacée (état 3), celui d'une note qui n'est plus publiée (état 5) et les mentions de date des sommaires ([croquis 04](04-sommaire.md)) ne changent pas : la réponse choisit entre deux rédactions du bandeau d'une copie, et ces textes-là n'en avaient qu'une.

## Ce que le bandeau ne dit pas

- Il ne dit plus de quelle note la page est la copie, ni que l'original fait foi : c'est le prix de la rédaction courte, dit plus haut.
- Tant qu'il parle de la copie, il ne dit pas depuis quand la note a changé : la fiche de la note donne la date de modification. Après un remplacement, il la donne lui aussi (réponse Q10).
- Après un remplacement, il ne dit plus de quand datait la copie, ni quand la vérification a eu lieu (hypothèse H130). Une copie trouvée identique à l'original, elle, garde le texte de l'état 2 : la réponse Q10 ne porte que sur le remplacement, et la question est posée (hypothèse H131 ; besoin, question 33).
- Il ne distingue pas une note retirée d'une note renommée : la page ne peut pas le savoir (hypothèse H16). **C'est le point le plus discutable de ce croquis** : une note seulement renommée est masquée jusqu'à la mise à jour des copies, alors que son texte est toujours public. L'autre choix, laisser le texte sous un bandeau qui dit que l'original a quitté cette adresse, est décrit dans la [décision D06](../../decisions/D06-verification-et-remplacement.md). **Le porteur du projet a accepté de masquer la copie le 22 décembre 2026** (réponse Q11) : une note renommée reçoit sa copie à la mise à jour suivante.
- Il ne propose pas de revenir à la copie une fois la note à jour affichée (hypothèse H19).

## Scénarios

5, 6, 7, 8 ; 9 et 11 pour l'anglais ; 13 (étape 6) et 21 (étape 6) pour ce que lisent les visiteurs pendant une panne.
