---
titre: "CF Décision D03 : un seul programme de mise en forme"
type: decision
numero: 3
statut_decision: proposee
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-26
metadata_verifiees: false
---
# D03 : un seul programme met les notes en forme

**Statut** : proposée. **Fonde** : scénarios 2, 5, 6, 7, 12, 15 ; hypothèses H47, H60, H78, H79, H80, H81, H90, H98, H99, H100, H108, H126, H127, H137, H140 ; réponses Q7, Q18 et Q35.

## Contexte

Mettre une note en forme n'est pas seulement convertir du Markdown. Le lecteur de notes résout les liens entre notes, inclut les notes et les dessins cités, dessine les encadrés, trace les dessins Excalidraw, applique le garde-fou de publication : 945 lignes de JavaScript (constat C9), plus le traceur de dessins.

La copie froide doit être ce que le lecteur afficherait. Sinon le remplacement ferait sauter la page, et deux programmes divergeraient un peu plus à chaque correction. « La même chose » se prouve, et la première version de cette décision promettait trop : un navigateur et le poste de l'auteur n'écrivent pas le HTML tout à fait de la même façon. On compare donc après une mise au propre commune (ordre des attributs, espaces, écriture des caractères spéciaux), et l'on dit d'avance ce qui a le droit de différer.

## Décision proposée

**La mise en forme est écrite une fois, en JavaScript, et exécutée à deux endroits : dans le navigateur par le lecteur de notes, sur le poste de l'auteur par le générateur de copies.**

- La partie du lecteur qui transforme le texte d'une note en HTML est sortie dans un fichier à part, qui ne dépend ni du réseau ni de la page : on lui donne le texte, la liste des fichiers du dépôt public et de quoi lire un autre fichier ; il rend le HTML et la liste de ce dont la note dépend.
- Le lecteur garde le reste : interroger GitHub, poser le résultat dans la page, tracer les diagrammes, colorer le code. **Il garde aussi le moment où chaque morceau entre dans la page.** Le générateur attend tout avant d'écrire une copie. Dans le navigateur, une page refaite attend le texte, les passages inclus et les formules, et ses dessins sont tracés ensuite ([D06](D06-verification-et-remplacement.md), étapes 5 et 7) ; devant une note sans copie, le lecteur pose le texte dès qu'il est mis en forme, et le reste à mesure ([D10](D10-anciennes-adresses.md)). Ce qui est calculé est le même dans les trois cas : seul l'ordre change.
- Le générateur de copies est un programme Node. Il charge ce même fichier, et les mêmes bibliothèques que le lecteur, dans les mêmes versions (marked 12.0.2, DOMPurify 3.1.5, js-yaml 4.1.0, KaTeX 0.16.11). Le nettoyage du HTML demande une page : le générateur lui en fournit une simulée, par une bibliothèque rangée et tenue à jour comme les autres. Après le nettoyage, rien de ce qui vient d'une note n'est remis dans la page sans être neutralisé ([D12](D12-ce-que-le-generateur-lit-et-ecrit.md)).
- **Les bibliothèques sont rangées dans le dépôt du site et servies par lui**, au lieu d'être demandées à un service tiers à chaque visite. Le lecteur et le générateur chargent ainsi les mêmes fichiers : leurs versions ne peuvent pas diverger, et la page ne dépend plus d'un tiers pour s'exécuter. Leur poids est à mesurer au lot 0 ; la plus lourde, celle des diagrammes, n'est chargée que par les pages qui en ont un.
- **Les dates sont écrites par le programme commun**, en clair et dans la langue de la page (H79). Aujourd'hui le lecteur laisse le navigateur écrire 296 des 300 dates du périmètre sous une forme brute, qui dépend du poste : une copie fabriquée ailleurs ne lui ressemblerait pas.
- **La coloration du code est réparée** (H78) : le lecteur la demande par un réglage que la bibliothèque, dans sa version actuelle, n'appelle plus (essai du 16 décembre 2026).
- **Le garde-fou est durci et les dessins nettoyés** (H81) : une note dont l'en-tête manque ou ne se lit pas n'est pas affichée ; un dessin est débarrassé de ce qui pourrait agir sur la page avant d'y être tracé.
- **Le garde-fou est le même pour un dessin, et il ne se contente plus d'un à-peu-près** (H98) : un dessin qui porte un en-tête n'est tracé que s'il est public, qu'on le demande seul ou qu'une note l'inclue ; la propriété `publication` doit être une liste dont un élément est exactement `notes-publiques`. **Depuis la réponse du 22 décembre 2026, il refuse aussi ce qui est rangé sous un dossier `brouillons`**, note ou dessin : le lecteur de notes n'affiche pas un fichier dont le chemin passe par un dossier de ce nom, et le traite comme une note qui n'est pas publique. C'est la règle du générateur de copies, au mot près ([D12](D12-ce-que-le-generateur-lit-et-ecrit.md), H126). Elle ne retire rien de ce que le lecteur affiche aujourd'hui : aucun chemin du dépôt public ne passe par un tel dossier, et la chaîne de publication n'en envoie plus ([état des lieux](../etat-des-lieux.md), section 11 ; H127). **Le statut d'une note n'y entre pas** : un brouillon rangé ailleurs, que l'auteur a voulu publier, s'affiche comme une autre note, et sa fiche dit son statut, à la ligne « Statut », dans le lecteur de notes comme dans la copie (réponse Q35 du 24 décembre 2026 ; H140).
- **Un lien vers une partie de la même note devient un lien, et deux parties de même titre ont chacune leur adresse dans la page** (H99). Aujourd'hui le lecteur laisse les premiers tels quels, crochets compris (268, dans 12 cours), et donne aux secondes la même adresse (dans 31 notes) : chaque ligne de leur table des matières mène à la première. La première partie d'un titre garde l'adresse qu'elle a aujourd'hui : les liens déjà diffusés tiennent.
- **Un lien vers une partie d'une autre note mène à cette partie quand elle existe ; sinon à la note, sans la partie** (H108). Le programme commun rend la liste de ces liens sans partie : le générateur les compte dans le compte rendu, et le lecteur de notes mène à la note de la même façon.
- **Un lien vers une image mène à l'image** (H100), au lieu d'être affiché en grisé comme une note non publiée.
- **La table des matières change de nom** (H90) : « Sommaire » désigne désormais la liste d'un dossier.
- **Retrouver une note comme Obsidian le fait** : sans tenir compte des majuscules, et par ses autres noms (H47). Cette correction vaut pour le lecteur comme pour le générateur, puisque c'est le même programme. Dans le navigateur, les autres noms viennent du registre des copies, qui les porte pour toutes les notes publiques (H80) : le lecteur n'a pas à lire l'en-tête de chaque note.
- **Comparer deux chemins se fait d'une seule façon** (H137) : une fonction du programme commun range les chemins entiers, octet par octet dans leur codage UTF-8, tels que le dépôt public les donne. Le générateur de copies, la page introuvable et le lecteur de notes s'en servent pour dire laquelle de plusieurs notes reçoit une adresse qu'elles donnent toutes. Ce n'est ni le tri des listes du lecteur, qui suit l'ordre alphabétique français, ni la comparaison ordinaire de deux textes en JavaScript, qui s'écarte de l'ordre des octets pour les caractères situés au-delà du plan de base d'Unicode (constat C51) : l'essai T49 de la [recette](../recette.md) le constate sur des noms choisis pour cela.

Essai du 16 décembre 2026 : le traceur de dessins du site, `js/excalidraw-svg.js`, s'exécute sous Node sans modification et trace les 17 dessins du périmètre. Les six croquis de cette spécification sont tracés de cette façon.

## Options écartées

| Option | Pourquoi |
| --- | --- |
| Réécrire la mise en forme en Python, langage des outils du coffre | Deux programmes à tenir d'accord. Chaque écart se verrait : la page changerait d'aspect au moment du remplacement |
| Piloter un navigateur sans écran, qui exécuterait le lecteur tel quel | Aucun code à partager, et les diagrammes seraient tracés. Mais un navigateur de plus à installer et à tenir à jour sur le poste de l'auteur, et plusieurs minutes par mise à jour au lieu de quelques secondes (H60). Reste une voie possible pour les seuls diagrammes ([D09](D09-ce-qui-est-trace-a-l-avance.md)) |
| Laisser l'hébergeur convertir le Markdown | Il sait convertir du Markdown, pas les liens entre notes, les inclusions, les encadrés ni les dessins. Et il n'accepte pas de programme ajouté |

## Conséquences

- **Le lecteur de notes est remanié avant tout le reste.** C'est le risque principal du projet : toucher à un programme qui marche. D'où le premier lot : sortir la mise en forme sans rien changer à ce qu'elle produit, et le prouver par une comparaison à trois, sur tous les fichiers Markdown du dépôt public, c'est-à-dire ses notes, ses traductions, ses dessins à en-tête et sa présentation, à une publication que l'essai fixe en commençant, puis à celle du jour où le lot se termine : 473 fichiers à la publication du 6 décembre 2026, 715 à celle du 24 ([lots](../lots.md) ; essai T1 de la [recette](../recette.md)) : le lecteur d'avant dans un vrai navigateur, le lecteur remanié dans le même navigateur, et le programme commun sous Node. Les trois résultats passent par la même mise au propre. Les corrections voulues viennent ensuite, une par une, chacune avec la liste de ce qu'elle change.
- **Neuf corrections changent ce que le lecteur actuel affiche** : les liens retrouvés (H47), les dates (H79), le code en couleurs (H78), le garde-fou durci et les dessins nettoyés (H81), le nom de la table des matières (H90), et trois que la contre-lecture du 17 décembre 2026 a fait ajouter : le garde-fou étendu aux dessins et resserré (H98), les liens vers une partie de la même note (H99), le lien vers une image (H100). Aucune n'est dans le brief. **Le porteur du projet les a voulues toutes les neuf, le 23 décembre 2026** (réponse Q18 du [journal](../elicitation/journal.md), entrée 21).
- Le dépôt du site reçoit un outil Node et la liste de ses bibliothèques. Jusqu'ici il n'avait aucune étape de fabrication.
- Des 53 liens que le lecteur affiche aujourd'hui en grisé, 44 redeviennent des liens, dans le lecteur comme dans les copies : 43 mènent à une note publique (H47), un à une image (H100). Les 9 autres visent des notes qui ne sont pas publiées, et restent grisés. C'est un changement visible du lecteur actuel, hors du brief, accepté avec les neuf corrections (réponse Q18).
- Mettre une bibliothèque à jour, c'est remplacer un fichier du dépôt du site : le lecteur et le générateur suivent ensemble. Toutes les copies que ce changement touche sont refaites, et le compte rendu le dit ([D05](D05-ne-reecrire-que-ce-qui-change.md)).

## Ce qui la ferait changer

- Un remaniement du lecteur jugé trop risqué. Le repli est le navigateur sans écran : plus lent, mais sans code partagé.
- Le rejet de H47 : les liens grisés à tort le resteraient, dans les copies aussi.
