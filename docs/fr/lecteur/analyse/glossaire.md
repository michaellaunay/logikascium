---
schema_version: 1
uid: "01MA6YQJ3KXY0FXFKVF4XBJJ56"
titre: "Lecteur de notes — Glossaire métier"
type: fiche
statut: brouillon
para: projet
domaines:
  - communication
themes:
  - informatique
  - markdown
  - obsidian
  - analyse
  - glossaire
resume: "Les mots de la consultation et les règles qui distinguent la liste des notes, les index et les sommaires."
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
# Glossaire métier

Dans ce dossier, le **visiteur** lit et le **lecteur de notes** est le programme. Le [tableau de suivi](suivi.md) compte les termes en gras des entrées qui suivent.

## Du fichier à l'écran

- **Visiteur** : personne qui ouvre une adresse du site. Elle peut aussi consulter le dépôt public directement. Variantes : visiteuse.
- **Navigateur** : programme qui affiche la page du site. Il garde l'historique des adresses et peut conserver l'index d'une visite à l'autre.
- **JavaScript** : langage dans lequel le lecteur est écrit. Si le navigateur n'en autorise pas l'exécution, la page propose un lien vers GitHub.
- **Lecteur de notes** : programme que le navigateur exécute pour aller chercher les fichiers et les afficher. Il s'arrête avec la page qui le contient.
- **Dépôt public** : ensemble des fichiers que l'auteur publie sur GitHub sous le nom NotesPubliques. Une note du coffre n'y figure pas nécessairement.
- **Publication** : état du dépôt public à un moment donné. Le lecteur peut demander tous les fichiers au même numéro de publication.
- **Index** : inventaire des chemins des notes, des dessins et des autres fichiers d'une publication. Il sert à retrouver une cible avant de lire son contenu.
- **Cache local** : emplacement où le navigateur peut garder l'index et son numéro de publication entre deux visites. Il ne contient pas le texte des notes.
- **Page** : ce que le navigateur affiche à l'adresse du lecteur. Son contenu change quand le visiteur passe de la liste à une note.
- **Rubrique** : groupe de notes formé à partir du premier dossier du chemin. Ses sous-dossiers gardent leur nom.
- **Liste** : ensemble des lignes que le visiteur peut filtrer dans une ou plusieurs rubriques. Elle peut omettre des entrées présentes dans l'index.
- **Filtre** : texte cherché dans chaque ligne de la liste. Il masque les lignes sans correspondance et laisse les compteurs inchangés.

## De la note au passage

- **Note** : fichier Markdown du dépôt public. L'en-tête décrit la note et le corps donne le texte à lire.
- **Fiche** : résumé et propriétés que le lecteur présente au-dessus du corps d'une note ouverte seule. La ligne « Source » désigne le document cité par l'auteur.
- **Source** : dans la fiche, document dont l'auteur s'est servi pour écrire sa note. Dans une inclusion, note d'où vient le passage affiché et que le visiteur peut ouvrir en suivant le lien « ↪ ».
- **Fil d'Ariane** : suite de liens qui remonte du fichier trouvé aux dossiers qui le contiennent. Le dernier nom désigne le fichier ouvert.
- **Sommaire** : liste des titres de niveaux 2 et 3 de la note ouverte, proposée dès qu'il y en a trois. Dans le nom d'un livre, « — Sommaire » désigne une note à part entière, classée en tête du groupe.
- **Partie** : passage qui commence par un titre et s'étend jusqu'au prochain titre de niveau égal ou supérieur, exclu.
- **Inclusion** : affichage d'une note ou d'une partie dans une autre note. Le lien « ↪ » ouvre la note d'origine. Le programme appelle cette opération une transclusion.
- **Dessin** : fichier Excalidraw que le lecteur trace seul ou dans une note. Une forme peut mener à une note ou à une pièce jointe.
- **Adresse** : ce que le visiteur copie pour retrouver une page. Elle peut désigner une rubrique, une note ou un dessin, et préciser une partie après le signe `#`.
- **Lien** : texte ou forme que le visiteur peut choisir pour aller à une adresse. Si le lecteur ne retrouve pas la note citée, il en grise le nom dans le texte et laisse la forme sans lien dans un dessin.

## Deux précautions de lecture

| À l'écran | Sens à cet endroit |
| --- | --- |
| « index thématique », « vue graphique » | Liens vers des fichiers particuliers du dossier. L'index qui a permis de les trouver contient aussi tous les autres chemins |
| « note non publiée » | En grisé, la cible du lien manque dans l'index sous ce nom. En titre d'erreur, le lecteur a lu l'en-tête et a refusé la note |

[Scénarios](analyse.md#scénarios) · [Objets](objets.md) · [Retour au lecteur](../README.md)
