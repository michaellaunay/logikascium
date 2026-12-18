---
titre: "CF Croquis 05 : compte rendu de la mise à jour des copies"
type: croquis
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-18
metadata_verifiees: false
---
# Croquis 05 : le compte rendu

![Croquis de onze comptes rendus affichés dans un terminal](05-compte-rendu.svg)

Source du dessin : [05-compte-rendu.excalidraw.md](05-compte-rendu.excalidraw.md). L'image est refaite par `make croquis`.

## Ce que montre l'écran

Le seul écran de l'auteur : le terminal où il a tapé `make publier POUSSER=1`, `make traduire=anglais` ou `make copies`. Le compte rendu est ce que la mise à jour des copies y écrit en se terminant.

Onze exemples : une publication réussie (A), un envoi refusé (B), une note non publique trouvée dans le dépôt public (C), une suppression massive arrêtée (D), une traduction écartée (E), les autres lignes possibles (F), ce que l'historique public du dépôt du site en retient (G), les réponses de la commande qui dit si l'hébergeur a suivi (H), un arrêt pendant lequel un retrait attend (I), un envoi demandé par l'auteur alors que les copies ont changé depuis leur préparation (J), et une commande qui attend son tour de publication (K). Les exemples H et I, le rappel qui termine l'exemple C et quatre lignes de l'exemple F ont été ajoutés le 17 décembre 2026, après la contre-lecture d'un autre modèle. Les exemples J et K, la troisième réponse de l'exemple H et quatre autres lignes de l'exemple F l'ont été le 18, après sa contre-lecture de la reprise.

## Les lignes, dans leur ordre

L'ordre ne change jamais (hypothèse H70). **Le compte rendu commence par ce qui demande à l'auteur d'agir** ; il donne ensuite les nombres. Une ligne qui n'a rien à dire n'est pas écrite, sauf la ligne 7, qui donne toujours ses quatre nombres, et les lignes 10 et 13.

| N° | Ligne | Quand | Texte exact |
| --- | --- | --- | --- |
| 1 | Ce qui est acquis | La commande a publié des notes, et la suite demande à l'auteur d'agir | « Publication des notes : faite. » |
| 2 | Alerte | Une note du dépôt public n'a pas passé le garde-fou de publication (scénario 14) | « ALERTE : 1 note non publique dans le dépôt public. » Puis, par note : son chemin et la propriété fautive ; « Aucune copie n'en est faite ; celle qui existait est supprimée. » ; « La note est encore lisible sur GitHub, et son ancienne copie dans l'historique du dépôt du site. » Quand la mise à jour s'arrête (ligne 3), ou que son envoi est refusé (ligne 6), alors qu'une note a cessé d'être publique, l'alerte est : « ALERTE : 1 retrait attend. » Puis, par note, son chemin et « n'est plus publique ; sa copie est encore sur le site. » (exemple I, hypothèse H94) |
| 3 | Arrêt | La mise à jour ne peut pas continuer : plus du quart des copies seraient supprimées, quelle qu'en soit la raison (scénario 21, hypothèse H72) ; deux notes recevraient la même adresse (hypothèse H11) ; deux notes portent le même identifiant (hypothèse H86) | « ARRÊT : 73 copies sur 166 seraient supprimées, plus du quart. », « Rien n'a été écrit ni envoyé. », ce que le générateur a constaté, puis « Si c'est voulu : make copies POUSSER=1 SUPPRIMER=73 » et « Sinon, corrigez le périmètre. » Dans les deux autres cas : « ARRÊT : deux notes recevraient l'adresse … » ou « ARRÊT : deux notes portent l'identifiant … », avec les deux chemins. Trois autres arrêts, qui viennent de la contre-lecture. La liste à supprimer n'est plus celle qui a été annoncée (hypothèse H72) : « ARRÊT : la liste a changé depuis l'annonce. », puis le nouveau nombre et la nouvelle commande, qui porte alors le rang de l'annonce : « Si c'est voulu : make copies POUSSER=1 SUPPRIMER=13/2 ». Le nombre seul est refusé : « ARRÊT : ce nombre confirme une annonce qui a été remplacée. » Le dépôt public ou le dépôt du site ont changé deux fois pendant la mise à jour (hypothèse H95) : « ARRÊT : le dépôt public a encore changé pendant la mise à jour. », « Rien n'a été envoyé. », « Pour reprendre : make copies POUSSER=1 ». Un tour de publication dure sur ce poste depuis plus de dix minutes (hypothèse H107, exemple K) : « ARRÊT : un tour de publication est en cours sur ce poste depuis plus de dix minutes. », « Rien n'a été envoyé. », « Pour reprendre : make copies POUSSER=1 ». Deux arrêts ne valent que pour l'envoi que l'auteur demande depuis son exemplaire du dépôt du site (hypothèse H106). Le premier, avant de rien faire : « ARRÊT : cet exemplaire n'est pas sur la branche que l'hébergeur sert. », « ARRÊT : cet exemplaire est en retard sur GitHub. » ou « ARRÊT : le modèle de page porte une retouche qui n'est pas enregistrée. », de même pour le périmètre et le programme, puis « Rien n'a été écrit ni envoyé. » Le second, quand la mise à jour refaite a changé quelque chose (exemple J) : « ARRÊT : les copies ont changé depuis leur préparation. », « Rien n'a été enregistré ni envoyé. », « Relisez ce qui a changé, puis relancez : make copies POUSSER=1 ». C'est le seul arrêt après lequel le dossier de travail a changé : la ligne 7 et les suivantes disent en quoi |
| 4 | Note écartée | L'en-tête d'une note ou d'une traduction manque ou ne se lit pas (scénario 22, hypothèse H81) | « 1 note écartée : son en-tête ne se lit pas. », son chemin, « Aucune copie n'en est faite. » Pour une traduction qui ne désigne pas la note française rangée au même chemin (hypothèse H102) : « 1 traduction écartée : elle ne désigne pas la note française de son chemin. », son chemin |
| 5 | Note non mise en forme | Le générateur n'a pas su mettre une note en forme (hypothèse H63) | « 1 note n'a pas pu être mise en forme : », son chemin, « Sa copie précédente est gardée. » Si cette copie montrait une note qui n'est plus publique (hypothèse H94) : « Sa copie est supprimée : elle montrait une note qui n'est plus publique. » Si un fichier dont elle a été faite a été remplacé par un autre : « Sa copie est supprimée : un fichier qu'elle montrait a été remplacé. » Si la note n'avait pas encore de copie : « Elle n'a pas de copie. » Dans ces trois cas, la ligne se termine par : « D'ici la prochaine mise à jour, les liens vers cette note mènent à GitHub. » (hypothèse H109) |
| 6 | Envoi refusé | Le dépôt du site a refusé l'envoi (scénario 13) | « ENVOI AU DÉPÔT DU SITE : ÉCHEC (accès refusé). », « Le site n'a pas changé : ses copies sont celles d'avant cette publication. », « Pour reprendre : make copies POUSSER=1 » |
| 7 | Copies froides | Toujours, sauf après un arrêt qui n'a rien écrit | « Copies froides : 2 créées, 5 refaites, 0 supprimée, 159 inchangées. » Quand aucune copie n'a changé mais que le registre des copies, lui, a changé, la ligne est suivie de « Registre des copies : mis à jour. » Quand le fichier d'une copie inchangée n'était plus celui que le registre décrit, parce qu'il a été retouché à la main, abîmé ou effacé, il est remis en état sous la même date, et la ligne est suivie de : « 1 copie remise en état : », le chemin de la note, « Son fichier n'était plus celui que le registre décrit. » ([décision D05](../../decisions/D05-ne-reecrire-que-ce-qui-change.md)) |
| 8 | Pages nouvelles | Une copie au moins a été créée (hypothèse H73) | « Pages nouvelles : cours/Podman.md, cours/Buildah.md. » Au-delà de dix : « Pages nouvelles : 164, dont la liste est dans le registre des copies. » |
| 9 | Raison d'une réfection générale | Toutes les copies sont refaites (scénario 15, hypothèse H65) | « Le modèle de page a changé : toutes les copies sont refaites. » |
| 10 | Anglais | Toujours, sauf après un arrêt | « Anglais : 1 des 91 cours, 0 des 59 projets. » ou « Anglais : aucune traduction dans le périmètre. » S'il y en a : « 1 traduction en retard : cours/Docker. » Les dossiers sont nommés comme dans le périmètre. Quand la chaîne de publication n'a fait que simuler : « Simulation : les traductions à faire ne sont pas comptées. » Tant que les copies anglaises ne sont pas livrées (hypothèse H104) : « Anglais : 3 traductions dans le périmètre, aucune copie anglaise : cette partie n'est pas encore livrée. » |
| 11 | Changements d'adresse | Une note a été renommée ou déplacée (scénarios 17 et 21) | « 1 copie a changé d'adresse : cours/seo → cours/referencement-naturel (page relais posée). » Au-delà de dix : « 73 copies ont changé d'adresse (pages relais posées). » Quand une note prend l'adresse qu'occupait une page relais (hypothèse H66) : « 1 page relais remplacée : l'adresse cours/seo porte maintenant la copie de cours/SEO.md. » |
| 12 | Copies trop lourdes | Une copie dépasse ce qu'un robot lit d'une page (hypothèse H08) | « 1 copie dépasse 2 Mo : », puis le chemin de la note et le poids de sa copie |
| 12 bis | Liens vers une partie absente | Un lien vise une partie d'une autre note, qui existe mais n'a aucune partie de ce titre (hypothèse H108) | « 4 liens visent une partie qui n'existe pas : », puis, par lien, le chemin de la note qui le porte, la note visée et la partie cherchée. Le lien mène à la note, sans la partie |
| 13 | Envoi | Toujours, sauf après un arrêt ou un envoi refusé | « Envoi au dépôt du site : fait. » ou « Rien n'a été envoyé. » Jamais « en ligne » : c'est l'hébergeur qui met en ligne, quelques minutes plus tard (hypothèse H96). Après un envoi où une copie au moins a été supprimée, ou une alerte donnée, la ligne est suivie de « Pour savoir si l'hébergeur a suivi : make copies EN_LIGNE=1 ». Quand la commande a attendu son tour de publication, la ligne est précédée de « Tour de publication : attendu 42 secondes. » (hypothèse H107). Quand c'est l'auteur qui a demandé l'envoi depuis son exemplaire, elle dit ce qui part, compté depuis le dernier enregistrement : « Envoi au dépôt du site : fait (0 créée, 168 refaites, 0 supprimée depuis le dernier enregistrement). » (hypothèse H106) |

Les trois mots qui arrêtent ou alertent sont en capitales : ALERTE, ARRÊT, ÉCHEC. Ils se lisent aussi dans un terminal sans couleurs.

Une seule ligne s'écrit avant le compte rendu, dès que la commande trouve un tour de publication en cours : « Un tour de publication est en cours sur ce poste : cette commande attend le sien. » (exemple K). Sans elle, l'auteur croirait la commande bloquée.

## Quand la commande se termine en erreur

Chaque fois que l'auteur doit agir, c'est-à-dire chaque fois qu'une des lignes 2 à 6 est écrite (hypothèse H70).

| Cas | Ce qui a été fait avant de terminer en erreur |
| --- | --- |
| Alerte (ligne 2) | Le reste est envoyé (scénario 14) |
| Arrêt (ligne 3) | Rien n'est écrit ni envoyé (scénario 21) |
| Arrêt, quand l'auteur demandait l'envoi et que les copies ont changé depuis leur préparation (ligne 3, exemple J) | Le dossier de travail de l'auteur est à jour ; rien n'est enregistré ni envoyé. Il relit, puis relance (scénarios 15 et 19, hypothèse H106) |
| Arrêt après dix minutes d'attente (ligne 3, exemple K) | Rien n'est envoyé. Si la commande avait publié des notes, elles le restent, et le compte rendu commence par le dire (ligne 1) |
| Arrêt, alors qu'une note a cessé d'être publique (lignes 2 et 3, exemple I) | Rien n'est écrit ni envoyé : la copie de cette note est encore sur le site, et le compte rendu commence par le dire. C'est à l'auteur de lever la cause de l'arrêt et de relancer (hypothèse H94) |
| Note écartée (ligne 4) | Le reste est envoyé (scénario 22) |
| Note non mise en forme (ligne 5) | Le reste est envoyé |
| Envoi refusé (ligne 6) | Rien n'est défait : la reprise n'a qu'à envoyer (scénario 13) |
| Copie trop lourde (ligne 12), lien vers une partie absente (ligne 12 bis), copie remise en état (ligne 7) | Rien de particulier : ce sont des avertissements, et la commande réussit. Les deux premiers reviennent à chaque fois. Une copie remise en état pendant un envoi que l'auteur demandait est un changement comme un autre : la commande s'arrête (exemple J) |

Une commande qui se termine en erreur n'annule jamais la publication des notes (hypothèse H23).

## La commande qui dit si l'hébergeur a suivi

`make copies EN_LIGNE=1` ne fabrique rien et n'envoie rien. Elle fait deux constats (exemple H, hypothèse H96). Le premier : le registre des copies que le site sert est celui de la dernière mise à jour envoyée. Le second porte sur ce que les envois ont changé depuis son dernier constat réussi : chaque fichier écrit est servi tel qu'il a été envoyé, et chaque adresse supprimée répond « introuvable », ou sert la copie de la note qui l'a reprise depuis. Comparer deux registres ne prouvait pas qu'une page retirée avait disparu : c'est la contre-lecture de la reprise qui l'a relevé.

| Cas | Texte exact | Fin de la commande |
| --- | --- | --- |
| Le site sert ce qui a été envoyé | « En ligne : oui. Le site sert ce que la dernière mise à jour a envoyé. » Si des adresses ont été supprimées : « 1 adresse retirée ne répond plus. » | Réussite |
| Le registre servi est le bon, mais une adresse supprimée répond encore, ou un fichier écrit n'est pas servi tel quel | « En ligne : en partie. Le registre servi est le bon, mais 1 adresse retirée répond encore : », l'adresse, puis « Relancez la mise en ligne chez l'hébergeur, puis cette commande. » | Erreur |
| Le site sert encore l'état d'avant | « En ligne : pas encore. Le site sert toujours ce qu'il servait avant le dernier envoi. », puis « Si cela dure plus de dix minutes, relancez la mise en ligne chez l'hébergeur. » | Erreur |
| Le site ne répond pas | « En ligne : le site n'a pas répondu. » | Erreur |

Dix minutes : c'est la durée que l'hébergeur accorde à une mise en ligne ([état des lieux](../../etat-des-lieux.md), section 7). La commande ne relance rien elle-même : la [mise en place](../../mise-en-place.md) dit comment le faire chez l'hébergeur.

## Où va le compte rendu

- **À l'écran de l'auteur, en entier.** C'est le seul endroit où un chemin de note est écrit.
- **Dans l'historique du dépôt du site, en nombres seulement** (exemple G, hypothèse H61). Cet historique est public : le message d'un enregistrement ne donne jamais le nom ni le chemin d'une note. Son titre est la ligne 7 ; son corps compte le reste : « 2 pages nouvelles. », « 1 alerte. », « 1 note écartée. ». Quand c'est l'auteur qui a demandé l'envoi, les nombres du titre sont comptés depuis le dernier enregistrement : ce sont ceux de sa préparation (hypothèse H106). Le dépôt public fait déjà de même, pour la même raison.

Le compte rendu nomme chaque page nouvelle parce que c'est le dernier moment où l'auteur peut voir qu'une note qu'il croyait privée vient d'être mise en ligne : le garde-fou de publication lit ce que l'auteur a déclaré, il ne protège pas d'une déclaration faite par erreur (hypothèse H73).

Dans les scénarios, un compte rendu cité ne reprend pas toujours toutes ses lignes : « […] » y tient la place de celles qui ne changent rien à l'histoire.

## Scénarios

12 (étapes 9 et 10), 13 (étapes 5 et 9), 14 (étapes 6 et 7), 15 (étapes 4 et 9), 16 (étape 6), 17 (étape 6), 18 (étape 9), 19 (étapes 4 et 8), 21 (étapes 5 et 9), 22 (étape 6).
