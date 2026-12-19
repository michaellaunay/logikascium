---
schema_version: 1
uid: "01MA6YQJ3G8599X0ZY1ES2FVCT"
titre: "Du Markdown à la page de lecture"
type: fiche
statut: brouillon
para: projet
domaines:
  - communication
themes:
  - informatique
  - markdown
  - obsidian
  - metadonnees
  - excalidraw
resume: "Écrire une note Obsidian pour le lecteur de Logikascium et prévoir ce qui apparaîtra dans la fiche, le sommaire et le texte."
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
# Du Markdown à la page de lecture

## 1. Où va le titre ?

Prenons une note d'exemple nommée `cours/Mémoire.md`. On ne garde ici que les propriétés utiles à la démonstration. Dans le coffre, l'identifiant, les dates et les autres propriétés du socle OSIA restent nécessaires.

```markdown
---
titre: Apprendre à se souvenir
type: cours
statut: brouillon
langue: fr
niveau: intermediaire
resume: Pourquoi espacer les rappels ?
themes:
  - apprentissage
  - memoire
confidentialite: publique
publication:
  - notes-publiques
metadata_verifiees: false
---

# Quand faut-il réviser ?

## Se rappeler
Voir [[cours/Apprendre|le cours sur l'apprentissage]].

## Espacer
> [!tip] Un exercice
> Fermez le livre et retrouvez les trois idées principales.

### Le lendemain
Refaites l'exercice avant de rouvrir le livre.
```

Il y a trois réponses à la question « Quel est le titre de cette note ? ».

| Où je regarde | Ce que je lis | D'où cela vient |
| --- | --- | --- |
| Liste des cours et fil d'Ariane | Mémoire | Nom du fichier sans l'extension |
| Onglet du navigateur | Apprendre à se souvenir — Notes \| Logikascium | Propriété `titre`, à défaut le nom du fichier sans `.md` |
| Première ligne du texte | Quand faut-il réviser ? | Titre de niveau 1 écrit dans le corps |

Le lecteur n'ajoute pas de grand titre au corps de la note. Il place avant le texte une **fiche** avec le résumé puis les propriétés renseignées. Ici, « Sommaire » contient « Se rappeler », « Espacer » et, en retrait, « Le lendemain ». Supprimons le dernier titre. Il ne reste que deux titres de niveaux 2 ou 3 et le sommaire entier disparaît.

## 2. Quelles propriétés le lecteur emploie-t-il ?

| Propriété de l'en-tête YAML | Usage dans le lecteur |
| --- | --- |
| `confidentialite`, `publication` | Si le lecteur obtient un en-tête exploitable, il attend `publique` et teste la présence de `notes-publiques` dans `publication` |
| `titre`, `resume` | Titre de l'onglet et premier paragraphe de la fiche. Le résumé est du texte simple, même s'il contient des liens Obsidian |
| `type`, `statut`, `niveau`, `langue` | Pastilles « Type », « Statut », « Niveau », « Langue ». Une note au statut `brouillon` peut être publique |
| `date_creation`, `date_modification`, `date_verification` | « Créée le », « Modifiée le », « Vérifiée le ». Une date reconnue par le lecteur YAML peut apparaître avec l'heure et le fuseau du poste |
| `source_type`, `themes` | « Support », puis une pastille par thème, dans l'ordre de la liste |
| `source_url`, `source_titre`, `source_auteurs` | « Source » prend la première adresse de la liste si elle commence par `http://` ou `https://`. Le lien porte le titre de la source ou son adresse. Les noms des auteurs de cette source suivent |
| `auteurs`, `licence`, `prerequis` | Absents de la fiche. Pour les donner à lire, les écrire aussi dans le corps |
| `uid`, `aliases` | Le lecteur retrouve une note par son chemin ou son nom de fichier. Il ne consulte aucun des deux champs |
| `rag`, `metadata_verifiees` | L'inclusion dans le corpus de recherche et la relecture humaine sont indépendantes de l'affichage |

> [!WARNING]
> **Le choix de publier se fait dans le coffre.** Quand le lecteur examine l'en-tête, le navigateur a déjà reçu le fichier du dépôt public. L'absence d'une note à l'écran ne prouve rien sur sa présence dans le dépôt. Les [cas limites du contrôle](fonctionnement.md#ce-que-contrôle-le-lecteur) comptent aussi pour les notes incluses.

## 3. Donner un autre nom au lien

Pour citer un site, un lien Markdown ordinaire suffit. Pour renvoyer à une autre note du dépôt, les doubles crochets font intervenir l'index. Par exemple, `[Apprendre](Apprendre.md)` laisse le navigateur chercher un fichier à côté de `notes.html`. Avec `[[Apprendre]]`, le lecteur trouve le cours dans le dossier `cours` et construit l'adresse qui l'affiche.

Le cours OSIA se déclare deux noms courts, « OSIA » et « Obsidian OSIA », parmi ses alias. Dans la liste des cours, taper `OSIA` fonctionne parce que ces lettres figurent dans le **nom du fichier**. Dans une note, `[[Obsidian OSIA]]` reste grisé quand aucun fichier ne porte ce nom. Pour obtenir un lien court, on peut écrire le chemin complet à gauche de la barre verticale et le texte à lire à droite.

```markdown
[[cours/Obsidian OSIA Construire son système d'exploitation personnel augmenté par l'IA|Obsidian OSIA]]
```

| Ce que j'écris | Ce que fait le lecteur |
| --- | --- |
| `[[Apprendre]]` | Cherche d'abord le chemin exact depuis la racine, puis un nom de fichier identique, majuscules comprises. En cas d'homonymie, préfère le dossier de la note, puis la première réponse de l'index |
| `[[cours/Apprendre]]` | Cherche ce chemin précis. Un chemin périmé dans une note peut échouer là où une [ancienne adresse du navigateur](analyse/scenarios/04-retrouver-une-note-deplacee.md) fonctionne encore |
| `[[GNULinux#Histoire]]` | Ouvre la note avec `#histoire`. Le lien existe dès que la note est trouvée. Si la partie manque, la page ne défile pas vers elle |
| `[[#Histoire]]` | Laisse les doubles crochets dans le texte. Dans la même note, utiliser un lien Markdown comme `[Histoire](#histoire)` |
| `[[Absent]]` | Montre « Absent » en grisé, souligné de pointillés. L'infobulle indique « note non publiée ». Cela peut aussi signaler une faute de frappe |

Pour former l'ancre d'un titre, `slug` met le texte en minuscules, retire les marques de mise en forme usuelles, conserve notamment les lettres accentuées et remplace les groupes de séparateurs par un tiret. Ainsi « 4.1 Une capacité très limitée » donne `4-1-une-capacité-très-limitée`. Deux titres identiques produisent la même ancre. Le navigateur retrouve le premier. Un numéro dans le titre permet de les distinguer.

## 4. Inclure un passage ou toute une note

Voici les deux inclusions du premier chapitre du [livre GNU Linux](analyse/scenarios/02-lire-un-chapitre.md).

```markdown
![[GNULinux#Histoire]]

![[Historique Linux]]
```

Le `!` change le sens du lien. Le texte apparaît **à l'endroit où on le cite**. Un lien précédé de « ↪ » permet de revenir à la source. Le lecteur retire son en-tête et conserve les titres du passage. Les images et les liens de cette note se résolvent à partir de son propre dossier.

- Pour une partie, le lecteur part du premier titre correspondant, titre compris. Il s'arrête avant le prochain titre de même niveau ou de niveau supérieur. Un `##` emporte donc les `###` qui le suivent. Cette recherche reconnaît les titres commençant par un à six `#` suivis d'un espace et écarte les blocs délimités par trois accents graves.
- Les titres inclus arrivent après la construction du sommaire. Ils n'y ajoutent aucune ligne. Leur identifiant reçoit le nom normalisé du fichier en préfixe, par exemple `gnulinux--histoire`.
- Une note peut en inclure une autre sur trois niveaux. Dans `A → B → C → D → E`, l'affichage s'arrête avant E. Si B rappelle A, il s'arrête dès ce retour. Le reste du chapitre reste lisible.

## 5. Illustrer la note

| Écriture | Résultat et limite |
| --- | --- |
| `> [!tip] Un exercice`, puis une seconde ligne citée | Encadré « Un exercice ». Sans titre, `tip` devient « Conseil », `warning` devient « Attention ». Les signes `+` et `-` sont acceptés sans bouton de pliage |
| `![Plan](plans/salle.png)` | Image relative au dossier de la note. Un chemin commençant par `/` part de la racine du dépôt. Les adresses HTTP, HTTPS et les données embarquées gardent leur adresse |
| `![[salle.png]]` | Cherche l'image à côté de la note. Avec `![[cours/plans/salle.png]]`, le chemin part de la racine du dépôt. Extensions reconnues en inclusion Obsidian — PNG, JPG, JPEG, GIF, SVG et WebP |
| `[[salle.png]]` | Cherche une note appelée « salle.png ». Une image pourtant présente peut donc être grisée |
| `![[cours/_INDEX_cours.excalidraw]]` | Réserve la place du dessin, puis le trace en SVG. Le lecteur sait aussi ouvrir le dessin seul |
| Bloc de code de langage `mermaid` | Mermaid essaie de tracer le diagramme. Une erreur de syntaxe peut laisser un message dans la page |
| `$x^2$` et `$$x^2$$` | KaTeX compose une formule dans la ligne ou une formule isolée, après la mise en forme Markdown. Les blocs de code restent du code |

Dans un cours qui enseigne Obsidian, comment montrer `[[Apprendre]]` sans le transformer en lien ? L'entourer d'accents graves ou le placer dans un bloc délimité par des accents graves ou des tildes. Un retrait de quatre espaces seul ne protège pas l'exemple pendant la réécriture des liens.

Pour aller plus loin, suivre [l'ordre des opérations](fonctionnement.md) ou revenir au [lecteur de notes](README.md).
