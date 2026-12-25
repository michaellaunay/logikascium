---
titre: "CF Scénario 19 : Mettre les copies froides en service"
type: scenario
numero: 19
cas_utilisation: 5
acteur_principal: "Auteur"
nature: "nominal"
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-24
metadata_verifiees: false
crud:
  Périmètre:
    C: [1]
  Note publique:
    R: [3, 9]
  Dessin:
    R: [3]
  Copie froide:
    C: [3]
    R: [7, 9, 10]
  Sommaire:
    C: [3]
    R: [7]
  Registre des copies:
    C: [3]
    R: [9, 10]
  Plan du site:
    C: [3]
  Compte rendu:
    C: [4, 8, 9]
    R: [4, 8, 9]
  Consignes aux robots:
    C: [5]
  Page introuvable:
    C: [5]
  Page d'accueil:
    U: [6]
---
# **Mettre les copies froides en service**
## Résumé
Le premier jour, le site n'a aucune copie froide, ni plan du site, ni consignes aux robots. Michaël règle le périmètre, lance la première mise à jour des copies dans son exemplaire du dépôt du site et relit le résultat. Il relie la chaîne de publication au site et publie une fois, puis fait envoyer les copies par la commande, qui les refait d'abord. Il fait enfin ce qu'aucun programme ne peut faire à sa place : imposer HTTPS chez l'hébergeur et soumettre le site aux moteurs de recherche.

## Acteurs en jeu
- **Michaël** : l'auteur.
- **Générateur de copies** : fait la première mise à jour des copies, puis l'envoie.
- **Chaîne de publication** : apprend où se trouve le dépôt du site, et publie une fois, avant le premier envoi.
- **GitHub** : donne le dépôt public ; reçoit le dépôt du site.
- **Hébergeur** : met le site en ligne ; reçoit le réglage HTTPS.
- **Moteur de recherche** : reçoit l'adresse du site et de son plan.

## Prérequis
- Nous sommes le 1er décembre 2026. Le générateur de copies et le lecteur de notes modifié sont prêts, et la recette est passée.
- Le périmètre compte 148 notes et 16 dessins qui portent un en-tête de note. Aucune note n'y a de traduction.
- Le dépôt public ne porte aucun brouillon : la chaîne de publication n'en envoie pas.
- Michaël a confirmé ce qui fait un brouillon : le dossier `brouillons` où un fichier est rangé, et non ce que l'en-tête d'une note déclare. Sans cette confirmation, la mise en service ne commence pas.
- Le site n'a ni plan du site, ni consignes aux robots, ni page introuvable.
- Dans le coffre, la chaîne de publication sait lancer la mise à jour des copies : il ne lui manque que l'emplacement du dépôt du site.
- Dans le périmètre, aucune note ne donne la même adresse qu'une autre.
- Il a noté ce que le moteur de recherche sait aujourd'hui des dix notes qu'il suivra (scénario 20).

## Étapes du scénario
1. Michaël fixe le périmètre : `cours` et `projets`.
2. Il tape `make copies` dans son exemplaire du dépôt du site.
3. Le générateur de copies lit le dépôt public sur GitHub et applique le garde-fou de publication à chaque note. Il crée les 164 copies froides, trace à part le dessin trop lourd pour une page, crée les sommaires français, le registre des copies et le plan du site.
4. Le générateur de copies écrit le compte rendu, que Michaël lit : « Copies froides : 164 créées, 0 refaite, 0 supprimée, 0 inchangée. Pages nouvelles : 164, dont la liste est dans le registre des copies. Anglais : aucune traduction dans le périmètre. 1 copie dépasse 2 Mo : cours/Obsidian OSIA… Rien n'a été envoyé. »
5. Il ajoute au site les deux fichiers écrits pour l'occasion : les consignes aux robots et la page introuvable.
6. Il corrige la page d'accueil : ses liens vers des notes du périmètre visent maintenant les copies froides, ses liens vers les dossiers `cours` et `projets` visent les sommaires, et le message qu'elle affiche sans JavaScript donne les liens vers les sommaires.
7. Sur son poste, il ouvre trois copies froides dans son navigateur, sans JavaScript puis avec, et parcourt les sommaires.
8. Dans son coffre, il indique à la chaîne de publication où se trouve l'exemplaire du dépôt du site réservé à la mise à jour des copies. Il y tape `make publier POUSSER=1` : la chaîne de publication publie, puis lance la mise à jour des copies, dont le compte rendu tient en deux lignes : « Copies froides : le site n'a pas encore de périmètre. Rien n'a été envoyé. »
9. Dans son exemplaire du dépôt du site, il enregistre ce qu'il a écrit lui-même aux étapes 1, 5 et 6. Puis il tape `make copies POUSSER=1`. Le générateur de copies refait la mise à jour, à partir du dépôt public tel que GitHub le donne à cet instant. Rien n'a changé depuis l'étape 3 : chaque fichier est bien celui que le registre des copies décrit. Il enregistre alors les copies froides et envoie le tout à GitHub. L'envoi fait, il redemande à GitHub où en est le dépôt public : il n'a pas changé. Le compte rendu se termine par « Envoi au dépôt du site : fait. »
10. L'hébergeur met le site en ligne. Michaël tape `make copies EN_LIGNE=1` : la commande lui dit que le site sert bien ce qui a été envoyé. Sur le site en ligne, il ouvre un ancien lien vers le lecteur de notes. Le lecteur de notes lit le registre des copies et le conduit à la copie froide.
11. Dans les réglages de l'hébergeur, il impose HTTPS : toute adresse du site demandée sans chiffrement est désormais renvoyée à son adresse chiffrée.
12. Il tape de nouveau `make copies EN_LIGNE=1` : le site sert le dernier envoi, et le dépôt public n'a pas changé depuis la dernière mise à jour. La commande ne réussit qu'à ces deux conditions. Il soumet alors le site et son plan aux moteurs de recherche, dans les outils qu'ils fournissent pour cela.
13. À partir de ce jour, quand Michaël tape `make publier POUSSER=1`, la chaîne de publication enchaîne sur la mise à jour des copies (scénario 12).

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant M as Michaël
    participant C as Chaîne de publication
    participant Gen as Générateur de copies
    participant G as GitHub
    participant H as Hébergeur
    participant Mot as Moteur de recherche
    M->>M: Écrit le périmètre
    M->>Gen: make copies
    Gen->>G: Lit le dépôt public
    Gen->>Gen: 164 copies, sommaires, registre, plan du site
    Gen-->>M: Compte rendu, 164 créées, rien d'envoyé
    M->>M: Consignes aux robots, page introuvable, page d'accueil
    M->>M: Dit à la chaîne de publication où est le dépôt du site
    M->>C: make publier POUSSER=1
    C->>G: Envoie le dépôt public
    C->>Gen: Lance la mise à jour des copies
    Gen-->>M: Le site n'a pas encore de périmètre, rien n'est envoyé
    M->>Gen: make copies POUSSER=1, dans son exemplaire
    Gen->>G: Relit le dépôt public, rien n'a changé
    Gen->>G: Enregistre et envoie le dépôt du site
    Gen->>G: Le dépôt public a-t-il changé ? Non
    G->>H: Le site est mis en ligne
    M->>H: Impose HTTPS
    M->>Gen: make copies EN_LIGNE=1
    M->>Mot: Soumet le site et son plan
```

Ce scénario n'était pas dans la première liste : c'est la matrice CRUD qui l'a réclamé, parce qu'aucun scénario ne créait le registre des copies, le plan du site, les consignes aux robots ni la page introuvable. La première mise à jour se fait à la main et sans envoi automatique, pour que Michaël puisse regarder les pages nouvelles avant de les montrer : il en ouvre quelques-unes, et la liste de toutes est dans le registre des copies. Il ne les envoie pas lui-même pour autant : à l'étape 9, la commande refait tout à partir du dépôt public du moment, et n'envoie que si rien n'a changé depuis sa relecture. Tant que cet envoi n'est pas fait, le site que l'hébergeur sert n'a pas de périmètre, et une publication n'y change rien : une note retirée pendant la relecture n'aurait fait bouger ni le site, ni rien de ce que Michaël regarde, et sa copie serait partie avec les autres (hypothèse H106). Si l'envoi de l'étape 9 reste sans réponse, rien d'autre ne part par-dessus : la reprise, depuis le coffre, le ferme d'abord, même sur un site qui n'a pas encore de périmètre ; puis Michaël remet son exemplaire à jour, et reprend à l'étape 2 (hypothèse H116 ; les gestes sont dans la [mise en place](../../mise-en-place.md)). C'est une publication, et non la seule reprise des copies, que Michaël lance à l'étape 8 : pour envoyer, le générateur de copies ne part que du dépôt public tel que ce poste l'a publié en dernier, et c'est la chaîne de publication qui le lui apprend en le lançant. Sans elle, la commande de l'étape 9 s'arrêterait en demandant de publier d'abord (hypothèse H125, venue de la huitième contre-lecture). La chaîne de publication est reliée au site avant cet envoi, à l'étape 8, et non après : la rédaction du 18 décembre le faisait en dernier, et une note retirée entre l'envoi et ce réglage aurait gardé sa copie en ligne sans qu'aucune commande ne le dise (hypothèse H113, relevée par la troisième contre-lecture). L'étape 12 commence par un constat pour la même raison : ce que les moteurs de recherche reçoivent doit être le site du jour. Les étapes 11 et 12 ne peuvent pas être confiées à un programme : l'une demande les droits du propriétaire du site, l'autre de prouver qu'on le possède. Le prérequis sur les brouillons vient de la réponse du 22 décembre 2026 : un brouillon ne doit jamais être publié, et c'est la chaîne de publication qui le garantit d'abord (hypothèse H127). Le prérequis sur les adresses ne demande plus rien à Michaël. Jusqu'au 23 décembre 2026, il devait avoir renommé une note, ou déclaré pour elle une exception : il ne fera ni l'un ni l'autre : c'est sa réponse Q21. Le dépôt public du 19 décembre porte pourtant deux notes qui donnent la même adresse, la note d'index de l'analyse de Kunereti et cette analyse. Ce scénario ne le joue pas : la première mise à jour des copies ne s'arrêterait pas, créerait une copie froide de moins, et le compte rendu de l'étape 4 nommerait la note qui n'en a pas et celle qui a reçu l'adresse (hypothèse H137 ; [croquis 05](../croquis/05-compte-rendu.md), ligne 12 ter).

**Ce scénario joue l'une des deux réponses que Michaël peut donner sur ce qui fait un brouillon** : celle où c'est le dossier ([besoin](../../elicitation/besoin.md), n° 28). S'il répond que le statut d'une note en fait un aussi, trois choses changent, et le reste se rejoue tel quel. Le prérequis sur les adresses est alors tenu par le dépôt public lui-même : les deux notes de l'analyse de Kunereti qui donnent la même adresse portaient ce statut le 19 décembre 2026, et aucune des deux n'aurait eu de copie froide tant qu'elles le gardaient. Le prérequis sur le dépôt public change : Michaël a d'abord dit ce que deviennent, dans le dépôt public et dans le lecteur de notes, les notes qui portent ce statut (besoin, n° 29). Et à l'étape 3, le générateur de copies ne crée pas leur copie froide : le compte rendu de l'étape 4 en compte moins. Ce scénario est daté du 1er décembre 2026 ; sur le dépôt public du 19 décembre, 57 des 150 notes du périmètre portaient ce statut, et il serait resté 93 notes et 16 dessins, soit 109 fichiers contre 166, et 109 copies froides contre 165 : deux des 166 donnent la même adresse (hypothèses H126 et H137 ; dixième et onzième contre-lectures). Le 24 décembre 2026, Michaël a dit avoir mis à jour les notes qui portaient encore ce statut hors du dossier, et la publication du même jour le montre : plus aucune note du dépôt public ne le porte, et les deux réponses donnent alors les mêmes copies froides.

Cas d'utilisation : « Mettre à jour les copies ». Retour à l'analyse : [analyse.md](../analyse.md).
