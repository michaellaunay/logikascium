---
titre: "CF Contrôles : ce que les tableaux ont montré"
type: controle
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-21
metadata_verifiees: false
---
# Contrôles : ce que les tableaux ont montré, et ce qui en a été fait

Les fichiers [suivi.md](suivi.md) et [crud.md](crud.md) sont fabriqués par un programme : ils ne s'éditent pas, et ils ne gardent pas la trace de leurs versions passées. Ce fichier-ci est écrit à la main. Il consigne ce que chaque passage a montré et ce qui en a été fait ; quand rien n'a été fait, il le dit.

Tout ce qui suit s'est passé le 16 décembre 2026, dans l'ordre, sauf les passages qui portent la date du 17, du 18, du 19, du 20 ou du 21 : ils suivent les six contre-lectures d'un autre modèle, dont deux le 19. **Rien de ce qui suit n'a été relu par le porteur du projet** : la section 6 dit ce qu'il lui reste à faire.

La première version de ce fichier affirmait « une action pour chaque anomalie ». C'était faux, et la [contre-lecture](../contre-lecture/README.md) l'a montré : la section 1 dit où.

## Où en sont les contrôles

| Contrôle | Dernier résultat |
| --- | --- |
| `make suivi` | 67 termes, 22 scénarios. Aucun terme inemployé. Aucun mot fréquent absent du glossaire |
| `make crud` | 18 objets, 22 scénarios. Aucune alerte, aucune erreur. À relire : 29 citations par un mot voisin, 49 mentions sans lettre, 13 données qu'aucun scénario ne demande |
| `make croquis` | 6 croquis, 393 textes, dont 77 hors de tout cadre. Aucun débordement |
| `make verifier` | 124 fichiers, 124 hypothèses, 12 décisions, 22 scénarios, 64 essais. Aucune faute. Depuis le 21 décembre 2026, le Markdown est lu par un lecteur de Markdown, et jugé sur ce qu'il affiche. Vingt-huit de ces fichiers sont la documentation du [lecteur de notes](../lecteur/README.md), entrée au dépôt le 19 décembre 2026 : le vérificateur les lit, cette spécification ne les décrit pas |
| `make eprouver` | La spécification intacte passe ; quatre-vingt-dix-huit spécifications faussées exprès sont refusées, chacune pour la faute qu'on y a mise, par le vérificateur ou par le contrôle des ordres de passage |
| `make ordres` | Les vingt-huit nombres du tableau de la [décision D04](../decisions/D04-mise-a-jour-a-la-publication.md) sont ceux que donne le modèle, sous les mêmes règles et les mêmes titres |

## 1. Tableau de suivi glossaire × scénarios

### Premier passage : 54 termes, 18 scénarios

Aucun terme du glossaire n'était inemployé. Le tableau a montré autre chose.

| Anomalie | Action | Résultat |
| --- | --- | --- |
| « Diagramme » employé dans 18 scénarios sur 18. Douze mots en tête de la liste des mots manquants, tous présents partout : « acteurs », « prérequis », « étapes », « séquence », « mermaid »… | **Corriger le programme.** Ce sont les mots du gabarit des scénarios, les mêmes dans chaque fichier. Les titres et la ligne finale ne sont plus lus | « Diagramme » : 2 scénarios. C'est le même piège que le mot-clé `participant` des diagrammes |
| Le verbe « vérifier » compté pour le terme **Vérification** dans les scénarios 12, 14 et 18, où c'est le générateur qui vérifie le garde-fou, et dans le scénario 11, où c'est Sarah qui vérifie une phrase | **Reformuler.** « Vérification » est ce que fait la page, et rien d'autre. Le générateur « applique » le garde-fou ; Sarah « relit » | Le terme n'est plus compté que là où la page vérifie |
| Le verbe « retirer » compté pour **Retrait** quand le générateur retire une ligne d'un sommaire (scénarios 8, 14, 16) | **Reformuler.** L'auteur retire une note ; le générateur « enlève » une ligne | Un mot, un sens |
| Le verbe « remplacer » compté pour **Remplacement** quand un moteur de recherche remplace une adresse par une autre (scénario 17) | **Reformuler** : le moteur « oublie l'ancienne au profit de la nouvelle » | « Remplacement » n'est plus employé qu'au scénario 6 |
| « cours » (14 scénarios), « lien » (14), « site » (14), « envoi » et « envoie » (5 et 7) absents du glossaire | **Ajouter cinq entrées** pour ces quatre mots : Cours, Lien, Site, Envoi, et Projet, pour que chacun des deux dossiers du périmètre ait son terme. « Lien » porte une vraie règle : où mène un lien selon que la note visée a une copie, est hors périmètre ou n'est pas publique | 59 termes |
| « Dessin » employé dans un seul scénario | **Compléter le scénario 2.** L'hypothèse H02 donne une copie aux dessins qui portent un en-tête, et aucun scénario ne le montrait. Étape 7 ajoutée : la carte des cours | La règle est jouée |
| « page », « texte », « navigateur », « commande », les mois, les prénoms… : 70 mots présents dans quatre scénarios ou plus | **Ne rien faire**, et l'écrire : ces mots sont rangés dans [mots-courants.txt](mots-courants.txt), chacun dans un groupe qui dit pourquoi. S'il prend un sens précis, un mot sort de ce fichier et entre au glossaire | Liste des mots manquants : vide, ce jour-là |

### Deuxième passage, après l'ajout du scénario 19 : 62 termes, 19 scénarios

| Anomalie | Action | Résultat |
| --- | --- | --- |
| « en-tête », « enregistre », « déclare » présents dans quatre scénarios | **Ajouter trois entrées** : En-tête, Enregistrement, Déclaration | 62 termes |
| « Déclarer » employé dans deux sens : ce qu'une page déclare d'elle-même, et le fait de déclarer le site à un moteur de recherche | **Reformuler** : l'auteur « soumet » le site ; une page « déclare » | Scénario 19, hypothèse H42 |
| Dix mots courants de plus | **Ne rien faire** : ajoutés à `mots-courants.txt` | 80 mots courants |
| **« index » et « renvoie » : présents dans quatre scénarios, absents du glossaire** | **Rien, à tort.** Le tableau les listait, et ce fichier disait la liste vide. « Index » était de surcroît le mot que le glossaire écarte au profit de « sommaire » | Relevé par la contre-lecture ; corrigé au troisième passage |

### Troisième passage, après la contre-lecture : 66 termes, 22 scénarios

Les vingt-deux scénarios ont été repris, et trois ont été ajoutés (20, 21, 22). Le premier tableau refait donnait 65 termes et **44 mots fréquents absents du glossaire**.

| Anomalie | Action | Résultat |
| --- | --- | --- |
| « index » employé dans quatre scénarios, alors que le glossaire demande d'éviter le mot. Il n'y désignait pas un sommaire, mais la note que le coffre fabrique pour lister un dossier | **Nommer la chose.** Les quatre phrases disent « note d'index » | **Note d'index** entre au glossaire |
| « modèle », « HTTPS », « mise en service » : employés avec un sens précis, sans entrée | **Ajouter trois entrées** : Modèle de page, HTTPS, Mise en service | 66 termes, avec la précédente |
| Le scénario 12 comptait pour **Projet** à cause de « comme avant ce projet » ; « Il copie les images » comptait pour **Copie froide** | **Reformuler** les deux phrases | Relevé par la contre-lecture |
| Les 44 mots fréquents : pour la plupart, des mots ordinaires que la réécriture a multipliés | **Trier un par un.** Ceux qui portaient une règle ont été reformulés avec un terme du glossaire ; les autres sont rangés dans `mots-courants.txt`, chacun dans son groupe | 121 mots courants. Liste des mots manquants : vide |
| **Projet** compté dans les scénarios 16 et 20 pour « hors de ce projet » et « n'est pas dans ce projet », où le mot désigne ce travail et non une note du dossier `projets` | **Reformuler** : « que cette spécification ne couvre pas », « sort de cette spécification ». Trouvé en recomptant le terme à la main (voir plus bas) | Projet : 13 occurrences, 8 scénarios |

### Quatrième passage, le 17 décembre 2026, après la contre-lecture d'un autre modèle : 66 termes, 22 scénarios

Seize scénarios ont été repris (1 à 4, 7, 8, 11 à 14, 16, 18 à 22) : onze dans leurs étapes ou leurs lettres, cinq dans leur seul commentaire, pour citer l'hypothèse nouvelle qui pèse sur eux. Aucun terme n'a été ajouté au glossaire ; six définitions ont été complétées (Garde-fou de publication, Empreinte, Lien mort, Vérification, Registre des copies, Plan du site).

| Anomalie | Action | Résultat |
| --- | --- | --- |
| « savoir », « aurait », « minutes » : présents dans quatre ou cinq scénarios depuis la reprise | **Ne rien faire** : trois mots ordinaires, sans règle propre, rangés dans `mots-courants.txt` | 124 mots courants. Liste des mots manquants : vide |
| Ce fichier annonçait 154 mots courants au troisième passage | **Corriger le nombre** : le fichier en comptait 121, et c'est ce que le tableau de suivi écrit lui-même | Trouvé en refaisant le compte, pas par un programme |
| Le contre-lecteur a recompté trois termes de son côté, hors gabarit et hors code : Diagramme (8, scénarios 2 et 7), Identifiant (9, scénarios 8, 17, 18 et 21), Empreinte (5, scénarios 5, 6, 11 et 18) | **Rien à corriger** : ses trois totaux étaient ceux du programme. Depuis, la reprise des scénarios 8 et 18 a porté Identifiant à 11 | Un second agent ne remplace pas plus que le premier le recomptage que la méthode confie au porteur du projet |
| « Empreinte » désignait trois calculs qui ne se comparent pas | **Compléter la définition** : celle que GitHub donne d'un fichier, celle que le traducteur automatique calcule sur une note source, celle que le générateur calcule sur une copie sans sa date | Relevé par la contre-lecture ; la [décision D08](../decisions/D08-anglais.md) reposait sur la confusion des deux premières |

### Cinquième passage, le 18 décembre 2026, après la contre-lecture de la reprise : 67 termes, 22 scénarios

Huit scénarios ont été repris : quatre dans leurs étapes ou leurs lettres (6, 15, 16, 19), quatre dans leur seul commentaire, pour citer l'hypothèse nouvelle qui pèse sur eux (1, 8, 13, 14). Un terme est entré au glossaire, « Tour de publication » ; deux définitions ont été complétées (Mise à jour des copies, Envoi).

| Anomalie | Action | Résultat |
| --- | --- | --- |
| Le terme nouveau devait s'appeler « Tour ». Le programme aurait compté pour lui « à leur tour », au scénario 4 | **Le nommer « Tour de publication »** | Une occurrence, au scénario 13 |
| « Tour de publication » n'est employé que dans un scénario, et dans son commentaire | **Ne rien faire, et le dire.** Aucune étape ne joue deux commandes qui se croisent : c'est un essai qui le joue (T27), et l'exemple K du croquis 05 qui le montre. Si le porteur du projet veut le lire dans un scénario, ce sera un vingt-troisième | Le tableau le range parmi les termes d'un seul scénario |
| « abord », « mènent », « relue », « renommée », « seconde », « serait » : présents dans quatre scénarios depuis la reprise | **Ne rien faire** : six mots ordinaires, sans règle propre, rangés dans `mots-courants.txt` | 130 mots courants. Liste des mots manquants : vide |
| « Retrait » passe de cinq à huit scénarios : les 14, 15 et 19 s'ajoutent | **Rien à corriger** : les trois occurrences ont été lues une à une (`--detail`), et toutes parlent d'une note retirée | C'est la reprise qui les y a mises : le retrait est ce que les deux envois oubliaient |

### Sixième passage, le 19 décembre 2026, après la troisième contre-lecture : 67 termes, 22 scénarios

Quatre scénarios ont été repris dans leurs étapes : le 12 et le 15, où la mise à jour repose la question à GitHub après son envoi ; le 19, dont les étapes 8 à 12 changent d'ordre, la chaîne de publication étant reliée au site avant le premier envoi ; le 21, pour la commande qui confirme une suppression. Aucun terme n'est entré au glossaire ; trois définitions ont été complétées (Tour de publication, Mise en service, Mise à jour des copies).

| Anomalie | Action | Résultat |
| --- | --- | --- |
| « bougé » : présent dans quatre scénarios (11, 12, 15, 19) depuis la reprise | **Reformuler** : aux scénarios 12, 15 et 19, le dépôt public « a changé », ou non. C'est le verbe du compte rendu (croquis 05), et « changé » est déjà un mot courant | Une occurrence, au scénario 11 |
| « dernier » : présent dans quatre scénarios (4, 12, 15, 19) | **Ne rien faire** : un adjectif ordinaire, rangé dans `mots-courants.txt` | 131 mots courants |
| « redemande » : présent dans quatre scénarios (12, 13, 15, 19). Il porte une règle : la question que la mise à jour repose à GitHub après son envoi (H111) | **Le ranger parmi les mots employés dans un sens précis, mais définis sous un autre terme** : la définition de « Mise à jour des copies » dit maintenant cette règle. Un terme de plus aurait nommé un geste, pas une chose | 132 mots courants. Liste des mots manquants : vide |
| « Publication » passe de seize à dix-sept scénarios : le 19 s'ajoute | **Rien à corriger** : c'est la reprise qui l'y a mise. À la mise en service, une publication lancée avant le premier envoi des copies n'écrit rien | Dix-sept scénarios |
| Trois règles nouvelles ne sont dans aucune étape : la trace d'un tour qui ne s'est pas terminé (H114), la copie gardée telle que le site la sert (H115), le retrait publié d'un autre poste (H111) | **Ne rien faire, et le dire**, comme au cinquième passage : ce sont des pannes et des croisements, qu'un essai joue (T27, T35, T11, T26) et que le croquis 05 montre (exemple L). **C'est la même faiblesse, et elle grandit** : le scénario de deux commandes qui se croisent manque toujours | Voir la section 3 |

### Septième passage, le 19 décembre 2026, après la quatrième contre-lecture : 67 termes, 22 scénarios

Deux scénarios ont été repris, d'une phrase chacun : le 19, où la commande qui dit si l'hébergeur a suivi ne réussit que si elle confirme les deux choses ; le 21, où le compte rendu signale le fichier qui nomme les copies à supprimer. Aucun terme n'est entré au glossaire ; quatre définitions ont été complétées (Envoi, Enregistrement, Périmètre, Tour de publication).

| Anomalie | Action | Résultat |
| --- | --- | --- |
| « dire » : présent dans quatre scénarios (11, 14, 19, 20) depuis la phrase ajoutée au scénario 19 | **Reformuler** : « la commande ne réussit qu'à ces deux conditions » | Trois scénarios |
| « chemin » : présent dans quatre scénarios (3, 18, 21, 22) depuis la phrase ajoutée au scénario 21. Aux scénarios 18 et 22, le mot porte une règle : la place d'un fichier dans le dépôt public. Au 3, c'est le sens courant | **Reformuler** au scénario 21 : le compte rendu « signale un fichier ». Un premier essai, « indique », faisait passer ce verbe-là à quatre scénarios | Trois scénarios. Liste des mots manquants : vide. 132 mots courants, comme au sixième passage |
| « chemin » porte une règle dans deux scénarios, dans la définition du registre des copies et dans onze hypothèses, dont H94, H115 et H118, sans être un terme du glossaire | **Ne rien faire, et le dire** : le seuil du contrôle n'est pas atteint, et la définition du registre des copies emploie le mot. **À relire par un humain** : si « au même chemin » devient la règle qui sépare une correction d'un retrait (question 25), le mot mérite son entrée | Voir la section 6 |
| Trois règles nouvelles ne sont dans aucune étape : l'envoi en suspens (H116), le site qui a des copies et plus de périmètre (H117), la pièce corrigée que montre une copie gardée (H118) | **Ne rien faire, et le dire**, comme aux deux passages précédents : ce sont des pannes, qu'un essai joue (T37, T38, T11) et que le croquis 05 montre (exemples M et N) | Voir la section 3 |

### Huitième passage, le 20 décembre 2026, après la cinquième contre-lecture : 67 termes, 22 scénarios

Trois scénarios ont été repris, dans leur commentaire seulement, sans toucher à une étape : le 13, le 15 et le 19, pour dire ce qu'il advient d'un envoi qui n'aboutit pas. Aucun terme n'est entré au glossaire ; trois définitions ont été complétées (Envoi, Enregistrement, Tour de publication).

| Anomalie | Action | Résultat |
| --- | --- | --- |
| « ensuite » (12, 15, 19, 21), « lancée » (12, 13, 15, 19) et « relire » (4, 11, 13, 15) : chacun présent dans quatre scénarios depuis les phrases ajoutées | **Reformuler** les phrases ajoutées : « puis » ; « depuis le coffre, par la reprise » ; « redemander à GitHub où en est le dépôt du site » | Un quatrième mot est alors apparu : « relance » (11, 13, 15, 19) |
| « relance » : quatre scénarios, par les mêmes phrases | **Reformuler** : Michaël « reprend à l'étape 2 » | Liste des mots manquants : vide. 132 mots courants, comme au septième passage |
| Quatre règles nouvelles ne sont dans aucune étape : le refus qui ne ferme rien (H116), l'envoi qui ne part que de l'état noté (H119), l'envoi des notes resté sans réponse (H120), les deux langues d'une note décidées ensemble (H121) | **Ne rien faire, et le dire**, comme aux trois passages précédents : ce sont des pannes, qu'un essai joue (T39, T40, T41, T36) et que le croquis 05 montre pour la première (exemple M) | Voir la section 3 |

### Neuvième passage, le 21 décembre 2026, après la sixième contre-lecture : 67 termes, 22 scénarios

Un scénario a été repris, le 13, et dans une étape cette fois : à l'étape 5, le compte rendu ne dit plus que le site n'a pas changé, il dit que rien n'a été envoyé au dépôt du site. Aucun terme n'est entré au glossaire, et aucune définition n'a changé.

| Anomalie | Action | Résultat |
| --- | --- | --- |
| Aucune. La phrase reprise n'emploie que des termes du glossaire : au scénario 13, Publication et Site perdent une occurrence, Envoi et Dépôt du site en gagnent une | Rien | Liste des mots manquants : vide. 132 mots courants, comme au huitième passage |
| Trois règles nouvelles ne sont dans aucune étape : la commande qui jette les copies préparées (H122), la branche qui ne revient pas à un état qu'elle a déjà porté (H123), le passage inclus dont la note n'est plus publique, retiré par la page elle-même (H124) | **Ne rien faire, et le dire**, comme aux quatre passages précédents : ce sont des reprises et des pannes, qu'un essai joue (T42, T39 et T41, T36) | Voir la section 3 |

### Ce qui reste, et pourquoi on n'y touche pas

| Constat | Décision |
| --- | --- |
| **Remplacement**, **Traduction en retard**, **Modèle de page**, **HTTPS** et **Tour de publication** ne sont employés que dans un scénario chacun (6, 11, 15, 19, 13) | Ne rien faire. Les trois premiers sont le sujet même de leur scénario ; HTTPS n'est imposé qu'une fois, à la mise en service ; pour le dernier, voir le cinquième passage |
| **Copie froide** et **Note** sont employés dans les 22 scénarios ; **Cours**, **Adresse**, **Site**, **Mise à jour des copies**, **Visiteur**, **GitHub** et **Hébergeur** dans plus des trois quarts | Ne rien faire. Un terme partout peut être un terme trop vague ; ici c'est le sujet du projet, ou un acteur qui sert chaque page |
| **Original** : 30 occurrences, dont 4 sont le mot anglais de l'avis de traduction (« French original », scénarios 9 et 11), qui désigne la note source | Ne rien faire, et le dire. Le texte de l'avis est celui de la réponse Q6. Le glossaire range l'exception parmi les mots à deux sens ; le bandeau anglais évite le mot pour que les deux sens ne se côtoient pas |

### Trois termes recomptés à la main, par l'agent

La méthode demande que **l'humain** recompte trois termes avant de se fier au programme. La première version de ce fichier présentait comme faite une vérification menée par l'agent, sur trois groupes de mots sans double sens, avec des chiffres périmés. Elle a été refaite, sur des termes choisis pour leurs pièges, en lisant chaque occurrence (`python3 scripts/suivi_glossaire.py fr --detail "Terme"`). **Elle ne remplace pas celle du porteur du projet.**

| Terme | Programme | Au sens du glossaire | Écart |
| --- | ---: | ---: | --- |
| Projet | 15 | 13 | Deux fois « ce projet », pour dire ce travail. Les deux phrases ont été reformulées : le programme compte 13 |
| Original | 30 | 26 | Quatre fois le mot anglais de l'avis de traduction. Laissé, et expliqué ci-dessus |
| Page relais | 16 | 16 | Aucun, pluriel compris |

Le programme ne se trompe pas dans ses comptes ; il ne sait pas quel sens porte un mot. C'est ce que la relecture d'un humain apporte.

## 2. Fiches QQOQCP

Vingt-deux fiches, une par scénario. Au 17 décembre 2026 : vingt-quatre « non dit » dans les tableaux, soixante-cinq points repris ; au 18, après la contre-lecture de la reprise : vingt-quatre toujours, et soixante-quinze points repris : dix fiches ont été reprises, avec dix points de plus. Ce qu'elles ont fait changer est résumé dans [qqoqcp/README.md](qqoqcp/README.md) : 22 hypothèses nouvelles (H47 à H68), le texte d'un bandeau, une ligne du compte rendu. Cinq fiches ont été reprises après la contre-lecture, et trois ajoutées ; douze l'ont été après celle d'un autre modèle, avec six points de plus. Au 19 décembre 2026, après les troisième et quatrième contre-lectures : vingt-quatre « non dit » toujours, et quatre-vingt-deux points repris, sept de plus. Cinq sont de la troisième, dans les fiches 8, 12, 13 et 19 ; deux de la quatrième, dans la fiche 19. L'index des fiches les portait dans ses nombres sans les résumer : une ligne le fait depuis la quatrième reprise.

Ce fichier annonçait vingt-cinq « non dit » et cinquante-huit points repris : la somme d'un index tenu à la main, dont deux nombres étaient faux dès le premier enregistrement (fiches 11 et 22). Après la reprise, quatre fiches ne s'accordaient plus avec lui (11, 13, 14, 22). L'index est corrigé, et `make verifier` le recompte maintenant dans les fiches.

## 3. Matrice CRUD objets × scénarios

### Premier passage : 17 objets, 18 scénarios, 4 alertes

| Anomalie | Action | Résultat |
| --- | --- | --- |
| **Registre des copies**, **Plan du site**, **Consignes aux robots**, **Page introuvable**, **Périmètre** : lus ou modifiés, jamais créés | **Écrire le scénario qui manquait.** Aucun scénario ne racontait le premier jour. Scénario 19, « Mettre les copies froides en service » | Les cinq objets ont leur C. Le scénario a fait apparaître deux gestes qu'aucun programme ne peut faire : imposer HTTPS, soumettre le site aux moteurs de recherche |
| **Traduction** jamais modifiée | **Compléter le scénario 11** : la traduction en retard est refaite (étapes 7 et 8). Le scénario disait comment le retard se voit, pas comment il finit | Traduction : CRUD |
| **Page relais** et **Sommaire** jamais supprimés | **Compléter le scénario 16** : la note retirée avait une page relais, et sa traduction était la seule d'un sommaire anglais. Les deux disparaissent avec elle | Page relais : CR–D. Sommaire : CRUD |
| Quatre étapes citées ne nommaient pas l'objet (scénario 1 étape 6, scénario 3 étape 7, scénario 9 étapes 2 et 6) | **Corriger** : deux citations retirées, deux étapes reformulées pour nommer ce dont elles parlent | 0 alerte |

### Deuxième passage : 17 objets, 19 scénarios

Aucune alerte, aucune erreur. La contre-lecture a montré que ce résultat rassurait à tort : le programme vérifiait qu'une étape citée existe et nomme l'objet, pas que la lettre est juste, ni qu'une étape qui nomme un objet est citée.

### Troisième passage, après la contre-lecture : 18 objets, 22 scénarios

| Anomalie | Action | Résultat |
| --- | --- | --- |
| Des lettres manquaient ou étaient fausses : au scénario 14, une copie froide modifiée sans U ; au scénario 10, la page introuvable lue sous le nom d'une copie ; au scénario 18, une étape qui racontait un changement de la page d'accueil, notée R | **Relire les champs `crud` des vingt-deux scénarios**, étape par étape. Au scénario 18, c'est l'étape qui a été reprise : la page d'accueil ne change pas, elle lit le registre des copies (hypothèse H68) | Les lettres ont été reprises avec les scénarios |
| « **Lien mort** : seulement lu ». Faux : les scénarios 14 et 16 en créent | **Corriger** les deux champs, et la phrase de ce fichier qui soutenait le contraire | Lien mort : CR–– |
| Le modèle de page, que le scénario 15 modifie, n'était pas un objet | **Ajouter l'objet** | 18 objets |
| Au premier tableau refait : 1 erreur (« Modèle de page » n'était pas un terme du glossaire) et 2 alertes (scénario 15 étape 3, scénario 19 étape 9 : l'étape citée ne nommait pas l'objet) | **Ajouter l'entrée** au glossaire ; **reformuler** les deux étapes | 0 alerte, 0 erreur |
| Le programme ne disait rien d'une étape citée qui ne nomme l'objet que par « la page » ou « le texte » | **Compléter le programme** : il liste ces citations, et les étapes qui nomment un objet sans qu'aucune lettre les cite | 27 et 49 lignes à relire : voir plus bas |
| La matrice ne disait rien de ce que portent les objets | **Compléter le programme** : il lit les fiches de [objets.md](objets.md) et liste les données qu'un seul scénario demande, celles qu'aucun ne demande, les objets à une seule donnée | 31, 2 et 5 lignes : voir plus bas |

### Quatrième passage, le 17 décembre 2026, après la contre-lecture d'un autre modèle : 18 objets, 22 scénarios

Aucune alerte, aucune erreur ; 27 citations par un mot voisin et 49 mentions sans lettre, comme au passage précédent. Le contre-lecteur a relu ces deux listes et y a trouvé deux lettres à revoir : c'est la lecture que le programme ne fait pas.

| Anomalie | Action | Résultat |
| --- | --- | --- |
| Scénario 7, étape 5 : la page trace les diagrammes, et la matrice ne notait aucune lecture de **Diagramme** | **Ajouter la lettre** : R à l'étape 5 | Diagramme : lu aux scénarios 2 et 7 |
| Scénario 11 : la lecture de **Note publique** était notée à l'étape 5, où Sarah ouvre la copie française. C'est une copie froide qu'elle lit là ; la note n'est lue qu'à l'étape 7, quand la traduction est refaite | **Déplacer la lettre** : R à l'étape 7 | La lettre est à l'étape qui la justifie |
| Ce fichier disait « Page relais : CR–D » ; la matrice dit CRUD | **Rien à corriger dans la matrice.** La ligne du premier passage donne le résultat de ce jour-là, quand aucun scénario ne modifiait de page relais. Depuis, le scénario 17 joue un second renommage, qui en modifie une | Page relais : CRUD |
| Ce fichier renvoyait à l'essai T11 pour la règle des images. T11 essaie une note qui ne se met pas en forme | **Corriger le renvoi** : la règle des images est essayée par R01 | Voir la ligne « Image » ci-dessous |
| Quatre données ajoutées aux fiches d'objets : les chemins qu'une note a portés (registre des copies, H103), l'identifiant de la note source (traduction, H102), le jour du dernier changement de la note (plan du site, H105), ce que la copie anglaise retient du calcul du retard (H83) | **Relancer la matrice** | 31 données demandées par un seul scénario, 2 par aucun : les mêmes nombres, pas tout à fait les mêmes lignes |

### Cinquième passage, le 18 décembre 2026, après la contre-lecture de la reprise : 18 objets, 22 scénarios

Premier résultat : quatre alertes. Après correction : aucune alerte, aucune erreur ; 29 citations par un mot voisin, 49 mentions sans lettre.

| Anomalie | Action | Résultat |
| --- | --- | --- |
| Scénario 15, étape 8 : citée pour **Modèle de page** (R) et pour **Registre des copies** (R), sans les nommer. Scénario 19, étape 8 : citée pour **Dessin** (R) et pour **Registre des copies** (R), sans les nommer | **Retirer deux lettres, réécrire deux étapes.** La passe qui précède l'envoi ne relit ni le modèle de page ni les dessins pour eux-mêmes : ces deux lettres étaient de trop. Elle compare bien chaque fichier à ce que le registre en dit : les deux étapes l'écrivent maintenant | Aucune alerte. Registre des copies : lu et modifié au scénario 15 |
| Deux citations par un mot voisin de plus : scénarios 15 et 19, étape 8, où « dépôt public » vaut pour **Note publique** | **Ne rien faire** : c'est bien le dépôt public que la commande relit à cette étape | 29 citations, à relire par un humain comme les 27 d'avant |
| Onze lignes des fiches d'objets reprises, cinq ajoutées : le rang d'un titre répété (note publique, H99), la langue d'une traduction (H102), la note française d'une copie anglaise (H110), l'empreinte de chaque note d'un sommaire (H98), et ce que le compte rendu dit de plus | **Relancer la matrice** | 31 données demandées par un seul scénario ; 7 par aucun, au lieu de 2 |
| Cinq données de plus qu'aucun scénario ne demande. Dans le registre des copies : ce dont une copie a été faite (H94), la note publique restée sans copie (H109). Dans le compte rendu : les liens vers une partie qui n'existe pas (H108), les copies remises en état, le temps passé à attendre son tour (H107) | **Ne rien faire, et le dire.** Chacune vient de la contre-lecture de la reprise, et c'est un essai qui la joue (T26, T3, T2, T27), pas une étape. **C'est une faiblesse** : cinq règles que les scénarios ne racontent pas | Voir « Les listes à relire », plus bas |

### Sixième passage, le 19 décembre 2026, après la troisième contre-lecture : 18 objets, 22 scénarios

Premier résultat : aucune alerte, aucune erreur ; 29 citations par un mot voisin, 49 mentions sans lettre.

| Anomalie | Action | Résultat |
| --- | --- | --- |
| Scénario 19 : ses étapes 8 à 12 ont changé d'ordre, et les lettres de sa matrice citaient les anciens numéros | **Reprendre les lettres avec les étapes**, avant de relancer la matrice. La passe qui précède l'envoi est maintenant l'étape 9 : c'est là que le dépôt public est relu | Aucune alerte |
| Trois lignes de la fiche du compte rendu ajoutées, deux reprises ; une ligne du registre des copies reprise | **Relancer la matrice** | Le compte rendu porte 16 données, au lieu de 13. 31 données demandées par un seul scénario ; 10 par aucun, au lieu de 7 |
| Trois données de plus qu'aucun scénario ne demande, toutes dans le compte rendu : les copies gardées dont un lien mène à une copie supprimée (H115), le tour qui ne s'est pas terminé (H114), la mise à jour qui est repartie (H95, H111) | **Ne rien faire, et le dire.** Chacune vient de la troisième contre-lecture, et c'est un essai qui la joue (T26, T27, T35), pas une étape | Voir « Les listes à relire », plus bas |

### Septième passage, le 19 décembre 2026, après la quatrième contre-lecture : 18 objets, 22 scénarios

Premier résultat : aucune alerte, aucune erreur ; 29 citations par un mot voisin, 49 mentions sans lettre. Aucune étape n'a changé de numéro, et aucune lettre n'a été reprise.

| Anomalie | Action | Résultat |
| --- | --- | --- |
| Une ligne de la fiche du compte rendu ajoutée, cinq reprises ; une ligne du registre des copies et celle du périmètre reprises | **Relancer la matrice** | Le compte rendu porte 17 données, au lieu de 16. 31 données demandées par un seul scénario ; 11 par aucun, au lieu de 10 |
| Une donnée de plus qu'aucun scénario ne demande, dans le compte rendu : l'envoi au dépôt du site resté sans réponse (H116) | **Ne rien faire, et le dire.** Elle vient de la quatrième contre-lecture, et c'est un essai qui la joue (T37), pas une étape | Voir « Les listes à relire », plus bas |

### Huitième passage, le 20 décembre 2026, après la cinquième contre-lecture : 18 objets, 22 scénarios

Premier résultat : aucune alerte, aucune erreur ; 29 citations par un mot voisin, 49 mentions sans lettre. Aucune étape n'a changé, et aucune lettre n'a été reprise.

| Anomalie | Action | Résultat |
| --- | --- | --- |
| Une ligne de la fiche du registre des copies ajoutée, deux reprises ; une ligne de la fiche du compte rendu ajoutée, trois reprises | **Relancer la matrice** | Le registre des copies porte 9 données, au lieu de 8 ; le compte rendu 18, au lieu de 17. 31 données demandées par un seul scénario ; 13 par aucun, au lieu de 11 |
| Deux données de plus qu'aucun scénario ne demande : dans le registre des copies, les fichiers de la zone qu'une copie montre ou désigne (H115) ; dans le compte rendu, les enregistrements partis pendant la commande (H116) | **Ne rien faire, et le dire.** Elles viennent de la cinquième contre-lecture, et ce sont des essais qui les jouent (T11, T37), pas des étapes | Voir « Les listes à relire », plus bas |

### Neuvième passage, le 21 décembre 2026, après la sixième contre-lecture : 18 objets, 22 scénarios

Premier résultat : aucune alerte, aucune erreur ; 29 citations par un mot voisin, 49 mentions sans lettre. L'étape 5 du scénario 13 a changé de phrase, pas d'objet : aucune lettre n'a été reprise.

| Anomalie | Action | Résultat |
| --- | --- | --- |
| Cinq lignes reprises dans les fiches d'objets, aucune ajoutée : une pour la copie froide, une pour le registre des copies, trois pour le compte rendu | **Relancer la matrice** | Les nombres n'ont pas changé : 31 données demandées par un seul scénario, 13 par aucun. Deux libellés ont changé dans les listes |
| La donnée que le scénario 13 demande au compte rendu n'est plus la même : après un échec, il ne dit plus que le site n'a pas changé, il dit ce qui est parti pendant la commande | **Ne rien faire de plus** : le scénario 13 la demande toujours, et son étape 5 en montre le premier cas, où rien n'est parti | Les deux autres cas, le seul enregistrement sans changement et des copies parties avant le refus, sont joués par des essais (T37, T39) ; la description du croquis 05 donne les trois phrases |

### Ce qui reste, et pourquoi on n'y touche pas

| Constat | Décision |
| --- | --- |
| **Dessin**, **Diagramme** : seulement lus | Ne rien faire. Ils naissent et disparaissent avec la note, dans le coffre : le logiciel les trace et les montre |
| **Langue d'affichage** : seulement lue | Ne rien faire. C'est la page d'accueil d'aujourd'hui qui la retient. Une copie ne retient rien (hypothèse H57) |
| **Page d'accueil**, **Modèle de page** : jamais créés ni supprimés | Ne rien faire. La première existe ; le second est écrit pendant la réalisation, hors de tout scénario |
| **Image** : créée et supprimée, jamais lue ni modifiée | Ne rien faire, et le dire : aucune note du périmètre ne montre aujourd'hui une image qui existe, et une seule est visée par un lien ([état des lieux](../etat-des-lieux.md)). Les deux règles sont écrites (H06, H100) et essayées sur le dépôt d'essai (R01) ; aucun scénario ne les joue devant un visiteur |
| **Périmètre** : jamais supprimé ; modifié au seul scénario 21 | Ne rien faire. Aucun scénario ne décrit l'ajout d'un dossier (H03) : le brief ne le demande pas. Sa disparition du site est une panne, qu'un essai joue (T38, hypothèse H117) |
| **Compte rendu** : jamais modifié ni supprimé | Ne rien faire. C'est un message : il est écrit, lu, et gardé avec l'enregistrement |
| **Registre des copies**, **Plan du site**, **Consignes aux robots**, **Page introuvable** : jamais supprimés | Ne rien faire. Ils durent autant que le site |
| **Consignes aux robots**, **Page introuvable** : jamais modifiées | Ne rien faire. Elles sont écrites à la main, une fois |

### Les listes « à relire » de la matrice

Ces listes ne sont pas des fautes. Elles disent où la matrice est faible.

| Liste | Ce qu'elle montre | Ce qui en a été fait |
| --- | --- | --- |
| 29 citations par un mot voisin | Vingt-quatre concernent **Note publique**, que les étapes appellent « la note », « le cours » ou « le dépôt public » ; cinq, **Copie froide**, appelée « la page » ou « la copie » | Rien : écrire « note publique » à chaque étape alourdirait les scénarios. **À relire par un humain** : c'est là qu'une lettre fausse passerait |
| 49 mentions sans lettre | Des étapes qui nomment un objet sans le créer, le lire, le modifier ni le supprimer : une explication, un constat, un rappel | L'agent les a relues une fois. **À relire par un humain** |
| 31 données demandées par un seul scénario | Chacune est la règle propre à son scénario : l'empreinte de la note source pour la traduction en retard, les anciennes adresses pour le renommage | Rien. Une donnée qu'un seul scénario demande disparaît avec lui : la liste dit quoi retirer si un scénario est abandonné |
| 13 données qu'aucun scénario ne demande | Dans le registre des copies, la liste de toutes les notes publiques, même hors périmètre : elle sert à résoudre les liens d'une note à jour comme le générateur (hypothèse H80). Pour un dessin, les copies qui le montrent : pour savoir quand supprimer son fichier. Les cinq du cinquième passage, les trois du sixième, celle du septième, et les deux du huitième | Rien. Toutes viennent d'une hypothèse ou d'une décision, pas d'une étape : si H80 est rejetée, la première tombe. **À relire par un humain** : treize règles sans scénario, c'est peut-être un scénario qui manque, celui de deux commandes qui se croisent, ou celui d'un envoi qui reste sans réponse |
| 5 objets à une seule donnée | Image, Diagramme, Lien mort, Périmètre, Langue d'affichage | Rien. Ce sont des objets que le logiciel montre ou lit, sans rien en retenir |

## 4. Croquis

`make croquis` retrace les six croquis avec le traceur du site et compare chaque texte au cadre qui le contient. Dernier passage, le 21 décembre 2026 : 393 textes, aucun débordement. Soixante-dix-sept textes sont posés hors de tout cadre (titres, légendes, numéros de zones) : le programme ne les compare qu'au cadre d'ensemble.

Le calcul est une estimation, pour une police à chasse fixe. Les six images ont aussi été regardées par l'agent après chaque retouche. Ce que le programme ne voit pas : deux textes qui se chevauchent, un texte lisible mais mal placé, un croquis qui ne dit pas ce que dit sa description.

Les six croquis ont été refaits après la contre-lecture, pour reprendre mot pour mot les textes des scénarios : voir [croquis/README.md](croquis/README.md). Après celle d'un autre modèle, seul le croquis 05 a été redessiné : il a gagné deux exemples et six lignes (23 textes). Après sa contre-lecture de la reprise, lui seul encore : deux exemples de plus, J et K, et cinq lignes dans les exemples F et H (33 textes). Le dessin a d'abord été refait à l'identique par le programme qui allait le modifier, pour s'assurer qu'il ne changeait rien d'autre. Après sa troisième contre-lecture, lui seul toujours : un exemple de plus, L, et des lignes dans les exemples D, H et K (29 textes), avec la même précaution. Son image a été regardée par l'agent les trois fois : la dernière a montré que l'exemple K oubliait de rappeler la commande qui dit si l'hébergeur a suivi. Après sa quatrième contre-lecture, lui seul encore : deux exemples de plus, M et N, et des lignes dans les exemples D, F, H et L (36 textes), toujours avec la même précaution. Son image a été regardée une quatrième fois, puis une cinquième : l'exemple M a été repris quand l'auteur a fait fermer l'envoi en suspens avant toute autre chose. Les descriptions des croquis 03 et 04 ont été reprises d'une phrase chacune, sans toucher à leur dessin. Après sa cinquième contre-lecture, le croquis 05 seul encore : aucun exemple de plus, et des lignes dans les exemples F, I, M et N (18 textes). Le dessin enregistré, refait par le programme qui l'a modifié, en sort identique : ce programme ne change rien d'autre. Les textes du nouveau dessin, comparés un par un à ceux de l'ancien, ne diffèrent que par les lignes voulues. Le programme a signalé que le titre allongé de l'exemple N débordait de son cadre : il a été raccourci. L'image a été regardée ensuite, aux exemples F, I, M et N. Après sa sixième contre-lecture, le croquis 05 seul toujours : aucun exemple de plus, aucun texte de plus, et deux phrases reprises, une dans l'exemple B, une dans l'exemple N. Le dessin a été comparé à celui d'avant, élément par élément : seuls ces deux textes et leur largeur ont changé, et le cadre d'ensemble est le même. L'image a été regardée ensuite, aux exemples B et N.

## 5. Vérificateur

`make verifier` contrôle la forme : en-têtes, liens, numéros, tableaux, caractères, et les suites de caractères que l'outil de l'hébergeur prendrait pour des instructions. Depuis le 21 décembre 2026, il fait lire le Markdown par un lecteur de Markdown, et juge ce qui s'affiche.

| Passage | Résultat | Ce qui en a été fait |
| --- | --- | --- |
| Avant la contre-lecture | 81 fichiers, 72 hypothèses, 19 scénarios, 29 essais : aucune faute | Rien. La contre-lecture a montré que le programme contrôlait moins que ce que la [mise en place](../mise-en-place.md) annonçait : il a été complété (scénarios et essais cités, un essai par scénario, fichiers autres que Markdown) |
| Après la reprise des scénarios | 87 fichiers, 92 hypothèses, 22 scénarios : 7 fautes, puis 4, puis 5 | Un lien vers une décision renommée ; un essai cité qui n'existait pas encore ; les scénarios 20, 21 et 22 sans essai. La [recette](../recette.md) a été réécrite |
| Après la reprise de la recette | 93 hypothèses, 47 essais : aucune faute | Un sixième contrôle a été ajouté : chaque essai est dans un lot de [lots.md](../lots.md), et un seul. Il a été essayé sur une copie faussée exprès : un essai dans deux lots, un essai dans aucun, un essai inconnu sont tous trois signalés |
| Le 17 décembre 2026, après la contre-lecture d'un autre modèle | 91 fichiers, 105 hypothèses, 54 essais : aucune faute | Le contre-lecteur avait faussé la recette de trois façons, et le programme les avait acceptées toutes les trois : la ligne d'un essai écrite deux fois, l'essai R02 rattaché au scénario 1, une recette sans aucun essai. Cause commune : les numéros étaient rangés dans un ensemble, et trois contrôles ne se faisaient que si cet ensemble n'était pas vide. **Trois contrôles ajoutés**, et les anciens ne dépendent plus de la présence d'essais. Les essais « sur une copie faussée exprès » étaient faits à la main, une fois : ils sont maintenant un programme, `make eprouver`, qui en rejoue neuf à chaque contrôle. **Trouvé en l'écrivant** : le vérificateur ne lisait que les numéros d'hypothèse à deux chiffres. Les renvois à H100 et au-delà n'étaient contrôlés par rien ; ils le sont |
| Le même jour, avant le second enregistrement | 91 fichiers : 4 fautes, puis aucune | **Un contrôle de plus** : l'index des fiches QQOQCP est recompté dans les fiches. Il a trouvé quatre fiches qui ne s'accordaient plus avec l'index (11, 13, 14, 22), dont deux depuis le premier enregistrement. `make eprouver` rejoue cette faute : dix spécifications faussées au lieu de neuf |
| Le 18 décembre 2026, après la contre-lecture de la reprise | 92 fichiers, 110 hypothèses, 56 essais : aucune faute | Le contre-lecteur avait faussé la spécification de quatre autres façons, et le programme les avait acceptées toutes les quatre : un essai de plus, rattaché à un scénario 23 qui n'existe pas ; la ligne d'un essai vidée de son texte ; dans l'index des fiches, le libellé 11 menant à la fiche 14 ; la ligne d'un essai écrite deux fois, la seconde avec deux espaces autour de son numéro. L'auteur les a refaites sur des copies provisoires avant de rien toucher : quatre acceptations. **Deux causes.** Le programme reconnaissait une ligne de tableau à sa forme exacte, un seul espace après la barre ; et il ne comparait les numéros que dans un sens. **Corrigé** : toute ligne de tableau se lit cellule par cellule, espaces retirés ; un essai sans scénario et une fiche sans scénario sont des fautes ; la ligne d'un essai a autant de cellules que son tableau a de colonnes, et aucune n'est vide ; l'index des fiches est contrôlé sur le libellé et sur la cible. **Cherché ensuite sur le même modèle** : quatre autres spécifications faussées, que l'ancien programme acceptait aussi. Une hypothèse écrite deux fois avec d'autres espaces, un lot de trop écrit de même, une fiche sans scénario, une hypothèse vidée de son texte. `make eprouver` rejoue les huit : dix-huit spécifications faussées au lieu de dix |
| Le même jour | `make ordres` : douze nombres, aucun écart | **Un sixième contrôle.** La [décision D04](../decisions/D04-mise-a-jour-a-la-publication.md) cite douze nombres tirés d'un modèle réduit, où deux commandes se croisent. Le programme énumère tous les ordres de passage, lit le tableau de la fiche et s'arrête en erreur au premier écart. Il retrouve d'abord les nombres du contre-lecteur : dix ordres, dont trois laissent le site en retard sans que rien le dise. Essayé sur deux copies faussées, un nombre changé puis une ligne retirée : refusées toutes les deux |
| Le 19 décembre 2026, après la troisième contre-lecture | 93 fichiers, 115 hypothèses, 58 essais : huit fautes, puis aucune | Le contre-lecteur avait faussé la spécification de cinq autres façons, et les contrôles les avaient acceptées toutes les cinq. Trois visaient le vérificateur : un essai séparé de son tableau par une ligne vide, et réduit à deux cellules ; un essai écrit une seconde fois, son numéro privé de son zéro ; un essai déplacé dans un lot de plus. L'auteur les a refaites sur des copies provisoires : trois acceptations. **Trois causes.** Une ligne hors de tout tableau n'avait pas de largeur à respecter ; deux numéros qui ne diffèrent que par un zéro passaient pour deux essais ; et rien ne comparait le plan des lots à autre chose qu'à lui-même. **Corrigé** : un tableau se reconnaît à ses titres, et une colonne à son titre ; une ligne d'essai ou d'hypothèse hors de son tableau est une faute ; un numéro n'a qu'une écriture ; chaque lot a sa démonstration ; un essai tiré d'un scénario est dans le lot de ce scénario, tout autre essai dans le lot que nomme la colonne « Quand » de la recette. **Les huit fautes** : ce dernier contrôle a trouvé huit essais dont la recette ne nommait pas le lot ; elle le nomme. Le contre-lecteur notait aussi que l'épreuve du « lot de trop » échouait pour une autre raison que celle de son nom : elle est renommée, et une autre éprouve le lot de plus. **Neuf autres variantes** ont été cherchées sur le même modèle ; huit passaient. `make eprouver` rejoue trente-quatre spécifications faussées, au lieu de dix-huit |
| Le même jour | `make ordres` : vingt-huit nombres, aucun écart | Les deux autres variantes du contre-lecteur visaient ce contrôle : dans le tableau de D04, deux libellés de règles échangés, puis deux titres de colonnes. Il ne lisait que les nombres, à leur rang. **Corrigé** : il compare aussi la règle, le site de départ et les titres. Et le modèle lui-même est repris : le contre-lecteur en avait retrouvé les douze nombres, puis, en changeant le seul site de départ, avait fait reparaître trois fins en retard que rien ne dit. Le modèle joue maintenant chaque règle depuis les deux départs, fait repasser toute reprise par la question posée à GitHub, et compte le constat fait après l'envoi. `make eprouver` rejoue quatre tableaux faussés : les deux du contre-lecteur, et les deux du 18 décembre |
| Le 19 décembre 2026, après la quatrième contre-lecture | 94 fichiers, 118 hypothèses, 60 essais : deux fautes, puis aucune | Le contre-lecteur avait faussé la spécification de sept autres façons, et les contrôles les avaient acceptées toutes les sept : la ligne de tirets du tableau des règles de D04 réduite à deux colonnes, puis celle du tableau des essais ; le numéro d'en-tête de D04 changé, puis celui du scénario 19 ; un essai recopié sous un numéro en gras ; la description d'un lot vidée ; le texte d'un essai remplacé par un commentaire HTML. L'auteur les a refaites sur des copies provisoires : sept acceptations. **Cinq causes.** Un tableau se reconnaissait à ses titres, sans regard pour la ligne de tirets qui en fait un tableau à l'affichage ; l'en-tête d'un fichier n'était comparé ni à son nom ni à son titre ; un identifiant ne se lisait que nu, si bien qu'une ligne au numéro décoré n'était pas une ligne d'essai ; rien ne regardait si une cellule du plan des lots était vide ; et ailleurs, une cellule comptait pour pleine dès qu'elle contenait des caractères, même invisibles. **Corrigé** : un tableau n'est reconnu que si sa ligne de tirets a la largeur de ses titres, et un tableau attendu qui ne l'est pas est une faute ; le type, le numéro, le titre et le nom de fichier d'une décision, d'un scénario, d'une fiche et d'un croquis s'accordent ; chaque ligne des tableaux d'hypothèses, d'essais et de fiches porte un identifiant lisible ; aucune cellule du plan des lots n'est vide ; une cellule ne compte que pour ce qu'elle affiche, et les balises et commentaires HTML sont refusés hors du code. `make ordres` exige de même six colonnes sous les titres du tableau de D04. **Les deux fautes** : le contrôle des balises prenait une adresse entre chevrons du brief pour une balise, et il a été resserré ; celui des en-têtes a trouvé que la décision D11, seule des douze, ne portait pas son numéro dans son titre, et elle le porte. **Vingt-deux autres variantes** ont été cherchées sur le même modèle ; vingt et une passaient. `make eprouver` rejoue cinquante-quatre spécifications faussées, au lieu de trente-quatre : les sept du contre-lecteur, et treize de celles-ci |
| Le même jour | `make ordres` : vingt-huit nombres, aucun écart | Le contre-lecteur a refait le modèle de son côté, à partir de la décision D04 et avant de lire le programme : ses vingt-huit nombres sont ceux du tableau. Son programme a été rejoué par l'auteur : mêmes nombres, et ceux qu'il donne pour un autre départ et pour un troisième poste. **Le modèle n'a pas été étendu** : les deux cas que ce rapport demande de traiter d'abord sont une réponse qui se perd et un réglage qui disparaît, que le modèle ne joue pas. La règle sur laquelle repose leur correction a été rejouée avec Git, hors du modèle : voir la [contre-lecture](../contre-lecture/README.md) |
| Le même jour, avant l'enregistrement | 122 fichiers : aucune faute | Entre-temps, la documentation du [lecteur de notes](../lecteur/README.md) est entrée au dépôt : vingt-huit fichiers sous `fr/lecteur/`, que le vérificateur lit avec les autres. Ils passent les contrôles renforcés tels qu'ils sont ; les nombres d'hypothèses, de décisions, de scénarios et d'essais n'en dépendent pas. Les tableaux de suivi et de CRUD de cette spécification ne les lisent pas : cette documentation a les siens |
| Le 20 décembre 2026, après la cinquième contre-lecture | 123 fichiers, 121 hypothèses, 63 essais : des fautes en cours de reprise, puis aucune | Le contre-lecteur avait faussé la spécification de onze autres façons. Huit passaient la cible entière : le tableau des ordres de D04 mis dans un bloc de code ; le texte d'un essai réduit à un lien par référence dont le texte est une espace ; un lien à titre vers un fichier absent ; un renvoi à un essai T dont le numéro, à trois chiffres, n'existe pas ; un renvoi à l'hypothèse 116 écrit avec un zéro devant son numéro ; l'hypothèse 11 numérotée de même, avec un zéro de trop ; le numéro d'une décision écrit deux fois dans son en-tête ; le numéro d'une autre remplacé par `true`. Les trois autres n'étaient arrêtées que par `make eprouver`, et par contrecoup : le numéro de D04 en double, le tableau des essais mis dans un bloc de code, puis en retrait de quatre espaces. L'auteur les a refaites sur des copies provisoires : le vérificateur seul acceptait les onze. **Quatre causes.** Chaque programme lisait les tableaux à sa façon, ligne par ligne, sans savoir si la ligne était dans un bloc de code ou en retrait : ce qu'un lecteur ne voit pas comme un tableau comptait quand même. Un lien ne se lisait que sous sa forme la plus simple : ni sa cible, quand il porte un titre ou passe par une référence, ni son texte, quand il passe par une référence, n'étaient regardés. Un renvoi se cherchait par un motif d'une largeur fixe, et un numéro se comparait après conversion en nombre : le renvoi à quatre chiffres n'était pas vu, et le numéro au zéro de trop valait le bon. Le vérificateur lit aussi ces renvois dans le code : c'est pourquoi cette ligne ne les écrit pas. Et l'en-tête d'un fichier se lisait avec une bibliothèque qui garde la dernière de deux clés égales, et pour qui `true` vaut 1. **Corrigé** : un programme de lecture, `lecture.py`, commun au vérificateur et au contrôle des ordres de passage. Il écarte les blocs de code et les lignes en retrait, reconnaît les tableaux, donne le texte qu'une cellule affiche et la cible de chaque lien, quelle que soit sa forme. Le vérificateur exige en plus un tableau d'hypothèses, un tableau d'essais R et un tableau d'essais T à leurs titres ; il lit un renvoi jusqu'au bout de ses chiffres et n'en accepte qu'une écriture ; il refuse une clé répétée dans un en-tête, et un numéro qui n'est pas un entier. Les onze sont refusées, chacune par un message qui la nomme. **Les fautes de la reprise elle-même**, que le vérificateur a signalées en chemin : trois essais nouveaux, écrits dans la recette avant d'être rangés dans un lot ; l'index des fiches, qui n'avait pas suivi trois fiches complétées ; et cette ligne même, qui citait en exemple trois renvois fautifs. **Sept autres variantes** ont été cherchées sur le même modèle ; six passaient. `make eprouver` rejoue soixante-douze spécifications faussées, au lieu de cinquante-quatre : les onze du contre-lecteur, et ces sept. **Trouvé en l'écrivant** : ce programme s'arrêtait sur une exception dès qu'une de ses préparations ne trouvait plus son repère ; il compte maintenant un écart, et s'arrête en le disant si la spécification intacte est refusée |
| Le même jour | `make ordres` : vingt-huit nombres, aucun écart | Le contre-lecteur a relancé le programme de son quatrième rapport : les vingt-huit nombres concordent. **Le modèle n'a pas été étendu** : ses deux cas bloquants se jouent à l'intérieur de ce que le modèle compte pour un seul pas, l'envoi. Ils ont été rejoués avec Git, hors du modèle, et deux essais les jouent (T39, T40) : voir la [contre-lecture](../contre-lecture/README.md). Le contrôle lit maintenant le tableau de D04 par le programme commun : dans un bloc de code ou en retrait, le tableau n'est plus lu, et c'est une faute |
| Le 21 décembre 2026, après la sixième contre-lecture | 124 fichiers, 124 hypothèses, 64 essais : aucune faute | Le contre-lecteur avait faussé la spécification de neuf autres façons. Sept passaient la cible entière : le texte d'un essai réduit à un lien sans texte, dont le titre porte des parenthèses ; dans un lot, un essai qui n'est plus nommé que dans la cible d'un lien, dont le texte en nomme un autre ; le lot d'un essai nommé dans le seul titre d'un lien ; une décision titrée du numéro d'une autre, sous un faux titre à son numéro placé dans un bloc de code ; un lien dont la cible porte des parenthèses, vers un fichier absent ; un lien défini à part, sa cible écrite à la ligne suivante, vers un fichier absent ; un renvoi à un essai T qui n'existe pas, l'un de ses chiffres écrit par son code. Les deux autres, une espace insécable devant la ligne de tirets du tableau des règles de D04, puis devant sa première ligne, n'étaient arrêtées que par `make eprouver`, et par contrecoup : la préparation de deux de ses cas ne retrouvait plus son repère. L'auteur les a refaites sur des copies provisoires : les deux programmes enregistrés la veille, lancés seuls, acceptaient les neuf. **Une cause, sous plusieurs formes.** Le programme de lecture écrit la veille reconnaissait le Markdown par des motifs qui lui étaient propres : il ne voyait pas toutes les formes d'un lien, ne lisait un caractère écrit par son code que dans le texte d'une cellule, et tenait pour une ligne de tableau une ligne qui commence par une espace insécable. Le vérificateur, lui, cherchait encore le titre d'un fichier dans le texte brut, et lisait les numéros de lot et d'essai dans des cellules telles qu'elles sont écrites, cibles et titres de liens compris. **Corrigé, par le moyen que le rapport propose** : `lecture.py` confie le Markdown à un lecteur de Markdown, markdown-it-py, réglé sur CommonMark avec les tableaux ; c'est celui que le contre-lecteur a employé. Les deux programmes jugent ce qu'il affiche : les titres, le texte de chaque cellule, le texte et la cible de chaque lien. Un identifiant, lui, se lit tel qu'il est écrit dans sa cellule, et un renvoi se cherche dans ce qui est écrit comme dans ce qui s'affiche. **Six contrôles ajoutés ou étendus** : toute ligne de tout tableau a autant de cellules que le tableau a de colonnes ; une décision, un scénario, une fiche et un croquis n'ont qu'un titre de premier niveau ; un lien écrit s'affiche en lien, a une cible, et l'ancre qu'il vise est celle d'un titre du fichier visé ; le fichier d'analyse mène à chaque scénario par un lien qui s'affiche ; seuls passent les lettres latines, les chiffres ordinaires et l'espace ordinaire, écrits tels quels ou par leur code ; et cinq écritures que GitHub ou le site mettent en forme autrement que ce lecteur sont refusées hors du code. Les neuf sont refusées, chacune par un message qui la nomme. **Ce que ces contrôles ont trouvé dans la spécification elle-même** : rien. **Seize autres variantes** ont été cherchées ensuite : treize passaient les deux programmes de la veille, deux étaient déjà refusées, et la dernière, un numéro de lot écrit par un chiffre en exposant, arrêtait le vérificateur sur une erreur de programme. **Trente-sept autres** ont été essayées à part contre les contrôles rebâtis : trente-deux sont refusées, et cinq acceptées, qui ne changent rien à ce que la spécification dit ; elles sont dans la [contre-lecture](../contre-lecture/README.md). `make eprouver` rejoue quatre-vingt-dix-huit spécifications faussées, au lieu de soixante-douze : les neuf du contre-lecteur, dont une jugée par les deux programmes, et les seize de l'auteur. **Une dépendance de plus** : les contrôles demandent markdown-it-py, en plus de PyYAML ; c'est proposé au porteur du projet, dans la [mise en place](../mise-en-place.md) |
| Le même jour | `make ordres` : vingt-huit nombres, aucun écart | Le contre-lecteur a relancé le contrôle : les vingt-huit nombres concordent. **Le modèle n'a pas été étendu** : ses trois cas à traiter d'abord sont hors de lui, voir la section 6. Le contrôle lit maintenant le tableau de D04 tel qu'un lecteur de Markdown l'affiche. Une espace insécable devant la ligne de tirets en fait du texte, et c'est une faute pour les deux programmes ; devant une ligne de règle, le tableau s'affiche comme avant, et c'est le contrôle des caractères du vérificateur qui la refuse |

## 6. Ce que ces contrôles ne voient pas, et ce qu'il reste à faire

- Le programme de suivi ne connaît que les formes qu'on lui déclare, plus un « s » ou un « x » final. Un verbe conjugué autrement lui échappe. Il ne sait pas quel sens porte un mot : deux des trois termes recomptés avaient des occurrences d'un autre sens.
- La matrice CRUD vérifie que l'étape citée existe et nomme l'objet. Elle ne vérifie pas que la lettre est la bonne : cela reste une lecture.
- Le vérificateur dit qu'un renvoi existe, pas qu'il est pertinent. `make eprouver` dit que quatre-vingt-dix-huit fautes connues sont refusées, pas qu'il n'en existe pas une quatre-vingt-dix-neuvième : aucune des trente-neuf que le contre-lecteur a trouvées, en six fois, n'était dans la liste du moment. Et il ne lit pas le sens : une cellule qui dit une sottise passe. **Ce qu'il juge est ce qu'affiche un lecteur de Markdown, pas ce qu'affichent GitHub et le site** : GitHub emploie un lecteur de la même famille, avec des ajouts ; le site met en forme avec un autre outil, kramdown, que les contrôles n'emploient pas. Cinq écritures que l'un ou l'autre lit autrement sont refusées hors du code ; rien ne dit que la liste est complète. Et un tableau placé dans une citation ou dans une liste est refusé à tort : la spécification n'en contient pas.
- `make ordres` dit que le tableau de la décision D04 est celui du modèle, pas que le modèle est le bon : le 18 décembre, il ne partait que d'un seul état du site, et c'est le contre-lecteur qui l'a vu. Il a deux commandes et un seul retrait. Il ne joue aucune panne : ni une commande qui meurt, ni une réponse qui se perd, ni un envoi que le serveur écrit après coup, ni l'hébergeur. **Les deux cas du quatrième rapport sont passés par là** : le modèle ne trouvait plus une fin en retard, et le contre-lecteur en a trouvé deux hors de lui. **Ceux du cinquième aussi** : ils se jouent à l'intérieur d'un seul pas du modèle, l'envoi. **Les trois du sixième aussi** : le modèle ne connaît ni l'exemplaire de l'auteur, ni une commande arrêtée entre deux écritures, ni une branche qui revient à un état qu'elle a déjà porté. Une reprise n'y réussit pas toujours : la mise à jour repart deux fois au plus, puis renonce en le disant.
- Les scénarios, les fiches, les lettres et ce fichier ont été écrits par le même agent. Les contrôles attrapent ses incohérences, pas ses erreurs de fond : la [contre-lecture](../contre-lecture/README.md) en a trouvé quatre-vingt-dix. Celle d'un autre modèle en a trouvé d'autres, dont deux qui remettaient en ligne un texte retiré alors que les quarante-sept essais prévus réussissaient. Relisant la reprise, il en a trouvé deux de plus, que les cinquante-quatre essais d'alors laissaient passer. Relisant la seconde reprise, deux encore, que les cinquante-six essais d'alors laissaient passer. Relisant la troisième, deux encore, sur un seul poste cette fois, que les cinquante-huit essais d'alors laissaient passer. Relisant la quatrième, deux encore, dans la fermeture même que la précédente venait d'écrire, que les soixante essais d'alors laissaient passer. Relisant la cinquième, trois encore, dans les gestes de reprise et dans la règle de fermeture que la précédente venait d'écrire, que les soixante-trois essais d'alors laissaient passer.

Ce que la méthode confie à l'humain, et qui n'a pas été fait :

| À faire par le porteur du projet | Où |
| --- | --- |
| Recompter trois termes à la main, de son choix | [suivi.md](suivi.md), avec l'option `--detail` |
| Relire les synonymes fusionnés et les mots à deux sens : l'agent a dressé les listes et les a appliquées sans que personne les coche | [glossaire.md](glossaire.md) |
| Relire les 29 citations par un mot voisin, les 49 mentions sans lettre et les 13 données qu'aucun scénario ne demande | [crud.md](crud.md) |
| Regarder les six croquis | [croquis/](croquis/README.md) |
