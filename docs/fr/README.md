---
titre: "Copies froides des notes : spécification"
type: specification
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-17
metadata_verifiees: false
---
# Copies froides des notes : spécification

Cette spécification répond à une demande du 16 décembre 2026 ([le brief](brief.md)) : donner aux notes des dossiers `cours` et `projets` une page que les moteurs de recherche peuvent retenir et qui se lit sans JavaScript, tout en disant très clairement qu'il s'agit d'une copie, pas forcément à jour, de la note publiée sur GitHub ; et relier les traductions anglaises à l'affichage anglais du site.

Elle suit la méthode des notes « MU26 00 » à « MU26 08 » : brief, élicitation, glossaire, scénarios, tableau de suivi, QQOQCP, CRUD, croquis, puis fiches de décision.

> [!WARNING]
> **Tout ici est une proposition.** Rien n'est réalisé, rien n'est validé. Chaque fichier a été écrit par un agent et porte `metadata_verifiees: false`. Six questions ont été posées au porteur du projet ; tout le reste a été supposé, et chaque supposition est numérotée dans les [hypothèses](elicitation/hypotheses.md).

## En une phrase

Chaque note des cours et des projets reçoit sur le site une page qui se lit sans JavaScript, que les moteurs de recherche peuvent retenir, qui dit qu'elle est une copie et de quand elle date, et qui s'efface devant la note du jour dès que le navigateur le permet.

## Lire en dix minutes

| Ordre | Fichier | Ce qu'on y trouve |
| --- | --- | --- |
| 1 | [Le besoin](elicitation/besoin.md) | La demande reformulée en dix lignes, et treize questions restées ouvertes |
| 2 | [Les hypothèses](elicitation/hypotheses.md), les huit lignes marquées ★ | Ce qu'il faut trancher en premier : H01, H04, H09, H15, H16, H26, H28, H35 |
| 3 | [L'analyse](analyse/analyse.md) | Les acteurs, sept cas d'utilisation, vingt-deux scénarios, et ce que leur écriture a fait apparaître |
| 4 | [Les croquis](analyse/croquis/README.md) | Six écrans, avec le texte exact de chaque libellé, en français et en anglais |
| 5 | [Les décisions proposées](decisions/README.md) | Douze fiches : ce qui est proposé, et surtout ce qui a été écarté |

## Ce que l'analyse a trouvé, et qui n'était pas dans le brief

Quatre faits changent le projet :

1. **Aucune note des deux dossiers n'est encore traduite.** Au premier jour, le site n'aura aucune page anglaise ; tout ce qui concerne l'anglais est spécifié pour le jour où la première traduction sera publiée ([décision D08](decisions/D08-anglais.md)).
2. **Deux notes recevraient la même adresse** : `KR Analyse.md` et `KR _Analyse.md`, dans `projets/Kunereti/Analyse/`. L'une des deux est à renommer avant la mise en service ([décision D02](decisions/D02-adresses.md)).
3. **Sans JavaScript, 983 diagrammes se liront en texte**, dans 96 notes. C'est le point faible de la proposition, et la raison de l'étoile de H04 ([décision D09](decisions/D09-ce-qui-est-trace-a-l-avance.md)).
4. **Le site peut être servi tel quel.** Il n'emploie aucune fonction de l'outil que l'hébergeur applique à ses fichiers ; s'en passer supprime la règle la plus fragile du projet ([décision D11](decisions/D11-servir-le-site-tel-quel.md), hypothèse H91).

L'[état des lieux](etat-des-lieux.md) a aussi relevé, dans le site d'aujourd'hui, des défauts que la demande ne mentionnait pas. Une copie froide les figerait : chacun a donc sa règle.

| Constaté le 16 décembre 2026 | Ce que la spécification propose |
| --- | --- |
| Le lecteur de notes grise à tort 44 des 56 liens qu'il affiche comme « note non publiée » : il ne retrouve une note ni par ses autres noms, ni sans tenir compte des majuscules. Trente et un de ces liens sont le même | Retrouver une note comme Obsidian le fait (H47) |
| Il affiche une note qui n'a pas d'en-tête, ou dont l'en-tête ne se lit pas : son garde-fou ne s'applique que si l'en-tête a été lu | Sans en-tête lisible, ni copie ni affichage (H81) |
| Il trace un dessin dans la page sans le nettoyer | Nettoyer le dessin, dans le lecteur comme dans les copies (H81) |
| Il écrit 296 des 300 dates sous une forme brute, avec l'heure et le fuseau du poste | Des dates en clair, écrites par le programme (H79) |
| La coloration du code ne fonctionne pas | La réparer (H78) |
| Avant d'exécuter le moindre programme, sa page demande ses caractères et deux feuilles de style à deux services tiers | Tout servir depuis le site (H77) |
| L'hébergeur publie une page que rien ne lie au site (`/principal.html`) ; la première visionneuse du site répond toujours | Servir le site tel quel ; le sort de ces fichiers est laissé à leur propriétaire (D11) |
| HTTPS n'est pas imposé ; le site n'a ni plan, ni consignes aux robots, ni page introuvable | La mise en service (scénario 19) |
| Le fichier d'exclusions du dépôt est un modèle fait pour un autre langage : il écarte tout dossier nommé `lib`, `build`, `dist`, `var`, `env` ou `target` | Enregistrer les copies sans en tenir compte, et le vérifier (H85) |
| Aucune note des deux dossiers ne montre aujourd'hui une image qui existe | La règle est écrite quand même (H06), et essayée sur le dépôt d'essai |
| GitHub n'accepte que 60 questions par heure d'un même poste : une salle de cours les partage | Une page qui n'a pas pu vérifier le dit, et garde sa copie ([décision D06](decisions/D06-verification-et-remplacement.md)) |

## Tous les fichiers

| Étape de la méthode | Fichier | Nature |
| --- | --- | --- |
| Brief | [brief.md](brief.md) | La demande, mot pour mot |
| Existant | [etat-des-lieux.md](etat-des-lieux.md) | Ce qui a été mesuré, et comment |
| Élicitation | [elicitation/journal.md](elicitation/journal.md) | Questions, réponses, dates |
| | [elicitation/besoin.md](elicitation/besoin.md) | Le besoin reformulé |
| | [elicitation/hypotheses.md](elicitation/hypotheses.md) | 93 hypothèses, à trancher |
| Glossaire | [analyse/glossaire.md](analyse/glossaire.md) | 66 termes |
| Scénarios | [analyse/analyse.md](analyse/analyse.md), [analyse/scenarios/](analyse/analyse.md) | 22 scénarios, 7 cas d'utilisation |
| Tableau de suivi | [analyse/suivi.md](analyse/suivi.md) | **Fabriqué** par `make suivi` |
| QQOQCP | [analyse/qqoqcp/](analyse/qqoqcp/README.md) | 22 fiches |
| Objets, CRUD | [analyse/objets.md](analyse/objets.md), [analyse/crud.md](analyse/crud.md) | 18 objets ; matrice **fabriquée** par `make crud` |
| Ce que les contrôles ont montré | [analyse/controles.md](analyse/controles.md) | Ce que chaque passage a montré, et ce qui en a été fait |
| Croquis | [analyse/croquis/](analyse/croquis/README.md) | 6 écrans ; images **fabriquées** par `make croquis` |
| Décisions | [decisions/](decisions/README.md) | 12 fiches, statut « proposée » |
| Après l'analyse | [recette.md](recette.md), [lots.md](lots.md) | 47 essais, dont un par scénario ; dix lots |
| Outillage | [mise-en-place.md](mise-en-place.md) | Rangement, contrôles, consignes proposées pour les agents |
| Contre-lecture | [contre-lecture/](contre-lecture/README.md) | Trois rapports, 90 remarques, et ce qui a été fait de chacune |

## Ce qui est décidé, ce qui est supposé

| | Combien | Où |
| --- | --- | --- |
| Décidé par le porteur du projet | 6 réponses | [Journal](elicitation/journal.md), entrées 3 et 4 |
| Constaté dans l'existant | 15 constats, et les mesures de l'état des lieux | [Journal](elicitation/journal.md), entrée 2 ; [état des lieux](etat-des-lieux.md) |
| Supposé par l'agent | 93 hypothèses, dont 8 à trancher en premier | [Hypothèses](elicitation/hypotheses.md) |
| Proposé par l'agent | 12 décisions | [Décisions](decisions/README.md) |

## Ce qu'il reste à faire, et par qui

| Quoi | Qui |
| --- | --- |
| Trancher les huit hypothèses marquées ★, puis les autres | Le porteur du projet |
| Recompter trois termes, relire les listes du glossaire et de la matrice | Le porteur du projet ([controles.md](analyse/controles.md)) |
| Relire les libellés des croquis | Le porteur du projet |
| Faire contre-lire par un autre modèle que celui qui a écrit | Le porteur du projet ; les demandes sont prêtes dans la [mise en place](mise-en-place.md) |
| Passer `metadata_verifiees` à `true`, fichier par fichier | Un humain, et lui seul |
| Décider si cette spécification doit être servie par le site | Le propriétaire du site ([décision D11](decisions/D11-servir-le-site-tel-quel.md)) |
| Relire ce qui est enregistré sur la branche `spec/copies-froides`, l'envoyer, puis la fusionner une fois cette décision prise | Le porteur du projet |
| Réaliser, lot par lot | Après tout ce qui précède ([lots](lots.md)) |

## Contrôler cette spécification

Depuis le dossier `docs/` : `make controle`. Le détail est dans la [mise en place](mise-en-place.md).
