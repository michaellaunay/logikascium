---
titre: "CF Croquis 04 : sommaires français et anglais"
type: croquis
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-26
metadata_verifiees: false
---
# Croquis 04 : les sommaires, en français et en anglais

![Croquis du sommaire français des cours, du sommaire anglais des cours et du sommaire français des projets](04-sommaire.svg)

Source du dessin : [04-sommaire.excalidraw.md](04-sommaire.excalidraw.md). L'image est refaite par `make croquis`.

## Ce que montre l'écran

En haut, le sommaire français des cours, à l'adresse `/note/fr/cours/` (scénario 1). Au milieu, le sommaire anglais des cours, à l'adresse `/note/en/cours/`, le jour où un seul cours est traduit (scénario 9). En bas, le sommaire français des projets, à l'adresse `/note/fr/projets/` : ce dossier a des sous-dossiers.

Un sommaire est fabriqué par la mise à jour des copies, comme une copie froide. Il dit de quand il date, pour la même raison (hypothèse H32).

## Zones

| N° | Zone | Texte exact | Ce qui se passe |
| --- | --- | --- | --- |
| 1 | Fil d'Ariane | « Notes > Cours » | « Notes » mène au sommaire général. Le dernier mot n'est pas un lien |
| 2 | Mention de date | « Sommaire établi le 6 décembre 2026 à partir des notes que l'auteur publie sur GitHub. » En anglais : "Index compiled on 20 December 2026 from the notes the author publishes on GitHub." | Le jour est celui de la dernière mise à jour qui a changé le sommaire. Il peut être plus récent que celui d'une copie : une copie qui n'a pas changé garde le sien (scénario 1, étape 4). Les mots « sur GitHub » mènent au dossier, dans le dépôt public. Avec JavaScript, le texte change : voir plus bas |
| 3 | Ligne de comptage | « 91 cours · Index thématique des cours · Carte des cours » | Les deux liens mènent aux copies froides de la note d'index que le coffre fabrique et de sa carte : on ne cherche pas dans un sommaire, on y feuillette (hypothèse H49) |
| 4 | Liste | Pour chaque note : son titre, puis son résumé | Le titre mène à la copie froide. Les notes sont rangées par ordre alphabétique de leur titre |
| 5 | Part de l'anglais | "1 of 91 courses is available in English." | N'existe que sur un sommaire anglais. Les deux nombres sont comptés par la mise à jour des copies. Au pluriel : "10 of 91 courses are available in English." (scénario 22) |
| 6 | Lien vers le sommaire français | "See all courses, in French" | Mène au sommaire français des cours (scénario 10, étape 4) |
| 7 | Lien de langue | « Français » sur le sommaire anglais ; « English » sur le sommaire français, quand le sommaire anglais existe | Mène au sommaire du même dossier dans l'autre langue |
| 8 | Sous-dossiers | « Kunereti », « Kunereti / Analyse », « Kunereti / kunereti_images », « Lulilo » : les noms des dossiers, tels quels | Le sommaire d'un dossier liste **toutes** les notes qu'il contient, sous-dossier par sous-dossier. Le titre de chaque sous-dossier est un lien vers son propre sommaire, par exemple `/note/fr/projets/kunereti/analyse/` (hypothèse H84) |

Le pied de page reprend le jour et donne le lien vers le dépôt public sur GitHub : « Sommaire du 6 décembre 2026 · Dépôt des notes sur GitHub · Licence CC BY-SA 4.0 ».

## Un sommaire à chaque niveau

Une adresse dont on retire la fin mène toujours quelque part : un visiteur l'essaie, un robot le suit (hypothèse H84).

| Adresse | Ce qu'on y trouve |
| --- | --- |
| `/note/fr/` | Le sommaire général |
| `/note/fr/cours/` | Les 91 cours |
| `/note/fr/projets/` | Les 59 notes de projets, sous-dossier par sous-dossier |
| `/note/fr/projets/kunereti/` | Les notes de ce dossier et de ses sous-dossiers |
| `/note/fr/projets/kunereti/analyse/` | Les 54 notes de l'analyse |
| `/note/fr/projets/kunereti/kunereti-images/` | Les quatorze copies de dessins de ce dossier |
| `/note/fr/projets/lulilo/` | Les deux notes de ce dossier |

Un dossier renommé laisse une page relais à l'adresse de son ancien sommaire ([croquis 06](06-pages-de-secours.md), scénario 21).

## Le sommaire général

Il n'est pas dessiné : c'est le même écran, avec une liste de dossiers à la place d'une liste de notes. Il se trouve à l'adresse `/note/fr/`, et à l'adresse `/note/en/` dès qu'une note au moins est traduite.

| Ligne | En français | En anglais |
| --- | --- | --- |
| Titre | « Notes » | "Notes" |
| Mention de date | Celle de la zone 2 | Celle de la zone 2 |
| Dossiers | « Cours (91 notes) », « Projets (59 notes) » | "Courses (1 of 91 in English)" ; un dossier sans traduction n'est pas cité |
| Le reste | « Les autres notes de l'auteur se lisent avec le lecteur de notes, qui demande JavaScript, ou sur GitHub. » | "The author's other notes are in French: see the French index." |

## Avec JavaScript

Un sommaire suit la règle des copies (hypothèse H32) : le lecteur de notes fait la vérification, puis corrige la liste. La mention de date change comme le bandeau de copie : elle garde le jour du sommaire tant que la liste est celle du sommaire. Ses textes ne changent pas avec les réponses Q10, Q39, Q40 et Q41 du porteur du projet, qui portent sur le bandeau d'une copie : un sommaire n'a ni fichier source, ni date de création. La question 33 du [besoin](../../elicitation/besoin.md) disait que les sommaires gardent les leurs, et sa réponse, le 26 décembre 2026, n'y change rien (hypothèse H131). **La réponse Q41 veut la source « toujours » présente ; l'analyse ne l'a pas écrite sur les sommaires** : la mention de date mène déjà au dossier, dans le dépôt public, par ses mots « sur GitHub », sans en écrire l'adresse. C'est une lecture de l'agent, que la question 55 du besoin soumet (hypothèse H146). La mention de date d'un sommaire donne le jour et l'heure d'une vérification, comme le bandeau d'une copie trouvée identique (hypothèse H53) ; elle est le seul texte qui écrive « à jour ».

| Ce que la vérification montre | Mention de date | Liste |
| --- | --- | --- |
| Rien n'a changé | « **Sommaire du 6 décembre 2026, à jour.** Vérifié le 8 décembre 2026 à 15 h 32. » En anglais : "**Index of 20 December 2026, up to date.** Checked on 22 December 2026 at 3:32 pm." | Inchangée |
| Une note a été retirée | « **Sommaire à jour.** Liste relue sur GitHub le 18 janvier 2027 à 14 h 05. Le sommaire de cette page datait du 12 janvier 2027. » En anglais : "**Up to date.** List read from GitHub on … at …. The index on this page was compiled on …." | Sa ligne est enlevée (scénario 8, étape 6) |
| Une note listée a changé | La même | Le sommaire retient l'empreinte de chaque note qu'il liste. Quand elle a changé, la page relit l'en-tête de cette note : si elle ne passe plus le garde-fou de publication, sa ligne est enlevée ; sinon son titre et son résumé sont repris (hypothèse H98). Sur un sommaire anglais, chaque ligne retient deux empreintes, celle de la traduction et celle de sa note française : dès que l'une a changé, la page relit les deux en-têtes, et enlève la ligne si l'une des deux notes ne passe plus le garde-fou, ou si la note française ne porte plus l'identifiant que la traduction désigne (hypothèse H110) |
| Une note du dossier n'a pas encore de copie froide | La même | La page lit l'en-tête de la note et lui applique le garde-fou de publication. Si elle le passe, une ligne est ajoutée, sous son titre : elle mène au lecteur de notes. Sinon, rien n'est ajouté, pas même son nom (hypothèse H98). Sur un sommaire anglais, la page vérifie aussi que la traduction désigne bien la note française de son chemin (hypothèse H102). Le lien de la ligne ajoutée porte le chemin exact de la note et son identifiant, comme celui que la page introuvable fabrique (hypothèse H128) : le lecteur de notes ne la cherche pas par son nom. **La note qu'une autre prive de son adresse est dans ce cas, même après une mise à jour réussie** (hypothèse H137) : le sommaire que le site sert ne la liste pas, celui qui se corrige l'ajoute. Sur un sommaire anglais, sa traduction est ajoutée de même, et mène au lecteur, jamais à l'adresse anglaise, qui n'est pas la sienne (onzième contre-lecture) |
| Plus de vingt fichiers seraient à lire | « **Sommaire du 6 décembre 2026.** La liste a changé. Impossible de la mettre à jour en entier. » En anglais : "**Index of 20 December 2026.** The list has changed. It could not be fully updated." | Les lignes des notes qui ne sont plus dans le dépôt public sont enlevées ; rien d'autre n'est corrigé, et aucun fichier n'est lu. C'est une borne : après une retouche de toutes les notes, un sommaire ne doit pas en lire cent cinquante. Elle compte des fichiers, et non des lignes : sur un sommaire anglais, une ligne à relire en demande deux, et la onzième fait passer la borne (hypothèse H110) |
| Une liste fraîche a montré un changement, et un en-tête à relire n'a pas pu être lu | La même | Les lignes des notes qui ne sont plus dans le dépôt public sont enlevées, et les autres corrections faites ; la ligne dont l'en-tête n'a pas pu être relu reste telle qu'elle était, et une note sans copie dont l'en-tête n'a pas pu être lu n'est pas ajoutée |
| La vérification n'a pas abouti, et la page ne sait pas si la liste a changé : GitHub n'a pas répondu, a refusé, ou a rendu une liste incomplète | « **Sommaire du 6 décembre 2026, non vérifié.** Cette page n'a pas pu vérifier qu'il est à jour. » En anglais : "**Index of 20 December 2026, not checked.** This page could not check that it is up to date." | Inchangée |

**Deux textes d'échec, comme pour une copie** (douzième contre-lecture ; [décision D06](../../decisions/D06-verification-et-remplacement.md)). La rédaction d'avant n'en avait qu'un : un sommaire dont la page venait d'enlever des lignes, sans pouvoir relire le reste, se disait « non vérifié », et taisait ce qu'elle savait. Le premier texte dit qu'elle ne sait pas ; le second, que la liste a changé et qu'elle n'a pas pu la mettre à jour en entier. Ce second texte est une proposition de l'agent, à confirmer avec les autres ([besoin](../../elicitation/besoin.md), question 40).

## Ce qui n'existe pas

- Un dossier dont aucune note n'est traduite n'a pas de sommaire anglais (hypothèse H33). Le dernier jour où il en a un, c'est le scénario 16 : la seule traduction du dossier disparaît, et le sommaire avec elle.
- Sans JavaScript, on ne cherche pas dans un sommaire, et on ne le filtre pas.
- Un sommaire ne garde pas la ligne d'une note qui a perdu le droit d'y figurer sans changer de place : il relit ce qui a changé (contre-lecture de la reprise).
- Un sommaire anglais ne garde pas davantage la ligne d'une traduction dont la note française a cessé d'être publique, même quand la traduction n'a pas changé (troisième contre-lecture).
- Un sommaire n'écrit jamais le nom d'un fichier qu'il n'a pas vérifié. La première version de ce croquis ajoutait une ligne d'après le seul nom du fichier, et laissait le lecteur de notes faire le contrôle : le nom d'une note refusée, ou d'une traduction écartée, se serait lu dans le sommaire (contre-lecture du 17 décembre 2026).
- Les copies de dessins sont dans les sommaires, mais pas dans le plan du site (scénario 4, étape 2).

## Scénarios

1 (étapes 1 et 2), 3 (étape 4), 8 (étapes 5 et 6), 9 (étape 3), 10 (étapes 3 et 4), 18 (étape 7), 21 (étape 8), 22 (étape 7).
