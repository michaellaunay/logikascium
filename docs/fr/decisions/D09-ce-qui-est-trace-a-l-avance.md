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
date_modification: 2026-12-19
metadata_verifiees: false
---
# D09 : ce qui est tracé à l'avance, et ce qui attend le navigateur

**Statut** : proposée. **Fonde** : scénarios 1, 2, 5, 7 ; hypothèses H04 ★, H05, H06, H07, H08, H31, H50, H64, H76, H77, H78, H99, H100, H108.

## Contexte

Une note n'est pas que du texte. Les deux dossiers contiennent 972 diagrammes dans 94 notes, 17 dessins, 41 fichiers d'image dont aucun n'est montré aujourd'hui par une note du périmètre (un seul est visé par un lien), des formules dans 8 notes, du code dans presque toutes ([état des lieux](../etat-des-lieux.md), section 5). Tout tracer à l'avance alourdit les pages et les outils ; ne rien tracer laisse des trous dans la copie.

## Décision proposée

**Est écrit dans la copie tout ce qui se fabrique sans navigateur et reste léger. Le reste a une forme lisible sans JavaScript, et s'améliore avec.**

| Élément | Dans la copie, sans JavaScript | Avec JavaScript | Pourquoi |
| --- | --- | --- | --- |
| Texte, titres, tableaux, encadrés | Mis en forme | Inchangé | |
| Liens entre notes | Résolus : vers une copie, vers GitHub, ou lien mort | Un lien vers une note hors périmètre mène au lecteur de notes (H31) | Sans JavaScript, le lecteur n'afficherait rien |
| Liens vers une partie de la même note | Vers cette partie, avec son titre pour texte. Deux parties de même titre ont chacune leur adresse dans la page (H99) | Inchangé | Le lecteur les laisse aujourd'hui tels quels, crochets compris : 268 liens, dans 12 cours |
| Liens vers une partie d'une autre note | Vers cette partie quand elle existe. Si la note n'a aucune partie de ce titre : vers la note, sans la partie, et le compte rendu le signale (H108) | Inchangé | Huit liens de ce genre dans les deux dossiers ; quatre n'atteignent aucun titre |
| Liens vers une image ou un autre fichier | Vers l'image, posée sur le site ; vers un autre fichier, sur GitHub. Si le fichier manque, lien mort (H100) | Inchangé | Un cours renvoie ainsi à une image qui existe ; le lecteur l'affiche aujourd'hui en grisé, comme une note non publiée |
| Notes incluses dans une autre | Incluses | Inchangé | Leur empreinte est retenue ([D06](D06-verification-et-remplacement.md)) |
| Images | Posées sur le site (H06). Une image dont le fichier manque est remplacée par son texte, suivi de « (image introuvable) » | Inchangé | Une copie qui irait chercher ses images chez GitHub ne se lirait plus quand GitHub ne répond pas. Aujourd'hui la règle n'a rien à poser : la seule image qu'une note du périmètre veut montrer vise un fichier absent |
| Dessins Excalidraw | Tracés dans la page, à sa largeur et sans limite de hauteur, avec un texte de remplacement (H50). Chacun est un lien vers le dessin seul, tracé dans un fichier à lui avec ses dimensions réelles (H76). Au-delà de 300 ko, la copie n'en donne que le lien et le poids (H05) | Le panneau d'agrandissement du lecteur de notes | Seize dessins pèsent de 5 à 41 ko ; le dix-septième, 4,1 Mo. Le lecteur borne aujourd'hui la hauteur d'un dessin à celle de l'écran et compte sur son panneau pour agrandir : sans JavaScript, un grand dessin ne se lirait pas |
| Formules | Tracées (H07) | Inchangé | Une formule non tracée est illisible |
| Code | Lisible, sans couleurs (H07) | Mis en couleurs, une fois la coloration réparée (H78) : elle ne fonctionne pas aujourd'hui | Colorer à l'avance alourdit les pages les plus longues ; un code sans couleurs reste du code |
| **Diagrammes** | **Leur texte**, précédé de la mention « **Diagramme** : son tracé demande JavaScript. En voici le texte. » (H04 ★). La mention est écartée des extraits, comme le bandeau | Tracés à la place du texte | Leur tracé demande un navigateur |
| Caractères et feuilles de style | Servis par le site, y compris ceux des formules (H77) | Inchangé | La page du lecteur de notes les demande aujourd'hui à deux services tiers avant d'exécuter le moindre programme |

Chaque mise à jour mesure le poids de chaque copie telle qu'elle est servie, avant toute compression, et nomme celles qui dépassent 2 Mo (H08). Le résumé et la table des matières sont en tête de la page ([croquis 01](../analyse/croquis/01-copie-froide.md), zones 5 et 6) : un robot qui s'arrête à 2 Mo les a lus.

## Options écartées

| Option | Pourquoi |
| --- | --- |
| Tracer les diagrammes à l'avance | C'est ce que le visiteur sans JavaScript préférerait. Il faut pour cela piloter un navigateur sans écran. Le poste de l'auteur en a un qui sait le faire, mais **l'essai n'a pas été fait** : ni la durée pour 972 diagrammes, ni le poids des tracés ne sont connus. La première version de cette fiche écartait l'option sur une affirmation non vérifiée ; la mesure est maintenant inscrite au lot 0 : le temps et le poids d'un premier tracé complet, puis d'une mise à jour où trois diagrammes ont changé. Si elle est bonne, c'est la première évolution : tracer chaque diagramme dans un fichier à part, nommé d'après son contenu, pour ne refaire que ceux qui changent |
| Masquer les diagrammes sans JavaScript | Un trou dans le cours, sans explication. Le texte d'un diagramme se lit, et un moteur de recherche le lit aussi |
| Colorer le code à l'avance | Les pages de code s'alourdiraient nettement (estimation, non mesurée), et le cours le plus long dépasse déjà ce qu'un robot lit |
| Laisser les images chez GitHub | Voir le tableau |
| Écrire le dessin de 4,1 Mo dans sa page | À lui seul, il dépasserait ce qu'un robot lit d'une page |

## Conséquences

- **Sans JavaScript, 94 notes montrent des diagrammes en texte** : 38 cours (911 diagrammes) et 56 notes de projets (61), où le diagramme est le plus souvent celui d'un scénario. Le compte est celui des blocs que le programme de mise en forme reconnaît ; le premier, fait en comptant des lignes, donnait 983 diagrammes dans 96 notes, parce qu'il prenait pour des diagrammes des exemples écrits dans du code (contre-lecture du 17 décembre 2026). Trois cours sont très chargés : « Open Spec » (361 diagrammes), « Les transformers » (220), « Les CNN et RNN » (141). C'est le point faible de la proposition, et la raison de l'étoile de H04.
- Les bibliothèques qui colorent le code et tracent les diagrammes sont servies par le site ([D03](D03-un-seul-programme-de-mise-en-forme.md)). Tant que JavaScript ne s'exécute pas, la page ne demande rien qu'à l'hébergeur (H77).
- Un dessin se lit sans JavaScript, mais moins bien qu'avec : pas de panneau, seulement le dessin seul dans le navigateur, qui fait défiler et agrandit.
- Un diagramme en texte et le même diagramme tracé n'ont pas la même hauteur : avec JavaScript, la page s'allonge ou se raccourcit pendant le chargement. Le lecteur de notes attend la fin du tracé pour remettre la page sur la partie lue.

## Ce qui la ferait changer

- La réponse à H04 ★. Si les diagrammes doivent se voir sans JavaScript, le navigateur sans écran entre dans l'outillage, et la mise à jour prend plus d'une minute la première fois.
