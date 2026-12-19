---
schema_version: 1
uid: "01MA6YQJ3JM3VNX41CWZBW5V35"
titre: "Lecteur de notes — Besoin, acteurs et cas d'utilisation"
type: document
statut: brouillon
para: projet
domaines:
  - communication
themes:
  - informatique
  - markdown
  - obsidian
  - analyse
  - 2tup
resume: "Deux cas d'utilisation relient les gestes du visiteur aux fichiers du site et aux réponses de GitHub."
auteurs:
  - "Codex (agent)"
langue: fr
date_creation: 2026-12-19
date_modification: 2026-12-19
confidentialite: publique
publication: []
rag: false
metadata_verifiees: false
---
# Lire un cours et retrouver la source d'un passage

Un enseignant donne le premier chapitre de son livre à lire. Dans le chapitre, l'étudiant trouve un passage qui vient d'un cours. Peut-il remonter au passage d'origine, en copier l'adresse et la rouvrir le lendemain ? Que retrouve-t-il si le fichier a changé de place ou si le navigateur n'obtient plus la liste des notes ?

## Du besoin aux constats

Nous appliquons la démarche du meetup à un logiciel qui existe. Les questions ci-dessous portent sur son fonctionnement. Les réponses se vérifient dans les [fichiers du lecteur](../fonctionnement.md) et dans les [essais](controles.md). Aucune réponse n'est attribuée à l'auteur.

| Question | Ce que l'on peut établir | Où le vérifier |
| --- | --- | --- |
| Qui choisit ce que le visiteur peut lire ? | L'auteur choisit les fichiers qu'il publie. Le lecteur ne voit que le dépôt public, puis applique un contrôle supplémentaire à certains fichiers | [Contrôle de l'en-tête](../fonctionnement.md#ce-que-contrôle-le-lecteur) |
| Pour retrouver le cours, suffit-il d'en connaître le sujet ? | Le filtre ne connaît que les libellés de la liste | `afficherIndex` et scénario 01 |
| Un chapitre peut-il reprendre une partie d'un autre cours ? | La partie s'insère dans le chapitre avec un lien de retour à la source | `rendreTransclusions` et scénario 02 |
| Une carte des cours peut-elle servir à choisir un cours ? | Les formes liées aux notes retrouvées sont cliquables | `rendreExcalidraw` et scénario 03 |
| Qu'est-ce qui survit à un déplacement ? | Un nom de fichier conservé peut suffire. Le choix reste ambigu en cas d'homonymie | `routerInterne` et scénario 04 |
| Que reste-t-il en cas de panne ? | Le navigateur peut garder une liste, sans disposer du texte. Sans JavaScript, l'hébergeur fournit un lien vers GitHub | `chargerIndex`, `notes.html` et scénarios 05 et 06 |

Le périmètre commence avec les fichiers déjà publics et s'arrête à leur consultation. L'écriture dans Obsidian, le choix des fichiers à publier, la traduction et les [copies froides proposées](../../README.md) relèvent d'autres travaux.

## Acteurs

| Acteur | Nature | Rôle |
| --- | --- | --- |
| Auteur | Personne | Rédige les notes et les dessins. Il a publié les fichiers avant le début des scénarios |
| Visiteur | Personne | Choisit un chemin de lecture. Karim consulte des cours. Sarah suit un lien ou une carte. Inès garde JavaScript désactivé |
| Hébergeur | Service du site | Fournit la page et les programmes du site |
| Navigateur | Programme du visiteur | Affiche la page, conserve l'historique et peut garder l'index entre deux visites |
| Lecteur de notes | Programme exécuté dans le navigateur | Construit l'index, lit les fichiers et compose la page |
| GitHub | Service extérieur | Fournit le numéro de publication, les chemins et les fichiers. Le visiteur peut aussi consulter le dépôt directement |

## Scénarios

Les personnages sont fictifs. L'état des fichiers est celui du [jeu d'essai](controles.md). Les numéros ci-dessous appartiennent au lecteur. Ils sont indépendants de ceux des copies froides.

| Cas d'utilisation | Scénario | Visiteur | Ce que le scénario permet de constater |
| --- | --- | --- | --- |
| 1. Parcourir les notes | [01. Retrouver un cours et partager un passage](scenarios/01-retrouver-un-cours.md) | Karim | Le filtre peut masquer le cours qui contient le mot recherché |
| 1. Parcourir les notes | [02. Lire un chapitre composé de plusieurs notes](scenarios/02-lire-un-chapitre.md) | Karim | Un lien ramène le visiteur à la source du passage inclus |
| 1. Parcourir les notes | [03. Ouvrir un cours depuis la carte](scenarios/03-ouvrir-la-carte.md) | Sarah | Un dessin peut tenir lieu d'index |
| 2. Rouvrir une adresse | [04. Retrouver une note déplacée](scenarios/04-retrouver-une-note-deplacee.md) | Sarah | Le fil d'Ariane et l'adresse saisie peuvent différer |
| 2. Rouvrir une adresse | [05. Relire une note quand la vérification échoue](scenarios/05-relire-une-note.md) | Karim | Un index en cache ne suffit pas pour lire une note |
| 2. Rouvrir une adresse | [06. Accéder au texte sans JavaScript](scenarios/06-lire-sans-javascript.md) | Inès | La page du site peut s'ouvrir sans que le lecteur démarre |

Chaque fiche donne un résumé, les acteurs, les prérequis, les étapes visibles, le diagramme de séquence et le cas d'utilisation. La [fiche QQOQCP](qqoqcp/README.md) renvoie aux étapes. Les lettres de l'en-tête `crud` reprennent leurs numéros.

## Ce que l'écriture des scénarios fait apparaître

Un même mot à l'écran peut désigner des choses différentes. « Sommaire » désigne aussi bien la note qui ouvre le livre que la liste des titres d'un chapitre. Et « note non publiée » peut vouloir dire que l'index ne retrouve aucun nom ou que le lecteur a bien reçu le fichier et en refuse l'affichage.

Il reste une question de choix éditorial. Quand deux notes portent le même nom, quelle cible l'auteur voulait-il désigner ? Le programme tranche par le chemin et la proximité du dossier. Seul l'auteur peut confirmer son intention. On peut lever l'ambiguïté en écrivant le chemin complet.

[Glossaire](glossaire.md) · [Croquis](croquis/README.md) · [Retour au lecteur](../README.md)
