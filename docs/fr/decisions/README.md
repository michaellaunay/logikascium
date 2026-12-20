---
titre: "CF Décisions proposées"
type: decisions
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-20
metadata_verifiees: false
---
# Décisions proposées

L'analyse dit **ce que** le système doit faire. Ces douze fiches disent **comment** l'agent propose de le faire, et surtout ce qu'il a écarté. Aucune n'est prise : toutes portent le statut « proposée ».

Une fiche se lit en deux minutes : le contexte, la décision, les options écartées et pourquoi, les conséquences, ce qui la ferait changer. C'est le tableau des options écartées qu'il faut attaquer en premier : une décision ne vaut que par ce qu'elle a comparé.

## Les douze fiches

| N° | Sujet | En une ligne | Dépend d'abord de |
| --- | --- | --- | --- |
| [D01](D01-une-note-une-adresse.md) | Une note, une adresse | La copie froide est la page de la note ; avec JavaScript, la même page se vérifie et se remplace | H15 ★, H28 ★ |
| [D02](D02-adresses.md) | Où vivent les copies | Tout sous `/note/`, avec la langue puis le dossier ; nom tiré du nom du fichier | H09 ★ |
| [D03](D03-un-seul-programme-de-mise-en-forme.md) | Un seul programme de mise en forme | Le même JavaScript et les mêmes bibliothèques dans le navigateur et dans le générateur ; neuf corrections du lecteur actuel | — |
| [D04](D04-mise-a-jour-a-la-publication.md) | La mise à jour suit la publication | Dernière étape de `make publier POUSSER=1`, dans un exemplaire réservé du dépôt du site ; publier et mettre à jour forment un tour de publication, et les tours passent un par un ; rien ne part sans avoir été refait depuis GitHub dans la même commande ; la question est reposée à GitHub après l'envoi ; un envoi resté sans réponse est en suspens tant qu'une relecture de la branche du site ne l'a pas fermé, et rien ne part par-dessus lui ; un envoi ne part que de l'état que le poste vient de noter ; un compte rendu qui nomme chaque page nouvelle | H26 ★ |
| [D05](D05-ne-reecrire-que-ce-qui-change.md) | Ne réécrire que ce qui change | Mêmes entrées, mêmes octets ; registre des copies ; copies orphelines supprimées ; le plan complet avant d'écrire | — |
| [D06](D06-verification-et-remplacement.md) | Vérification et remplacement | La copie retient des empreintes ; le lecteur les compare à la liste des fichiers du dépôt public ; une liste gardée ne sert qu'à confirmer | H15 ★, H16 ★ |
| [D07](D07-moteurs-de-recherche.md) | Ce que la copie dit aux moteurs de recherche | Sa propre adresse pour référence ; d'où elle vient et de quand elle date, dans la page et dans ses déclarations | H01 ★ |
| [D08](D08-anglais.md) | L'anglais | Une traduction, une copie anglaise ; deux mentions ; liens vers le français signalés | H35 ★ |
| [D09](D09-ce-qui-est-trace-a-l-avance.md) | Ce qui est tracé à l'avance | Dessins, formules et images dans la copie ; diagrammes en texte ; code sans couleurs ; rien n'est demandé à un tiers sans JavaScript | H04 ★ |
| [D10](D10-anciennes-adresses.md) | Les anciennes adresses | Pages relais, page introuvable, lecteur qui conduit à la copie | H28 ★ |
| [D11](D11-servir-le-site-tel-quel.md) | Servir le site tel quel | Demander à l'hébergeur de ne plus transformer les fichiers ; l'autre voie, garder son outil, reste décrite | — |
| [D12](D12-ce-que-le-generateur-lit-et-ecrit.md) | Ce que le générateur lit et écrit | Le dépôt public seulement ; garde-fou refait et durci, le même partout ; le retrait passe avant la conservation ; une zone réservée ; alertes ; rien de nominatif dans l'historique public | — |

La dernière colonne renvoie aux huit [hypothèses](../elicitation/hypotheses.md) marquées d'une étoile : tant qu'elles ne sont pas tranchées, la fiche peut tomber.

## Dans quel ordre les lire

1. **D01** et **D02** : ce qu'est une copie, et où elle vit. Tout le reste en découle.
2. **D07** et **D08** : ce que le brief demande en toutes lettres, les moteurs de recherche et l'anglais.
3. **D06** et **D09** : ce que voit le visiteur, avec et sans JavaScript.
4. **D03**, **D04**, **D05** : comment c'est fabriqué.
5. **D10**, **D11**, **D12** : ce qui protège les liens, le site et les notes privées.

## Ce que la contre-lecture a changé

Les douze fiches ont été attaquées le 16 décembre 2026 ([contre-lecture](../contre-lecture/README.md)). Une a changé de sens : **D11** proposait de garder l'outil de l'hébergeur, elle propose maintenant de s'en passer. Six ont changé de contenu : D03 (la preuve d'égalité, les bibliothèques servies par le site, les corrections du lecteur), D04 (le message public, les pages nouvelles), D05 (ce que le registre porte), D06 (la liste gardée, la note déplacée, la salle de cours), D09 (les dessins, les tiers), D12 (ce que le second contrôle ne voit pas). Les autres ont été précisées.

Codex les a ensuite relues quatre fois, en lecture seule. Après son [premier rapport](../contre-lecture/rapport-codex.md), le 17 décembre 2026, onze fiches ont été reprises, D04 la première : une mise à jour qui repart de GitHub, un retrait qui passe avant la conservation.

Après son [second rapport](../contre-lecture/rapport-codex-reprise.md), rendu le soir même et traité le 18, **D04 a changé de mécanique** : publier et mettre à jour forment un tour de publication, et l'auteur n'envoie plus lui-même ce qu'il a préparé. Six autres ont changé de contenu : D05 (le plan complet avant d'écrire, « inchangée » à l'octet près, ce dont une copie a été faite), D06 (la traduction refaite seule, la note française d'une copie anglaise, le sommaire qui relit ce qu'il liste), D08 (pas de copie anglaise en ligne sans ce qui la vérifie), D10 (deux notes de même nom, une note restée sans copie), D11 (les deux CV, la seule image), D12 (l'identité de ce dont une copie est faite). D07 a été précisée.

Après son [troisième rapport](../contre-lecture/rapport-codex-troisieme.md), rendu le soir du 18 décembre 2026 et traité le 19, sept fiches ont été reprises. **D04** la première, encore : la mise à jour repose la question à GitHub après son envoi, et repart deux fois au plus ; `make copies` prend le tour, avec ou sans envoi ; l'enregistrement est comparé au plan avant de partir ; l'exemplaire de l'auteur n'est jamais remis dans l'état du dépôt distant ; la chaîne de publication est reliée au site avant le premier envoi ; et son tableau joue chaque règle depuis deux états du site. Quatre autres ont changé de contenu : D05 (six caractères de contrôle pour confirmer une suppression, au lieu d'une annonce retenue sur le poste), D06 (une seule lecture de la note française pour deux règles, deux empreintes par ligne d'un sommaire anglais, les cinq minutes d'une liste gardée), D08 (la traduction dont la note française n'a pas de copie), D12 (la copie gardée telle que le site la sert, et ses liens ; les inclusions qui se renvoient l'une à l'autre). D03 et D09 ont été précisées : elles disent où mène un lien vers une partie qui n'existe pas.

Après son [quatrième rapport](../contre-lecture/rapport-codex-quatrieme.md), rendu et traité le 19 décembre 2026, sept fiches ont été reprises. **D04** la première, toujours : un envoi resté sans réponse n'est plus un échec, il est en suspens, et la mise à jour suivante commence par faire avancer la branche du site, même si elle n'a rien à changer ; un site qui a des copies doit avoir un périmètre ; chaque envoi est noté sur le poste avant de partir ; la commande qui dit si l'hébergeur a suivi ne réussit que si elle confirme les deux choses. Quatre autres ont changé de contenu : D05 (les quatre conditions pour garder une copie, aucune adresse donnée deux fois, le relevé des copies à supprimer, la seule exception à « n'enregistrer que ce qui change »), D07 (une copie gardée ne déclare que ce qui est encore vrai ; ce que désignent les données structurées quand la copie française manque), D08 (la copie gardée dont la traduction a été retirée), D12 (la copie gardée et les pièces qu'elle montre). D06 et D10 ont été précisées : le masquage qui l'emporte sur une lecture en échec, la borne qui compte des fichiers, la note renommée qui ne se met pas en forme. D11 n'a changé que de titre : elle était la seule à ne pas y porter son numéro.

## Du mot du glossaire au moyen technique

Les scénarios n'emploient que les mots du [glossaire](../analyse/glossaire.md). Les fiches nomment aussi les moyens techniques, pour qui réalisera.

| Mot du glossaire | Moyen technique |
| --- | --- |
| Adresse de référence | Lien `rel="canonical"` |
| Autre langue | Liens `rel="alternate"` avec `hreflang` |
| Déclaration | Balises `title`, `meta`, `link` et données structurées schema.org au format JSON-LD |
| Marque qui écarte le bandeau des extraits | Attribut `data-nosnippet` |
| Plan du site | Fichier `sitemap.xml` |
| Consignes aux robots | Fichier `robots.txt` |
| Page introuvable | Fichier `404.html`, servi avec le code 404 |
| Page relais | Page HTML à rafraîchissement immédiat (`meta http-equiv="refresh"`) |
| Empreinte | Pour une note : l'empreinte que Git donne à son fichier. Pour une page : un condensé SHA-256 |
| Registre des copies | Fichier `note/registre.json` |
| Enregistrement, envoi | `git commit`, `git push` |
| Enregistrement sans changement | `git commit-tree` : un enregistrement fabriqué sans passer par le dossier de travail, qui a pour seul parent l'enregistrement de la branche que la commande vient de relire, et pour fichiers les siens. Il est envoyé sans forcer. La version d'avant la cinquième contre-lecture nommait `git commit --allow-empty`, qui prend pour parent l'enregistrement sur lequel l'exemplaire se trouve : rejoué, il a mis en ligne la copie qu'il devait écarter |
| Envoi qui ne part que si GitHub annonce l'état noté (H119) | Un contrôle `pre-push`, donné à la seule commande (`git -c core.hooksPath=… push`) : Git lui passe l'état que le dépôt distant annonce pour la branche, et un état autre que l'état noté interrompt l'envoi avant qu'il parte. Rejoué : le dépôt distant n'a rien reçu. Pas `--force-with-lease`, qui est un envoi en force : rejoué avec un enregistrement sans lien avec la branche, il l'a remplacée |
| Enregistrement fabriqué, dans l'exemplaire de l'auteur (H106) | Construit à part, avec un index provisoire (`GIT_INDEX_FILE`) et `git commit-tree`, puis envoyé ; il n'est placé sur la branche de l'exemplaire qu'une fois que la branche du site le porte (`git update-ref`, puis `git reset -q -- note sitemap.xml`). « Retirer » l'enregistrement fabriqué, c'est ne pas l'y placer : ce que l'auteur avait préparé pour son prochain enregistrement n'est jamais touché |
| Liste des envois du poste, et ses deux repères (H96, H114) | Trois fichiers à côté du verrou, hors des deux dépôts, écrits chacun par remplacement d'un seul geste |
| Tour de publication | Un verrou du poste (`flock`), posé sur un fichier d'un emplacement convenu, hors des deux dépôts |
| Hébergeur | GitHub Pages, et son outil de construction Jekyll |
| Générateur de copies | Programme Node, dans le dépôt du site |
| Lecteur de notes | `notes.html` et `js/notes-viewer.js`, plus le programme commun de mise en forme |
| Modèle de page | Un fichier du générateur |
| Réglage du dépôt du site (périmètre) | Un fichier de réglages lu par le générateur |

## Ce que ces fiches ne décident pas

- La présentation des copies : elle reste celle du lecteur de notes.
- Le découpage du programme en fichiers : la [mise en place](../mise-en-place.md) en propose un.
- L'ordre de réalisation : voir les [lots](../lots.md).
- Tout ce que les [hypothèses](../elicitation/hypotheses.md) laissent au porteur du projet.

## Comment une fiche devient une décision

1. Le porteur du projet tranche les hypothèses dont elle dépend.
2. Un contre-lecteur l'attaque : il rend une liste, il ne corrige rien ([contre-lecture](../contre-lecture/README.md)).
3. Le porteur du projet écrit « acceptée », « amendée » ou « rejetée » dans l'en-tête de la fiche, à la propriété `statut_decision`, avec la date.
