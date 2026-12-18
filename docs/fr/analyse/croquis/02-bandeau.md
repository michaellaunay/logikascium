---
titre: "CF Croquis 02 : les cinq textes du bandeau de copie"
type: croquis
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-18
metadata_verifiees: false
---
# Croquis 02 : les cinq textes du bandeau de copie

![Croquis des cinq textes que peut prendre le bandeau de copie](02-bandeau.svg)

Source du dessin : [02-bandeau.excalidraw.md](02-bandeau.excalidraw.md). L'image est refaite par `make croquis`.

## Ce que montre l'écran

Le bandeau de copie est la zone de la page qui dit ce qu'elle est. Il est dessiné ici seul, dans ses cinq états. Le reste de la page est celui du [croquis 01](01-copie-froide.md).

Règles communes aux cinq états :

- le bandeau ne disparaît jamais (hypothèse H15) ;
- il ne dit que ce que la page a pu constater. Il ne dit « à jour » qu'après une vérification réussie, et il dit de quand elle date ;
- tant que la page montre le texte de la copie, le bandeau garde le jour de la copie : les états 1, 2 et 4 commencent par les mêmes mots ;
- le jour et l'heure d'une vérification sont ceux du poste du visiteur, écrits selon la langue de la page (hypothèse H53). Ce sont ceux du moment où GitHub a répondu : une page qui s'en tient à une liste gardée donne l'heure de cette liste, pas celle où elle s'ouvre ;
- le changement de texte est annoncé à un lecteur d'écran, sans déplacer ce que le visiteur est en train de lire ; sur un téléphone, le bandeau passe à la ligne sans rien couper ;
- le bandeau est écrit dans le fichier de la page, avant le titre de la note : il ne dépend d'aucun programme ;
- sans JavaScript, seul le premier état existe. Un robot qui exécute JavaScript voit les mêmes états qu'un visiteur : rien n'est fait pour le traiter à part (hypothèse H74).

## Les cinq états

| N° | Quand | Texte exact, en français | Ce que devient le texte de la page |
| --- | --- | --- | --- |
| 1 | À l'arrivée, avant toute vérification. C'est ce que lit tout programme qui n'exécute pas JavaScript | « **Copie du 1er décembre 2026.** Cette page est une copie de la note « Docker » que son auteur publie sur GitHub. Elle n'est pas forcément à jour : l'original sur GitHub fait foi. » | C'est celui de la copie froide |
| 2 | La vérification a réussi, et la copie est identique à l'original (scénario 5) | « **Copie du 1er décembre 2026, à jour.** Vérifié le 8 décembre 2026 à 15 h 32 : cette page est identique à l'original sur GitHub. » | Il n'est pas retouché ; la page ne saute pas |
| 3 | La vérification a réussi, et l'original a changé : remplacement (scénario 6). Ou bien l'original n'est plus à sa place, mais la page l'a retrouvé ailleurs par son nom de fichier, sous le même identifiant (scénario 21, étape 6) | « **Note à jour.** Vous lisez la note relue sur GitHub le 15 décembre 2026 à 9 h 12. La copie de cette page datait du 1er décembre 2026. » | Il est remplacé par la note à jour. La page reste sur la partie que le visiteur lisait, repérée par son titre et par son rang quand ce titre se répète (hypothèse H99). La fiche de la note est refaite elle aussi, comme le pied de page et ce que la page déclare aux moteurs de recherche |
| 4 | La vérification n'a pas abouti : GitHub n'a pas répondu au bout de huit secondes, a refusé de répondre, ou a donné une liste incomplète ; ou bien la note à jour n'a pas pu être mise en forme (scénario 7, hypothèse H54) | « **Copie du 1er décembre 2026, non vérifiée.** Cette page n'a pas pu vérifier qu'elle est à jour. L'original sur GitHub fait foi. » | C'est toujours celui de la copie froide. La page ne réessaie pas tant qu'elle reste ouverte (hypothèse H55) |
| 5 | L'original n'est plus dans le dépôt public et la page ne l'a pas retrouvé (scénario 8) ; ou bien il y est encore, mais n'y est plus déclaré public (hypothèse H82) ; ou bien c'est une autre note, d'un autre identifiant, qui a pris sa place (hypothèse H97) ; ou bien, sur une copie anglaise, c'est la note française qui n'est plus dans le dépôt public, n'y est plus déclarée publique, ou n'est plus celle que la traduction désigne (hypothèse H110) | « **Cette note n'est plus publiée à cette adresse.** Son auteur l'a retirée ou renommée ; la copie qui se trouvait ici a été masquée. », puis le lien « Sommaire des projets » | Le titre, la fiche de la note, la table des matières et le texte sont masqués. Le lien mène au sommaire du dossier de la note |

Dans les états 1, 2 et 4, les mots « original sur GitHub » mènent à la note sur GitHub. Dans l'état 3, ce sont les mots « sur GitHub ».

L'état 4 ne donne pas la raison de l'échec : la page ne sait pas toujours la distinguer, et le visiteur n'y peut rien. Il la trouve en suivant le lien vers l'original (scénario 7, étape 7).

## Les mêmes textes sur une copie anglaise

| N° | Texte exact, en anglais |
| --- | --- |
| 1 | "**Copy made on 20 December 2026.** This page is a copy of the note “Docker”, which its author publishes on GitHub. It may be out of date: the latest version is on GitHub." |
| 2 | "**Copy made on 20 December 2026, up to date.** Checked on 22 December 2026 at 3:32 pm: this page is identical to the note on GitHub." |
| 3 | "**Up to date.** You are reading the note as read from GitHub on 7 January 2027 at 9:12 am. The copy on this page was made on 20 December 2026." |
| 4 | "**Copy made on 20 December 2026, not checked.** This page could not check that it is up to date. The latest version is on GitHub." |
| 5 | "**This note is no longer published at this address.** Its author has withdrawn or renamed it; the copy that was here has been hidden.", puis le lien "Courses index" ou, à défaut de sommaire anglais, "Courses (in French)" |

Le texte anglais ne dit ni « original » ni « reference » : ces deux mots sont pris, sur la même page, par l'avis de traduction ([croquis 03](03-copie-anglaise.md)). Sur une copie anglaise, « the note on GitHub » désigne la traduction rangée dans le dépôt public. Le bandeau y dit seulement si la copie est fidèle à cette traduction ; c'est l'avis de traduction qui dit si la traduction est en retard sur la note française (hypothèse H83).

## Une autre rédaction, proposée par la contre-lecture

Le contre-lecteur du 17 décembre 2026 propose des textes plus courts, où le lien est une action. Ils ne sont pas dessinés. **Le choix des mots revient au porteur du projet** : c'est la phrase que lisent tous les visiteurs et tous les robots.

| N° | Rédaction de ce croquis | Rédaction proposée |
| --- | --- | --- |
| 1 | « **Copie du 1er décembre 2026.** Cette page est une copie de la note « Docker » que son auteur publie sur GitHub. Elle n'est pas forcément à jour : l'original sur GitHub fait foi. » | « **Copie du 1er décembre 2026.** Elle peut être périmée. », puis le lien « Consulter l'original sur GitHub » |
| 2 | « **Copie du 1er décembre 2026, à jour.** Vérifié le 8 décembre 2026 à 15 h 32 : cette page est identique à l'original sur GitHub. » | « **Copie du 1er décembre.** Conforme à la version GitHub vérifiée le 8 décembre à 15 h 32. » |
| 1, en anglais | "**Copy made on 20 December 2026.** This page is a copy of the note “Docker”, which its author publishes on GitHub. It may be out of date: the latest version is on GitHub." | "**Copy made on 20 December 2026.** It may be out of date.", puis le lien "View the published translation on GitHub" |

Ce que la rédaction courte gagne : elle se lit d'un coup d'œil, et tient sur un téléphone. Ce qu'elle perd : elle ne dit plus de quoi la page est la copie, ni que l'original fait foi. Le brief demande que ce soit « très clair », pour le visiteur comme pour un moteur de recherche qui ne lit que cette phrase : c'est pourquoi ce croquis garde la rédaction longue, sans que la question soit tranchée.

## Ce que le bandeau ne dit pas

- Il ne dit pas depuis quand la note a changé : la fiche de la note donne la date de modification.
- Il ne distingue pas une note retirée d'une note renommée : la page ne peut pas le savoir (hypothèse H16). **C'est le point le plus discutable de ce croquis** : une note seulement renommée est masquée jusqu'à la mise à jour des copies, alors que son texte est toujours public. L'autre choix, laisser le texte sous un bandeau qui dit que l'original a quitté cette adresse, est décrit dans la [décision D06](../../decisions/D06-verification-et-remplacement.md).
- Il ne propose pas de revenir à la copie une fois la note à jour affichée (hypothèse H19).

## Scénarios

5, 6, 7, 8 ; 9 et 11 pour l'anglais ; 13 (étape 6) et 21 (étape 6) pour ce que lisent les visiteurs pendant une panne.
