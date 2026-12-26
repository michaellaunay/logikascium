---
titre: "CF Décision D01 : une note, une adresse"
type: decision
numero: 1
statut_decision: proposee
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-26
metadata_verifiees: false
---
# D01 : une note, une adresse

**Statut** : proposée. **Fonde** : scénarios 1, 4, 5, 6, 20 ; hypothèses H14, H15 ★, H28 ★, H48, H74, H77, H90, H128, H130, H137, H138, H145 ; réponses Q3, Q4, Q9, Q10, Q13, Q23, Q36, Q39 et Q40.

## Contexte

Le brief pose deux exigences qui tirent en sens contraire : un texte déjà écrit dans la page, pour les robots et les navigateurs sans JavaScript ; et la note du jour, pour le visiteur dont le navigateur le permet (réponse Q3). Le lecteur de notes d'aujourd'hui ne sait faire que la seconde.

Le 22 décembre 2026, le porteur du projet a tranché les deux étoiles de cette fiche ([journal](../elicitation/journal.md), entrée 17). Un ancien lien vers le lecteur conduit d'office à la copie, puisque la copie s'affiche puis se vérifie : « c'est le but du cache », dit sa réponse Q13 (H28, acceptée). Et le bandeau ne disparaît pas, mais il change de sujet après un remplacement : il donne la source de la note et ses dates, sans plus parler de la copie (réponse Q10 ; H15, rejetée sur ce point). Le 23 décembre 2026, il a retenu pour les autres textes du bandeau la rédaction courte que la contre-lecture proposait (réponse Q23 ; H14, rejetée ; H138, pour les textes que cette rédaction ne donnait pas). Le 26 décembre 2026, il a changé les premiers mots de la phrase qui donne la source, et l'a étendue à la copie que la vérification trouve identique à l'original (réponses Q39 et Q40 ; H130, H131) : après une vérification réussie, le bandeau ne parle plus de copie.

## Décision proposée

**Chaque note du périmètre a une page, et une seule. Cette page est sa copie froide ; quand JavaScript fonctionne, c'est la même page qui se vérifie et se remplace.**

- La copie froide est un fichier HTML complet, servi tel quel par l'hébergeur : le titre, le bandeau de copie, la fiche de la note, la table des matières et le texte y sont écrits.
- Elle charge le lecteur de notes. S'il s'exécute, il fait la vérification, change le texte du bandeau et, s'il le faut, fait le remplacement ([D06](D06-verification-et-remplacement.md)). S'il ne s'exécute pas, la page reste ce qu'elle est.
- L'adresse ne change jamais au cours de la visite.
- **Une exception à « chaque note a une page », voulue** : quand plusieurs notes donnent la même adresse, une seule a cette page. Les autres n'en ont pas, dans aucune des deux langues, tant qu'elles gardent ce nom (H137, réponse Q21 ; [D02](D02-adresses.md)).
- L'ancienne adresse d'une note dans le lecteur (`notes.html?note=…`) conduit d'office à cette page ([D10](D10-anciennes-adresses.md)).
- Tant qu'une note publique n'a pas encore sa page, son adresse ne reste pas sans suite quand JavaScript fonctionne : la page introuvable cherche la note et conduit au lecteur de notes, qui l'affiche (réponses Q9 et Q36, H128, [D10](D10-anciennes-adresses.md)). Le porteur du projet l'a redit le 25 décembre 2026 : la copie est là pour accélérer, et non pour tenir la place de l'affichage des notes publiques ; sans copie, la note s'affiche comme avant. Avec la note qu'une autre prive de son adresse (H137), c'est le seul cas où le lecteur affiche encore une note du périmètre.

Ce que contient une copie froide, de haut en bas :

| Partie | Rôle |
| --- | --- |
| Déclarations de l'en-tête HTML | Titre, description, langue, adresse de référence, autre langue, données destinées aux moteurs de recherche ([D07](D07-moteurs-de-recherche.md)) |
| En-tête du site, fil d'Ariane | Les mêmes que ceux du lecteur de notes |
| Bandeau de copie | [Croquis 02](../analyse/croquis/02-bandeau.md) |
| Avis de traduction | Sur une copie anglaise seulement ([D08](D08-anglais.md)) |
| Titre, fiche de la note, table des matières, texte | [Croquis 01](../analyse/croquis/01-copie-froide.md) |
| Pied de page | Date de copie, lien vers l'original, sommaire, licence. Après un remplacement, la date de copie en est retirée (H130) ; sur une copie trouvée identique à l'original, elle y reste, et c'est le seul endroit où la page la donne encore (H145) |
| Ce que la copie a retenu | Le chemin et l'identifiant de sa note, les empreintes, la façon dont ses liens ont été résolus : de quoi faire la vérification ([D06](D06-verification-et-remplacement.md)) |
| Appel du lecteur de notes | Chargé après le texte, pour ne pas retarder la lecture. Tant qu'il ne s'exécute pas, la page ne demande rien à un autre service que l'hébergeur : ses caractères et ses feuilles de style viennent du site (H77) |

## Options écartées

| Option | Pourquoi |
| --- | --- |
| Deux pages par note : une page figée, et le lecteur de notes à côté | Deux adresses pour un même texte. Un moteur de recherche doit en choisir une, et les liens déjà diffusés continuent de pointer vers celle qu'il ne lit pas |
| Reconnaître les robots, et leur servir une page que les visiteurs ne voient pas | C'est montrer une chose au robot et une autre au visiteur : ce que les moteurs de recherche sanctionnent. L'hébergeur ne sait d'ailleurs pas le faire |
| Le lecteur seul, en comptant sur le fait que Google exécute JavaScript | C'est la situation actuelle : les notes ne sont pas proposées. Les autres moteurs et la plupart des robots n'exécutent rien, et un visiteur sans JavaScript ne lit rien |
| Un service qui fabrique la page à la demande | L'hébergeur ne sert que des fichiers (constat C12). Changer d'hébergeur est hors périmètre |

## Conséquences

- Le visiteur avec JavaScript voit d'abord la copie, puis, une ou deux secondes après, la note du jour si elle a changé. Le texte peut donc changer sous ses yeux : c'est pourquoi la page garde sa place. Le bandeau change de texte au même moment. Depuis la réponse Q10, il ne dit plus en toutes lettres que le texte vient d'être remplacé : il donne la source de la note et le jour de sa mise à jour, et c'est à ce changement que le visiteur le voit (H130). Depuis la réponse Q40, il donne la même phrase quand rien n'a changé : le visiteur ne lit plus, dans le bandeau, laquelle des deux choses s'est produite ; la date de mise à jour, qui est alors celle que la fiche portait déjà, et le pied de page, qui garde alors la date de copie, sont seuls à le dire (H145).
- Un robot qui exécute JavaScript voit ce que voit un visiteur : la copie, puis la note à jour si elle a changé (H74). Les deux sont la même note à des dates différentes, sous la même adresse et le même titre ; rien n'est fait pour le reconnaître. S'il n'obtient pas de réponse de GitHub, il lit la copie sous le bandeau qui dit qu'elle n'a pas pu être vérifiée. S'il en obtient une, il lit la phrase qui donne la source de la note : c'est à lui aussi que le porteur du projet la destine (réponse Q39 ; [D07](D07-moteurs-de-recherche.md)).
- Le lecteur de notes devient un programme à deux usages : afficher une note hors périmètre comme aujourd'hui, et accompagner une copie froide. Il garde le premier pour une note du périmètre dont la copie manque (H128).

## Ce qui la ferait changer

- La réponse Q3, si le porteur du projet préférait que la page ne change jamais d'elle-même et propose seulement un lien « lire la version du jour ». Le bandeau n'aurait alors que deux textes, et D06 se réduirait à une vérification.
