---
titre: "CF Croquis 05 : compte rendu de la mise à jour des copies"
type: croquis
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-19
metadata_verifiees: false
---
# Croquis 05 : le compte rendu

![Croquis de douze comptes rendus affichés dans un terminal](05-compte-rendu.svg)

Source du dessin : [05-compte-rendu.excalidraw.md](05-compte-rendu.excalidraw.md). L'image est refaite par `make croquis`.

## Ce que montre l'écran

Le seul écran de l'auteur : le terminal où il a tapé `make publier POUSSER=1`, `make traduire=anglais` ou `make copies`. Le compte rendu est ce que la mise à jour des copies y écrit en se terminant.

Douze exemples : une publication réussie (A), un envoi refusé (B), une note non publique trouvée dans le dépôt public (C), une suppression massive arrêtée (D), une traduction écartée (E), les autres lignes possibles (F), ce que l'historique public du dépôt du site en retient (G), les réponses de la commande qui dit si l'hébergeur a suivi (H), un arrêt pendant lequel un retrait attend (I), un envoi demandé par l'auteur alors que les copies ont changé depuis leur préparation (J), une commande qui attend son tour de publication (K), et ce qui s'est interrompu sans avoir pu le dire (L). Les exemples H et I, le rappel qui termine l'exemple C et quatre lignes de l'exemple F ont été ajoutés le 17 décembre 2026, après la contre-lecture d'un autre modèle. Les exemples J et K, la troisième réponse de l'exemple H et quatre autres lignes de l'exemple F l'ont été le 18, après sa contre-lecture de la reprise. L'exemple L, les lignes « Notes » de l'exemple H, la fin de l'exemple K et les six caractères qui suivent le nombre dans l'exemple D l'ont été le 19, après sa troisième contre-lecture.

## Les lignes, dans leur ordre

L'ordre ne change jamais (hypothèse H70). **Le compte rendu commence par ce qui demande à l'auteur d'agir** ; il donne ensuite les nombres. Une ligne qui n'a rien à dire n'est pas écrite, sauf la ligne 7, qui donne toujours ses quatre nombres dès que le site a un périmètre, et les lignes 10 et 13.

| N° | Ligne | Quand | Texte exact |
| --- | --- | --- | --- |
| 1 | Ce qui est acquis | La commande a publié des notes, et la suite demande à l'auteur d'agir | « Publication des notes : faite. » |
| 2 | Alerte | Une note du dépôt public n'a pas passé le garde-fou de publication (scénario 14) | « ALERTE : 1 note non publique dans le dépôt public. » Puis, par note : son chemin et la propriété fautive ; « Aucune copie n'en est faite ; celle qui existait est supprimée. » ; « La note est encore lisible sur GitHub, et son ancienne copie dans l'historique du dépôt du site. » Quand la mise à jour s'arrête (ligne 3), ou que son envoi est refusé (ligne 6), alors qu'une note a cessé d'être publique, l'alerte est : « ALERTE : 1 retrait attend. » Puis, par note, son chemin et « n'est plus publique ; sa copie est encore sur le site. » (exemple I, hypothèse H94) |
| 3 | Arrêt | La mise à jour ne peut pas continuer : plus du quart des copies seraient supprimées, quelle qu'en soit la raison (scénario 21, hypothèse H72) ; deux notes recevraient la même adresse (hypothèse H11) ; deux notes portent le même identifiant (hypothèse H86) | « ARRÊT : 73 copies sur 166 seraient supprimées, plus du quart. », « Rien n'a été écrit ni envoyé. », ce que le générateur a constaté, puis « Si c'est voulu : make copies POUSSER=1 SUPPRIMER=73/4f9c2a » et « Sinon, corrigez le périmètre. » Le nombre est suivi de six caractères de contrôle, tirés de la liste annoncée et de l'état du dépôt du site (hypothèse H72). Dans les deux autres cas : « ARRÊT : deux notes recevraient l'adresse … » ou « ARRÊT : deux notes portent l'identifiant … », avec les deux chemins. Quatre autres arrêts, qui viennent de la contre-lecture. La confirmation ne vaut pas pour ce qui serait supprimé maintenant, parce que la liste ou le site ont changé depuis l'annonce (hypothèse H72) : « ARRÊT : cette confirmation ne vaut plus : la liste ou le site ont changé depuis l'annonce. », puis le nouveau nombre et la nouvelle commande. Le nombre seul est refusé : « ARRÊT : la confirmation est incomplète. », puis la commande entière. Le dépôt public ou le dépôt du site ont changé une troisième fois pendant la mise à jour, qui ne repart que deux fois (hypothèses H95 et H111) : « ARRÊT : le dépôt public a encore changé pendant la mise à jour. », « Les copies du site sont en retard sur le dépôt public. », « Pour reprendre : make copies POUSSER=1 ». Un tour de publication dure sur ce poste depuis plus de dix minutes (hypothèse H107, exemple K) : « ARRÊT : un tour de publication est en cours sur ce poste depuis plus de dix minutes. » Puis, si la commande n'a encore rien publié : « Rien n'a été publié ni envoyé. » et « Pour reprendre : », suivi de la commande d'origine avec ses options. Si les notes sont déjà parties : « Rien n'a été envoyé. » et « Pour reprendre : make copies POUSSER=1 ». L'enregistrement fabriqué n'est pas celui du plan ([décision D04](../../decisions/D04-mise-a-jour-a-la-publication.md), étape 6) : « ARRÊT : l'enregistrement fabriqué n'est pas celui que la mise à jour a préparé. », « Il a été défait ; rien n'a été envoyé. » Quatre arrêts ne valent que pour l'envoi que l'auteur demande depuis son exemplaire du dépôt du site (hypothèses H106 et H111). Le premier, avant de rien faire : « ARRÊT : cet exemplaire n'est pas sur la branche que l'hébergeur sert. », « ARRÊT : cet exemplaire est en retard sur GitHub. » ou « ARRÊT : le modèle de page porte une retouche qui n'est pas enregistrée. », de même pour le périmètre et le programme, puis « Rien n'a été écrit ni envoyé. » Le second, quand la mise à jour refaite a changé quelque chose (exemple J) : « ARRÊT : les copies ont changé depuis leur préparation. », « Rien n'a été enregistré ni envoyé. », « Relisez ce qui a changé, puis relancez : make copies POUSSER=1 ». C'est le seul arrêt après lequel le dossier de travail a changé : la ligne 7 et les suivantes disent en quoi. Le troisième, quand l'un des deux dépôts change pendant l'envoi, ou que l'envoi est refusé : « ARRÊT : le dépôt du site a changé pendant l'envoi. » ou « ARRÊT : le dépôt public a changé pendant l'envoi. », « Rien n'a été envoyé. L'enregistrement fabriqué a été retiré ; vos fichiers sont en place. », « Mettez cet exemplaire à jour, puis relancez : make copies POUSSER=1 ». Le quatrième, après l'envoi : « ARRÊT : le dépôt public a changé juste après l'envoi : les copies envoyées sont en retard. », « Relancez : make copies POUSSER=1 » |
| 4 | Note écartée | L'en-tête d'une note ou d'une traduction manque ou ne se lit pas (scénario 22, hypothèse H81) | « 1 note écartée : son en-tête ne se lit pas. », son chemin, « Aucune copie n'en est faite. » Pour une traduction qui ne désigne pas la note française rangée au même chemin (hypothèse H102) : « 1 traduction écartée : elle ne désigne pas la note française de son chemin. », son chemin |
| 5 | Note non mise en forme | Le générateur n'a pas su mettre une note en forme (hypothèse H63) | « 1 note n'a pas pu être mise en forme : », son chemin, « Sa copie précédente est gardée. » Si cette copie montrait une note qui n'est plus publique (hypothèse H94) : « Sa copie est supprimée : elle montrait une note qui n'est plus publique. » Si un fichier dont elle a été faite a été remplacé par un autre : « Sa copie est supprimée : un fichier qu'elle montrait a été remplacé. » Si la note n'avait pas encore de copie : « Elle n'a pas de copie. » Dans ces trois cas, la ligne se termine par : « D'ici la prochaine mise à jour, les liens vers cette note mènent à GitHub. » (hypothèse H109) Quand une copie gardée mène, par un de ses liens, à une copie supprimée depuis (hypothèse H115) : « 1 copie gardée mène à une page qui n'existe plus : », puis le chemin de sa note |
| 6 | Envoi refusé, ou sans réponse | Le dépôt du site a refusé l'envoi (scénario 13), ou n'a pas répondu (hypothèse H95) | « ENVOI AU DÉPÔT DU SITE : ÉCHEC (accès refusé). », « Le site n'a pas changé : ses copies sont celles d'avant cette publication. », « Pour reprendre : make copies POUSSER=1 » Quand l'envoi reste sans réponse, le générateur redemande à GitHub où en est le dépôt du site : s'il y trouve son enregistrement, l'envoi est fait, et rien de plus n'est écrit ; s'il ne l'apprend pas : « ENVOI AU DÉPÔT DU SITE : RÉSULTAT INCONNU (pas de réponse). », « GitHub ne dit pas si l'envoi est arrivé. », « Pour le savoir, et reprendre s'il le faut : make copies POUSSER=1 » (exemple L) |
| 7 | Copies froides | Toujours, sauf après un arrêt qui n'a rien écrit | « Copies froides : 2 créées, 5 refaites, 0 supprimée, 159 inchangées. » Tant que le site que l'hébergeur sert n'a pas de périmètre (scénario 19, hypothèse H113), la ligne est : « Copies froides : le site n'a pas encore de périmètre. » ; la ligne 10 n'est pas écrite, et la commande réussit. Quand aucune copie n'a changé mais que le registre des copies, lui, a changé, la ligne est suivie de « Registre des copies : mis à jour. » Quand le fichier d'une copie inchangée n'était plus celui que le registre décrit, parce qu'il a été retouché à la main, abîmé ou effacé, il est remis en état sous la même date, et la ligne est suivie de : « 1 copie remise en état : », le chemin de la note, « Son fichier n'était plus celui que le registre décrit. » ([décision D05](../../decisions/D05-ne-reecrire-que-ce-qui-change.md)) |
| 8 | Pages nouvelles | Une copie au moins a été créée (hypothèse H73) | « Pages nouvelles : cours/Podman.md, cours/Buildah.md. » Au-delà de dix : « Pages nouvelles : 164, dont la liste est dans le registre des copies. » |
| 9 | Raison d'une réfection générale | Toutes les copies sont refaites (scénario 15, hypothèse H65) | « Le modèle de page a changé : toutes les copies sont refaites. » |
| 10 | Anglais | Toujours, sauf après un arrêt | « Anglais : 1 des 91 cours, 0 des 59 projets. » ou « Anglais : aucune traduction dans le périmètre. » S'il y en a : « 1 traduction en retard : cours/Docker. » Les dossiers sont nommés comme dans le périmètre. Quand la chaîne de publication n'a fait que simuler : « Simulation : les traductions à faire ne sont pas comptées. » Tant que les copies anglaises ne sont pas livrées (hypothèse H104) : « Anglais : 3 traductions dans le périmètre, aucune copie anglaise : cette partie n'est pas encore livrée. » |
| 11 | Changements d'adresse | Une note a été renommée ou déplacée (scénarios 17 et 21) | « 1 copie a changé d'adresse : cours/seo → cours/referencement-naturel (page relais posée). » Au-delà de dix : « 73 copies ont changé d'adresse (pages relais posées). » Quand une note prend l'adresse qu'occupait une page relais (hypothèse H66) : « 1 page relais remplacée : l'adresse cours/seo porte maintenant la copie de cours/SEO.md. » |
| 12 | Copies trop lourdes | Une copie dépasse ce qu'un robot lit d'une page (hypothèse H08) | « 1 copie dépasse 2 Mo : », puis le chemin de la note et le poids de sa copie |
| 12 bis | Liens vers une partie absente | Un lien vise une partie d'une autre note, qui existe mais n'a aucune partie de ce titre (hypothèse H108) | « 4 liens visent une partie qui n'existe pas : », puis, par lien, le chemin de la note qui le porte, la note visée et la partie cherchée. Le lien mène à la note, sans la partie |
| 13 | Envoi | Toujours, sauf après un arrêt ou un envoi refusé | « Envoi au dépôt du site : fait. » ou « Rien n'a été envoyé. » Jamais « en ligne » : c'est l'hébergeur qui met en ligne, quelques minutes plus tard (hypothèse H96). Après un envoi où une copie au moins a été supprimée, ou une alerte donnée, la ligne est suivie de « Pour savoir si l'hébergeur a suivi : make copies EN_LIGNE=1 ». Quand la commande a attendu son tour de publication, la ligne est précédée de « Tour de publication : attendu 42 secondes. » (hypothèse H107). Quand la mise à jour est repartie parce qu'un dépôt avait changé (hypothèses H95 et H111), elle est précédée de « Le dépôt public a changé pendant la mise à jour : elle est repartie. », ou de la même phrase pour le dépôt du site (exemple L). Quand c'est l'auteur qui a demandé l'envoi depuis son exemplaire, elle dit ce qui part, compté depuis le dernier enregistrement : « Envoi au dépôt du site : fait (0 créée, 168 refaites, 0 supprimée depuis le dernier enregistrement). » (hypothèse H106) |

Les mots qui arrêtent ou alertent sont en capitales : ALERTE, ARRÊT, ÉCHEC, RÉSULTAT INCONNU. Ils se lisent aussi dans un terminal sans couleurs.

Deux lignes peuvent s'écrire avant le compte rendu. La première, dès que la commande trouve un tour de publication en cours : « Un tour de publication est en cours sur ce poste : cette commande attend le sien. » (exemple K). Sans elle, l'auteur croirait la commande bloquée. La seconde, quand la commande trouve sur le poste la trace d'un tour qui ne s'est pas terminé (hypothèse H114, exemple L) : « Le tour précédent ne s'est pas terminé : », la commande et l'heure où elle a été lancée, puis « Les notes étaient envoyées ; les copies n'avaient pas suivi. » ou « Rien n'avait été envoyé. » La mise à jour qui suit rattrape le retard.

## Quand la commande se termine en erreur

Chaque fois que l'auteur doit agir, c'est-à-dire chaque fois qu'une des lignes 2 à 6 est écrite (hypothèse H70).

| Cas | Ce qui a été fait avant de terminer en erreur |
| --- | --- |
| Alerte (ligne 2) | Le reste est envoyé (scénario 14) |
| Arrêt (ligne 3) | Rien n'est écrit ni envoyé (scénario 21) |
| Arrêt, quand l'auteur demandait l'envoi et que les copies ont changé depuis leur préparation (ligne 3, exemple J) | Le dossier de travail de l'auteur est à jour ; rien n'est enregistré ni envoyé. Il relit, puis relance (scénarios 15 et 19, hypothèse H106) |
| Arrêt après dix minutes d'attente (ligne 3, exemple K) | Rien n'est envoyé. Si la commande avait publié des notes, elles le restent, et le compte rendu commence par le dire (ligne 1). Si elle n'avait rien publié, rien ne l'est : la commande à relancer est celle d'origine |
| Arrêt après deux reprises (ligne 3) | Un envoi a pu partir avant le dernier changement : les copies du site sont en retard sur le dépôt public, et le compte rendu le dit (hypothèses H95 et H111) |
| Arrêt, quand l'auteur demandait l'envoi et qu'un dépôt a changé pendant l'envoi (ligne 3) | L'enregistrement fabriqué est retiré ; les fichiers et les enregistrements de l'auteur sont en place ; rien n'est envoyé. Si le dépôt public a changé juste après l'envoi : les copies envoyées sont en retard, et la même commande les refait (hypothèses H106 et H111) |
| Arrêt, alors qu'une note a cessé d'être publique (lignes 2 et 3, exemple I) | Rien n'est écrit ni envoyé : la copie de cette note est encore sur le site, et le compte rendu commence par le dire. C'est à l'auteur de lever la cause de l'arrêt et de relancer (hypothèse H94) |
| Note écartée (ligne 4) | Le reste est envoyé (scénario 22) |
| Note non mise en forme (ligne 5) | Le reste est envoyé |
| Envoi refusé (ligne 6) | Rien n'est défait : la reprise n'a qu'à envoyer (scénario 13) |
| Envoi sans réponse (ligne 6, exemple L) | Rien n'est défait non plus. La reprise dit ce qu'il en est : rien à envoyer si l'envoi était arrivé, l'envoi sinon (hypothèse H95) |
| Copie trop lourde (ligne 12), lien vers une partie absente (ligne 12 bis), copie remise en état (ligne 7) | Rien de particulier : ce sont des avertissements, et la commande réussit. Les deux premiers reviennent à chaque fois. Une copie remise en état pendant un envoi que l'auteur demandait est un changement comme un autre : la commande s'arrête (exemple J) |

Une commande qui se termine en erreur n'annule jamais la publication des notes (hypothèse H23).

## La commande qui dit si l'hébergeur a suivi

`make copies EN_LIGNE=1` ne fabrique rien et n'envoie rien. Elle fait deux constats sur le site (exemple H, hypothèse H96). Le premier : le registre des copies que le site sert est celui du dernier envoi. Le second porte sur tous les envois faits depuis son dernier constat réussi : chaque chemin que l'un d'eux a écrit ou supprimé est comparé à ce qu'il est dans le dernier envoi. Un fichier qui s'y trouve doit être servi à l'octet près ; une adresse qui ne s'y trouve plus doit répondre « introuvable », même si elle a été créée puis retirée entre deux constats. Une adresse retirée qu'une autre note a reprise depuis est un fichier du dernier envoi : elle est constatée avec les autres, sans texte à part. Comparer deux registres ne prouvait pas qu'une page retirée avait disparu : c'est la contre-lecture de la reprise qui l'a relevé. La troisième a fait dire ce que vaut le constat après plusieurs envois, et distinguer trois choses que l'ancien texte mêlait.

| Cas | Texte exact | Fin de la commande |
| --- | --- | --- |
| Le site sert ce qui a été envoyé | « En ligne : oui. Le site sert ce que la dernière mise à jour a envoyé. » Si des adresses ont été supprimées : « 1 adresse retirée ne répond plus. » | Réussite |
| Le registre servi est le bon, mais une adresse supprimée répond encore | « En ligne : en partie. Le registre servi est le bon, mais : », « 1 adresse retirée répond encore : », l'adresse, puis « Relancez la mise en ligne chez l'hébergeur, puis cette commande. » | Erreur |
| Le registre servi est le bon, mais un fichier écrit n'est pas servi tel quel | La même première ligne, puis « 1 fichier n'est pas servi tel qu'il a été envoyé : », l'adresse, et la même dernière ligne. Les deux listes peuvent se suivre | Erreur |
| Le site sert encore l'état d'avant | « En ligne : pas encore. Le site sert toujours ce qu'il servait avant le dernier envoi. », puis « Si cela dure plus de dix minutes, relancez la mise en ligne chez l'hébergeur. » | Erreur |
| Le site ne répond pas | « En ligne : le site n'a pas répondu. » | Erreur |
| Le repère du dernier constat réussi manque sur ce poste | Avant le reste : « Aucun constat précédent sur ce poste : toute la zone est constatée. » | Celle du constat |

Un constat qui échoue ne déplace pas le repère : le suivant porte sur les mêmes envois, et sur ceux qui ont suivi.

**Que le site serve le dernier envoi ne dit pas que cet envoi est d'accord avec les notes.** La commande le dit donc à part, sur une ligne « Notes », d'après ce que le poste a retenu de la dernière mise à jour menée à son terme ([décision D04](../../decisions/D04-mise-a-jour-a-la-publication.md), étape 8). Elle ne refait rien : c'est la mise à jour qui dit ce qui changerait.

| Cas | Texte exact | Fin de la commande |
| --- | --- | --- |
| Le dépôt public n'a pas changé depuis la dernière mise à jour menée à son terme sur ce poste | « Notes : le dépôt public n'a pas changé depuis la dernière mise à jour. » | Celle du constat |
| Il a changé | « Notes : le dépôt public a changé depuis la dernière mise à jour. », puis « Les copies sont peut-être en retard : make copies POUSSER=1 » | Erreur |
| Le poste ne connaît aucune mise à jour menée à son terme, GitHub ne répond pas, ou le dépôt public a changé pendant le constat : la commande pose la question avant et après | « Notes : à confirmer. », puis « Pour mettre les copies à jour : make copies POUSSER=1 » | Celle du constat |
| Un tour de publication ne s'est pas terminé sur ce poste (hypothèse H114) | Avant la ligne « Notes » : « Un tour de publication ne s'est pas terminé sur ce poste : », la commande et l'heure | Erreur |

La commande termine toujours par ce qu'elle a examiné, pour que l'auteur sache de quel envoi et de quel état des notes elle parle : « Examiné : le dernier envoi (9b41e07) et le dépôt public (c52d1f3). » Les deux repères sont les débuts des noms que Git donne aux deux enregistrements. Quand GitHub ne répond pas, le second est remplacé par « sans réponse ».

Dix minutes : c'est la durée que l'hébergeur accorde à une mise en ligne ([état des lieux](../../etat-des-lieux.md), section 7). La commande ne relance rien elle-même : la [mise en place](../../mise-en-place.md) dit comment le faire chez l'hébergeur.

## Où va le compte rendu

- **À l'écran de l'auteur, en entier.** C'est le seul endroit où un chemin de note est écrit.
- **Dans l'historique du dépôt du site, en nombres seulement** (exemple G, hypothèse H61). Cet historique est public : le message d'un enregistrement ne donne jamais le nom ni le chemin d'une note. Son titre est la ligne 7 ; son corps compte le reste : « 2 pages nouvelles. », « 1 alerte. », « 1 note écartée. ». Quand c'est l'auteur qui a demandé l'envoi, les nombres du titre sont comptés depuis le dernier enregistrement : ce sont ceux de sa préparation (hypothèse H106). Le dépôt public fait déjà de même, pour la même raison.

Le compte rendu nomme chaque page nouvelle parce que c'est le dernier moment où l'auteur peut voir qu'une note qu'il croyait privée vient d'être mise en ligne : le garde-fou de publication lit ce que l'auteur a déclaré, il ne protège pas d'une déclaration faite par erreur (hypothèse H73).

Dans les scénarios, un compte rendu cité ne reprend pas toujours toutes ses lignes : « […] » y tient la place de celles qui ne changent rien à l'histoire.

## Scénarios

12 (étapes 9 et 10), 13 (étapes 5 et 9), 14 (étapes 6 et 7), 15 (étapes 4 et 9), 16 (étape 6), 17 (étape 6), 18 (étape 9), 19 (étapes 4, 8, 9, 10 et 12), 21 (étapes 5 et 9), 22 (étape 6).
