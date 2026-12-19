---
schema_version: 1
uid: "01MA6YQJ41FBJAFFNT1516CM6R"
titre: "Lecteur de notes — Objets et données"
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
  - donnees
resume: "Distinguer ce que le lecteur demande au dépôt, ce que le navigateur conserve et ce qui n'existe que le temps de l'affichage."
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
# Que conserve le lecteur ?

Sur la carte des cours, Sarah clique sur « 100 % ». Quel objet vient-elle de modifier ? Si elle rouvre le dessin sur un autre poste, le zoom aura-t-il changé ? Le [scénario 03](scenarios/03-ouvrir-la-carte.md) oblige à distinguer le fichier et la manière dont la page l'affiche.

## Les objets du glossaire

- **Index** : chemins disponibles pour une publication et numéro sous lequel les relire.
- **Note** : fichier Markdown lu dans le dépôt public.
- **Dessin** : fichier Excalidraw lu dans ce même dépôt.
- **Page** : document ouvert dans le navigateur, avec son contenu du moment.
- **Liste** : vue des entrées proposées dans une ou plusieurs rubriques.
- **Inclusion** : passage qu'une note fait apparaître dans une autre.

La fiche, le fil d'Ariane et le sommaire font partie de la page. Ils sont recalculés à l'ouverture de la note. Les données viennent des [fiches QQOQCP](qqoqcp/README.md). Les numéros de la dernière colonne désignent les scénarios qui les emploient.

## Les fichiers et leur inventaire

### Index

- Créé par : le lecteur de notes à partir des chemins donnés par GitHub.
- Renvoie à : Note, Dessin.

| Donnée | À quoi sert-elle ? | Scénarios |
| --- | --- | --- |
| Numéro de publication | Vérifier le cache et retrouver les fichiers à la même date | 01, 05 |
| Chemin, nom et dossier de chaque entrée | Grouper les lignes et résoudre un lien, y compris après un déplacement | 01, 02, 03, 04, 05 |

### Note

- Créé par : l'auteur, avant la consultation.
- Renvoie à : Note, Dessin.

| Donnée | À quoi sert-elle ? | Scénarios |
| --- | --- | --- |
| Chemin | Demander le bon fichier | 01, 02, 03, 04, 05 |
| En-tête | Examiner la destination de publication et renseigner la fiche | 01, 02, 03, 04, 05 |
| Corps | Donner le texte à lire et retrouver ses titres et ses liens | 01, 02, 03, 04, 05 |
| Cibles des inclusions et des dessins | Demander les fichiers cités | 02, 04 |

### Dessin

- Créé par : l'auteur avec Excalidraw.
- Renvoie à : Note.

| Donnée | À quoi sert-elle ? | Scénarios |
| --- | --- | --- |
| Formes, positions, dimensions et textes | Tracer la carte et les croquis | 03, 04 |
| Cible portée par une forme | Ouvrir le cours choisi | 03 |

## Ce qui existe dans le navigateur

### Page

- Créé par : le navigateur à l'ouverture du document fourni par l'hébergeur.
- Renvoie à : Liste, Note, Dessin, Inclusion.

| Donnée | À quoi sert-elle ? | Scénarios |
| --- | --- | --- |
| Adresse demandée et contenu initial | Savoir où l'on est et garder le lien de secours sans JavaScript | 01, 02, 03, 04, 05, 06 |
| Chemin retrouvé et liens des dossiers parents | Revenir au dossier par le fil d'Ariane | 01, 03, 04 |
| Titre de l'onglet, fiche et texte | Identifier la note et la lire | 01, 02, 03, 04, 05 |
| Titres, niveaux et ancres | Composer le sommaire et atteindre une partie | 01, 02 |
| Échelle et position du dessin | Agrandir et se déplacer dans la carte | 03 |
| Avertissement ou erreur, avec la suite possible | Distinguer une liste ancienne d'une note indisponible | 05 |

### Liste

- Créé par : le lecteur de notes pour les rubriques demandées.
- Renvoie à : Index, Note, Dessin.

| Donnée | À quoi sert-elle ? | Scénarios |
| --- | --- | --- |
| Rubrique, sous-dossier, libellé et adresse de chaque ligne | Trouver un cours ou un chapitre | 01, 02, 04, 05 |
| Effectif de la rubrique, saisie du filtre et lignes visibles | Filtrer sans refaire le décompte initial | 01 |

### Inclusion

- Créé par : le lecteur de notes à la lecture du chapitre.
- Renvoie à : Note.

| Donnée | À quoi sert-elle ? | Scénarios |
| --- | --- | --- |
| Chemin de la note source et titre éventuel de la partie | Extraire le bon passage et former le lien « ↪ » | 02 |
| Emplacement et texte mis en forme | Insérer les deux passages dans l'ordre du chapitre | 02 |

## Comment lire la matrice

`C` crée l'objet, `R` le lit, `U` le modifie et `D` le supprime. Chaque lettre de la [matrice CRUD](crud.md) vient des étapes indiquées dans l'en-tête du scénario. On suit le travail du lecteur pendant la consultation. La fermeture du navigateur et l'administration du cache sont en dehors des scénarios.

Les fichiers **Note** et **Dessin** restent en lecture seule. La commande « 100 % » change la vue dans la **Page**. Seul l'**Index** peut survivre à la fermeture du navigateur dans le stockage local du lecteur.

[Contrôles](controles.md) · [Retour à l'analyse](analyse.md)
