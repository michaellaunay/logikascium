---
titre: "CF Analyse"
type: analyse
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-26
metadata_verifiees: false
---
# Remarque générale

Cette analyse applique au projet des copies froides la phase d'analyse de la méthode 2TUP, telle que la décrivent les notes « MU26 00 » à « MU26 08 » : on identifie les acteurs, on fixe un glossaire métier, puis on écrit des scénarios d'usage concrets, que l'on regroupe en cas d'utilisation. Chaque étape contrôle les précédentes.

Elle a été rédigée par un agent (Claude) à partir du [brief](../brief.md), du [journal d'élicitation](../elicitation/journal.md) et de la lecture de l'existant. Tous les fichiers portent `metadata_verifiees: false` : ils attendent leur relecture.

> [!WARNING]
> **Rien n'est réalisé.** Les scénarios décrivent le comportement attendu, pas un logiciel existant. Les personnages (Inès, Karim, Sarah) et les faits qu'on leur prête sont inventés. Les dates sont celles d'un calendrier d'exemple : on y fait comme si les copies froides étaient en service depuis le 1er décembre 2026, avec le dépôt public tel qu'il était le 6 décembre 2026. Les notes citées, elles, existent dans le dépôt public, sauf celle du scénario 14, inventée pour ne prêter de fuite à aucune note réelle. Les textes entre guillemets sont des propositions de libellés. Dans un compte rendu cité, « […] » tient la place des lignes qui ne changent rien au scénario : le compte rendu entier est décrit au [croquis 05](croquis/05-compte-rendu.md). Les nombres cités avec ce dépôt public, 91 cours et 59 projets, sont ceux du 6 décembre 2026 : ce sont des exemples, qu'aucun essai n'attend, et le dépôt public du 24 décembre 2026 porte 92 cours.

# Cahier des charges

- [Le brief](../brief.md) : la demande, mot pour mot.
- [Le besoin](../elicitation/besoin.md) : sa reformulation en douze lignes, après quarante et une réponses.
- [Les hypothèses](../elicitation/hypotheses.md) : ce qu'il a fallu supposer pour écrire la suite.

En une phrase : chaque note publique des cours et des projets reçoit sur le site une page qui se lit sans JavaScript, que les moteurs de recherche peuvent retenir, qui dit qu'elle est une copie et de quand elle date, et qui, quand le navigateur le permet, cède la place à la note du jour dès que le texte de celle-ci est mis en forme, avec ses passages inclus et ses formules.

# Glossaire métier

Voir le [glossaire](glossaire.md). Les scénarios n'emploient que ses mots.

# Acteurs

| Acteur | Nature | Ce qu'il fait |
| --- | --- | --- |
| Auteur | Humain | Écrit les notes, décide de ce qui est public, publie, retire, renomme. Lit le compte rendu |
| Visiteur | Humain | Lit une copie froide, un sommaire ; suit des liens ; passe d'une langue à l'autre par un lien |
| Robot | Automatique, extérieur | Visite les pages pour le compte d'un moteur de recherche. On ne suppose pas qu'il exécute JavaScript |
| Moteur de recherche | Service extérieur | Retient ou non une page, et la propose à ceux qui cherchent |
| Générateur de copies | Automatique, **à réaliser** | Fabrique les copies froides, les sommaires, les pages relais et le plan du site ; tient le registre des copies ; écrit le compte rendu |
| Lecteur de notes | Automatique, **à faire évoluer** | Dans le navigateur : fait la vérification et le remplacement ; affiche les notes hors périmètre, comme aujourd'hui |
| Chaîne de publication | Automatique, existante | Construit le dépôt public, lance le traducteur automatique, envoie le tout à GitHub, puis lance la mise à jour des copies |
| Traducteur automatique | Automatique, existant | Produit les traductions et les range dans le dépôt public |
| GitHub | Service extérieur | Héberge le dépôt public ; répond, ou non, au lecteur de notes |
| Hébergeur | Service extérieur | Sert les fichiers du dépôt du site, sans rien exécuter |

Les personnages gardent leur nom d'un scénario à l'autre :

| Personnage | Qui | Situation |
| --- | --- | --- |
| **Michaël** | L'auteur | Publie depuis son coffre, sur son poste |
| **Inès** | Visiteuse, étudiante en informatique | A coupé JavaScript dans son navigateur |
| **Karim** | Visiteur, administrateur système | Arrive par un moteur de recherche ou par ses marque-pages ; JavaScript fonctionne |
| **Sarah** | Visiteuse, développeuse à Dublin | Navigateur réglé en anglais ; JavaScript fonctionne |

# Cas d'utilisation

```mermaid
flowchart LR
    Ines([Visiteur sans JavaScript])
    Karim([Visiteur avec JavaScript])
    Sarah([Visiteur anglophone])
    Robot([Robot])
    Michael([Auteur])
    Trad([Traducteur automatique])

    UC1[1. Lire une note sans JavaScript]
    UC2[2. Faire retenir une note par un moteur de recherche]
    UC3[3. Lire la note à jour]
    UC4[4. Lire en anglais]
    UC5[5. Mettre à jour les copies]
    UC6[6. Retirer ou renommer une note]
    UC7[7. Publier une traduction]

    Ines --> UC1
    Robot --> UC2
    Karim --> UC3
    Sarah --> UC4
    Michael --> UC5
    Michael --> UC6
    Trad --> UC7
    UC5 -. alimente .-> UC1
    UC5 -. alimente .-> UC2
    UC6 -. passe par .-> UC5
    UC7 -. passe par .-> UC5
    UC4 -. s'appuie sur .-> UC3
```

Chaque cas d'utilisation a au moins un scénario où tout se passe bien et au moins un où quelque chose manque, casse ou se conteste : c'est la règle de la méthode. La première version de cette analyse n'en avait pas pour les cas 2, 6 et 7. La [contre-lecture](../contre-lecture/README.md) l'a relevé ; les scénarios 20, 21 et 22 ont été ajoutés. Le scénario 23 est venu le 25 décembre 2026, d'une réponse du porteur du projet : une note publique qui n'a pas encore sa copie s'affiche comme avant les copies froides (réponse Q36).

| Cas d'utilisation | Où tout se passe bien | Où quelque chose manque, casse ou se conteste |
| --- | --- | --- |
| 1. Lire une note sans JavaScript | 1, 2 | 3 (le lecteur de notes ne peut rien afficher) |
| 2. Faire retenir une note par un moteur de recherche | 4 | 20 (le moteur retient une autre adresse) |
| 3. Lire la note à jour | 5, 6 | 7 (GitHub ne répond pas), 8 (la note a été retirée), 23 (la copie manque encore) |
| 4. Lire en anglais | 9, 10 | 11 (la traduction est en retard) |
| 5. Mettre à jour les copies | 12, 15, 19 | 13 (l'envoi est refusé), 14 (une note n'est pas publique) |
| 6. Retirer ou renommer une note | 16, 17 | 21 (la mise à jour supprimerait trop de copies) |
| 7. Publier une traduction | 18 | 22 (une traduction ne se lit pas) |

Cinq scénarios ont pour acteur principal un programme : le robot (4), le générateur de copies (14, 21, 22), le traducteur automatique (18).

## Gabarit d'un scénario

Tous les scénarios suivent la même forme. Le scénario 2 a servi de modèle aux autres.

| Partie | Ce qu'on y met |
| --- | --- |
| En-tête | `titre` (« CF Scénario NN : » suivi du titre), `numero`, `cas_utilisation`, `acteur_principal`, `nature` (nominal, panne, contestation, garde-fou, acteur automatique), `metadata_verifiees: false`, et le champ `crud` : pour chaque objet touché, les lettres C, R, U, D et les numéros des étapes qui les justifient |
| Titre | À l'infinitif, du point de vue de l'acteur principal |
| Résumé | Trois à cinq lignes : qui, ce qu'il veut, ce qui se passe |
| Acteurs en jeu | Un par ligne, par son nom du glossaire ou son nom de personnage, avec son rôle dans ce scénario |
| Prérequis | La date de l'exemple, l'état du site et du dépôt public, ce qui s'est passé avant |
| Étapes du scénario | Numérotées. Une étape, un acteur, une action. Les mots sont ceux du [glossaire](glossaire.md) ; les textes affichés sont entre guillemets |
| Diagramme de séquence Mermaid | Les mêmes échanges, acteur par acteur |
| Commentaire | Pourquoi ce scénario ; la réponse ou l'hypothèse qu'il joue ; ce qu'il concède |
| Dernière ligne | Le cas d'utilisation, et le lien de retour vers cette page |

# Liste des scénarios concrets

## Cas d'utilisation 1 : Lire une note sans JavaScript

### 1. **Lire un cours sans JavaScript**
- **Acteur** : Visiteur
- **Scénario** : Inès ouvre le sommaire des cours, lit le cours « Docker », suit un lien vers un autre cours puis vers une note hors périmètre. À chaque page, le bandeau de copie lui dit ce qu'elle lit.
- **Fiche** : [scénario 01](scenarios/01-lire-un-cours-sans-javascript.md)

### 2. **Lire une note illustrée sans JavaScript**
- **Acteur** : Visiteur
- **Scénario** : Dessins tracés à l'avance, diagramme donné sous forme de texte, dessin trop lourd ouvert à part, lien mort : ce que devient, sans JavaScript, tout ce qui n'est pas du texte.
- **Fiche** : [scénario 02](scenarios/02-lire-une-note-illustree.md)

### 3. **Ouvrir un ancien lien vers le lecteur de notes**
- **Acteur** : Visiteur
- **Scénario** : Un lien diffusé avant les copies froides mène au lecteur de notes, qui ne peut rien afficher sans JavaScript. Il le dit et montre le chemin des sommaires. Avec JavaScript, il conduit à la copie.
- **Fiche** : [scénario 03](scenarios/03-ouvrir-un-ancien-lien.md)

## Cas d'utilisation 2 : Faire retenir une note par un moteur de recherche

### 4. **Retenir la copie d'un cours**
- **Acteur** : Robot
- **Scénario** : Le robot lit les consignes, le plan du site, puis la copie du cours « SEO » : son texte, son adresse de référence, ce qu'elle déclare de son original. Le moteur de recherche la propose ensuite sous le titre de la note.
- **Fiche** : [scénario 04](scenarios/04-retenir-la-copie-d-un-cours.md)

### 20. **Constater quelle adresse un moteur de recherche a retenue**
- **Acteur** : Auteur
- **Scénario** : Un mois après la mise en service, Michaël interroge le moteur de recherche. Pour un cours, il a retenu l'adresse du site ; pour un autre, celle de la note sur GitHub. Le site a dit ce qu'il avait à dire : rien ne peut obliger le moteur à le suivre.
- **Fiche** : [scénario 20](scenarios/20-constater-l-adresse-retenue.md)

## Cas d'utilisation 3 : Lire la note à jour

### 5. **Lire une copie identique à l'original**
- **Acteur** : Visiteur
- **Scénario** : Karim arrive d'un moteur de recherche. La page fait sa vérification, et constate qu'elle est identique à l'original : son bandeau cesse de parler de copie, et donne la source de la note. Le texte ne bouge pas.
- **Fiche** : [scénario 05](scenarios/05-lire-une-copie-identique.md)

### 6. **Lire une note modifiée depuis sa copie**
- **Acteur** : Visiteur
- **Scénario** : L'original a changé depuis la date de copie. La page fait le remplacement : Karim lit la note à jour, à la même adresse, sans perdre sa place.
- **Fiche** : [scénario 06](scenarios/06-lire-une-note-modifiee.md)

### 7. **Lire une copie quand GitHub ne répond pas**
- **Acteur** : Visiteur
- **Scénario** : La vérification est impossible. La copie reste, et son bandeau dit qu'elle n'a pas pu être vérifiée.
- **Fiche** : [scénario 07](scenarios/07-lire-sans-github.md)

### 8. **Ouvrir la copie d'une note retirée entre-temps**
- **Acteur** : Visiteur
- **Scénario** : La note a été retirée, mais la mise à jour des copies n'a pas encore abouti. La page constate que l'original n'existe plus, masque le texte et le dit.
- **Fiche** : [scénario 08](scenarios/08-ouvrir-une-note-retiree.md)

### 23. **Lire une note qui n'a pas encore sa copie**
- **Acteur** : Visiteur
- **Scénario** : Michaël vient de publier un cours et en donne l'adresse à Karim. La copie n'est pas encore servie : la page introuvable retrouve la note, et le lecteur de notes l'affiche comme avant les copies froides.
- **Fiche** : [scénario 23](scenarios/23-lire-une-note-sans-copie.md)

## Cas d'utilisation 4 : Lire en anglais

### 9. **Lire un cours en anglais**
- **Acteur** : Visiteur
- **Scénario** : Depuis la page d'accueil en anglais, Sarah atteint la copie anglaise du cours « Docker ». Elle y lit le bandeau de copie, l'avis de traduction, et passe à la note française.
- **Fiche** : [scénario 09](scenarios/09-lire-un-cours-en-anglais.md)

### 10. **Suivre un lien vers une note non traduite**
- **Acteur** : Visiteur
- **Scénario** : Le lien est signalé « (in French) » et mène à la copie française. Le sommaire anglais ne liste que ce qui est traduit, et dit combien il en manque.
- **Fiche** : [scénario 10](scenarios/10-suivre-un-lien-non-traduit.md)

### 11. **Lire une traduction en retard sur sa note source**
- **Acteur** : Visiteur
- **Scénario** : La note française a changé, la traduction pas encore. L'avis de traduction le dit ; Sarah doute d'un passage et le vérifie dans la note source.
- **Fiche** : [scénario 11](scenarios/11-lire-une-traduction-en-retard.md)

## Cas d'utilisation 5 : Mettre à jour les copies

### 12. **Publier des notes et mettre à jour leurs copies**
- **Acteur** : Auteur
- **Scénario** : Une seule commande. Après l'envoi des notes, le générateur de copies crée, refait, laisse en l'état ou supprime chaque copie, puis envoie le tout au dépôt du site. Michaël lit le compte rendu.
- **Fiche** : [scénario 12](scenarios/12-publier-et-mettre-a-jour-les-copies.md)

### 13. **Reprendre une mise à jour des copies qui a échoué**
- **Acteur** : Auteur
- **Scénario** : Les notes sont publiées, les copies n'ont pas suivi. Le compte rendu le dit sans détour ; la publication reste acquise ; une commande reprend la mise à jour seule.
- **Fiche** : [scénario 13](scenarios/13-reprendre-apres-un-echec.md)

### 14. **Refuser une note qui n'est pas publique**
- **Acteur** : Générateur de copies
- **Scénario** : Une note qui ne satisfait pas le garde-fou de publication se trouve dans le dépôt public. Le générateur n'en fait pas de copie, supprime celle qui existait, et alerte.
- **Fiche** : [scénario 14](scenarios/14-refuser-une-note-non-publique.md)

### 15. **Changer la présentation des copies**
- **Acteur** : Auteur
- **Scénario** : Michaël modifie le modèle de page et refait toutes les copies, sans publier. Quand il demande l'envoi, la commande refait tout une seconde fois : rien ne change, et c'est à cette condition qu'elle envoie.
- **Fiche** : [scénario 15](scenarios/15-changer-la-presentation.md)

### 19. **Mettre les copies froides en service**
- **Acteur** : Auteur
- **Scénario** : Le premier jour : régler le périmètre, créer toutes les copies, le registre, le plan du site, les consignes aux robots et la page introuvable, corriger la page d'accueil, relire, relier la chaîne de publication au site, faire envoyer le tout par la commande, qui le refait d'abord, imposer HTTPS, soumettre le site aux moteurs de recherche. Ce scénario a été ajouté après coup : c'est la matrice CRUD qui l'a réclamé.
- **Fiche** : [scénario 19](scenarios/19-mettre-en-service.md)

## Cas d'utilisation 6 : Retirer ou renommer une note

### 16. **Retirer une note du domaine public**
- **Acteur** : Auteur
- **Scénario** : La note quitte le dépôt public ; sa copie froide, celle de sa traduction, leurs lignes dans les sommaires et dans le plan du site disparaissent à la mise à jour. Son adresse répond « introuvable ».
- **Fiche** : [scénario 16](scenarios/16-retirer-une-note.md)

### 17. **Renommer une note déjà copiée**
- **Acteur** : Auteur
- **Scénario** : La copie change d'adresse. À l'ancienne adresse, une page relais conduit à la nouvelle : le marque-page de Karim marche toujours.
- **Fiche** : [scénario 17](scenarios/17-renommer-une-note.md)

### 21. **Arrêter une mise à jour qui supprimerait trop de copies**
- **Acteur** : Générateur de copies
- **Scénario** : Un dossier du périmètre est renommé dans le coffre, et le périmètre n'a pas suivi : près de la moitié des copies seraient supprimées. Le générateur s'arrête avant d'avoir rien écrit et le dit. Le périmètre corrigé, les copies changent d'adresse au lieu de disparaître.
- **Fiche** : [scénario 21](scenarios/21-arreter-une-suppression-massive.md)

## Cas d'utilisation 7 : Publier une traduction

### 18. **Livrer la traduction d'un cours**
- **Acteur** : Traducteur automatique
- **Scénario** : La traduction arrive dans le dépôt public. Le générateur crée la copie anglaise, relie les deux langues, et ouvre le sommaire anglais des cours.
- **Fiche** : [scénario 18](scenarios/18-livrer-une-traduction.md)

### 22. **Écarter une traduction dont l'en-tête ne se lit pas**
- **Acteur** : Générateur de copies
- **Scénario** : Dix traductions arrivent ; l'en-tête de l'une est abîmé. Faute de pouvoir prouver qu'elle est publique, le générateur n'en fait pas de copie, traite les neuf autres et le dit.
- **Fiche** : [scénario 22](scenarios/22-ecarter-une-traduction-illisible.md)

# Scénarios hésitants, scénarios écartés

La méthode demande de signaler les scénarios que l'on hésite à inclure. Quatre ont été gardés avec un doute :

| Scénario | Le doute | Pourquoi il reste |
| --- | --- | --- |
| 3. Ouvrir un ancien lien | Il décrit une page d'avant le projet, pas une copie froide | Les liens déjà diffusés sont la seule chose que le projet peut casser chez des tiers |
| 15. Changer la présentation des copies | C'est un geste de maintenance, que l'auteur fera rarement | C'est le seul qui refait tout, puis ne refait rien : il montre que la mise à jour retrouve chaque fois les mêmes fichiers |
| 19. Mettre les copies froides en service | Il ne se joue qu'une fois | Sans lui, personne ne crée le registre des copies, le plan du site, les consignes aux robots ni la page introuvable |
| 20. Constater quelle adresse un moteur a retenue | Aucun programme du projet n'y agit | C'est le critère de réussite du premier enjeu, et le seul échec possible du cas 2 |

Neuf situations n'ont pas de scénario. Chacune a une règle, et la plupart un essai dans la [recette](../recette.md) :

| Situation | Où elle est traitée | Pourquoi pas un scénario |
| --- | --- | --- |
| Une note qui ne se met pas en forme | H63, recette | Même déroulement que le scénario 22, à une règle près |
| Deux notes pour un même identifiant | H86, recette | Un arrêt et un message : rien à dérouler |
| Deux notes pour une même adresse | H11, D02 | Le cas existe aujourd'hui ; il se règle avant la mise en service |
| Une note qui sort du périmètre, ou y entre | H75 | Variante des scénarios 16 et 12 |
| Un dossier ajouté au périmètre | H03 | Variante du scénario 19 |
| Une suppression massive voulue | H72, recette | Le scénario 21 donne la commande ; la jouer n'apprend rien de plus |
| Un robot qui exécute JavaScript | H74 | Il voit ce que voit Karim aux scénarios 5 à 8 |
| Une classe entière derrière une seule connexion | Scénario 7, D06 | C'est le scénario 7, trente fois |
| Une fraude | H81, D12 | Tout le contenu vient de l'auteur. Le cas voisin, un dessin qui porterait de quoi agir sur la page, est une règle et un essai |

# Ce que l'écriture des scénarios a fait apparaître

Aucun de ces points n'était dans le brief ni dans les réponses aux six questions. On ne les voit qu'en déroulant les étapes une à une. Chacun a reçu une réponse par défaut dans les [hypothèses](../elicitation/hypotheses.md) ; aucun n'était tranché quand ce tableau a été écrit. Deux le sont depuis le 22 décembre 2026 : H16 et H35. Trois autres depuis le 23 : H47, H100 et H106, acceptées ; et la dernière ligne a reçu sa réponse, qui écarte le renommage.

| Ce qui est apparu | En écrivant | Réponse par défaut |
| --- | --- | --- |
| **Deux retards différents sur une même page.** Une copie peut être en retard sur son original ; une traduction peut être en retard sur sa note source. Ce ne sont pas les mêmes, et ils ne se corrigent pas au même moment | Scénario 11 | Deux mentions distinctes : le bandeau de copie et l'avis de traduction (H36) |
| **Un sommaire est lui aussi une copie.** Il date, il peut citer une note retirée ou ignorer une note récente | Scénarios 1 et 8 | Il dit sa date et se corrige comme une copie (H32) |
| **Un retrait n'est pas respecté à la même vitesse pour tous.** Avec JavaScript, la page masque le texte dès que la note quitte le dépôt public ; sans JavaScript, la copie se lit jusqu'à la mise à jour suivante | Scénario 8 | C'est le délai accepté par la réponse Q2 (H16, acceptée par la réponse Q11) |
| **La page ne sait pas distinguer une note retirée d'une note renommée.** Dans les deux cas, la note n'est plus à sa place | Fiche QQOQCP 08 | Le bandeau dit « retirée ou renommée » (H16) |
| **Le lecteur de notes doit apprendre l'anglais.** Sans cela, une copie anglaise ne peut ni se vérifier ni se remplacer | Scénario 9 | Le lecteur devient bilingue (H35 ★, acceptée par la réponse Q14) |
| **Un dessin peut être une note.** Seize des dix-sept dessins portent un en-tête, et la page d'accueil pointe sur l'un d'eux | Scénario 2 | Un dessin qui porte un en-tête a sa copie (H02) |
| **Sans JavaScript, un lien vers une note hors périmètre serait une impasse** | Scénario 1 | Il mène à GitHub (H31) |
| **Le bandeau doit donner le jour et l'heure de la vérification.** Sans eux, « vérifié » ne veut rien dire sur une page restée ouverte | Scénario 5 | Jour et heure du poste du visiteur (H53). Depuis la réponse Q10, le bandeau ne les donne plus après un remplacement (H130) ; depuis la réponse Q40, il ne les donne plus du tout, et seule la mention de date d'un sommaire les porte encore (H131) |
| **Il faut deux commandes de plus** : une pour reprendre après un échec, une pour qui travaille sur le site sans publier | Scénarios 13 et 15 | `make copies POUSSER=1` dans le coffre, `make copies` dans le dépôt du site (H23, H25). La seconde y prend aussi `POUSSER=1`, depuis que l'auteur n'envoie plus lui-même ce qu'il a préparé (H106, acceptée par la réponse Q28) |
| **Le lecteur d'aujourd'hui grise à tort 44 liens** sur 53, dont 30 sont le même : il ne retrouve une note ni par ses autres noms, ni sans tenir compte des majuscules, et il prend un lien vers une image pour un lien vers une note. Une copie figerait ces faux liens morts et les donnerait tels quels aux moteurs de recherche | Scénario 2, en cherchant un exemple de lien mort | Retrouver une note comme Obsidian le fait (H47) ; mener à l'image (H100). Ce sont deux des neuf corrections que la réponse Q18 accepte |
| **Le premier jour est un scénario.** Personne ne créait le registre des copies, le plan du site, les consignes aux robots ni la page introuvable | Matrice CRUD | Scénario 19 |
| **Le compte rendu est un écran**, le seul de l'auteur. Les scénarios le citaient sous des formes différentes | Croquis 05 | Un ordre fixe, ce qui demande d'agir en tête (H70) |
| **Les pages écrites à la main ne savent pas ce qui existe en anglais** | Croquis 06 | Elles lisent le registre des copies (H69) |
| **Deux notes réelles recevraient la même adresse** | En appliquant la règle d'adresse aux 166 notes et dessins à en-tête des deux dossiers | Renommer l'une d'elles avant la mise en service : c'était la réponse par défaut. Le porteur du projet a choisi de ne pas s'en occuper (réponse Q21) : une seule des deux a sa copie, celle dont le chemin est le plus petit ([D02](../decisions/D02-adresses.md), H137) |

# Ce que la contre-lecture a fait apparaître

Trois relecteurs hostiles ont rendu quatre-vingt-dix remarques : voir la [contre-lecture](../contre-lecture/README.md). Les plus lourdes ont changé l'analyse :

| Ce qui est apparu | Où | Ce qui a changé |
| --- | --- | --- |
| **Le garde-fou ne protège pas l'auteur de lui-même.** Une note déclarée publique par erreur passe tous les contrôles, puisqu'ils lisent la même déclaration | Scénario 14 | Le compte rendu nomme chaque page nouvelle (H73) |
| **Le message d'un enregistrement est public.** Y écrire le nom d'une note que le garde-fou vient de refuser, c'était publier ce qu'il fallait taire | Scénarios 12 et 14 | Ce message ne donne plus que des nombres (H61) |
| **La date affichée contredisait sa propre règle.** Une copie inchangée garde sa date : les exemples montraient pourtant partout la date de la dernière publication | Scénarios 1 à 9 | Calendrier repris : une copie de la mise en service est datée du 1er décembre |
| **Une liste gardée cinq minutes peut être plus vieille que la copie.** S'y fier ferait remplacer une copie récente par un texte plus ancien | Scénario 5 | Une liste gardée ne sert qu'à confirmer (H20) |
| **Trois cas d'utilisation n'avaient pas de scénario d'échec** | Cas 2, 6 et 7 | Scénarios 20, 21 et 22 |
| **Le lecteur de notes a cinq défauts que les copies auraient figés** : des dates illisibles, un code jamais mis en couleurs, une note sans en-tête affichée quand même, des dessins tracés sans précaution, deux services tiers appelés avant tout programme | [État des lieux](../etat-des-lieux.md) | H77, H78, H79, H81 |
| **Un grand dessin ne se lit pas sans le panneau d'agrandissement**, qui demande JavaScript | Scénario 2 | Chaque dessin s'ouvre seul, à sa taille (H76) |
| **Une note déplacée était masquée comme une note retirée**, alors que le lecteur de notes sait déjà la retrouver par son nom | Scénarios 8 et 21 | La page la cherche avant de masquer (H16) |

Un quatrième relecteur, d'un autre modèle, a lu la spécification une fois enregistrée. Il a trouvé ce que les trois premiers, et les contrôles, avaient laissé passer :

| Ce qui est apparu | Où | Ce qui a changé |
| --- | --- | --- |
| **Garder une copie que l'on n'a pas pu refaire, c'était parfois garder le texte d'une note retirée** : celui qu'elle inclut | Scénario 14, essai T11 | Le retrait passe avant la conservation (H94) |
| **Deux publications pouvaient se croiser**, et la plus lente refaire la copie d'une note que la plus récente venait de retirer | Scénario 13, [D04](../decisions/D04-mise-a-jour-a-la-publication.md) | Une mise à jour repart de GitHub dès que quelque chose a bougé (H95) |
| **Une liste gardée pouvait faire masquer une copie toute neuve** : la règle était écrite, le tableau des étapes ne la suivait pas | Scénario 5, [D06](../decisions/D06-verification-et-remplacement.md) | Hors « identique », aucune conclusion sans liste fraîche (H20) |
| **Un sommaire qui se corrige écrivait le nom d'une note sans l'avoir vérifiée** | [Croquis 04](croquis/04-sommaire.md) | Le garde-fou d'abord, et le même partout (H98) |
| **Une traduction en retard ne pouvait plus cesser de l'être** aux yeux de la page, quand la note française revenait à son texte d'avant | Scénario 11 | La page refait le calcul du traducteur automatique (H83) |
| **Le lecteur de notes a quatre défauts de plus** : les liens vers une partie de la même note laissés tels quels, les parties de même titre confondues, un lien vers une image grisé, un dessin tracé sans garde-fou | [État des lieux](../etat-des-lieux.md) | H98, H99, H100 |
| **Le plan du site aurait daté toutes les pages du même jour** à chaque changement de présentation | Scénario 4 | Il donne le jour où la note a changé (H105) |
| **Trois mesures étaient fausses** : 53 liens grisés et non 56, 972 diagrammes et non 983, dans 94 notes et non 96 | [État des lieux](../etat-des-lieux.md) | Mesures refaites avec le programme du lecteur, et non en comptant des lignes |

Le même relecteur a ensuite relu la reprise. Les deux premières lignes sont dans ce qu'elle venait d'écrire :

| Ce qui est apparu | Où | Ce qui a changé |
| --- | --- | --- |
| **Ce que l'auteur a relu n'est plus forcément ce que le dépôt public donne.** Entre la préparation des copies et leur envoi, une note peut être retirée sans que rien ne bouge sous ses yeux : le premier jour, la chaîne de publication n'est pas encore reliée au site | Scénarios 15 et 19 | L'auteur n'envoie plus lui-même : la commande refait les copies, et n'envoie que si rien n'a changé (H106) |
| **Une commande qui renonce perd sa demande.** Une seconde publication retirait une note, trouvait la mise à jour occupée et s'arrêtait ; la première envoyait ses pages, et plus personne ne devait rien au retrait | Scénario 13, [D04](../decisions/D04-mise-a-jour-a-la-publication.md) | Un tour de publication : la commande attend le sien, et le dit (H107) |
| **« Supprimée » ne se comptait pas partout de la même façon.** Le garde-fou sur le volume comptait les originaux absents, pas les copies qu'une note retirée emporte avec elle | Scénario 21, [D05](../decisions/D05-ne-reecrire-que-ce-qui-change.md) | Le compte porte sur le plan complet, une fois tout fabriqué à blanc (H72) |
| **Un registre servi ne prouve pas qu'une page a disparu** | Scénario 16 | Deux constats distincts : le registre est le bon ; les adresses retirées ne répondent plus (H96) |
| **Une copie anglaise survivait, dans le navigateur, à la note française dont elle vient** | Scénario 8 | La page vérifie aussi la note française (H110) |
| **Une note publique peut rester sans copie**, quand elle ne se met pas en forme et que sa copie d'avant ne peut pas être gardée. Rien ne disait où menaient alors les liens vers elle | Scénario 14, essai T26 | Jusqu'à la mise à jour suivante, elle est traitée comme une note hors périmètre (H109) |
| **Quatre liens réels visent une partie qui n'existe pas** dans la note visée | [État des lieux](../etat-des-lieux.md) | Le lien mène à la note, et le compte rendu le nomme (H108) |
| **Le vérificateur acceptait encore quatre spécifications fausses** : un essai sans scénario, un essai vidé de son texte, un index qui se trompe de fiche, une ligne écrite deux fois avec d'autres espaces | [Contrôles](controles.md) | Les tableaux se lisent cellule par cellule, les numéros se comparent dans les deux sens ; dix-huit spécifications faussées sont rejouées |

Il a relu une troisième fois, le soir du 18 décembre 2026. Les deux premières lignes sont, de nouveau, dans ce que la reprise venait d'écrire :

| Ce qui est apparu | Où | Ce qui a changé |
| --- | --- | --- |
| **Un tour de publication ne vaut que sur un poste.** Sur deux postes, un retrait qui remet le site dans l'état d'où le premier était parti ne laisse rien à envoyer au second ; le premier envoie alors la copie d'une note retirée, et rien ne le refuse | Scénario 13, [D04](../decisions/D04-mise-a-jour-a-la-publication.md) | La mise à jour repose la question à GitHub après son envoi, qu'elle ait envoyé ou non, et repart si le dépôt public a changé (H111). La spécification suppose qu'un seul poste publie (H112) |
| **Le premier jour, les copies partaient avant que la chaîne de publication soit reliée au site.** Un retrait publié entre les deux n'était suivi d'aucune mise à jour, et le plan soumis aux moteurs de recherche contenait la copie | Scénario 19 | La chaîne est reliée avant le premier envoi ; tant que le site n'a pas de périmètre, la mise à jour qu'elle lance n'écrit rien, et le dit (H113) |
| **Une confirmation restée dans un terminal redevenait valable** pour une autre liste de même taille | Scénario 21, [D05](../decisions/D05-ne-reecrire-que-ce-qui-change.md) | Le nombre est suivi de six caractères de contrôle, tirés de la liste annoncée ; le nombre seul est refusé (H72) |
| **Deux règles se contredisaient quand seule la traduction change** : l'une faisait recalculer le retard, l'autre interdisait de relire la note française | Scénario 11, [D06](../decisions/D06-verification-et-remplacement.md) | La page lit la note française une fois, dès que l'une des deux empreintes a changé (H83, H110) |
| **Garder une copie, c'était parfois garder un fichier que le site n'a jamais servi** : une copie retouchée à la main, ou seulement préparée | Scénario 14, essai T11 | Une copie gardée est le fichier de la branche que l'hébergeur sert, repris tel quel (H115) |
| **Une commande qui meurt ne laissait rien.** Arrêtée entre l'envoi des notes et la mise à jour des copies, elle laissait le site en retard sans que personne le sache | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), essai T35 | La commande laisse une trace du tour qu'elle prend ; la suivante commence par dire qu'un tour ne s'est pas terminé (H114) |
| **Le modèle des ordres de passage ne partait que d'un seul état du site.** En changeant ce seul état, le relecteur a fait reparaître trois fins en retard que rien ne dit | [Contrôles](controles.md) | Deux sites de départ, et le constat fait après l'envoi : vingt-huit nombres, au lieu de douze |
| **Les contrôles acceptaient encore cinq spécifications fausses** : deux libellés échangés, deux titres échangés, un essai sorti de son tableau, un essai écrit deux fois sous deux noms, un essai déplacé dans un lot de plus | [Contrôles](controles.md) | Un tableau se reconnaît à ses titres, le plan des lots se compare à la recette ; trente-quatre spécifications faussées sont rejouées |

Il a relu une quatrième fois, le matin du 19 décembre 2026. Les deux premières lignes se produisent sur un seul poste, et hors de ce que le modèle des ordres de passage sait jouer :

| Ce qui est apparu | Où | Ce qui a changé |
| --- | --- | --- |
| **Un envoi dit échoué pouvait aboutir ensuite.** La réponse se perd, la branche relue n'a pas changé, la commande conclut à l'échec. L'auteur retire la note, et la mise à jour qui suit n'a rien à envoyer. Le serveur écrit alors le premier envoi : la copie de la note retirée est en ligne, après un compte rendu qui disait le retrait fait | Scénario 13, [D04](../decisions/D04-mise-a-jour-a-la-publication.md) | Un envoi sans réponse est en suspens : tant qu'il reste noté sur le poste, toute mise à jour qui envoie commence par faire avancer la branche du site, avant de rien lire d'autre (H116) |
| **Un site dont le réglage du périmètre avait disparu passait pour un site qui n'a pas encore ouvert.** Chaque publication réussissait sans toucher aux copies, y compris celle d'une note retirée | Scénario 19, [D04](../decisions/D04-mise-a-jour-a-la-publication.md) | Un site qui a des copies doit avoir un périmètre : sinon la mise à jour s'arrête en erreur, et commence par dire quel retrait attend (H117) |
| **La trace d'un tour disait plus qu'elle ne savait.** Écrite après l'envoi, elle était la même que rien ne soit parti ou que tout le soit ; et une commande qui n'envoie pas l'effaçait | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), [croquis 05](croquis/05-compte-rendu.md) | Chaque envoi est noté avant de partir ; la commande suivante n'affirme d'un envoi sans réponse que ce qu'elle relit sur GitHub ; une commande qui n'envoie pas ne touche pas à la trace (H114) |
| **Une copie gardée pouvait tromper de trois façons** : montrer une image corrigée depuis, porter l'adresse qu'une autre note vient de recevoir, annoncer une traduction retirée | Essais T11 et T36, [D05](../decisions/D05-ne-reecrire-que-ce-qui-change.md), [D07](../decisions/D07-moteurs-de-recherche.md) | Une copie n'est gardée qu'à quatre conditions (H115). Par défaut, corriger une pièce n'est pas la retirer : la question est posée au porteur du projet (H118, question 25 du [besoin](../elicitation/besoin.md)) |
| **La commande qui dit si l'hébergeur a suivi pouvait réussir sans le savoir** : « à confirmer » ne l'arrêtait pas, et rien ne liait ce qu'elle disait des notes à ce qu'elle disait du site | Scénario 19, [croquis 05](croquis/05-compte-rendu.md) | Elle ne réussit que si ses deux lignes sont affirmatives, pour la branche du site telle que la dernière mise à jour l'a laissée (H96) |
| **Les contrôles acceptaient encore sept spécifications fausses** : deux lignes de tirets tronquées, deux numéros d'en-tête changés, un essai recopié sous un numéro en gras, la description d'un lot vidée, un texte d'essai caché dans un commentaire | [Contrôles](controles.md) | Un tableau se reconnaît aussi à sa ligne de tirets, un fichier à l'accord de son nom, de son numéro et de son titre, une cellule à ce qu'elle affiche ; cinquante-quatre spécifications faussées sont rejouées |

Il a relu une cinquième fois, en fin de matinée le même jour ; son rapport a été repris le 20 décembre 2026. Les deux premières lignes sont dans la fermeture que la reprise précédente venait d'écrire. Elles se jouent sur un seul poste, à l'intérieur de ce que le modèle des ordres de passage compte pour un seul pas, l'envoi :

| Ce qui est apparu | Où | Ce qui a changé |
| --- | --- | --- |
| **Un refus était pris pour une preuve.** Pour fermer un envoi resté sans réponse, la mise à jour envoie un enregistrement sans changement. Refusé, elle en déduisait que la branche venait d'avancer, et tenait l'envoi pour fermé. Or un envoi se refuse aussi pour d'autres raisons : un droit d'écrire perdu, une règle posée sur la branche. La branche n'avait pas bougé, et l'envoi resté sans réponse pouvait encore aboutir, avec la copie de la note retirée | Scénario 13, [D04](../decisions/D04-mise-a-jour-a-la-publication.md) | Seule une relecture de la branche ferme un envoi : il est fait si elle le porte, sans suite si elle a quitté l'état dont il partait sans le porter, en suspens sinon. Ni un refus ni un délai n'y changent rien, et rien ne part par-dessus un envoi en suspens (H116) |
| **L'état noté n'était pas forcément celui d'où l'envoi partait.** Le poste demande où en est la branche, puis envoie : ce sont deux échanges. Si la branche change entre les deux, la note dit un départ et GitHub en a reçu un autre : resté sans réponse, cet envoi aurait été dit sans suite alors qu'il pouvait aboutir | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), essai T40 | Un envoi ne part que si GitHub annonce, dans l'échange même où il se fait, la branche dans l'état que le poste vient de noter (H119) |
| **Une reprise des copies ne ferme pas un envoi des notes.** Un envoi qui retire une note du dépôt public, resté sans réponse, peut aboutir après une mise à jour qui n'avait rien à changer : la copie reste alors sur le site, et plus aucune commande n'a rien à dire | Scénario 13, [mise en place](../mise-en-place.md) | La mise à jour relit la branche publique et dit ce qu'il en est ; tant que l'envoi peut aboutir, elle garde sa note, nomme la commande à reprendre et se termine en erreur. **Le fermer n'est pas à la portée de ce projet** : c'est demandé à la chaîne de publication, et posé au porteur du projet (H120, question 26 du [besoin](../elicitation/besoin.md)) |
| **Garder une copie dépendait de l'ordre de lecture.** Chaque copie gardée était comparée à un plan qui dépend lui-même des copies gardées : quand les deux mises en forme d'une note échouent, garder les deux et n'en garder aucune se tenaient | Essai T36, [D08](../decisions/D08-anglais.md) | Les deux langues d'une note se décident ensemble, avant que l'une ou l'autre soit écrite (H121) |
| **Les conditions d'une copie gardée laissaient trois trous** : sa date de copie, retouchée seule ; une image abîmée sous une page intacte ; une image à laquelle la copie ne fait que mener | Essai T11, [D05](../decisions/D05-ne-reecrire-que-ce-qui-change.md) | Une cinquième condition : les fichiers qu'elle montre, ou auxquels elle mène, sont sur la branche et intacts ; le registre garde l'empreinte du fichier entier (H115, H118) |
| **La trace d'un tour se remplaçait d'un tour au suivant** : une commande arrêtée juste après avoir écrit son nom faisait oublier les envois encore en suspens. Et un constat sans réponse disait « envoi accepté » même quand rien n'était parti | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), [croquis 05](croquis/05-compte-rendu.md) | La liste des envois du poste se complète, et la note d'un envoi n'en sort que fermé (H114) ; ce qui est parti se dit de trois façons, selon que les copies, le seul enregistrement sans changement ou rien n'est parti (H95) |
| **Les contrôles acceptaient encore huit spécifications fausses sur onze** : un tableau mis dans un bloc de code, un texte d'essai réduit à un lien sans texte, un lien à titre vers un fichier absent, trois renvois ou numéros écrits avec un zéro de trop ou vers un essai absent, un numéro d'en-tête en double, un autre qui n'était pas un nombre | [Contrôles](controles.md) | Une lecture du Markdown commune aux deux programmes, qui ne voit que ce qu'un lecteur voit ; soixante-douze spécifications faussées sont rejouées |

Il a relu une sixième fois, le 21 décembre 2026. Les trois premières lignes sont hors du modèle des ordres de passage : elles tiennent à l'exemplaire de l'auteur, à une commande qui s'arrête entre deux écritures, et à une branche qui revient en arrière :

| Ce qui est apparu | Où | Ce qui a changé |
| --- | --- | --- |
| **Reprendre son exemplaire pouvait coûter à l'auteur un travail mis de côté.** Les gestes écrits pour cela mettaient de côté, puis retiraient ou reprenaient « la dernière mise de côté », sans regarder laquelle : quand il n'y avait rien à mettre de côté, c'est un travail plus ancien qui partait, ou qui s'appliquait à l'exemplaire | [Mise en place](../mise-en-place.md), [D04](../decisions/D04-mise-a-jour-a-la-publication.md), essai T42 | Une commande du générateur remet les copies préparées dans l'état du dernier enregistrement, sans rien toucher d'autre ; la mise à jour de l'exemplaire met de côté et rend d'elle-même ce qui était en cours (H122) |
| **Une commande arrêtée entre deux écritures préparait le retour d'une copie retirée.** Après un envoi réussi, la branche de l'exemplaire était déplacée avant ce qui est préparé pour le prochain enregistrement : arrêtée entre les deux, la commande laissait préparé le retour de la copie, qu'un enregistrement ordinaire de l'auteur remettait en ligne | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), essai T33 | L'ordre est inversé, et la branche n'est déplacée que si elle est encore celle d'où l'envoi est parti ; sinon la commande n'écrit rien dans l'exemplaire, et le dit (H106) |
| **Un envoi dit sans suite pouvait redevenir possible.** Une branche qui quitte un état, puis y revient, accepte l'envoi qui en partait. Or la chaîne du coffre reconstruit la branche publique, et deux publications d'un même état lui donnent le même enregistrement | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), [mise en place](../mise-en-place.md), essais T39 et T41 | Aucune branche ne revient à un enregistrement qu'elle a déjà porté : pour le dépôt public, chaque publication se termine par un enregistrement neuf, marqué d'un jeton tiré au hasard. **C'est demandé au coffre**, et posé au porteur du projet (H123, question 26 du [besoin](../elicitation/besoin.md)) |
| **Une relecture ne prouve que ce qu'elle rend.** Un état plus ancien que le départ faisait dire « sans suite » d'un envoi qui pouvait aboutir ; et le contrôle de départ ne retenait rien quand il n'était pas en place | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), essais T37 et T40 | Un envoi n'est dit sans suite que si l'état relu descend de celui d'où il est parti ; le contrôle de départ est écrit et vérifié avant chaque envoi, et laisse une preuve de ce qu'il a décidé (H116, H119) |
| **Une copie gardée, ou une page à jour, pouvait montrer ce qu'une note retirée contenait** : par une ligne du registre qui omet une source ; ou, dans le navigateur, par une traduction incluse dont la note française n'est plus publique | Essais T26 et T36, [D06](../decisions/D06-verification-et-remplacement.md) | Une copie n'est gardée que si sa ligne du registre et la page énumèrent les mêmes sources (H115) ; une copie retient tout ce qu'elle inclut, et la page retire elle-même le passage dont le retrait est établi (H124) |
| **Le compte rendu affirmait ce qu'il ne savait pas.** Après un refus, il disait que le site n'avait pas changé, même quand des copies étaient parties plus tôt dans la commande | Scénario 13, [croquis 05](croquis/05-compte-rendu.md) | Il dit ce qui est parti pendant la commande, de trois façons, et ne dit plus rien de ce que le site montre : une autre commande le dit |
| **Les contrôles acceptaient encore neuf spécifications fausses**, dont deux n'étaient arrêtées que par accident : des liens sous des formes que le programme ne reconnaissait pas, un numéro nommé dans la cible ou le titre d'un lien, un titre caché sous un faux titre, un chiffre écrit par son code, une espace insécable devant une ligne de tableau | [Contrôles](controles.md) | Le Markdown est lu par un lecteur de Markdown, et jugé sur ce qu'il affiche ; quatre-vingt-dix-huit spécifications faussées sont rejouées |

Il a relu une septième fois, le 21 décembre 2026 ; son rapport a été repris le 22. Les deux premières lignes sont hors du modèle des ordres de passage. L'une tient à ce que la reprise précédente venait d'écrire pour l'exemplaire de l'auteur ; l'autre était là depuis le début :

| Ce qui est apparu | Où | Ce qui a changé |
| --- | --- | --- |
| **Une lecture en retard faisait revenir une copie retirée, sans aucun envoi en suspens.** Une note est publiée, puis retirée, et sa copie supprimée. Une reprise lit ensuite, du dépôt public, la publication d'avant le retrait, trois fois de suite : elle refait la copie, l'envoie sur une branche du site qui a bien avancé, et dit que tout va bien. Chaque règle était respectée, et aucune n'employait ce que le poste savait avoir publié | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), essai T43 | Le poste garde le dernier état qu'il tient pour acquis de chaque branche, et ne croit pas une lecture qui le ferait revenir en arrière : elle vaut une absence de réponse. Une branche du site réécrite exprès s'admet par un geste de l'auteur (H125) |
| **Mettre son exemplaire à jour changeait ce que l'auteur avait préparé.** La mise à jour met de côté, puis rend les fichiers, pas ce qui était préparé pour le prochain enregistrement : une version préparée pouvait disparaître, ou une retouche partir à sa place. Et la précaution donnée pour les fichiers que Git ne suit pas en manquait | [Mise en place](../mise-en-place.md), [D04](../decisions/D04-mise-a-jour-a-la-publication.md), essai T42 | Rien n'est préparé hors des copies quand l'exemplaire est mis à jour : la commande qui jette ce qui a été préparé le vérifie, compare ce que l'état reçu apporte à ce que Git ne suit pas, et ne donne le geste que si rien n'est à perdre (H122) |
| **Un enregistrement de l'auteur pouvait emporter une copie.** Arrêtée entre ses deux écritures, la commande laisse une copie préparée ; un enregistrement ordinaire l'emporte ; replacé par-dessus le retrait de cette copie, il la remet en ligne. Et l'exemplaire peut changer pendant que la commande y écrit | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), essai T33 | Les commandes des copies refusent de partir tant qu'un enregistrement de l'auteur touche à la zone des copies ; la commande constate après ses deux écritures ce qu'elle ne peut pas empêcher entre elles, et le dit (H106) |
| **Une avance de la branche ne prouve rien sans preuve du départ.** Deux lignes du classement d'un envoi resté sans réponse pouvaient s'appliquer à la fois. Et l'enregistrement qui ferme pouvait être, octet pour octet, un enregistrement que l'auteur avait déjà fait, dont l'envoi à fermer descend | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), essais T37 et T40 | Le classement est ordonné, et la preuve du départ passe avant la comparaison des états ; chaque enregistrement sans changement porte un jeton tiré au hasard ; le tour de publication tient tant que vit un programme que la commande a lancé (H107, H116, H119) |
| **Dans le navigateur, une lecture qui échoue arrêtait la vérification d'une autre note**, et une traduction qui arrive sans qu'aucune empreinte change laissait la page se dire identique | [D06](../decisions/D06-verification-et-remplacement.md), [D08](../decisions/D08-anglais.md), essais T12 et T36 | La page vérifie d'abord ce qu'elle montre déjà, et en retire aussitôt ce dont le retrait est établi ; elle refait à chaque vérification le choix de langue de ce qu'elle inclut (H54, H83, H93, H124) |
| **« Terme pour terme » ne disait pas quels termes.** Deux fiches énuméraient différemment les sources d'une copie, et l'égalité de deux listes ne voit pas un oubli qu'elles partagent | [D05](../decisions/D05-ne-reecrire-que-ce-qui-change.md), essai T26 | La liste des sources est définie une fois, en cinq champs ; les marques posées dans la page à chaque passage servent de troisième témoin (H115) |
| **Le compte rendu affirmait encore ce qu'il ne savait pas** : après un refus, que le dépôt du site portait les copies d'avant la commande | Scénario 13, [croquis 05](croquis/05-compte-rendu.md) | Il ne dit plus que ce que la commande a envoyé |
| **Les contrôles acceptaient encore sept spécifications fausses**, et n'en arrêtaient une huitième que par accident : un numéro porté par le seul texte qui remplace une image, un lien que le navigateur lit autrement que le programme, une ligne de tableau dans une citation, une case à cocher, une formule qui n'affiche rien | [Contrôles](controles.md) | Une image ne nomme plus rien ; une cible de lien est découpée avant d'être décodée ; ce que GitHub rend autrement est refusé ; cent douze spécifications faussées sont rejouées, et six retouches qui doivent passer. Un septième contrôle recalcule les nombres de la règle des deux langues |

Il a relu une huitième fois, le 22 décembre 2026 ; son rapport a été repris le même jour. Les deux premières lignes sont hors du modèle des ordres de passage, et toutes deux dans ce que la reprise précédente venait d'écrire :

| Ce qui est apparu | Où | Ce qui a changé |
| --- | --- | --- |
| **Mettre son exemplaire à jour pouvait effacer un fichier de travail de l'auteur.** Rien n'étant préparé, un fichier que Git ne suit pas, et que le fichier d'exclusions écarte, était remplacé pendant que Git replaçait un à un les enregistrements de l'auteur. La commande ne comparait ce fichier qu'à ce que l'état reçu ajoute, et la mise à jour passait par des états qu'elle ne regardait pas. Git se terminait par le code de la réussite | [Mise en place](../mise-en-place.md), [D04](../decisions/D04-mise-a-jour-a-la-publication.md), essai T42 | Le geste change : l'état reçu est fusionné à ce que l'exemplaire porte, en une fois et sans rien mettre de côté. Rien n'est rejoué, et la commande compare ce que Git ne suit pas à tout ce que l'état reçu a changé depuis l'état commun (H122). Ce que le geste coûte, un enregistrement de fusion dans l'historique du site, est une question posée au porteur du projet |
| **Une publication d'avant la mémoire du poste était crue.** Le poste ne refusait que les lectures qu'il savait dépassées : une publication plus ancienne que sa mémoire, où une note retirée figure encore, passait pour nouvelle, devenait l'état acquis, et faisait refuser ensuite les lectures exactes. Et une mise à jour faite pendant qu'un envoi des notes attendait sa réponse pouvait créer la copie d'une note que cet envoi retirait | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), essais T41 et T43 | Pour le dépôt public, aucune lecture n'écrit plus l'état acquis : le poste ne le tient que de ce qu'il a publié, et ne croit qu'une lecture qui le rend. Un poste qui n'a encore rien publié ainsi s'arrête, et dit de publier d'abord. Tant qu'un envoi des notes attend sa réponse, aucune copie ne change (H120, H125) |
| **La mémoire du poste pouvait se contredire, et son admission retenait trop peu.** Elle tenait en quatre fichiers, écrits l'un après l'autre ; et l'admission d'une réécriture voulue tenait au début d'un nom, sans souvenir des états déjà quittés | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), essai T43 | Un seul fichier, remplacé d'un seul geste ; l'admission prend deux noms entiers, et le poste garde les états que le site a quittés (H87, H114, H125) |
| **Le verrou ne passait pas tout seul au client Git**, quand un programme le lance de la façon ordinaire. Et une fermeture retrouvée au redémarrage laissait « en suspens » l'envoi qu'elle fermait | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), essais T37 et T40 | Chaque programme qui lance un client Git lui passe le fichier du verrou ; le classement d'un envoi a une ligne de plus, et tous les envois notés sont classés sur la même relecture (H107, H116) |
| **Dans le navigateur, des raccords manquaient.** Une note qui change de dossier échappait à la vérification de ce qu'elle inclut ; une autre note pouvait prendre la place d'une note incluse ; une traduction arrivée, et que la règle écarte, laissait en place le passage français ; une réponse tardive pouvait réécrire la page | [D06](../decisions/D06-verification-et-remplacement.md), [D08](../decisions/D08-anglais.md), essais T12, T26 et T36 | Une note déplacée est vérifiée comme les autres ; l'identifiant de chaque source est comparé ; une traduction arrivée est lue avant que rien soit gardé ; une seule vérification écrit dans la page ; les marques se comptent par passage, et un fichier peut avoir deux usages (H93, H94, H97, H115, H124) |
| **Un nombre disait moins que son nom**, et le contrôle des deux langues ne regardait pas la décision que ce nombre accompagne | [Hypothèses](../elicitation/hypotheses.md), essai T36 | Les paires renommées sont comptées à part ; la langue gardée à égalité est calculée, et comparée à ce que disent l'hypothèse et l'essai (H121) |
| **Les contrôles acceptaient huit retouches du contre-lecteur, dont sept faussaient la spécification** : un lien que le navigateur lit autrement que le système de fichiers, un essai cité deux fois dans un lot, une ligne de tableau égarée dans un paragraphe, une image qui vise une page, la décision de H121 inversée | [Contrôles](controles.md) | Les sept sont refusées ; la huitième, une alerte de GitHub, reste admise. Cent vingt-quatre spécifications faussées sont rejouées, et neuf retouches qui doivent passer |

# Ce que la première réponse à une question ouverte a fait apparaître

Le 22 décembre 2026, le porteur du projet a répondu à la première question du [besoin](../elicitation/besoin.md) : un brouillon ne doit jamais être publié ([journal](../elicitation/journal.md), entrée 16). Pour l'appliquer, il a fallu relire le statut des notes publiées et l'outillage du coffre, deux fois : la chaîne de publication a été renforcée entre les deux lectures (entrée 18).

| Ce qui est apparu | Où | Ce qui a changé |
| --- | --- | --- |
| **La chaîne de publication ne lit pas le statut d'une note.** Le dépôt public porte 67 notes au statut `brouillon`, dont 57 dans les deux dossiers | [État des lieux](../etat-des-lieux.md), sections 9 et 11 | Le garde-fou de publication refuse un brouillon, partout où il s'applique (H98). L'hypothèse H01 a sa réponse |
| **Ce qui fait un brouillon n'était pas dit, et l'analyse a d'abord retenu le mauvais critère.** Elle a lu le statut : 57 notes des deux dossiers perdaient leur copie, dont celles de Kunereti, contre le brief. Le même jour, la chaîne renforcée dans le coffre a retenu le dossier : rien de ce qui est rangé sous `brouillons` n'est publié | [État des lieux](../etat-des-lieux.md), section 11 ; [journal](../elicitation/journal.md), entrée 18 | L'analyse suit la chaîne (H126, H127) : aucune note publique n'est un brouillon, et les 150 notes des deux dossiers ont leur copie. Plus rien n'est demandé au coffre sur ce point. La question 28 soumet cette lecture ; la question 29 est sans objet. **Cette ligne est celle du 22 décembre** : depuis la neuvième contre-lecture, la lecture de l'analyse ne décide plus de rien, voir plus bas |
| **Aucun scénario ne joue un brouillon** : le scénario 14 joue une note qui cesse d'être déclarée publique | Scénarios 14 et 19 | Le scénario 14 dit qu'un brouillon est refusé de même ; le scénario 19 a pour prérequis que le dépôt public n'en porte pas ; l'essai R14 le joue, à la variante D8 |
| **Le mot « brouillon » avait déjà un emploi** : depuis la huitième contre-lecture, il désignait un fichier que l'auteur garde dans son exemplaire sans le faire suivre par Git | [Glossaire](glossaire.md), mots qui ont deux sens | Ce fichier s'appelle un « fichier de travail » ; le compte rendu de la contre-lecture garde le mot du rapport |
| **Les deux dossiers sont traduits depuis le 19 décembre 2026.** Le plan plaçait l'anglais en dernier parce qu'aucune de leurs notes ne l'était | [État des lieux](../etat-des-lieux.md), section 9 | Ce que H104 prévoyait s'applique : l'anglais est livré avant la mise en service, ou le site ouvre en français seulement (question 16) |

# Ce que les sept autres réponses ont fait apparaître

Le même jour, le porteur du projet a répondu aux sept autres questions étoilées ([journal](../elicitation/journal.md), entrée 17). Six réponses sont des accords, une donne un texte. Les appliquer a demandé de relire le lecteur de notes, les notes publiées et l'outillage du coffre :

| Ce qui est apparu | Où | Ce qui a changé |
| --- | --- | --- |
| **Une adresse sans copie ne menait nulle part.** La forme des adresses est acceptée à une condition : une telle adresse aboutit à la copie, ou à une page qui sait aller chercher la note. Rien ne le prévoyait | [D10](../decisions/D10-anciennes-adresses.md), [croquis 06](croquis/06-pages-de-secours.md) | Avec JavaScript, la page introuvable cherche la note et conduit au lecteur de notes (H128). Un critère de réussite de plus, un essai de plus, T44, et une étape complétée aux scénarios 10 et 16 |
| **Après un remplacement, le bandeau parlait encore de la copie.** Le porteur du projet en a donné un autre texte : la source de la note sur GitHub, sa date de création et celle de sa mise à jour | [Croquis 02](croquis/02-bandeau.md), [D06](../decisions/D06-verification-et-remplacement.md), scénario 6 | Le texte 3 est le sien, à quatre retouches près (H130). Ni le bandeau ni le pied de page ne donnent alors la date de copie. Les quatre autres textes ne changent pas : c'est une supposition (H131) |
| **Ce texte emploie deux mots que le glossaire réservait** : « source », qui désignait la note française d'une traduction, et « mise à jour », qui désignait l'opération sur les copies | [Glossaire](glossaire.md), mots qui ont deux sens | Deux exceptions gardées et signalées, comme l'était déjà « French original » |
| **Une traduction peut être relue depuis le 19 décembre 2026.** L'outillage du coffre garde ce que l'auteur corrige ; le constat C6 disait le contraire trois jours plus tôt, et l'avis de traduction disait "not reviewed" de toutes | [État des lieux](../etat-des-lieux.md), section 10 | L'avis dit si l'auteur a relu, d'après une propriété de l'en-tête (H132). Aucune des 160 traductions publiques n'est déclarée relue. Depuis la neuvième contre-lecture, cette convention attend d'être confirmée : voir plus bas |
| **Treize blocs sont écrits dans un langage de diagramme que le lecteur de notes ne trace pas** : PlantUML, D2, Graphviz, nomnoml | [État des lieux](../etat-des-lieux.md), section 10 | Ils restent du texte, avec ou sans JavaScript, sans la mention des diagrammes (H133). Tracer les diagrammes à l'avance n'est plus une évolution à étudier |
| **Les mots « aller chercher le markdown » ne disent pas quand.** Lue à la lettre, la réponse ferait télécharger la note à chaque visite | [D06](../decisions/D06-verification-et-remplacement.md) | La page interroge GitHub à chaque ouverture, et ne télécharge la note que si la copie en diffère (H129, question 35). La neuvième contre-lecture a montré qu'elle ne l'interroge pas à chaque ouverture : voir plus bas |
| **Trois mots hors du glossaire étaient entrés dans les scénarios repris** : « porteur », « forme », « lui-même » | [Contrôles](controles.md), tableau de suivi | Reformulés : dans un scénario, le porteur du projet est « l'auteur » |

# Ce que la réponse sur la note sensible a fait apparaître

Le même jour encore, le porteur du projet a répondu à la question 9 du [besoin](../elicitation/besoin.md) : effacer le texte d'une note retirée est fait par la chaîne de publication, qui ne copie que les notes publiques ([journal](../elicitation/journal.md), entrée 18). Pour le vérifier, il a fallu relire cette chaîne :

| Ce qui est apparu | Où | Ce qui a changé |
| --- | --- | --- |
| **La réponse parle du dépôt public, et la question portait sur le dépôt du site.** La chaîne reconstruit le premier à chaque publication. Elle n'écrit pas dans le second, où les copies seront enregistrées : le texte d'une copie supprimée y reste lisible. Cette ligne écrivait aussi, le 22 décembre, que la chaîne retire une note du dépôt public avec tout son historique : c'était trop dire, voir la section sur la neuvième contre-lecture | [État des lieux](../etat-des-lieux.md), sections 11 et 12 | H87 a reçu sa réponse : aucune commande d'effacement. Une hypothèse de plus, H134. Une question de plus, la 36 |
| **L'effacer ne serait pas une commande de plus.** Il faudrait servir les copies depuis un dépôt sans historique, sous d'autres adresses, réécrire à chaque retrait la branche que l'hébergeur sert, ou, voie ajoutée par la neuvième contre-lecture, ne plus enregistrer les copies | [D12](../decisions/D12-ce-que-le-generateur-lit-et-ecrit.md), options écartées ; H123 | Rien : la fiche D12 le dit, dans ce qui la ferait changer |
| **Une réécriture n'efface pas tout de GitHub** : d'après sa documentation, les enregistrements remplacés restent accessibles par leur empreinte | [État des lieux](../etat-des-lieux.md), section 11 | Rien dans ce projet : le constat est rapporté. Il vaut aussi pour le dépôt public, que la chaîne réécrit à chaque publication |
| **La chaîne de publication avait changé depuis la lecture du début de l'après-midi** : elle écarte ce qui est rangé sous un dossier `brouillons` | [État des lieux](../etat-des-lieux.md), section 11 | La lecture de la réponse sur les brouillons est corrigée : voir plus haut |

# Ce que la neuvième contre-lecture a fait apparaître

Le 23 décembre 2026, le contre-lecteur a relu la huitième reprise, et ce que les neuf réponses du porteur du projet avaient fait reprendre ; son rapport a été repris le même jour ([contre-lecture](../contre-lecture/README.md)). Il ne dit aucune remarque bloquante. Les sept premières lignes tiennent à ce qu'il range en tête ; cinq d'entre elles, à ce que l'analyse avait conclu de quatre réponses du porteur du projet :

| Ce qui est apparu | Où | Ce qui a changé |
| --- | --- | --- |
| **L'analyse avait pris sa lecture d'une réponse pour la réponse.** Celle sur les brouillons ne dit ni « dossier » ni « statut ». L'analyse avait retenu le dossier, parce que la chaîne de publication le retient. Si le statut compte aussi, 57 notes des deux dossiers et leurs 57 traductions n'ont pas de copie : 202 fichiers à copier, au lieu de 316 | [État des lieux](../etat-des-lieux.md), section 12 ; [besoin](../elicitation/besoin.md), question 28 | La règle du dossier reste la lecture de l'analyse, et ne décide de rien : aucune mise en service avant la réponse (H01, H126, H127). Le scénario 19 en fait un prérequis ; la question 29 redevient conditionnelle |
| **La chaîne de publication n'ôte pas de l'historique du dépôt public tout ce que l'analyse lui faisait ôter.** L'ancien texte y reste quand une note a été renommée, déplacée ou supprimée, et dans les versions passées d'une note restée publique. Rejoué sur un dépôt fictif : six cas, dont quatre le gardent | [État des lieux](../etat-des-lieux.md), section 12 ; [journal](../elicitation/journal.md), constat C30 | H87 n'est dite acceptée que pour un retrait ordinaire ; H134 ne suppose plus rien pour une publication par erreur ; la question 36 demande à part ce que le site cesse de servir, ce que chaque historique garde, et ce qui le prouve. Le scénario 16 ne dit plus ce que la chaîne fait de cet historique. Trois choses sont demandées au coffre |
| **Une visite peut ne rien demander à GitHub**, alors que l'accord sur les anciens liens pose pour condition que la copie s'affiche, puis déclenche le téléchargement de la note. Pendant cinq minutes, une liste gardée dispense la page de toute question : une note retirée une minute après une première visite se dit encore à jour | [D06](../decisions/D06-verification-et-remplacement.md), essai R08 | H28 est dite acceptée sous une condition que l'analyse ne remplit pas à la lettre ; trois parcours sont décrits (H129) ; la question 35 expose deux choix, et ce que chacun coûte |
| **Mettre son exemplaire à jour pouvait encore remplacer un fichier de travail de l'auteur**, quand un enregistrement a un fichier là où l'autre a un dossier : Git range le fichier en conflit sous un nom qu'il fabrique, et abandonner la fusion le supprime. Et la fusion tapée à la main pouvait réussir sans rien intégrer, selon un réglage de Git | [Mise en place](../mise-en-place.md), [D04](../decisions/D04-mise-a-jour-a-la-publication.md), essai T42 | Plus aucune fusion n'est tapée. Une commande des copies calcule la fusion à part, sans toucher à l'exemplaire, s'arrête avant d'écrire sur un conflit prévu, enregistre la fusion calculée, puis constate ce qu'elle a fait (H122). Un conflit se règle dans un autre exemplaire |
| **Une traduction que l'auteur corrige à la main n'atteignait pas sa copie.** Le mode d'emploi du coffre fait corriger dans le dépôt public ; cet envoi n'est pas une publication du poste, et la mise à jour des copies refuse un état qu'elle ne connaît pas | [État des lieux](../etat-des-lieux.md), section 12 ; [journal](../elicitation/journal.md), constat C32 | Une correction atteint sa copie par une publication (H135) : c'est à confirmer, question 37. Un essai de plus, T47. La mémoire du poste n'est pas élargie pour autant |
| **Une adresse à laquelle répond encore la copie d'une autre note n'aboutit pas.** L'hébergeur ne sert la page introuvable que si rien ne répond : quand une nouvelle note a pris le chemin d'une note retirée, l'ancienne copie est masquée, et rien ne conduit à la nouvelle | [D10](../decisions/D10-anciennes-adresses.md), [croquis 06](croquis/06-pages-de-secours.md) | La promesse d'une adresse qui aboutit s'entend d'une note à qui l'adresse appartient déjà (H97 ; besoin, ligne 12). Le cas dure le temps d'une mise à jour |
| **Dire d'une traduction qu'elle a été relue était une convention de l'analyse.** Rien, dans le coffre, ne donne ce sens à la propriété de l'en-tête que l'avis lisait ; et les dates d'une traduction sont recopiées de la note française | [Journal](../elicitation/journal.md), constat C33 ; [croquis 03](croquis/03-copie-anglaise.md) | La convention ne s'applique que confirmée : d'ici là, l'avis perd seulement "not reviewed" (H132, question 34). Le bandeau dit ce que valent ces dates (H130) |
| **Ce que la page introuvable remet au lecteur de notes n'était pas dit.** Le lecteur pouvait reprendre une liste plus ancienne que celle où la page avait trouvé la note, la manquer, ou retomber sur une note du même nom. Et rien ne disait ce que fait une adresse anglaise avant le lot de l'anglais | [D10](../decisions/D10-anciennes-adresses.md), essais T44 et T45 | La page remet le chemin exact, l'identifiant et la publication, que le lecteur vérifie de nouveau, sans repli par nom ; un refus ne nomme rien ; une adresse anglaise ne mène à rien avant le lot 9 (H104, H128). Un essai sans navigateur de plus, T45, dont les adresses attendues sont écrites à la main |
| **Un fichier sans en-tête rangé sous un dossier de brouillons échappait à la règle** : une image, un dessin brut, retrouvés par leur nom | [D12](../decisions/D12-ce-que-le-generateur-lit-et-ecrit.md), essai T46 | Les chemins interdits sont retirés avant toute recherche, replis par nom compris (H64, H100, H126). Une note rangée depuis sous un tel dossier est écartée sans qu'aucun fichier y soit lu, et sa copie masquée ne nomme plus rien ([D06](../decisions/D06-verification-et-remplacement.md), scénario 8) |
| **La mémoire du poste avait trois défauts.** Une toute première publication, restée sans réponse, relevait de deux règles contraires. Un état acquis que l'exemplaire réservé n'avait pas reçu ne pouvait être comparé à rien. Et dans un historique lu en partie, une absence se concluait à tort | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), essais T37 et T43 | La tentative notée passe avant l'absence de repère ; un état n'est tenu pour acquis qu'une fois gardé dans l'exemplaire réservé ; une absence ne se dit que d'un historique lu en entier (H116, H125) |
| **Pour dire ce qui attend derrière un envoi des notes, la commande fabriquait à blanc**, ce qu'une autre règle interdit | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), [croquis 05](croquis/05-compte-rendu.md), essai T41 | Elle ne fait plus que lire : le registre des copies comparé à la liste des fichiers, trois nombres, et ce que ce décompte ne voit pas (H120) |
| **Le modèle des ordres de passage jouait une règle que la reprise précédente avait remplacée** : entre deux postes, il laissait le premier repartir sur la publication du second | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), [contrôles](controles.md) | Il joue la mémoire du poste : sept règles, cinquante nombres. Entre deux postes, le retard se dit et ne se corrige pas de lui-même (H111, H112) ; la question 24 est réécrite |
| **Les contrôles acceptaient sept spécifications faussées**, dont une réponse du porteur du projet changée dans le journal, et une hypothèse tranchée privée de sa réponse | [Contrôles](controles.md) | Six sont refusées. Chaque entrée du journal a son empreinte ; une réponse est citée, dans ses mots, par l'hypothèse qu'elle tranche. Cent trente-quatre spécifications faussées étaient alors rejouées, et dix retouches qui doivent passer. La septième reste admise par les contrôles : c'est le programme d'un essai qui la refusera |

# Ce que la dixième contre-lecture a fait apparaître

Le 23 décembre 2026, le contre-lecteur a relu la neuvième reprise ; son rapport a été repris le même jour ([contre-lecture](../contre-lecture/README.md)). Il range en tête ce que disent les trois premières lignes ; les deux suivantes viennent juste après :

| Ce qui est apparu | Où | Ce qui a changé |
| --- | --- | --- |
| **Un passage ôté d'une note qui reste publique peut rester en ligne après une mise à jour réussie** : dans sa traduction, tant qu'elle n'est pas refaite ; dans toute copie qui inclut cette traduction ; dans une copie gardée faute de pouvoir la refaire ; et, pour une image remplacée, dans une copie gardée qui la montre. L'analyse traitait ce cas comme une modification ordinaire, et la question 36 le disait réglé | [D08](../decisions/D08-anglais.md), [D12](../decisions/D12-ce-que-le-generateur-lit-et-ecrit.md), essai T48 | Une hypothèse de plus, H136 : ôter un passage est une correction, pas un retrait ; le remède d'aujourd'hui est de retirer la note le temps d'une publication. Une question de plus, la 38. La première partie de la question 36 est réécrite : deux de ses phrases étaient fausses |
| **Une traduction corrigée à la main peut revenir à sa version d'avant.** La mémoire de l'outillage retrouve une traduction par l'empreinte de sa note française : quand cette note revient à un état déjà traduit, c'est la version gardée pour cet état qui est remise en place ; et une écriture en échec y est annoncée comme faite | [État des lieux](../etat-des-lieux.md), section 13 ; [journal](../elicitation/journal.md), constat C36 | Livrer une correction et la conserver sont deux gestes (H135) ; la question 37 les présente, avec la commande que le contre-lecteur préfère. Deux corrections sont demandées au coffre |
| **Une tentative ancienne, relue en retard, pouvait contredire une publication acceptée depuis** : deux règles de la même fiche s'appliquaient, et l'une ramenait l'état acquis en arrière, jusqu'à créer la copie d'une note retirée | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), essais T41 et T43 | L'ordre de la liste des envois décide, pas celui des lectures ; une acceptation ferme, dans la même écriture, les envois plus anciens restés sans réponse (H114, H120, H125) |
| **Le lecteur de notes pouvait vérifier sur une publication dépassée** ce que la page introuvable lui remettait : une note retirée entre les deux pages s'affichait encore. Et l'adresse du lecteur, rouverte plus tard, pouvait mener à la copie d'une autre note du même nom | [D10](../decisions/D10-anciennes-adresses.md), [croquis 06](croquis/06-pages-de-secours.md), essais T44 et T45 | Le lecteur demande où en est le dépôt public à chaque ouverture d'une telle adresse : une question de plus à GitHub, et une seconde exception au délai de H20 (H128 ; question 30). Rouverte après un changement de publication, l'adresse ne mène qu'à la copie de la note qu'elle nomme (H103) |
| **Régler un conflit dans un second exemplaire, par la fusion de Git, pouvait écarter sans un mot ce que l'auteur avait enregistré**, sous deux réglages de Git. Et un fichier seulement annoncé à Git échappait à la lecture de ce qui est préparé | [Mise en place](../mise-en-place.md), [décisions](../decisions/README.md), essai T42 | La commande qui s'arrête sur un conflit donne le geste entier, ces réglages neutralisés, et ce qu'il faut lire avant d'enregistrer ; un fichier annoncé l'arrête aussi (H122) |
| **L'exemplaire réservé pouvait ne pas tenir ce qu'il compare** : créé en empruntant ses enregistrements à un autre dépôt, il les perd au ménage de celui-ci ; et un remplacement posé par Git lui fait dire qu'un envoi abouti n'est pas dans la branche | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), essais T37 et T43 | Un exemplaire réservé qui emprunte, ou qui porte un remplacement, est refusé, et les comparaisons ignorent les remplacements (H125). **Trouvé en rejouant ces refus** : un ancien fichier de greffes produit le même effet, et rien ne le fait ignorer ; il est refusé aussi |
| **La chaîne de publication lit deux fois la branche publique avant de la remplacer**, sans comparer les deux réponses : une correction publiée entre les deux peut être remplacée par l'ancienne, même sous la condition d'envoi que l'analyse demandait | [État des lieux](../etat-des-lieux.md), section 13 ; [journal](../elicitation/journal.md), constat C38 | La demande faite au coffre est complétée : une seule révision pour ce qui est annoncé, repris, noté et attendu à l'envoi, et une condition de création pour une branche qui n'existe pas encore |
| **Ce qui fait un brouillon décidait encore de plus qu'il n'était dit** : les deux notes qui se disputent une adresse ne sont candidates que sous la règle du dossier ; le scénario 19 ne jouait qu'une des deux réponses ; et l'alerte nommait les fichiers d'un dossier `brouillons`, que la règle interdit de nommer | [D02](../decisions/D02-adresses.md), scénario 19, [croquis 05](croquis/05-compte-rendu.md), essai T46 | D02 et le scénario 19 disent ce que l'autre réponse change ; l'alerte nomme le dossier et compte ses fichiers (H126, H127) ; chaque question a son échéance, écrite dans les [lots](../lots.md) |
| **Le modèle des ordres de passage ne dit pas tout ce que ses nombres laissent croire** : une fin dite n'est pas une fin sue ; une lecture en retard au moment du constat laisse dix fins muettes sur cent sept ; et des preuves remises dans le désordre, tant que la chaîne publie sans le tour, ne sont pas jouées | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), essai T27 | Le modèle n'est pas étendu : la fiche écrit ces trois limites, et la question 24 dit la première (H111) |
| **Les contrôles acceptaient onze spécifications faussées de plus, et s'arrêtaient sans message sur une douzième** : parmi elles, une réponse du porteur du projet réduite à un mot, un faux titre d'entrée glissé devant le journal, une entrée réécrite dont on retire l'empreinte | [Contrôles](controles.md) | Les douze sont refusées : une réponse se cite en entier ; le journal est gardé depuis son chapeau, et ses empreintes sont comparées au dernier enregistrement du dépôt. **Un vingtième contrôle** compare ce qu'une fiche de décision dit la fonder à ce que les hypothèses disent peser sur elle : une comparaison faite à la main y avait trouvé un écart deux fois de suite. Cent cinquante-trois spécifications faussées sont rejouées, et quatorze retouches qui doivent passer |

# Ce que quinze réponses de plus ont fait apparaître

Le 23 décembre 2026, le porteur du projet a répondu aux questions 10 à 23 et 25 du [besoin](../elicitation/besoin.md) ([journal](../elicitation/journal.md), entrée 21). La plupart de ces réponses confirment ce que l'analyse proposait, ou choisissent entre deux voies qu'elle présentait. Trois s'appuient sur un fait que l'existant ne montre pas, et une quatrième sur un fait qu'il ne montre qu'en partie : il a fallu aller les lire.

| Ce qui est apparu | Où | Ce qui a changé |
| --- | --- | --- |
| **Trois réponses comptent sur GitHub, ou sur le coffre, pour une chose qu'ils ne font pas.** GitHub ne règle pas la visite des robots sur le site, qui n'a pas de consignes ; il ne choisit pas entre deux notes de même adresse, puisque c'est la mise à jour des copies qui écrit le fichier servi ; et le `Makefile` du coffre ne fait pas attendre une commande qu'une autre ait fini | [État des lieux](../etat-des-lieux.md), section 14 ; [journal](../elicitation/journal.md), constats C40, C42 et C45 | Ce que chaque réponse décide est appliqué, et ce qu'elle suppose est dit dans la question qui la suit. H40 est gardée, et la question 41 soumet cette lecture ; H137 écrit la règle que GitHub ne donne pas, et la question 39 la soumet ; H107 n'est pas tranchée, et la question 21 reste posée |
| **Deux notes de même adresse n'arrêtent plus la mise à jour : il faut donc dire laquelle est servie.** Sans règle, ce serait la dernière traitée, et elle pourrait changer d'une mise à jour à l'autre. Le cas n'est pas à venir : deux notes de Kunereti le présentent, parce que la règle d'adresse rapproche deux noms qu'Obsidian distingue | [D02](../decisions/D02-adresses.md), [croquis 05](croquis/05-compte-rendu.md), [croquis 06](croquis/06-pages-de-secours.md), essais T14, T36, T44 et T45 | H11 est rejetée pour ce cas, et H137 écrite : l'adresse va à la note dont le chemin vient le premier ; l'autre n'a pas de copie, sa traduction non plus, et le compte rendu la nomme à chaque mise à jour. Aujourd'hui, c'est la note d'index de l'analyse de Kunereti qui reste sans page. Deux arrêts demeurent : un nom qui ne donne aucune adresse, et un nom qui donne celle d'un sommaire |
| **Le bandeau court ne dit plus de quelle note la page est la copie, ni que l'original fait foi.** Et la rédaction retenue n'écrivait que trois des six textes qui parlent de la copie | [Croquis 02](croquis/02-bandeau.md), [D01](../decisions/D01-une-note-une-adresse.md), [D06](../decisions/D06-verification-et-remplacement.md), scénarios 1, 5, 7, 9 et 11 | H14 est rejetée, et H138 écrite : les trois textes manquants sont de l'agent, sur le même modèle, et la question 40 les soumet. À l'écran, « Conforme à la version GitHub » remplace « à jour » ; les noms des états du bandeau ne changent pas |
| **Les deux CV restent des liens, et le site sera pourtant servi tel quel.** La documentation de l'hébergeur ne dit pas ce que deviennent de tels liens sans son outil | [D11](../decisions/D11-servir-le-site-tel-quel.md), essai T10 ; [journal](../elicitation/journal.md), constat C46 | La recommandation de les remplacer est retirée. L'essai T10 en décide, sur une copie du dépôt d'abord : si les deux CV n'y sont plus servis tels quels, le site réel ne change pas, et le porteur du projet choisit |
| **La liste des notes publiques ne viendra pas de ce projet.** La réponse la laisse au coffre, qui ne la publie pas : ses notes d'index ne donnent ni les chemins, ni les identifiants, ni les autres noms ; et un lien mort n'arrête pas sa chaîne | [D06](../decisions/D06-verification-et-remplacement.md) ; [journal](../elicitation/journal.md), constats C43 et C44 | Rien : les deux limites de H80 demeurent, et la fiche dit ce que cette liste lèverait si le coffre la publiait un jour |
| **Une hypothèse peut recevoir deux réponses, et les contrôles n'en jugeaient qu'une.** H91 et H98 en citent deux du même jour ; H16, une de chaque jour | [Contrôles](controles.md) | Le contrôle des réponses citées juge chaque citation d'une colonne « Tranché », sous le jour écrit juste avant elle. Cinq spécifications faussées de plus sont rejouées, cent cinquante-huit en tout, et quinze retouches qui doivent passer |

Trois des questions rappelées au porteur du projet n'ont pas de réponse : la 24, la 26 et la 27. Sa réponse numérotée 24 portait sur la question 25 : la liste qui lui avait été rappelée passait de 23 à 25, et son affichage l'avait renumérotée ([journal](../elicitation/journal.md), entrée 21).

# Ce que la onzième contre-lecture a fait apparaître

Le 24 décembre 2026, le contre-lecteur a relu la reprise qui a suivi les quinze réponses du 23 ; son rapport a été repris le même jour ([contre-lecture](../contre-lecture/README.md)). Le même jour, le porteur du projet a dit avoir mis à jour les notes encore marquées comme brouillons hors du dossier ([journal](../elicitation/journal.md), entrée 22). Le contre-lecteur range en tête ce que disent la première et la sixième ligne ; les lignes 3, 5 et 7, et la dernière, viennent juste après :

| Ce qui est apparu | Où | Ce qui a changé |
| --- | --- | --- |
| **À une adresse anglaise que deux notes donnent, la page introuvable pouvait afficher la traduction de l'autre note.** Elle cherchait une traduction qui donne l'adresse, et passait à la suivante après un refus : la traduction de la note retenue manquant, celle de l'autre s'affichait, sous l'adresse et les déclarations de la première | [D02](../decisions/D02-adresses.md), [D08](../decisions/D08-anglais.md), [croquis 06](croquis/06-pages-de-secours.md), essais T36 et T45 | Les hypothèses H137 et H128 sont récrites : le choix se fait une fois, entre les notes françaises, et vaut pour les deux langues ; l'adresse anglaise n'appartient qu'à la traduction de la note retenue, cherchée à son chemin exact |
| **La note retenue n'a pas une place acquise, et « le premier » ne disait pas dans quel ordre.** Une troisième note, au chemin plus petit, prend l'adresse sans que les deux autres bougent ; un renommage peut ne rien changer. Et le lecteur de notes range ses listes dans l'ordre alphabétique français, qui désigne ici l'autre note | [D02](../decisions/D02-adresses.md), [D03](../decisions/D03-un-seul-programme-de-mise-en-forme.md), [D05](../decisions/D05-ne-reecrire-que-ce-qui-change.md), essais T14, T44 et T49 | H137 : le plus petit des chemins alors candidats, pris en entier et comparés octet par octet ; une seule fonction fait cette comparaison, dans le programme commun. Un essai de plus, T49, la joue seule, puis sur six états du dépôt public d'essai |
| **Un lien d'une copie gardée peut ouvrir une autre note que celle qu'il annonce** : la copie n'est pas retouchée, et l'adresse où mène son lien peut être passée à une autre note. L'hypothèse H115 disait d'un tel lien qu'il menait à la page introuvable | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), [D06](../decisions/D06-verification-et-remplacement.md), [D10](../decisions/D10-anciennes-adresses.md), [croquis 05](croquis/05-compte-rendu.md), essai T50 | Une hypothèse de plus, H139 : la mise à jour le voit, garde la copie, et le compte rendu le signale à part. L'autre choix, ne pas garder la copie, est une question de plus, la 43 |
| **Le sommaire qui se corrige ajoutait la note que la règle laisse sans copie**, quand l'hypothèse H109 l'écartait des sommaires | [Croquis 04](croquis/04-sommaire.md), [D12](../decisions/D12-ce-que-le-generateur-lit-et-ecrit.md), essai T44 | Les deux tiennent ensemble, et c'est dit : le sommaire servi ne la liste pas ; celui qui se corrige l'ajoute, par son chemin exact et son identifiant |
| **Servir le site tel quel retire plus de pages que prévu, et l'essai ne peut pas se faire sur une copie qui porte le nom du site.** L'outil de l'hébergeur fait une page de chaque fichier Markdown du dossier `docs/` : 122 le 24 décembre 2026, dont cette spécification. Et le fichier qui donne son nom au site ne peut pas servir deux sites | [D11](../decisions/D11-servir-le-site-tel-quel.md), essai T10, [lots](../lots.md), lot 0 | L'hypothèse H45 est récrite, et une question de plus, la 42, demande si ces pages peuvent disparaître. L'essai T10 est récrit : inventaire par famille de pages, copie d'essai sans ce fichier, témoin, CV essayés deux fois, règle d'arrêt, puis le site réel |
| **Retirer une note ne retire pas toujours une image** : une autre copie, gardée faute d'avoir pu être refaite, peut la montrer encore, et son fichier reste servi. Et rien ne borne le temps qu'une copie gardée peut attendre | [D05](../decisions/D05-ne-reecrire-que-ce-qui-change.md), essais T11 et T48 | H136 est complétée : le geste est de supprimer ou de renommer le fichier de l'image. La lecture de la réponse Q30, qui acceptait ce délai, n'avait pas été soumise : c'est la question 44 |
| **Le bandeau taisait ce que la page savait** : quand GitHub a répondu, que la source a changé et que la page n'a pas pu se refaire, elle disait seulement que la copie n'avait pas pu être vérifiée | [Croquis 02](croquis/02-bandeau.md), [D06](../decisions/D06-verification-et-remplacement.md), essais T12, T36 et T48, scénarios 9 et 11 | L'état « non vérifiée » a deux textes (H138, H54, H83, H124). Le texte anglais d'une copie vérifiée reprend le début que la première contre-lecture avait écrit |
| **Deux lectures de l'agent passaient pour des réponses** : que le site se passe de la liste des notes publiques (réponse Q24), et qu'une image corrigée peut attendre (réponse Q30) | [Besoin](../elicitation/besoin.md), questions 44 et 45 ; [hypothèses](../elicitation/hypotheses.md) H80 et H118 | Les deux colonnes « Tranché » disent ce qui vient de la réponse et ce qui vient de l'agent ; deux questions de plus |
| **Trois constats disaient plus que ce qui avait été lu** : la limite de poids d'une page est celle du robot de Google pour son moteur de recherche ; un site sans consignes laisse lire, sans y obliger, et pour ce nom de domaine seulement | [D07](../decisions/D07-moteurs-de-recherche.md) ; [état des lieux](../etat-des-lieux.md), section 15 | Les hypothèses H08 et H40 et la décision D07 le disent ; constats C50 et C52 |
| **Les notes marquées comme brouillons hors du dossier ne le sont plus.** La déclaration du porteur du projet a été vérifiée sur le dépôt public, republié dans la nuit : plus aucun en-tête n'y porte ce statut. Les deux lectures de la question 28 donnent les mêmes copies, 318 fichiers pour 316 pages | [Besoin](../elicitation/besoin.md), question 28 ; [D02](../decisions/D02-adresses.md) ; [lots](../lots.md) ; scénario 19 | La question 28 ne porte plus que sur la règle, et la mise en service attend toujours sa réponse. Les deux notes de même adresse sont candidates sous les deux lectures : le cas se présente dès la première mise à jour |
| **Douze spécifications faussées passaient les contrôles**, dont cinq par le contrôle des réponses citées | [Contrôles](controles.md), section 5 | Le journal dit quelles hypothèses citent chaque réponse, et le contrôle compare dans les deux sens. Deux contrôles de plus : les numéros d'une liste, et les textes du bandeau, qui n'ont plus qu'une source. Trois des douze passent encore, et c'est écrit |

Quatre choses que le rapport propose ne sont pas suivies, ou pas d'office. Le texte d'une note qui n'est plus publiée ne change pas : le porteur du projet l'a accepté avec le masquage, et la question 40 lui présente la rédaction que le contre-lecteur propose. Le compte rendu ne dit pas depuis quand une copie gardée attend : la question 44 demande d'abord si ce délai doit avoir une borne. Aucun motif n'est ajouté pour chaque paraphrase : le contre-lecteur lui-même le déconseille. Et son essai de deux commandes lancées ensemble dans le coffre n'a pas été rejoué : l'agent ne lance aucune commande du coffre, et il a relu les lignes du `Makefile` qui le montrent.

# Ce que cinq réponses du 24 décembre 2026 ont fait apparaître

Le 24 décembre 2026, le porteur du projet a répondu aux questions 21, 24, 26, 27 et 28 du [besoin](../elicitation/besoin.md) ([journal](../elicitation/journal.md), entrée 23). Une réponse confirme ce que l'analyse demandait ; les quatre autres lui retirent une chose qu'elle supposait, demandait ou construisait. Trois s'appuient sur un fait : il a fallu aller le lire.

| Ce qui est apparu | Où | Ce qui a changé |
| --- | --- | --- |
| **Le coffre tient le tour de publication, et le prend avant de construire.** `make publier` et `make traduire` attendent leur tour depuis le 24 décembre 2026 : sur un poste, deux publications ne se croisent plus, et l'envoi périmé que l'attente seule laissait passer disparaît | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), « Le tour » ; [état des lieux](../etat-des-lieux.md), section 16 ; [croquis 05](croquis/05-compte-rendu.md) ; essais T27 et T40 | H107 est acceptée. Les commandes des copies prennent le même tour, par le même fichier, et écrivent la même trace ; le croquis 05 donne les mots de la chaîne tels qu'ils ont été relevés. Restent à ce projet le passage du verrou à chaque client Git qu'il lance, et le lancement de la mise à jour depuis le programme qui tient le tour ([mise en place](../mise-en-place.md)) |
| **Plusieurs postes publient, et rien dans l'outillage n'ordonne leurs publications.** La réponse s'en remet à l'usage de Git dans le coffre. La chaîne ne vérifie pas que le coffre est à jour avec son dépôt distant, et envoie le dépôt public en force : un coffre en retard peut republier une note qu'un autre poste venait de retirer | [D04](../decisions/D04-mise-a-jour-a-la-publication.md) ; [mise en place](../mise-en-place.md), « Dans le coffre » ; [recette](../recette.md), limites ; [journal](../elicitation/journal.md), constat C55 | H112 est rejetée : aucun verrou commun n'est construit ni demandé. Ce que la décision D04 disait hors de son hypothèse de marche en fait partie : chaque poste ne croit du dépôt public que ce qu'il y a publié (H125). Une question de plus, la 46 : faire refuser par la chaîne un coffre qui n'est pas à jour |
| **Aucun envoi des notes n'est plus suivi.** Les quatre demandes faites au coffre tombent, et avec elles ce que l'analyse construisait dessus : la liste des envois des notes, leur fermeture, la suspension des copies, le jeton d'une publication | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), « Un envoi resté sans réponse » ; [croquis 05](croquis/05-compte-rendu.md) ; essais T37, T41 et T43 ; [lots](../lots.md), lot 7 | H114, H120 et H123 sont rejetées pour le dépôt public, et gardées pour le dépôt du site. L'état que le poste tient pour acquis du dépôt public ne vient plus que du nom que la chaîne remet à la mise à jour qu'elle lance. Un envoi des notes refusé, ou resté sans réponse, arrête la chaîne avant la mise à jour : les copies sont en retard jusqu'à la publication suivante |
| **Ce rejet fait revenir un cas que la huitième contre-lecture avait fait fermer.** Un envoi qui retirait une note aboutit sans que le poste le sache ; une lecture rend en retard l'état d'avant, que le poste tient encore pour acquis, et elle est crue ; si la copie de cette note manquait encore au site, elle est créée après le retrait | [D04](../decisions/D04-mise-a-jour-a-la-publication.md) ; [hypothèses](../elicitation/hypotheses.md) H120 et H125 ; essai T41 ; [recette](../recette.md), limites | C'est écrit comme une limite, que la réponse accepte : il y faut une réponse perdue, une lecture en retard, que personne n'a observée chez GitHub, et une copie manquante ; la publication suivante la supprime |
| **L'auteur met lui-même son exemplaire à jour, avec Git.** Il replace ses enregistrements et règle les conflits à mesure : la commande qui fusionnait, son calcul fait à part et le second exemplaire n'ont plus d'objet | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), « Quand c'est l'auteur qui envoie » ; [mise en place](../mise-en-place.md) ; [croquis 05](croquis/05-compte-rendu.md) ; essais T33 et T42 | H122 est rejetée pour la fusion, et gardée pour `make copies JETER=1`, qui ne dit plus ce que la mise à jour trouvera sur son chemin. Ce que les contre-lectures avaient rejoué de ce geste reste écrit, comme un coût que ce projet ne garde plus. Deux lectures de l'agent sont soumises : c'est la question 47 |
| **Un brouillon est une note qui en porte le statut, et la chaîne ne lit pas le statut.** Sous un dossier `brouillons`, rien n'est publié ; ailleurs, un brouillon publié l'est parce que l'auteur l'a voulu, et garde son statut. Mais une note part dès qu'elle porte ses deux propriétés de publication : rien, dans le coffre, ne distingue un brouillon forcé d'un autre | [Glossaire](glossaire.md) ; [D03](../decisions/D03-un-seul-programme-de-mise-en-forme.md), [D12](../decisions/D12-ce-que-le-generateur-lit-et-ecrit.md) ; [croquis 01](croquis/01-copie-froide.md) ; [journal](../elicitation/journal.md), constats C56 et C57 | H126 est rejetée pour ce qui fait un brouillon, et sa règle des copies confirmée ; H01 est complétée. Le verrou de la mise en service est levé. Une hypothèse de plus, H140 : la fiche de la copie dit le statut, et rien d'autre ne le marque ; c'est la question 48. La question 29 est reposée : ce que forcer une publication veut dire dans le coffre |
| **Deux essais faisaient dire à une commande ce qu'elle ne peut pas savoir.** `make copies EN_LIGNE=1`, devant une publication que le poste ne tient pas pour acquise, répond que les notes sont à confirmer : les essais T27 et T35 lui faisaient dire que le dépôt public avait changé | [Recette](../recette.md), essais T27 et T35 ; [croquis 05](croquis/05-compte-rendu.md) | Les deux phrases sont corrigées. Le croquis 05 donne à cette réponse sa propre suite : relancer si la lecture est en retard, publier d'ici sinon |

Ce que ces réponses ne disent pas, et que l'analyse a dû lire, est soumis au porteur du projet : trois questions de plus, de 46 à 48, et la question 29, reposée. Les questions 21, 24 et 26 à 28 sont closes ; vingt restent ouvertes, de la 29 à la 48.

# Ce que la douzième contre-lecture a fait apparaître

Le 25 décembre 2026, le contre-lecteur a relu les deux reprises du 24, celle de son onzième rapport et celle des cinq réponses du porteur du projet ; son rapport a été repris le même jour ([contre-lecture](../contre-lecture/README.md) ; [journal](../elicitation/journal.md), entrée 24). Il dit bloquant ce que disent les quatre premières lignes ; il demande de trancher la cinquième avant qu'un premier brouillon soit proposé aux moteurs de recherche, et de corriger les trois suivantes avant les lots concernés :

| Ce qui est apparu | Où | Ce qui a changé |
| --- | --- | --- |
| **La commande qui jette les copies préparées pouvait supprimer un dépôt Git entier.** Rangé à la place d'un fichier suivi, une copie ou le plan du site, il était remplacé avec son historique, et les deux vérifications qui suivent réussissaient. Une fusion lancée sans la conclure n'arrêtait pas non plus la commande | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), « Quand c'est l'auteur qui envoie » ; [croquis 05](croquis/05-compte-rendu.md) ; essai T42 ; [état des lieux](../etat-des-lieux.md), section 17 | H122 est complétée : la commande examine l'exemplaire et la zone avant d'écrire, et refuse de partir devant un dépôt Git, un dossier qui ne se lit pas, ou une opération de Git inachevée, qu'elle nomme. L'essai T42 joue cinq endroits et quatre opérations. Un fichier suivi devenu simple dossier n'est pas refusé |
| **Après le retour d'une note retirée au dépôt public, la traduction d'une autre note en faisait refaire la copie.** La chaîne de traduction part du dépôt public tel qu'il est, et la mise à jour tenait pour acquis tout nom qu'elle lui remet : la décision D04 assurait qu'aucune copie n'en était refaite | [D04](../decisions/D04-mise-a-jour-a-la-publication.md) ; [croquis 05](croquis/05-compte-rendu.md) ; essai T41 ; fiche QQOQCP du scénario 18 ; [journal](../elicitation/journal.md), constat C61 | Une hypothèse de plus, H141 : ce nom n'est tenu pour acquis que s'il prolonge ce que le poste a publié, sans rien changer hors des traductions ; sinon la mise à jour dit que la traduction est publiée, que les copies n'ont pas suivi, et de publier d'abord. La règle suit la proposition du contre-lecteur, et la question 49 la soumet |
| **Deux postes dont le coffre est à jour peuvent annuler un retrait**, si leurs publications se chevauchent : le premier construit avec la note, le second la retire et publie, le premier envoie en force ce qu'il avait construit. Aucune lecture en retard n'y est nécessaire | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), « Une quatrième » ; [hypothèses](../elicitation/hypotheses.md) H112 ; fiche QQOQCP du scénario 12 ; [journal](../elicitation/journal.md), constat C62 | **Le cas n'est pas fermé.** L'analyse écrit ce qu'elle suppose : l'auteur mène chaque publication à son terme avant d'en commencer une autre. La question 46 le fait confirmer. Ce qui le fermerait sans dépendre de l'usage est une modification du coffre, que la réponse Q33 lui laisse, et que ce projet ne redemande pas |
| **L'essai d'un envoi ancien donnait une seule fin à deux gestes que Git ne traite pas de même.** Un envoi en force retenu après l'annonce est refusé si la branche a changé d'enregistrement, et aboutit si elle porte de nouveau le même | Essai T41 ; [lots](../lots.md), lot 0 ; [journal](../elicitation/journal.md), constat C60 | L'essai joue l'envoi ancien de trois façons, et dit la fin de chacune. Ce que GitHub fait d'un envoi en force qu'il retient reste à constater au lot 0 |
| **Une note déjà publique qui repasse au statut `brouillon` reste publiée, sans que l'auteur ait rien forcé** : elle garde ses deux marques de publication, et la chaîne ne lit pas le statut. L'analyse en déduisait qu'il l'avait voulu | [Besoin](../elicitation/besoin.md), questions 29 et 48 ; [hypothèses](../elicitation/hypotheses.md) H140 ; [croquis 05](croquis/05-compte-rendu.md), ligne 12 quater ; essai T5 | La question 29 isole ce cas. Le compte rendu de chaque mise à jour nomme les notes publiées qui portent ce statut : c'est là que l'auteur verrait la première. Sa copie n'est pas retenue d'office : la réponse Q35 veut qu'un brouillon publié le soit avec son statut |
| **Trois textes attendaient du dépôt public un nombre qu'il n'a plus** : 473 fichiers Markdown, quand il en porte 715. Et une hypothèse comptait 91 cours, quand ils sont 92 | [D03](../decisions/D03-un-seul-programme-de-mise-en-forme.md) ; [lots](../lots.md), lot 1 ; essais T1 et T18 ; [hypothèses](../elicitation/hypotheses.md) H49 | Les essais T1 et T18 fixent la publication sur laquelle ils travaillent et comptent eux-mêmes, puis sont rejoués sur celle du jour. Les nombres portent leur jour ; ceux des scénarios sont dits des exemples, qu'aucun essai n'attend |
| **Deux notes de même adresse étaient une erreur à un endroit, et une information à un autre** : la décision D04 poursuivait la mise à jour, puis imposait une sortie en erreur, quand l'essai T14 attend une réussite | [D04](../decisions/D04-mise-a-jour-a-la-publication.md) ; [hypothèses](../elicitation/hypotheses.md) H70 ; essais T14 et T49 | Ce n'est une erreur nulle part. Les essais constatent le code de la commande entière, celui de sa relance, et ce que devient la ligne du compte rendu le jour où une autre note échoue vraiment |
| **Un essai confondait deux codes** : le programme du coffre qui renonce à attendre le tour rend le code 75, et `make`, qui l'a lancé, rend le code 2 | Essai T27 ; [croquis 05](croquis/05-compte-rendu.md) ; [état des lieux](../etat-des-lieux.md), sections 16 et 17 | L'essai constate le code aux deux niveaux, et le diagnostic écrit |
| **Une adresse pouvait mener à deux notes selon la langue, et rien ne disait laquelle de deux anciennes titulaires y laisse sa page relais.** Une note traduite est renommée, une autre prend son ancienne adresse française : l'ancienne adresse anglaise menait encore à la première. Et la page introuvable pouvait comparer d'autres notes que la mise à jour | [D02](../decisions/D02-adresses.md), [D05](../decisions/D05-ne-reecrire-que-ce-qui-change.md), [D10](../decisions/D10-anciennes-adresses.md) ; [croquis 06](croquis/06-pages-de-secours.md) ; essais T20, T36 et T45 | Une hypothèse de plus, H142 : une adresse a un seul titulaire, dans les deux langues ; la reprise d'une adresse est définitive ; la page introuvable compare les mêmes candidates que la mise à jour. La règle suit les propositions du contre-lecteur, et la question 50 la soumet |
| **Renommer une image ne la retire pas** : son adresse sur le site tient à ses octets, et son fichier reste servi tant qu'une copie le montre. L'hypothèse H136 donnait ce geste pour un retrait | [D05](../decisions/D05-ne-reecrire-que-ce-qui-change.md) ; [hypothèses](../elicitation/hypotheses.md) H118 et H136 ; essais T11 et T48 | Le geste qui fait partir une image est de supprimer son fichier, ou d'en changer le contenu, partout où le dépôt public porte ces octets. La question 38 le dit, et dit que la rédaction d'avant proposait de renommer |
| **Un texte de bandeau en affirmait plus que la page n'en sait, et le sommaire n'avait qu'un texte d'échec.** Le second texte d'une copie non vérifiée dit que la source a changé, quand c'est peut-être un passage inclus, ou la place de la note ; et un sommaire qui venait d'enlever des lignes se disait « non vérifié » | [Croquis 02](croquis/02-bandeau.md), [croquis 04](croquis/04-sommaire.md) ; [D06](../decisions/D06-verification-et-remplacement.md) ; essais T12, T31, T32 et T36 | « La source » est définie : tout ce dont la page est faite. Le sommaire a deux textes d'échec, dans les deux langues. Trois rédactions sont posées au porteur du projet, à la question 40 : le texte plus précis que propose le contre-lecteur, le second texte du sommaire, et les mots d'une copie masquée |
| **Une citation ne vaut pas accord sur toute une hypothèse.** Des réponses étaient citées par des lignes dont elles ne décident qu'une clause : la liste des notes publiques, les notes de même adresse, le nombre de postes | [Hypothèses](../elicitation/hypotheses.md), en tête, et H11, H16, H80, H112, H118, H120 et H122 ; [besoin](../elicitation/besoin.md), questions 39, 45 et 46 | Sept colonnes « Tranché » sont complétées après leur citation, sans que les mots cités changent : chacune dit la clause que la réponse décide, et la question qui porte le reste. La règle de lecture est écrite en tête du fichier |
| **Le générateur prenait pour acquis le tour qu'il hérite de la chaîne, sans regarder ce qu'il reçoit** | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), « Le tour » ; essai T40 ; [état des lieux](../etat-des-lieux.md), section 17 | Il examine ce qu'il reçoit avant de s'en servir : le chemin, le fichier resté ouvert, et le verrou. Sinon il le dit, et se termine en erreur sans rien lire ni fabriquer. L'essai joue l'héritage ordinaire, quatre héritages incohérents, et un programme qui survit à celui qui l'a lancé |
| **Douze spécifications faussées passaient les contrôles**, dont dix réunies | [Contrôles](controles.md), section 5 | Onze sont refusées. Un contrôle de plus, le vingt-troisième : un lien mène au fichier que ses mots nomment. Trois sont resserrés : les réponses citées, les textes du bandeau, les écritures que GitHub lit autrement que du texte. La douzième passe encore, et c'est écrit : ce qu'un essai constate ne se juge pas avant qu'il existe |

Sept choses que le rapport propose ne sont pas suivies, ou pas d'office. Fermer le cas des deux postes demande une modification du coffre, que la réponse Q33 lui laisse : la question 46 fait confirmer ce que l'analyse suppose. La copie d'une note qui repasse au statut `brouillon` n'est pas retenue : la retenir d'office serait trancher la question 29 à la place du porteur du projet. Deux textes de bandeau ne sont pas changés d'office : la question 40 les présente. Les citations ne sont pas produites depuis le journal par un programme : les colonnes « Tranché » restent des phrases que l'agent propose, et le contrôle des réponses citées cherche au journal les mots qu'elles prêtent. Les deux premières colonnes de l'hypothèse H126 ne sont pas récrites : une hypothèse tranchée garde ce qu'elle supposait, et sa colonne « Tranché » se lit en premier. Et un fichier suivi devenu simple dossier, sans dépôt Git, n'est pas refusé par la commande qui jette : la zone est celle du générateur, et la commande y enlève, par sa règle même, tout ce que le dernier enregistrement n'y met pas.

Deux questions de plus sont posées au porteur du projet, la 49 et la 50, et dix sont reprises ; vingt-deux restent ouvertes, de la 29 à la 50. Le contre-lecteur recommande de trancher d'abord la question 29.

# Ce que la réponse du 25 décembre 2026 a fait apparaître

Le 25 décembre 2026, à 23 h 25, le porteur du projet a répondu à la question 30 du [besoin](../elicitation/besoin.md) ([journal](../elicitation/journal.md), entrée 25). Sa réponse va plus loin que la question : elle dit ce que fait une adresse sans copie, à quoi sert une copie, et quand elle cède la place. Elle s'appuie sur ce que le lecteur de notes faisait avant les copies froides : il a fallu aller le lire.

| Ce qui est apparu | Où | Ce qui a changé |
| --- | --- | --- |
| **Une note publique sans copie s'affiche comme avant les copies froides**, par le lecteur de notes, avec son message de chargement. La réponse ne pose que deux conditions, et la règle vaut pour toute note publique | [D10](../decisions/D10-anciennes-adresses.md) ; [hypothèses](../elicitation/hypotheses.md), H128 ; [scénario 23](scenarios/23-lire-une-note-sans-copie.md) ; essais R23 et T44 | H128 est acceptée dans sa règle. Le cas, qui n'était qu'une règle et un essai, devient le scénario 23, avec sa fiche et son essai. Deux lectures de l'agent sont soumises : l'adresse où la note se lit, et la question de plus posée à GitHub ; c'est la question 52 |
| **La copie est là pour accélérer, non pour tenir la place de la note.** Elle reste à l'écran tant que la note du jour n'est pas entièrement mise en forme | [Besoin](../elicitation/besoin.md), lignes 6 et 12 ; [D06](../decisions/D06-verification-et-remplacement.md), étape 5 ; [D09](../decisions/D09-ce-qui-est-trace-a-l-avance.md) ; [scénario 06](scenarios/06-lire-une-note-modifiee.md) ; essai R06 | La page remplaçait dès le texte mis en forme, puis mettait le code en couleurs et traçait les diagrammes sous les yeux du visiteur. Elle prépare maintenant la page à part, tracés compris, et remplace en une fois. Une hypothèse de plus, H143 : ce que couvre « entièrement calculée », une borne de huit secondes, et « plus récente » lu dans les empreintes et non dans une date ; c'est la question 51 |
| **Le lecteur d'aujourd'hui affiche le texte avant d'avoir fini** : les passages inclus, les dessins, les formules et les diagrammes arrivent ensuite, et un diagramme se trace dans la page affichée, sans que rien en attende la fin | [État des lieux](../etat-des-lieux.md), section 18 ; [journal](../elicitation/journal.md), constat C66 | Pour une note sans copie, le lecteur garde cet ordre : la réponse demande l'affichage d'avant. Pour une page refaite, les tracés se font à part, dans une partie de la page qui existe sans se voir : un moyen de plus au [tableau des moyens](../decisions/README.md) |
| **La réponse redit, pour la troisième fois, un parcours que l'analyse ne suit pas à la lettre** : la copie s'affiche, le navigateur charge la note, puis la compare. L'analyse compare d'abord des empreintes, ne charge la note que si elle a changé, et ne demande rien pendant cinq minutes | [Hypothèses](../elicitation/hypotheses.md), H129 ; [besoin](../elicitation/besoin.md), question 35 ; [D06](../decisions/D06-verification-et-remplacement.md), première option écartée | Rien n'est changé d'office : la réponse portait sur une autre question, et ne dit rien des cinq minutes ni des soixante questions de l'heure. H129 est complétée sans être tranchée, et la question 35 dit que c'est à elle d'en décider |

Deux questions de plus sont posées au porteur du projet, la 51 et la 52, et la question 35 est complétée. La question 30 est close ; vingt-trois restent ouvertes : la 29, et les questions 31 à 52.

# Ce que la réponse du 26 décembre 2026 a fait apparaître

Le 26 décembre 2026, à 1 h 06, le porteur du projet a répondu à la question 51 du [besoin](../elicitation/besoin.md) ([journal](../elicitation/journal.md), entrée 26). Sa réponse corrige une lecture que l'agent avait faite la veille, en confirme deux, et nomme un moyen que le dépôt public ne donne pas tel quel : il a fallu aller voir ce que git et GitHub disent d'une note.

| Ce qui est apparu | Où | Ce qui a changé |
| --- | --- | --- |
| **La copie n'attend que le texte de la note du jour, ses passages inclus et ses formules.** Les dessins, le code en couleurs et les diagrammes peuvent s'afficher à mesure | [D06](../decisions/D06-verification-et-remplacement.md), étapes 5 et 7 ; [D09](../decisions/D09-ce-qui-est-trace-a-l-avance.md) ; [scénario 06](scenarios/06-lire-une-note-modifiee.md) ; essai T51 | L'agent attendait aussi les tracés : c'est corrigé. La page refaite se prépare hors de l'écran, remplace la copie en une fois, puis trace dans la page affichée. Le scénario 6 a une étape de plus. Aucun diagramme ne se trace plus hors de la page affichée : le moyen ajouté la veille est retiré du [tableau des moyens](../decisions/README.md) |
| **La borne de huit secondes est acceptée** | [Hypothèses](../elicitation/hypotheses.md), H143 ; [D06](../decisions/D06-verification-et-remplacement.md), étape 5 | Elle vaut pour ce qui reste attendu. Ce que la page fait, à la borne, d'un passage inclus ou d'une formule en retard est une lecture de l'agent : c'est le troisième point de la question 53 |
| **Devant une note sans copie, le lecteur de notes affiche dès qu'il a du texte**, et ne fait pas attendre | [D10](../decisions/D10-anciennes-adresses.md) ; [scénario 23](scenarios/23-lire-une-note-sans-copie.md) ; essai T44 | Rien ne change : le scénario 23 décrivait déjà cet ordre, qui est celui du lecteur d'aujourd'hui. La lecture est confirmée |
| **« Plus récente » s'entend au sens de git, par un numéro de commit.** Or git numérote les états du dépôt, pas les notes ; la chaîne de publication reconstruit le dépôt public et l'envoie en force, si bien que ces numéros ne durent pas d'une publication à l'autre ; et la copie n'en retient aucun | [État des lieux](../etat-des-lieux.md), section 19 ; [journal](../elicitation/journal.md), constats C67 à C69 ; [hypothèses](../elicitation/hypotheses.md), H144 | Le sens est appliqué, non la lettre : la page compare, comme avant, les empreintes que git donne aux fichiers. Une hypothèse de plus, H144. Ce que la lettre permettrait d'ajouter, un numéro de commit gardé par le site, est proposé : ce sont les deux premiers points de la question 53 |

Une question de plus est posée au porteur du projet, la 53, et la question 35 est complétée une seconde fois. La question 51 est close ; vingt-trois restent ouvertes : la 29, les questions 31 à 50, la 52 et la 53.

# Ce que trois réponses de plus, le 26 décembre 2026, ont fait apparaître

Le 26 décembre 2026, à 8 h 11, le porteur du projet a répondu aux questions 31, 32 et 33 du [besoin](../elicitation/besoin.md) ([journal](../elicitation/journal.md), entrée 27). Une réponse confirme ce que l'analyse proposait pour les dessins ; les deux autres changent les mots du bandeau, et disent à qui sa phrase est destinée : au lecteur, et à l'indexation de Google. Il a fallu aller voir ce qu'un moteur de recherche lit de cette phrase.

| Ce qui est apparu | Où | Ce qui a changé |
| --- | --- | --- |
| **Un SVG ne se donne jamais en texte** : le navigateur l'affiche de lui-même, et il doit rester interprétable sans JavaScript | [D09](../decisions/D09-ce-qui-est-trace-a-l-avance.md) ; [scénario 02](scenarios/02-lire-une-note-illustree.md) ; essai R02 | Les dessins restent tracés à l'avance (H133, acceptée). Une ligne de D09 dit ce qu'il advient d'un SVG qu'une note écrirait dans son texte. Aucune note des deux dossiers ne montre d'image SVG ni n'en écrit : l'essai R02 le constate sur une note d'essai |
| **Après une vérification réussie, le bandeau dit où est la source de la note, dans les mots de l'auteur**, que la note ait été remplacée ou que la copie soit identique à l'original | [Croquis 02](croquis/02-bandeau.md) ; [D06](../decisions/D06-verification-et-remplacement.md) ; scénarios 5, 6, 9 et 11 ; essais R05 et R06 | Le bandeau a cinq textes pour cinq états, au lieu de six. Le texte qui disait la copie conforme n'a plus cours. H130 est acceptée pour ce que sa phrase donne, et rejetée pour ses premiers mots ; H131 est rejetée pour la copie identique |
| **Le bandeau ne dit plus quand la page a été vérifiée, ni qu'elle l'a été** | [D06](../decisions/D06-verification-et-remplacement.md), règles et dernière conséquence ; [hypothèses](../elicitation/hypotheses.md), H53 ; essais R05, R08, R11 et T28 | L'heure d'une vérification ne se lit plus que dans la mention de date d'un sommaire. Pendant les cinq minutes où une liste gardée confirme une copie, rien ne dit plus de quand date cette liste : la question 35 en est complétée |
| **La phrase est destinée aussi à l'indexation de Google, et le fichier de la copie ne la porte pas.** La page l'écrit après une vérification réussie ; un programme qui n'exécute rien lit le premier texte du bandeau, qui ne dit la source que par son lien | [D07](../decisions/D07-moteurs-de-recherche.md) ; [état des lieux](../etat-des-lieux.md), section 20 ; [journal](../elicitation/journal.md), constat C70 | Rien n'est changé d'office au premier texte, que la réponse ne nomme pas. Rien n'interdit à un robot qui exécute JavaScript d'interroger GitHub : les deux services que la page interroge ne publient pas de consignes aux robots. Ce qu'il en obtient reste à mesurer (H74). La question 54 demande s'il faut écrire la source dans le premier texte |
| **Deux adresses sur trois changent quand elles sont codées** : celles de 214 des 318 fichiers, 212 pour une espace ou une lettre accentuée, et deux pour un signe plus. La plus longue compte 174 caractères comme elle se lit ; codée, la plus longue en compte 216 | [État des lieux](../etat-des-lieux.md), section 20 ; [tableau des moyens](../decisions/README.md) | L'adresse est écrite comme elle se lit, et le lien qu'elle porte a la forme codée (H145). L'essai R05 le constate sur une note dont le nom porte un accent, des espaces et des `+` |
| **Une copie identique n'a pas relu sa note** : elle n'a, pour dates, que celles qu'elle porte | [Croquis 02](croquis/02-bandeau.md) ; [scénario 05](scenarios/05-lire-une-copie-identique.md) ; fiches QQOQCP 05 et 09 | Ses deux dates sont celles de sa fiche, et son pied de page garde le jour de la copie (H145) |

Une question de plus est posée au porteur du projet, la 54 ; la question 40 est réduite, et la question 35 complétée une troisième fois. Les questions 31, 32 et 33 sont closes ; vingt et une restent ouvertes : la 29, les questions 34 à 50, la 52, la 53 et la 54.

# Ce que la réponse à la question 54, le 26 décembre 2026, a fait apparaître

Le 26 décembre 2026, à 14 h 10, le porteur du projet a répondu aux cinq points de la question 54 du [besoin](../elicitation/besoin.md) ([journal](../elicitation/journal.md), entrée 28). Trois points confirment ce que l'analyse avait écrit le matin ; un autre corrige une lecture qu'elle avait faite ; le dernier met la source de la note dans chaque texte du bandeau. Il a fallu calculer ce que ces textes occupent sur un téléphone, et relire ce que Google écrit d'un lien dont le texte est une adresse.

| Ce qui est apparu | Où | Ce qui a changé |
| --- | --- | --- |
| **La source doit toujours être présente.** La phrase du porteur du projet termine chaque texte qui montre une note : à l'arrivée, après une vérification, et quand la vérification échoue | [Croquis 02](croquis/02-bandeau.md) ; [D06](../decisions/D06-verification-et-remplacement.md) ; [D07](../decisions/D07-moteurs-de-recherche.md) ; scénarios 1, 4, 7, 9 et 11 ; essais R01, R04, R07 et T4 | Le lien de cinq mots vers l'original quitte le bandeau : l'adresse, écrite en entier, est le lien. La phrase est dans le fichier de chaque copie, où la lit un programme qui n'exécute rien. Tant que la page n'a rien vérifié, elle s'arrête après l'adresse, sans les dates de la note : c'est une lecture de l'agent (H146) |
| **Une copie identique à l'original retrouve un texte à elle.** L'analyse avait lu, dans la réponse du matin, qu'elle prenait la phrase d'une note remplacée telle quelle : le porteur du projet a corrigé cette lecture | [Croquis 02](croquis/02-bandeau.md) ; [scénario 05](scenarios/05-lire-une-copie-identique.md) ; [hypothèses](../elicitation/hypotheses.md), H131, H145 et H53 ; fiches QQOQCP 05 et 09 ; essais R05, R08, R11 et T28 | Le bandeau a de nouveau six textes pour cinq états. Celui d'une copie identique donne le jour de la copie, le jour et l'heure de la vérification, puis la phrase et les deux dates que la copie porte. La page redit qu'elle a été vérifiée, et quand. Les mots qui le disent sont de l'agent (H146) |
| **Le bandeau s'allonge, et l'estimation donnée avec la question était trop basse.** À quarante caractères par ligne, sur un téléphone, le texte de l'arrivée tenait en trois lignes : il en compte de cinq à huit selon la note, et celui d'une copie identique de huit à onze. La question annonçait cinq ou six lignes pour une note sur deux, sept ou huit pour la plus longue, et pour le seul texte d'une note remplacée | [État des lieux](../etat-des-lieux.md), section 21 ; [journal](../elicitation/journal.md), constat C74 ; essais R05 et T23 | L'adresse reste écrite en entier, comme le porteur du projet l'a choisi. Le calcul est écrit sous sa réponse, à la question 54, et dans H146. Ce n'est pas une mesure : la largeur d'une ligne est supposée, et l'essai T23 compte les lignes sur un téléphone |
| **Google ne dit pas ce qu'un moteur fait de cette phrase.** Sa documentation dit qu'un texte marqué ne sert pas d'extrait, et rien de plus sur ce texte ; qu'un texte de lien doit décrire et rester court, et que les mots placés avant et après un lien comptent. Elle ne dit rien d'un lien dont le texte est une adresse | [État des lieux](../etat-des-lieux.md), section 21 ; [journal](../elicitation/journal.md), constat C75 ; [D07](../decisions/D07-moteurs-de-recherche.md) | Le bandeau reste marqué pour ne pas servir d'extrait (H18). La phrase fournit les mots placés avant le lien, et le pied de page garde un lien de trois mots vers la même adresse. Ce qu'un moteur en retient reste à mesurer (H74) ; ce qu'un lecteur d'écran lit de l'adresse n'a pas été essayé |
| **La source n'est pas écrite à deux endroits** : dans le texte d'une copie masquée, où la page ne nomme plus la note, et dans la mention de date d'un sommaire, dont le lien mène au dossier | [Croquis 02](croquis/02-bandeau.md) ; [croquis 04](croquis/04-sommaire.md) ; [hypothèses](../elicitation/hypotheses.md), H146 | Rien n'y est changé. C'est une lecture de l'agent, alors que la réponse dit « toujours » : la question 55 la soumet |

Une question de plus est posée au porteur du projet, la 55 : elle soumet ce que l'agent a écrit au-delà de sa réponse. La question 54 est close. La question 40 est réduite de nouveau : la place du lien n'est plus à confirmer. La question 35 est reprise : une copie rouverte dans les cinq minutes est dite identique à sa source, sous l'heure de la première visite. Vingt et une questions restent ouvertes : la 29, les questions 34 à 50, la 52, la 53 et la 55.

# Contrôles

Ces fichiers et ces programmes contrôlent les scénarios et ce qui en découle. Deux fichiers sont fabriqués par un programme et ne s'éditent pas à la main.

| Contrôle | Fichier | Fabriqué par |
| --- | --- | --- |
| Chaque terme du glossaire est-il employé, et où ? | [suivi.md](suivi.md) | `make suivi` |
| Chaque scénario dit-il qui, quoi, où, quand, comment, combien, pourquoi ? | [qqoqcp/](qqoqcp/README.md) | un agent, à relire |
| Chaque objet est-il créé, lu, modifié et supprimé quelque part ? | [crud.md](crud.md) | `make crud` |
| Chaque scénario a-t-il un écran ? Un texte déborde-t-il d'un croquis ? | [croquis/](croquis/README.md) | un agent, à relire ; `make croquis` pour les débordements |
| Les liens, les numéros, les tableaux et les en-têtes sont-ils cohérents, tels qu'ils s'affichent ? | Tous | `make verifier` |
| Les contrôles refusent-ils une spécification faussée, et acceptent-ils ce que rien n'interdit ? | Une copie provisoire, faussée deux cent deux fois, et retouchée vingt-huit fois | `make eprouver` |
| Les nombres que cite la décision D04 sont-ils ceux que donne le modèle ? | [D04](../decisions/D04-mise-a-jour-a-la-publication.md) | `make ordres` |
| Les nombres que cite l'hypothèse H121, et la langue qu'elle garde à égalité, sont-ils ceux que donne l'énumération des deux langues ? | [Hypothèses](../elicitation/hypotheses.md) | `make langues` |

Ce que ces contrôles ont montré, et ce qui en a été fait, est consigné dans [controles.md](controles.md).
