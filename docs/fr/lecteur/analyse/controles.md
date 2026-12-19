---
schema_version: 1
uid: "01MA6YQJ43667YV963841VEHQ8"
titre: "Lecteur de notes — Essais et contrôles"
type: procedure
statut: brouillon
para: projet
domaines:
  - communication
themes:
  - informatique
  - markdown
  - obsidian
  - analyse
  - tests
resume: "Rejouer les six scénarios de lecture, observer les requêtes et distinguer un défaut de rendu d’une erreur de comptage."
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
# Comment vérifier l'affichage ?

## Ce qui a été essayé le 19 décembre 2026

Le lecteur du dépôt, dans la [version du 1er décembre](https://github.com/michaellaunay/logikascium/tree/ef4a0315452bd31b0a174b5f5558bc629ba5ffaa), a été exécuté dans Chromium avec les versions des bibliothèques JavaScript que charge `notes.html`. Les 536 fichiers d'une copie locale de NotesPubliques datée du 6 décembre ont servi aux essais. Les neuf supports du meetup et le cours OSIA y sont identiques, octet pour octet, aux documents de référence.

Les demandes de fichiers, d'arbre et de numéro de publication ont été interceptées avec Playwright. Les chemins de l'arbre ont été reconstruits à partir des fichiers de la copie. Les numéros de publication et les pannes ont été simulés. Les constatations portent sur le comportement du lecteur. Les réponses du site en production, les polices distantes et les quotas effectifs de GitHub n'ont pas été mesurés.

## Rejouer une lecture

Pour lancer le site depuis la racine du dépôt, Python suffit.

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Ouvrir [la liste des cours en local](http://127.0.0.1:8000/notes.html?dossier=cours) et l'onglet « Réseau » du navigateur. Les adresses des scénarios peuvent se rejouer en remplaçant `https://www.logikascium.com` par `http://127.0.0.1:8000`. Sans simulation, cette visite demande les bibliothèques et les notes sur Internet. Les noms et les effectifs peuvent évoluer avec les publications.

| Scénario | Faire | Constat sur la copie du 6 décembre |
| --- | --- | --- |
| [01](scenarios/01-retrouver-un-cours.md) | Partir d'une fenêtre sans cache local. Filtrer les cours avec `métacognition` puis `APPRENDRE`. Ouvrir le cours, choisir la partie 2.1, puis suivre « Obsidian » | Zéro puis une ligne visible. Le compteur « Cours » indique 91. Aucun corps de note n'est demandé pendant le filtrage. L'adresse reçoit l'ancre de la partie. Le passage à Obsidian conserve le numéro de publication |
| [02](scenarios/02-lire-un-chapitre.md) | Ouvrir le premier chapitre de GNU Linux puis « ↪ GNULinux › Histoire » | Le lecteur demande le chapitre, GNULinux et Historique Linux. Les deux inclusions ont un lien d'origine. Le chapitre n'a pas de sommaire automatique. L'ouverture de la source redemande GNULinux et vise `#histoire` |
| [03](scenarios/03-ouvrir-la-carte.md) | Dans une fenêtre de 1 280 × 940 pixels, ouvrir la carte des cours. Choisir « 100 % », puis le cadre « Apprendre » | Un panneau défilant apparaît. Le texte de la forme peut intercepter le clic. Un clic sur le fond du cadre ouvre le cours |
| [04](scenarios/04-retrouver-une-note-deplacee.md) | Essayer l'ancien lien `?file=kunereti%2Fpr%C3%A9sentation_kunereti`. Ouvrir le dossier du fil d'Ariane | L'adresse initiale reste affichée pendant la lecture. Le fil montre « projets › Kunereti ». Les quatorze croquis sont tracés. Le clic sur le dossier ouvre `?dossier=projets%2FKunereti` |
| [05](scenarios/05-relire-une-note.md) | Garder l'index puis faire échouer la vérification, ensuite la lecture du fichier. Revenir à la liste et simuler une nouvelle publication | Avertissement avec le texte, puis « Note indisponible ». La liste conserve « Apprendre ». Une nouvelle publication reçue remplace le numéro du cache |
| [06](scenarios/06-lire-sans-javascript.md) | Désactiver JavaScript avant d'ouvrir l'adresse copiée au scénario 01 | « Chargement… » et le lien vers le dépôt restent visibles. Aucune demande d'index ou de fichier de note |

### Isoler une panne

Avec un index déjà conservé, bloquer dans le navigateur la seule demande dont le chemin finit par `commits/master` et recharger la note. L'avis d'index non vérifié doit apparaître. Débloquer cette demande, bloquer à sa place celle qui se termine par `/cours/Apprendre.md` et recharger. C'est cette fois le texte qui manque. Retirer les blocages après l'essai.

Pour comparer les réponses HTTP et les coupures réseau, intercepter les demandes avec un navigateur de test et fournir les réponses indiquées ci-dessous. Il est inutile d'épuiser un quota réel.

| Cache avant l'essai | Réponses fournies | Observation |
| --- | --- | --- |
| Ancien numéro | Nouveau numéro puis erreur HTTP 429 sur l'arbre | Avertissement et demande du texte à l'ancien numéro |
| Même situation | Nouveau numéro puis interruption de la demande d'arbre avant toute réponse HTTP | « Index indisponible » |
| Vide | Erreur HTTP 403 pour le numéro, arbre disponible sur `master` | Texte lu sur la branche. La clé `np-index-v3` reste absente |
| Vide | Erreur HTTP 403 pour le numéro, HTTP 429 pour l'arbre | « Index indisponible » et explication du quota |

### Vérifier la mise en forme

Les essais qui exigent un fichier artificiel se font en substituant une réponse locale à la demande du navigateur. Aucun fichier d'essai n'a été publié.

| Faire | Ce que l'on observe |
| --- | --- |
| Utiliser [l'exemple Mémoire](../ecrire-une-note.md) puis lui retirer le titre de niveau 3 | Trois entrées au sommaire, puis disparition du sommaire. L'onglet garde « Apprendre à se souvenir » |
| Comparer le lien court `[[Obsidian OSIA]]` dans le cours et le lien avec chemin complet de l'exemple | Le premier est grisé. Le second ouvre le cours sous le libellé court |
| Présenter une note fictive déclarée `interne`, puis un texte sans en-tête, puis un texte dont l'en-tête délimité contient `liste: [oops` | Refus de la première. Affichage du corps des deux autres sans fiche |
| Inclure dans une même note la note elle-même, une partie absente, une note refusée, puis deux fois la même note lisible | Trois messages locaux et deux extraits lisibles. Un seul chargement pour les deux exemplaires du dernier fichier |
| Écrire deux titres `## Test`, un troisième titre et `[[#Test]]`. Placer un lien Obsidian entre accents graves | Deux identifiants `test` identiques, des doubles crochets encore visibles et un exemple de code intact |
| Insérer un diagramme simple, `$x^2$` et un bloc JavaScript | Diagramme tracé, formule composée et code sans coloration |

**Comment compter les diagrammes que Mermaid réussit à tracer ?** Dans le [cours OSIA](https://www.logikascium.com/notes.html?note=cours%2FObsidian%20OSIA%20Construire%20son%20syst%C3%A8me%20d%27exploitation%20personnel%20augment%C3%A9%20par%20l%27IA.md) de l'essai, 49 blocs Mermaid ont produit 49 SVG. Dix de ces SVG affichent « Syntax error in text » avec Mermaid 10.9.1. Pour refaire le comptage, attendre la fin du tracé puis comparer le nombre de blocs et le nombre de blocs en erreur dans la console du navigateur.

```javascript
const blocs = [...document.querySelectorAll(".np-note .mermaid")]
blocs.length
blocs.filter(bloc => bloc.querySelector(".error-text")).length
```

## Contrôler la documentation

Depuis la racine du dépôt, avec GNU Make, Python 3, PyYAML, Node et GNU sed, lancer la commande suivante.

```bash
make -C docs/fr/lecteur controle
```

Cette commande refait le [suivi](suivi.md), la [matrice CRUD](crud.md) et les [croquis SVG](croquis/README.md), puis appelle le vérificateur de `docs/`. Elle ne lance pas de navigateur. Les trois générateurs sont ceux du dépôt. Le [Makefile local](../Makefile) adapte le titre, la langue et le dossier de lancement des tableaux au lecteur. Les contrôles de recette et de lots du dossier parent concernent la spécification des copies froides.

### Ce que les tableaux ont fait corriger

- **Visiteur.** Le premier comptage oubliait Sarah et Inès. La variante « visiteuse » est maintenant déclarée dans le [glossaire](glossaire.md).
- **Fiche.** Les liens « Fiche QQOQCP » en fin de scénario faisaient compter six mentions sans rapport avec la fiche affichée. Les liens portent désormais le seul sigle QQOQCP et le numéro. Il reste six emplois dans quatre scénarios.
- **Source.** La première recherche de ce terme ne donnait aucun résultat. La ligne « Source » était pourtant visible au croquis 02 et les deux liens « ↪ » au croquis 03. L'étape 6 des scénarios 01 et 02 précise maintenant chacun des deux sens.
- **Inclusion.** Les quatre emplois du mot au scénario 02 se retrouvent aux étapes 3 à 6. Les deux premières créent chacune un passage, les deux suivantes les consultent.
- **Note.** Les six lignes « sans lettre » de la matrice ont été relues. Le mot apparaît dans `notes.html`, le nom « lecteur de notes », le menu et certains messages. Au scénario 05, étape 4, la demande du fichier échoue. Aucune de ces mentions ne suffit à compter une lecture réussie.

Pour examiner les passages comptés, lancer par exemple `python3 docs/scripts/suivi_glossaire.py fr/lecteur --detail "Fiche"`. Les [mots courants écartés](mots-courants.txt) restent consultables. Le tableau compte des mots. Les étapes justifient chaque opération.

## Conventions du dossier

Les fiches reprennent le socle OSIA version 1 avec un identifiant stable par fichier. Les types `scenario` et `qqoqcp` ainsi que les numéros et le champ `crud` sont propres au formalisme de ce dépôt. Les deux tableaux produits par programme suivent la convention locale `genere: true` et portent un en-tête réduit. Les liens entre fiches sont relatifs pour rester utilisables dans Git et Obsidian.

Les documents sont rédigés pour un dépôt public. La liste `publication: []` ne demande aucune diffusion supplémentaire par le coffre. `rag: false` ne les inscrit pas dans un corpus de recherche. Les métadonnées restent à relire par une personne.

[Retour au lecteur de notes](../README.md) · [Fonctionnement](../fonctionnement.md)
