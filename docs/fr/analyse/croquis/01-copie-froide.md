---
titre: "CF Croquis 01 : copie froide sans JavaScript"
type: croquis
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-26
metadata_verifiees: false
---
# Croquis 01 : une copie froide, sans JavaScript

![Croquis de la copie froide du cours « Docker », lue sans JavaScript](01-copie-froide.svg)

Source du dessin : [01-copie-froide.excalidraw.md](01-copie-froide.excalidraw.md). L'image est refaite par `make croquis`.

## Ce que montre l'écran

La copie froide du cours « Docker », à l'adresse `/note/fr/cours/docker.html`, telle que la lisent Inès (scénarios 1 et 2) et un robot qui n'exécute rien (scénario 4).

C'est un écran composé. Il réunit sur une page ce que les scénarios 1 et 2 montrent sur quatre notes : une image, un dessin, un diagramme, un lien vers un dessin trop lourd, un lien mort. Aucune note du périmètre ne montre d'image aujourd'hui (hypothèse H06) : la zone 9 dessine une règle qui n'a encore rien à poser.

La présentation est celle du lecteur de notes d'aujourd'hui : même en-tête, mêmes caractères, mêmes couleurs. Sur un petit écran, tout se range en une colonne et le bandeau reste en tête (hypothèse H48). Tout ce que la page affiche vient du site : tant que JavaScript ne s'exécute pas, elle ne demande rien à un autre service (hypothèse H77).

## Zones

| N° | Zone | Texte exact | Ce qui se passe |
| --- | --- | --- | --- |
| 1 | En-tête du site | « Accueil », « Prestation », « Notes », « Contact » : ceux du lecteur de notes. À droite, « English » quand la copie anglaise existe | « Notes » mène au sommaire général, `/note/fr/`, et non au lecteur de notes, qui n'affiche rien sans JavaScript. « English » mène à la copie anglaise de la même note (scénario 9). Une note sans traduction n'a ni ce lien ni aucune mention en anglais (hypothèse H88) |
| 2 | Fil d'Ariane | « Notes > Cours > Docker » | Chaque niveau est un lien vers son sommaire, sauf le dernier (hypothèse H84). Pour une note rangée plus bas : « Notes > Projets > Kunereti > Analyse > … » |
| 3 | Bandeau de copie | « **Copie du 1er décembre 2026.** Elle peut être périmée. La source de cette note est sur mon dépôt GitHub : `https://github.com/michaellaunay/NotesPubliques/blob/master/cours/Docker.md`. » | L'adresse est un lien, qui mène à la note sur GitHub : avec la phrase que le porteur du projet a donnée, elle a pris la place du lien de cinq mots le 26 décembre 2026 (réponses Q39 et Q41, hypothèses H145 et H146). Le début est celui de la rédaction courte, retenue le 23 décembre 2026 (réponse Q23, hypothèse H138). La phrase n'a pas les dates de la note, que la page n'a pas encore pu vérifier : la fiche, zone 5, les donne. Sur un téléphone, l'adresse se coupe, et le bandeau prend de cinq à huit lignes ([croquis 02](02-bandeau.md)). Le bandeau ne disparaît jamais. Le jour est celui où cette copie a été écrite : une copie retrouvée identique à la publication suivante garde le sien (scénario 12, étape 6). Le bandeau est marqué pour ne pas servir d'extrait à un moteur de recherche. Avec JavaScript, son texte change, comme le dit le même croquis |
| 4 | Titre | Le titre de la note : « Docker » | C'est aussi le titre que la page déclare aux moteurs de recherche. La copie d'un dessin sans titre prend pour titre le nom de son fichier (hypothèse H76) |
| 5 | Fiche de la note | Le résumé, puis « Type », « Statut », « Niveau », « Langue », « Créée le », « Modifiée le » ; « Vérifiée le » et « Support » quand l'en-tête les porte ; les thèmes ; « Source : » quand la note en cite une : comme aujourd'hui. S'y ajoutent « Auteur : » et « Licence : » | Les valeurs sont celles de l'en-tête, telles quelles (« intermediaire » y est écrit sans accent). Un brouillon que l'auteur a voulu publier y porte « brouillon » à la ligne « Statut » : rien d'autre ne le marque dans la page ; le compte rendu de la mise à jour, lui, nomme la note (hypothèse H140, réponse Q35 ; [besoin](../../elicitation/besoin.md), question 48). Les dates sont écrites en clair, de la même façon sur tous les postes (hypothèse H79) : le lecteur de notes les affiche aujourd'hui sous une forme brute. La licence est celle que porte l'en-tête ; à défaut, celle du dépôt public, CC BY-SA 4.0 (hypothèse H43). Son nom mène au texte de la licence |
| 6 | Table des matières | « Table des matières », puis les titres de parties | Chaque titre mène à sa partie, dans la page. Le lecteur de notes l'intitule aujourd'hui « Sommaire » : ce mot désigne désormais la liste d'un dossier (hypothèse H90) |
| 7 | Texte et liens | Le texte de la note | Un lien vers une note qui a une copie froide mène à cette copie (scénario 1, étape 7) |
| 8 | Bloc de code | Le code, tel que l'auteur l'a écrit | Lisible, sans couleurs (hypothèse H07). Avec JavaScript, le lecteur de notes le met en couleurs, une fois cette fonction réparée (hypothèse H78) |
| 9 | Image, dessin | Aucun libellé | L'image est servie par le site, pas par GitHub. Le dessin est tracé dans la page, en SVG, que le navigateur affiche sans JavaScript : il n'est jamais donné en texte (réponse Q38, hypothèse H133). Il s'adapte à sa largeur, sans limite de hauteur, et porte un texte de remplacement fait de son nom et des textes qu'il contient (hypothèse H50). Il est un lien : vers la copie du dessin s'il en a une, sinon vers le dessin seul, tracé à sa taille réelle (hypothèse H76) |
| 10 | Diagramme | « **Diagramme** : son tracé demande JavaScript. En voici le texte. », puis le texte du diagramme dans un bloc de code | La mention est marquée, comme le bandeau, pour ne pas servir d'extrait. Avec JavaScript, elle disparaît et le diagramme est tracé à la place de son texte |
| 11 | Liens particuliers | « Crash github et publication de clé » ; « CoursInformatique (dessin, 4,1 Mo) » ; « Tests » en grisé, avec l'info-bulle « note non publiée » | Le premier vise une note publique hors périmètre : il mène à cette note sur GitHub (hypothèse H31). Le deuxième mène à un dessin trop lourd pour la page, tracé dans un fichier à part (hypothèse H05). Le troisième est un lien mort : il ne se clique pas |
| 12 | Pied de page | « Copie du 1er décembre 2026 · Original sur GitHub · Sommaire des cours · Licence CC BY-SA 4.0 » | Rappelle le jour de la copie au bas d'une longue page. « Original sur GitHub » mène au même endroit que l'adresse du bandeau. Le pied de page est marqué comme le bandeau. Avec JavaScript, après un remplacement, « Copie du 1er décembre 2026 » en est retiré : la page ne montre plus la copie (réponse Q10, hypothèse H130). Sur une copie trouvée identique à l'original, il y reste, comme dans le bandeau (réponse Q41, hypothèse H146) |

## Quand quelque chose manque

Quatre de ces cas existent déjà dans le lecteur de notes. La copie froide affiche les mêmes mentions, au même endroit, puisque c'est le même programme qui met la note en forme ([décision D03](../../decisions/D03-un-seul-programme-de-mise-en-forme.md)). Le premier est nouveau.

| Cas | Ce que la page affiche |
| --- | --- |
| La note montre une image dont le fichier manque | Le texte de remplacement de l'image, suivi de « (image introuvable) » (hypothèse H06). C'est le cas, aujourd'hui, de la seule image qu'une note du périmètre veut montrer |
| La note inclut un dessin que le dépôt public ne contient pas | « (dessin introuvable : nom du dessin) » |
| La note inclut un dessin qui ne se lit pas | « Dessin illisible : », suivi de la raison |
| La note inclut une note qui n'est pas publique | « (note non publiée : nom de la note) » : le texte de cette note n'apparaît nulle part |
| La note cite une note qui n'est pas publique | Le lien mort de la zone 11 |

Deux cas ne donnent aucune page :

- la note entière ne peut pas être mise en forme : sa copie précédente est gardée, et le compte rendu le dit ([croquis 05](05-compte-rendu.md), hypothèse H63). Si cette copie montrait une note qui n'est plus publique, elle est supprimée (hypothèse H94) ;
- l'en-tête de la note manque ou ne se lit pas : la note est écartée, aucune copie n'en est faite, et le compte rendu la nomme (hypothèse H81, scénario 22).

## La copie d'un dessin

Un dessin qui porte un en-tête a sa propre copie (scénario 2, étapes 2 et 7). Elle reprend cet écran : en-tête, fil d'Ariane, bandeau, titre, fiche, puis le dessin seul, sur toute la largeur de la page. Le dessin y est un lien vers le fichier où il est tracé à sa taille réelle : c'est le navigateur qui permet alors de l'agrandir, sans JavaScript (hypothèse H76).

## Scénarios

1 (étapes 3 à 10), 2 (toutes), 4 (étapes 3 à 7).
