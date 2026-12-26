---
titre: "CF Décision D09 : ce qui est tracé à l'avance"
type: decision
numero: 9
statut_decision: proposee
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-26
metadata_verifiees: false
---
# D09 : ce qui est tracé à l'avance, et ce qui attend le navigateur

**Statut** : proposée. **Fonde** : scénarios 1, 2, 5, 7 ; hypothèses H04 ★, H05, H06, H07, H08, H31, H50, H64, H76, H77, H78, H99, H100, H108, H133, H143 ; réponses Q8, Q17, Q36, Q37 et Q38.

## Contexte

Une note n'est pas que du texte. Les deux dossiers contiennent 972 diagrammes dans 94 notes, 17 dessins, 41 fichiers d'image dont aucun n'est montré aujourd'hui par une note du périmètre (un seul est visé par un lien), des formules dans 8 notes, du code dans presque toutes ([état des lieux](../etat-des-lieux.md), section 5). Tout tracer à l'avance alourdit les pages et les outils ; ne rien tracer laisse des trous dans la copie.

**Le 22 décembre 2026, le porteur du projet a tranché H04** (réponse Q8 du [journal](../elicitation/journal.md)) : c'est le lecteur de notes qui met les diagrammes en forme, dans le navigateur ; ce qu'il ne sait pas lire, parce que JavaScript est coupé ou que le format lui est inconnu, se lit en texte. La décision ci-dessous le proposait pour les diagrammes ; elle le dit maintenant aussi des formats que le lecteur ne connaît pas. Treize blocs des deux dossiers sont dans ce cas ([état des lieux](../etat-des-lieux.md), section 10).

**Le 25 décembre 2026, il a dit quand une copie cède la place à la note du jour** (réponse Q36) : une fois sa mise en forme entièrement calculée. **Le 26, il a dit ce que ces mots couvrent** (réponse Q37) : le texte, les passages inclus et les formules ; les dessins, le code en couleurs et les diagrammes peuvent s'afficher à mesure qu'ils sont calculés. Cette fiche ne change pas ce qu'une copie porte ; elle dit, plus bas, ce qu'une page refaite attend, et à quel moment se tracent ses dessins et ses diagrammes (H143).

**Le 26 décembre 2026, il a tranché pour les dessins** (réponse Q38) : un navigateur affiche le SVG sans JavaScript, et rien ne doit l'en empêcher en donnant ce SVG en texte. Un dessin tracé à l'avance est du SVG : il reste tracé. Une image SVG reste une image, et un SVG qu'une note écrirait dans son texte reste du SVG (H133, acceptée). Aucune note des deux dossiers ne montre d'image SVG ni n'en écrit dans son texte : le seul SVG qu'une copie porte aujourd'hui est le tracé de ses dessins ([état des lieux](../etat-des-lieux.md), section 20).

## Décision proposée

**Est écrit dans la copie tout ce qui se fabrique sans navigateur et reste léger. Le reste a une forme lisible sans JavaScript, et s'améliore avec.**

| Élément | Dans la copie, sans JavaScript | Avec JavaScript | Pourquoi |
| --- | --- | --- | --- |
| Texte, titres, tableaux, encadrés | Mis en forme | Inchangé | |
| Liens entre notes | Résolus : vers une copie, vers GitHub, ou lien mort | Un lien vers une note hors périmètre mène au lecteur de notes (H31) | Sans JavaScript, le lecteur n'afficherait rien |
| Liens vers une partie de la même note | Vers cette partie, avec son titre pour texte. Deux parties de même titre ont chacune leur adresse dans la page (H99) | Inchangé | Le lecteur les laisse aujourd'hui tels quels, crochets compris : 268 liens, dans 12 cours |
| Liens vers une partie d'une autre note | Vers cette partie quand elle existe. Si la note n'a aucune partie de ce titre : vers la note, sans la partie, et le compte rendu le signale (H108) | Inchangé | Huit liens de ce genre dans les deux dossiers ; quatre n'atteignent aucun titre |
| Liens vers une image ou un autre fichier | Vers l'image, posée sur le site ; vers un autre fichier, sur GitHub. Si le fichier manque, lien mort (H100) | Inchangé | Un cours renvoie ainsi à une image qui existe ; le lecteur l'affiche aujourd'hui en grisé, comme une note non publiée |
| Notes incluses dans une autre | Incluses | Inchangé. Une page refaite attend ses passages inclus avant de remplacer la copie (réponse Q37 ; [D06](D06-verification-et-remplacement.md), étape 5) | Leur empreinte est retenue ([D06](D06-verification-et-remplacement.md)) |
| Images | Posées sur le site (H06). Une image dont le fichier manque est remplacée par son texte, suivi de « (image introuvable) » | Inchangé | Une copie qui irait chercher ses images chez GitHub ne se lirait plus quand GitHub ne répond pas. Aujourd'hui la règle n'a rien à poser : la seule image qu'une note du périmètre veut montrer vise un fichier absent. Une image SVG est posée et montrée comme les autres, jamais donnée en texte (réponse Q38) : aucun des 41 fichiers d'image n'en est une |
| Dessins Excalidraw | Tracés dans la page, à sa largeur et sans limite de hauteur, avec un texte de remplacement (H50). Chacun est un lien vers le dessin seul, tracé dans un fichier à lui avec ses dimensions réelles (H76). Au-delà de 300 ko, la copie n'en donne que le lien et le poids (H05) | Le panneau d'agrandissement du lecteur de notes. Quand la page se refait parce que la note a changé, ses dessins sont tracés dans la page affichée, après le remplacement (réponse Q37 ; [D06](D06-verification-et-remplacement.md), étape 7) | Seize dessins pèsent de 5 à 41 ko ; le dix-septième, 4,1 Mo. Le lecteur borne aujourd'hui la hauteur d'un dessin à celle de l'écran et compte sur son panneau pour agrandir : sans JavaScript, un grand dessin ne se lirait pas. La réponse Q8 citait Excalidraw parmi ce que le lecteur interprète ; le porteur du projet a confirmé le tracé à l'avance le 26 décembre 2026 : un tracé est du SVG, que le navigateur affiche sans JavaScript (réponse Q38, H133) |
| SVG écrit dans le texte d'une note | Laissé tel quel, pour que le navigateur le trace ; le nettoyage du HTML en ôte ce qui agirait sur la page, comme du reste de la note ([D03](D03-un-seul-programme-de-mise-en-forme.md)) | Inchangé | Réponse Q38 : un SVG ne se donne pas en texte. Aucune note des deux dossiers n'en écrit aujourd'hui, et ce que le lecteur de notes en fait n'a pas été essayé : la [recette](../recette.md) le constate sur une note d'essai (essai R02) |
| Formules | Tracées (H07) | Inchangé. Une page refaite attend ses formules avant de remplacer la copie (réponse Q37 ; [D06](D06-verification-et-remplacement.md), étape 5) | Une formule non tracée est illisible |
| Code | Lisible, sans couleurs (H07) | Mis en couleurs, une fois la coloration réparée (H78) : elle ne fonctionne pas aujourd'hui | Colorer à l'avance alourdit les pages les plus longues ; un code sans couleurs reste du code |
| **Diagrammes** | **Leur texte**, précédé de la mention « **Diagramme** : son tracé demande JavaScript. En voici le texte. » (H04 ★, acceptée par la réponse Q8). La mention est écartée des extraits, comme le bandeau | Tracés à la place du texte, **une fois le tracé réussi** : un diagramme dont le texte est fautif, ou une bibliothèque qui ne se charge pas, laisse le texte et sa mention en place, et le reste de la page n'en souffre pas (neuvième contre-lecture ; [D06](D06-verification-et-remplacement.md), étape 7). Quand la page se refait parce que la note a changé, les diagrammes de la note du jour sont tracés de même dans la page affichée, après le remplacement, qui ne les attend pas (réponse Q37, H143 ; D06, étapes 5 et 7) | Leur tracé demande un navigateur. Le lecteur d'aujourd'hui remplace le bloc de texte avant de tracer, et lance les tracés sans en attendre la fin : un diagramme fautif perd son texte, et la page ne sait ni qu'un tracé a échoué, ni quand sa hauteur a cessé de changer (`js/notes-viewer.js`, fonction `rendreMermaid`, lue le 23 décembre 2026) |
| Blocs écrits dans un langage de diagramme que le lecteur ne connaît pas | Leur texte, dans un bloc de code, sans la mention des diagrammes | Inchangé | Réponse Q8 : un format inconnu se lit en texte. Treize blocs aujourd'hui : PlantUML, D2, Graphviz et nomnoml (H133) |
| Schémas faits de caractères | Tels quels, dans leur bloc de texte | Inchangé | Ce sont déjà des textes : rien n'est à tracer |
| Caractères et feuilles de style | Servis par le site, y compris ceux des formules (H77) | Inchangé | La page du lecteur de notes les demande aujourd'hui à deux services tiers avant d'exécuter le moindre programme |

Chaque mise à jour mesure le poids de chaque copie telle qu'elle est servie, avant toute compression, et nomme celles qui dépassent 2 Mo (H08). Le plus long des cours n'est pas découpé pour autant : le porteur du projet accepte que sa fin ne soit pas lue par un robot (réponse Q17). Le résumé et la table des matières sont en tête de la page ([croquis 01](../analyse/croquis/01-copie-froide.md), zones 5 et 6) : un robot qui s'arrête à 2 Mo les a lus.

## Options écartées

| Option | Pourquoi |
| --- | --- |
| Tracer les diagrammes à l'avance | C'est ce que le visiteur sans JavaScript préférerait. Il faut pour cela piloter un navigateur sans écran. Le poste de l'auteur en a un qui sait le faire, mais **l'essai n'a pas été fait** : ni la durée pour 972 diagrammes, ni le poids des tracés ne sont connus. La première version de cette fiche écartait l'option sur une affirmation non vérifiée ; la mesure a ensuite été inscrite au lot 0. **Écartée par la réponse Q8, le 22 décembre 2026** : un diagramme que le navigateur ne trace pas se lit en texte. La mesure est retirée du lot 0 ; si la question revenait, c'est par elle qu'il faudrait commencer |
| Donner aussi les dessins en texte sans JavaScript, comme le ferait la réponse Q8 lue à la lettre | Le texte d'un dessin est une liste de coordonnées : il ne se lit pas. Et le programme de mise en forme trace un dessin sans navigateur : le tracer à l'avance ne demande aucun outil de plus. **Écartée par la réponse Q38, le 26 décembre 2026** : un navigateur affiche le SVG sans JavaScript, et il ne faut pas l'en empêcher en le donnant en texte (H133) |
| Masquer les diagrammes sans JavaScript | Un trou dans le cours, sans explication. Le texte d'un diagramme se lit, et un moteur de recherche le lit aussi |
| Colorer le code à l'avance | Les pages de code s'alourdiraient nettement (estimation, non mesurée), et le cours le plus long dépasse déjà ce qu'un robot lit |
| Laisser les images chez GitHub | Voir le tableau |
| Écrire le dessin de 4,1 Mo dans sa page | À lui seul, il dépasserait ce qu'un robot lit d'une page |

## Conséquences

- **Sans JavaScript, 94 notes montrent des diagrammes en texte** : 38 cours (911 diagrammes) et 56 notes de projets (61), où le diagramme est le plus souvent celui d'un scénario. Le compte est celui des blocs que le programme de mise en forme reconnaît ; le premier, fait en comptant des lignes, donnait 983 diagrammes dans 96 notes, parce qu'il prenait pour des diagrammes des exemples écrits dans du code (contre-lecture du 17 décembre 2026). Trois cours sont très chargés : « Open Spec » (361 diagrammes), « Les transformers » (220), « Les CNN et RNN » (141). C'est le point faible de la proposition, et la raison de l'étoile de H04. Le porteur du projet l'a accepté le 22 décembre 2026 (réponse Q8).
- Les bibliothèques qui colorent le code et tracent les diagrammes sont servies par le site ([D03](D03-un-seul-programme-de-mise-en-forme.md)). Tant que JavaScript ne s'exécute pas, la page ne demande rien qu'à l'hébergeur (H77).
- Un dessin se lit sans JavaScript, mais moins bien qu'avec : pas de panneau, seulement le dessin seul dans le navigateur, qui fait défiler et agrandit.
- Un diagramme en texte et le même diagramme tracé n'ont pas la même hauteur : avec JavaScript, une copie qui reste à l'écran s'allonge ou se raccourcit pendant que ses diagrammes sont tracés. Le lecteur de notes attend la fin de ces tracés pour remettre la page sur la partie lue ([D06](D06-verification-et-remplacement.md), étape 6) ; celui d'aujourd'hui va à la partie visée sans les attendre (constat C66). Une page refaite s'allonge ou se raccourcit de même, une fois qu'elle a remplacé la copie : ses dessins et ses diagrammes n'y sont pas attendus (réponse Q37, H143 ; D06, étapes 5 et 7).

## Ce qui la ferait changer

- La réponse à H04 ★ est venue le 22 décembre 2026 : sans JavaScript, un diagramme se lit en texte. Si les diagrammes devaient un jour se voir sans JavaScript, le navigateur sans écran entrerait dans l'outillage, et la mise à jour prendrait plus d'une minute la première fois.
- La réponse à la question 31 du [besoin](../elicitation/besoin.md) est venue le 26 décembre 2026 (réponse Q38) : les dessins restent tracés à l'avance, et aucun SVG n'est donné en texte (H133). H05, H50 et H76 tiennent. Si une note venait à montrer une image SVG ou à en écrire dans son texte, la règle s'y appliquerait sans rien ajouter à l'outillage.
- La réponse à la question 51 du [besoin](../elicitation/besoin.md) est venue le 26 décembre 2026 (réponse Q37) : les tracés ne comptent pas dans ce que la page attend, et une page refaite trace ses dessins et ses diagrammes après avoir remplacé la copie (H143).
