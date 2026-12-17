---
titre: "CF Fiches QQOQCP"
type: qqoqcp
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-16
metadata_verifiees: false
---
# Fiches QQOQCP

Une fiche par scénario. On pose au scénario sept questions : qui, quoi, où, quand, comment, combien, pourquoi. Pour chacune, trois colonnes :

1. ce que **dit** le scénario, avec le numéro de l'étape qui répond ;
2. l'**objet** concerné, qui est un terme du [glossaire](../glossaire.md) ;
3. ce que cet objet **doit porter** pour que l'étape soit possible.

Deux règles :

- quand le scénario ne répond pas, la fiche écrit « **non dit** », sans inventer. Le point est repris sous « Non dit », et une réponse par défaut est rangée dans les [hypothèses](../../elicitation/hypotheses.md) ;
- une phrase à la voix passive cache souvent son acteur (« la copie est supprimée » : par qui ?). Chaque fiche les relève.

Tous les « non dit » n'appellent pas un choix. Six sont des grandeurs que personne ne connaît à l'avance : le nombre de liens déjà diffusés (fiche 03), le temps d'une vérification (05) et d'un remplacement (06), la durée d'une panne (08), le nombre de liens signalés dans une copie anglaise (10), le délai d'un moteur de recherche (19, 20). Ceux-là n'ont pas d'hypothèse : ils se mesureront à la recette ou à l'usage.

La troisième colonne, mise bout à bout, donne [objets.md](../objets.md).

## Les fiches

| Fiche | Scénario | « Non dit » dans le tableau | Points repris | Hypothèses concernées |
| --- | --- | ---: | ---: | --- |
| [01](01.md) | Lire un cours sans JavaScript | 3 | 3 | H08, H48, H49 |
| [02](02.md) | Lire une note illustrée sans JavaScript | 2 | 3 | H04, H05, H50 |
| [03](03.md) | Ouvrir un ancien lien vers le lecteur de notes | 1 | 2 | H51 |
| [04](04.md) | Retenir la copie d'un cours | 3 | 4 | H08, H40, H42, H52 |
| [05](05.md) | Lire une copie identique à l'original | 1 | 2 | H53 |
| [06](06.md) | Lire une note modifiée depuis sa copie | 1 | 3 | H54 |
| [07](07.md) | Lire une copie quand GitHub ne répond pas | 0 | 2 | H55 |
| [08](08.md) | Ouvrir la copie d'une note retirée entre-temps | 1 | 2 | H16 |
| [09](09.md) | Lire un cours en anglais | 0 | 3 | H53, H56, H57 |
| [10](10.md) | Suivre un lien vers une note non traduite | 1 | 2 | H58, H68 |
| [11](11.md) | Lire une traduction en retard sur sa note source | 2 | 3 | H59 |
| [12](12.md) | Publier des notes et mettre à jour leurs copies | 1 | 4 | H25, H60, H61, H62 |
| [13](13.md) | Reprendre une mise à jour des copies qui a échoué | 0 | 2 | H63 |
| [14](14.md) | Refuser une note qui n'est pas publique | 0 | 2 | H64 |
| [15](15.md) | Changer la présentation des copies | 0 | 2 | H65 |
| [16](16.md) | Retirer une note du domaine public | 0 | 3 | H87 |
| [17](17.md) | Renommer une note déjà copiée | 1 | 2 | H66, H67 |
| [18](18.md) | Livrer la traduction d'un cours | 0 | 2 | H24, H68 |
| [19](19.md) | Mettre les copies froides en service | 3 | 4 | H41 |
| [20](20.md) | Constater quelle adresse un moteur de recherche a retenue | 3 | 3 | H44, H92 |
| [21](21.md) | Arrêter une mise à jour qui supprimerait trop de copies | 1 | 3 | H16, H72 |
| [22](22.md) | Écarter une traduction dont l'en-tête ne se lit pas | 1 | 2 | H63, H81 |

## Ce que les fiches ont fait changer

- **22 hypothèses nouvelles**, de H47 à H68, rangées dans la section I des hypothèses.
- **Trois fiches de plus**, 20 à 22, pour les trois scénarios d'échec que la contre-lecture a fait ajouter.
- **Le texte d'un bandeau.** La fiche 08 demandait qui avait retiré la note, et comment la page le savait. Réponse : elle ne le sait pas. Quand une note n'est plus à sa place dans le dépôt public, la page ne peut pas distinguer un retrait d'un renommage. Le bandeau dit donc « retirée ou renommée » ; le scénario 8 et l'hypothèse H16 ont été repris.
- **Une ligne du compte rendu.** La fiche 11 demandait combien de traductions étaient en retard : personne ne le disait à l'auteur. Le compte rendu les compte désormais (hypothèse H61).
- **Une dépendance cachée.** La fiche 07 a relevé que « mettre le code en couleurs ne dépend pas de GitHub » est vrai, mais que cela dépend d'un autre tiers. La décision D09 en tient compte.

## Limite

Ces fiches ont été écrites par l'agent qui a écrit les scénarios. Un auteur qui se relit retrouve ce qu'il a voulu dire, pas ce qu'il a écrit : c'est le rôle de la [contre-lecture](../../contre-lecture/README.md) d'y remédier. Elle a eu lieu : cinq fiches ont été reprises (02, 04, 11, 15, 18).
