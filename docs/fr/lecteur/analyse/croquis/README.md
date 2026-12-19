---
schema_version: 1
uid: "01MA6YQJ42QCAV96G5KQMBAS03"
titre: "Lecteur de notes — Croquis des écrans"
type: index
statut: brouillon
para: projet
domaines:
  - communication
themes:
  - informatique
  - markdown
  - obsidian
  - analyse
  - excalidraw
resume: "Les commandes et les messages du lecteur, de la liste des cours au lien de secours, avec les étapes de chaque scénario."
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
# Qu'est-ce que le visiteur voit ?

Chaque croquis isole les zones utiles à une étape. Les couleurs et les proportions sont simplifiées. « […] » marque du texte omis. Les dessins sont modifiables dans Obsidian avec Excalidraw. On peut lire les images ci-dessous sans l'extension.

| Scénario | Étapes | Croquis | À regarder |
| --- | --- | --- | --- |
| [01. Retrouver un cours](../scenarios/01-retrouver-un-cours.md) | 2 à 7 | [01](#01-la-liste-filtrée), [02](#02-la-fiche-et-le-sommaire) | Le nombre de cours et la place du mot recherché |
| [02. Lire un chapitre](../scenarios/02-lire-un-chapitre.md) | 3 à 6 | [03](#03-les-deux-inclusions) | Le lien vers chaque source |
| [03. Ouvrir la carte](../scenarios/03-ouvrir-la-carte.md) | 2 à 4 | [04](#04-la-carte) puis 02 | Le cadre cliquable et le zoom |
| [04. Retrouver une note déplacée](../scenarios/04-retrouver-une-note-deplacee.md) | 2 à 6 | 02 puis 01 | Mêmes écrans. Le fil d'Ariane indique le dossier actuel, les dessins apparaissent dans le corps |
| [05. Relire une note](../scenarios/05-relire-une-note.md) | 2 à 5 | [05](#05-les-trois-messages) puis 01 | Avertissement au-dessus de la note ou erreur à sa place |
| [06. Accéder au texte sans JavaScript](../scenarios/06-lire-sans-javascript.md) | 1 à 3 | 05 | Le lien vers le dépôt |

## 01 La liste filtrée

![La saisie APPRENDRE laisse une seule ligne sous Cours. Le compteur affiche toujours 91.](01-liste.svg)

« Filtrer les notes… » est l'invite du champ vide. Quand Karim écrit, la saisie prend sa place. L'effectif reste celui de la rubrique. Dans le [jeu d'essai](../controles.md), les dessins autres que les cartes d'index sont compris dans cet effectif. Un clic sur « Apprendre » mène à l'écran suivant.

[Modifier le croquis de la liste](01-liste.excalidraw.md)

## 02 La fiche et le sommaire

![La fiche d’Apprendre contient métacognition. Le sommaire commence par la partie 2.1.](02-note.svg)

Le fil d'Ariane ramène à la liste. La fiche précède le texte de la note, y compris son premier encadré « Refonte ». La ligne « Source » mène à la vidéo citée. À droite, les lignes du sommaire mènent aux parties du cours. À 800 pixels de largeur de fenêtre ou moins, le sommaire passe au-dessus du corps.

[Modifier le croquis de la note](02-note.excalidraw.md)

## 03 Les deux inclusions

![Deux passages du chapitre D’Unix à Linux sont signalés par un double trait et un lien de retour à la source.](03-chapitre.svg)

Dans le premier passage, « ↪ GNULinux › Histoire » mène à la partie citée du cours GNULinux. Juste dessous, « Historique Linux » mène à une autre note. Le second passage inclut précisément cette autre note. L'absence de « Sommaire » pour les titres du chapitre est expliquée dans la [fiche QQOQCP 02](../qqoqcp/02.md).

[Modifier le croquis du chapitre](03-chapitre.excalidraw.md)

## 04 La carte

![Dans le panneau de la carte, le cadre Apprendre se trouve sous Pédagogie et apprentissage. Quatre commandes règlent le zoom.](04-carte.svg)

Le croquis montre la zone de la carte que Sarah a rejointe en défilant. « Largeur » ajuste la largeur de l'ensemble du dessin au panneau. « 100 % » rétablit la taille réelle. « − » et « + » modifient l'échelle par paliers. Cliquer sur le fond du cadre « Apprendre » ouvre le cours.

[Modifier le croquis de la carte](04-carte.excalidraw.md)

## 05 Les trois messages

![En haut, l’avis d’index ancien laisse le cours lisible. Au milieu, une erreur de lecture propose le retour à l’index. En bas, sans JavaScript, reste le lien vers GitHub.](05-secours.svg)

Il s'agit de trois visites distinctes. Dans la première, l'avertissement est placé avant la zone qui change à chaque clic. Il peut donc rester visible quand on change de note. Dans la deuxième, « Revenir à l'index » ramène à la liste. Dans la troisième, « Chargement… » reste affiché même après l'apparition de l'explication.

[Modifier le croquis des messages](05-secours.excalidraw.md) · [Diagnostic des autres erreurs](../../fonctionnement.md#quand-la-lecture-échoue) · [Retour à l'analyse](../analyse.md)
