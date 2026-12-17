---
titre: "CF Croquis 06 : page relais, page introuvable, lecteur de notes sans JavaScript"
type: croquis
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-16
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
- elle est gardée sans limite de durée, sauf si une autre note prend un jour cette adresse : la copie de cette note la remplace (hypothèse H66) ;
- une ancienne adresse anglaise conduit à la nouvelle adresse anglaise si la traduction existe encore, sinon à la nouvelle adresse française (hypothèse H67) ;
- une note qui quitte le périmètre sans quitter le dépôt public n'a pas de page relais : son ancienne adresse mène à la page introuvable. Une page relais conduirait au lecteur de notes, qui n'affiche rien sans JavaScript (hypothèse H75).

## B. La page introuvable

L'hébergeur la sert, avec la réponse « introuvable », pour toute adresse du site qui ne mène à rien : celle d'une note retirée (scénario 16), ou une adresse anglaise qui n'existe pas (scénario 10). Elle est écrite une fois, à la main (scénario 19, étape 5).

Elle ne sait pas quelle langue attendait le visiteur : elle est écrite dans les deux.

| Zone | Texte exact | Ce qui se passe |
| --- | --- | --- |
| Français | « **Page introuvable** », puis « Cette adresse ne mène à aucune page du site. Si vous cherchiez une note, son auteur l'a peut-être retirée ou renommée. » | |
| Liens français | « Sommaire des cours », « Sommaire des projets », « Accueil » | Mènent aux deux sommaires français et à la page d'accueil |
| Anglais | "**Page not found**", puis "This address does not lead to any page of this site. If you were looking for a note, its author may have withdrawn or renamed it." | |
| Liens anglais | "Courses (in French)", "Projects (in French)", "Home" | Sans JavaScript, ils mènent aux sommaires français : un sommaire anglais n'existe que s'il y a une traduction. Avec JavaScript, la page lit le registre des copies ; si le sommaire anglais existe, le lien y mène et perd sa mention (hypothèse H69) |

Elle ne cite jamais la note que le visiteur cherchait : elle ne la connaît pas, et le titre d'une note retirée n'a plus à être montré.

Ses liens nomment les deux dossiers du périmètre : elle est écrite à la main. Si le périmètre change, comme au scénario 21, elle est à retoucher à la main elle aussi ; les pages relais des anciens sommaires évitent, en attendant, que ses liens ne mènent à rien.

## C. Le lecteur de notes ouvert sans JavaScript

C'est la page du lecteur de notes d'aujourd'hui, `notes.html`, quand rien ne s'y exécute (scénario 3). Aujourd'hui, elle renvoie à GitHub.

| Zone | Texte exact | Ce qui se passe |
| --- | --- | --- |
| Français | « Cette page a besoin de JavaScript pour afficher une note. Les cours et les projets se lisent sans JavaScript : **sommaire des cours**, **sommaire des projets**. Les autres notes se lisent sur GitHub. » | Les deux sommaires sont des liens. « sur GitHub » mène au dépôt public |
| Anglais | "This page needs JavaScript to display a note. Courses and projects can be read without JavaScript: **courses index**, **projects index** (both in French). The other notes can be read on GitHub." | Les liens mènent aux sommaires français (hypothèse H69) |

La page ne peut pas dire quelle note était demandée : sans JavaScript, elle ne sait pas lire sa propre adresse.

Le message que la page d'accueil affiche sans JavaScript reçoit les deux mêmes liens (scénario 19, étape 6, hypothèse H71).

Avec JavaScript, il n'y a rien à dessiner : le lecteur de notes comprend la demande comme aujourd'hui, consulte le registre des copies et conduit d'office à la copie froide, en gardant la partie visée (scénario 3, étapes 6 et 7, hypothèse H28).

## Scénarios

3 (étapes 2 à 4), 10 (étape 6), 16 (étapes 7 et 8), 17 (étapes 7 à 9), 19 (étapes 5 et 6), 21 (étape 8).
