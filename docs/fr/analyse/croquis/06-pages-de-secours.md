---
titre: "CF Croquis 06 : page relais, page introuvable, lecteur de notes sans JavaScript"
type: croquis
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-26
metadata_verifiees: false
---
# Croquis 06 : les trois pages de secours

![Croquis de la page relais, de la page introuvable et du lecteur de notes sans JavaScript](06-pages-de-secours.svg)

Source du dessin : [06-pages-de-secours.excalidraw.md](06-pages-de-secours.excalidraw.md). L'image est refaite par `make croquis`.

## Ce que montre l'écran

Trois petites pages que l'on ne cherche pas, et sur lesquelles on arrive quand une adresse ne mène plus où elle menait.

## A. La page relais

Elle se trouve à l'ancienne adresse d'une note renommée ou déplacée (scénario 17), ou à celle du sommaire d'un dossier renommé (scénario 21). Elle est écrite par la mise à jour des copies.

| Zone | Texte exact | Ce qui se passe |
| --- | --- | --- |
| Texte, pour une note | « Cette note a changé d'adresse : **Référencement naturel**. » En anglais, pour une copie anglaise : "This note has moved: **…**." | Le titre de la note est un lien vers la nouvelle adresse |
| Texte, pour un sommaire | « Ce dossier a changé d'adresse : **chantiers**. » En anglais : "This folder has moved: **…**." | Le nom du dossier est un lien vers son nouveau sommaire (hypothèse H84) |
| Rien d'autre | | La page conduit d'office à la nouvelle adresse, que JavaScript fonctionne ou non. Elle déclare la nouvelle adresse comme adresse de référence. Elle n'est pas dans le plan du site |

Quatre règles la complètent :

- après plusieurs renommages, chaque page relais conduit directement à l'adresse du jour (scénario 17, étape 9, hypothèse H66) ;
- elle est gardée sans limite de durée, sauf si une autre note prend un jour cette adresse, dans l'une ou l'autre langue : la page relais est alors supprimée dans les deux, et la copie de cette note la remplace là où elle en a une. La reprise est définitive : si cette autre note s'en va à son tour, l'adresse ne revient pas à la première (hypothèses H66 et H142 ; [besoin](../../elicitation/besoin.md), question 50) ;
- une ancienne adresse anglaise conduit à la nouvelle adresse anglaise si la traduction existe encore, sinon à la nouvelle adresse française (hypothèse H67), et seulement tant qu'aucune autre note ne tient l'ancienne adresse française (hypothèse H142) ;
- une note qui quitte le périmètre sans quitter le dépôt public n'a pas de page relais : son ancienne adresse mène à la page introuvable. Une page relais conduirait au lecteur de notes, qui n'affiche rien sans JavaScript (hypothèse H75).

## B. La page introuvable

L'hébergeur la sert, avec la réponse « introuvable », pour toute adresse du site qui ne mène à rien : celle d'une note retirée (scénario 16), une adresse anglaise qui n'existe pas (scénario 10), ou celle d'une note publique dont la copie n'est pas encore servie (scénario 23). Elle est écrite une fois, à la main (scénario 19, étape 5).

Elle ne sait pas quelle langue attendait le visiteur : elle est écrite dans les deux.

Sans JavaScript, elle n'est que ce texte. Avec JavaScript, elle fait une chose de plus depuis la réponse Q9 du porteur du projet : pour une adresse de la forme de celle d'une copie, elle cherche la note avant de dire qu'il n'y a rien (hypothèse H128). Le porteur du projet l'a confirmé le 25 décembre 2026 : une note publique dont le site n'a pas la copie s'affiche comme avant les copies froides (réponse Q36). Le tableau qui suit donne son texte ; celui d'après, cette recherche.

| Zone | Texte exact | Ce qui se passe |
| --- | --- | --- |
| Français | « **Page introuvable** », puis « Cette adresse ne mène à aucune page du site. Si vous cherchiez une note, son auteur l'a peut-être retirée ou renommée. » | |
| Liens français | « Sommaire des cours », « Sommaire des projets », « Accueil » | Mènent aux deux sommaires français et à la page d'accueil |
| Anglais | "**Page not found**", puis "This address does not lead to any page of this site. If you were looking for a note, its author may have withdrawn or renamed it." | |
| Liens anglais | "Courses (in French)", "Projects (in French)", "Home" | Sans JavaScript, ils mènent aux sommaires français : un sommaire anglais n'existe que s'il y a une traduction. Avec JavaScript, la page lit le registre des copies ; si le sommaire anglais existe, le lien y mène et perd sa mention (hypothèse H69) |

### Quand l'adresse est celle d'une note qui n'a pas encore sa copie

Une adresse a la forme de celle d'une copie quand elle s'écrit `/note/`, une langue, des dossiers, puis un nom en `.html`. Pour toute autre adresse, celle d'un sommaire comprise, la page ne cherche rien.

| Étape | Ce que fait la page, avec JavaScript | Ce que lit le visiteur |
| --- | --- | --- |
| 1 | Elle reconnaît la forme de l'adresse | « Recherche de la note… », et en anglais "Looking for the note…", à la place du texte de la page introuvable |
| 2 | Elle demande à GitHub la liste des fichiers du dépôt public, comme le fait la vérification d'une copie. Elle en retire les chemins qui passent par un dossier `brouillons`, puis y cherche la note française dont le chemin donne cette adresse par la règle des adresses ([décision D02](../../decisions/D02-adresses.md)), que l'adresse soit française ou anglaise. Quand plusieurs notes la donnent, elle les prend dans l'ordre de leurs chemins, comparés en entier, octet par octet (hypothèse H137) | Le même texte, huit secondes au plus |
| 3 | Elle lit l'en-tête de cette note et lui applique le garde-fou de publication. Si elle ne passe pas et qu'une autre donne la même adresse, elle lit l'en-tête de la suivante : c'est une lecture de plus par note essayée. **Pour une adresse anglaise**, elle lit ensuite l'en-tête de la traduction de la note retenue, au même chemin sous `locale/en/`, et vérifie qu'elle désigne cette note et déclare la langue de son dossier (hypothèse H102). Si cette traduction manque ou ne passe pas, elle n'en essaie aucune autre : la traduction d'une autre note n'a pas cette adresse | Le même texte |
| 4 | La note passe : la page conduit au lecteur de notes, en gardant la partie visée et en prenant la place de sa propre entrée dans l'historique du navigateur. Elle lui remet le chemin exact du fichier, la langue, l'identifiant lu, le nom de la publication, et le fait que la copie manque | Le lecteur de notes écrit « Chargement… », son message d'aujourd'hui, vérifie de nouveau, puis affiche la note, lue sur GitHub et mise en forme dans le navigateur (réponse Q36). La barre d'adresse montre l'adresse du lecteur |
| 4 bis | Aucune note ne donne cette adresse ; aucune de celles qui la donnent ne passe le garde-fou ; pour une adresse anglaise, la traduction de la note retenue manque ou ne passe pas ; GitHub n'a pas répondu en huit secondes, ou a refusé | Le texte de la page introuvable, tel qu'il est écrit plus haut. Rien n'est nommé |

Cette recherche n'est pas dessinée : à l'écran, c'est une ligne de texte à la place de celui de la page.

Jusqu'au 23 décembre 2026, une adresse que deux fichiers donnent laissait la page introuvable telle quelle : elle ne choisissait pas. Le porteur du projet ayant demandé de ne plus s'arrêter à ce cas (réponse Q21), la page retient la note que la mise à jour des copies retient elle-même : la première, dans l'ordre des chemins, que le garde-fou accepte (hypothèse H137 ; [besoin](../../elicitation/besoin.md), question 39). Depuis le 24 décembre 2026, elle part de la note française dans les deux langues : la rédaction d'avant cherchait une adresse anglaise parmi les traductions, et pouvait conduire à celle d'une autre note quand celle de la note retenue manquait (onzième contre-lecture).

Le lecteur de notes qui arrive ainsi affiche la note lui-même : il ne reconduit pas à l'adresse de la copie, même si le registre des copies en annonce une que l'hébergeur ne sert pas encore. Sans cela, le visiteur tournerait entre les deux pages. Il ne cherche rien d'autre que ce que la page lui a remis, et le cherche dans la publication du moment : il demande à GitHub où en est le dépôt public, garde la liste remise si c'est la même publication, prend celle du moment sinon, et y lit le fichier à ce chemin exact, sans repli par nom, seulement s'il porte l'identifiant annoncé et passe le garde-fou. S'il refuse, ou si GitHub ne répond pas, son message ne nomme rien : ni titre, ni fil d'Ariane tiré du chemin. L'adresse qu'il garde à l'écran porte ce que la page a vérifié : rechargée après un changement de publication, elle conduit à la copie de cette note si le registre la connaît, jamais à une note du même nom (hypothèse H128, dixième contre-lecture).

Une adresse anglaise n'est cherchée qu'une fois le lot 9 livré : avant lui, la page garde son texte (hypothèse H104). Et la page n'est pas servie quand un fichier répond encore à l'adresse : l'ancienne copie d'une note retirée, dont une autre note a pris le chemin, est masquée par sa propre vérification, sans que rien conduise à la nouvelle ([décision D10](../../decisions/D10-anciennes-adresses.md)).

L'hébergeur a répondu « introuvable » avant que la page cherche : un moteur de recherche ne retient pas cette adresse, et elle n'est pas dans le plan du site. La note y entre avec sa copie, à la mise à jour suivante.

Que la note cherchée existe ou non, la page ne la cite jamais : le titre d'une note retirée n'a plus à être montré, et le nom d'un fichier que le garde-fou refuse ne s'écrit ni dans la page, ni dans une adresse que le site fabrique. Ce que le visiteur a tapé reste dans sa barre d'adresse : la page n'y peut rien.

Ses liens nomment les deux dossiers du périmètre : elle est écrite à la main. Si le périmètre change, comme au scénario 21, elle est à retoucher à la main elle aussi ; les pages relais des anciens sommaires évitent, en attendant, que ses liens ne mènent à rien.

## C. Le lecteur de notes ouvert sans JavaScript

C'est la page du lecteur de notes d'aujourd'hui, `notes.html`, quand rien ne s'y exécute (scénario 3). Aujourd'hui, elle renvoie à GitHub.

| Zone | Texte exact | Ce qui se passe |
| --- | --- | --- |
| Français | « Cette page a besoin de JavaScript pour afficher une note. Les cours et les projets se lisent sans JavaScript : **sommaire des cours**, **sommaire des projets**. Les autres notes se lisent sur GitHub. » | Les deux sommaires sont des liens. « sur GitHub » mène au dépôt public |
| Anglais | "This page needs JavaScript to display a note. Courses and projects can be read without JavaScript: **courses index**, **projects index** (both in French). The other notes can be read on GitHub." | Les liens mènent aux sommaires français (hypothèse H69) |

La page ne peut pas dire quelle note était demandée : sans JavaScript, elle ne sait pas lire sa propre adresse.

Le message que la page d'accueil affiche sans JavaScript reçoit les deux mêmes liens (scénario 19, étape 6, hypothèse H71).

Avec JavaScript, il n'y a rien à dessiner : le lecteur de notes comprend la demande comme aujourd'hui, consulte le registre des copies et conduit d'office à la copie froide, en gardant la partie visée (scénario 3, étapes 6 et 7, hypothèse H28, acceptée par la réponse Q13 sous une réserve que la question 35 du besoin expose). Il ne le fait pas quand il vient de la page introuvable : la copie manque, et c'est lui qui affiche la note (hypothèse H128).

## Scénarios

3 (étapes 2 à 4), 10 (étape 6), 16 (étapes 7 et 8), 17 (étapes 7 à 9), 19 (étapes 5 et 6), 21 (étape 8), 23 (étapes 2 à 5).
