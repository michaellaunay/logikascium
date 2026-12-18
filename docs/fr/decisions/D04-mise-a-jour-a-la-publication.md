---
titre: "CF Décision D04 : la mise à jour suit la publication"
type: decision
numero: 4
statut_decision: proposee
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-18
metadata_verifiees: false
---
# D04 : la mise à jour des copies est la dernière étape de la publication

**Statut** : proposée. **Fonde** : scénarios 12 à 19, 21, 22 ; hypothèses H21 à H25, H26 ★, H61, H62, H63, H70, H72, H73, H85, H89, H94, H95, H96, H106, H107, H109 ; réponse Q1.

## Contexte

Réponse Q1 : les copies se refont « avec `make publier` », sans geste de plus. Deux dépôts sont en jeu : le dépôt public des notes, que la chaîne de publication reconstruit depuis le coffre, et le dépôt du site, d'où l'hébergeur sert les pages.

Deux contre-lectures ont montré où cette fiche laissait repartir le texte d'une note retirée. La première : une commande lente reprenait avec des notes périmées. La seconde, sur la fiche reprise : l'auteur envoyait lui-même des pages préparées avant un retrait, et une demande de mise à jour se perdait quand deux commandes se croisaient. Les deux règles en gras ci-dessous en viennent.

## Décision proposée

**`make publier POUSSER=1` enchaîne sur la mise à jour des copies, après l'envoi des notes. La mise à jour travaille dans un exemplaire du dépôt du site qui lui est réservé, y enregistre son résultat et l'envoie.**

**Publier et mettre à jour forment un tour de publication, et les tours passent un par un (H107). Aucune page fabriquée ne part sans avoir été refaite, dans la même commande, à partir du dépôt public tel que GitHub le donne à cet instant (H106).**

Le déroulement :

| Étape | Qui | Ce qui se passe |
| --- | --- | --- |
| 0 | Chaîne de publication | Prend le tour. Si un autre tour est en cours sur le poste, elle le dit et attend le sien ; au bout de dix minutes, elle se termine en erreur, sans avoir rien publié. Elle ne rend le tour qu'après l'étape 8 (H107) |
| 1 | Chaîne de publication | Contrôles, construction et envoi du dépôt public : rien ne change |
| 2 | Chaîne de publication | Lance la mise à jour des copies, en lui donnant le dépôt public qu'elle vient de construire |
| 3 | Générateur de copies | Prend le tour, si la commande qui le lance ne le tient pas déjà. Remet son exemplaire du dépôt du site dans l'état de la branche que l'hébergeur sert. Note de quelle publication du dépôt public et de quel état du dépôt du site il part (H95) |
| 3 bis | Générateur de copies | Lit le dépôt public et le registre des copies. S'arrête là si deux notes ont la même adresse ou le même identifiant (H11, H86) |
| 4 | Générateur de copies | Fabrique à blanc, dans un dossier provisoire : copies, sommaires, pages relais, fichiers, plan du site, registre ([D05](D05-ne-reecrire-que-ce-qui-change.md)). Il en tire le plan de la mise à jour : ce qui sera créé, refait, gardé ou supprimé, y compris les copies qu'il ne peut ni refaire ni garder (H94) |
| 4 bis | Générateur de copies | S'arrête là, sans avoir rien écrit dans sa zone, si le plan supprime plus du quart des copies, quelle qu'en soit la raison (H72). Sinon il applique le plan |
| 5 | Générateur de copies | Se contrôle : chaque copie a son bandeau et son adresse de référence ; aucun lien d'une copie ne mène à une page absente (H109) ; **chaque fichier de sa zone est, à l'octet près, celui que le plan y met**. Un fichier retouché à la main, ou resté d'un autre état, est refait ou supprimé, et compté |
| 6 | Générateur de copies | Ajoute ses fichiers sans tenir compte des règles d'exclusion du dépôt, vérifie que chacun est bien pris (H85), puis enregistre le tout en une fois, au nom de l'auteur. Le message dit que l'enregistrement est fabriqué et ne donne que des nombres : jamais le nom ni le chemin d'une note (H61, H62) |
| 7 | Générateur de copies | Redemande à GitHub où en sont le dépôt public et la branche du site. Si rien n'a bougé, envoie sur la branche que l'hébergeur sert, sans jamais forcer l'envoi (H26, H95) |
| 8 | Générateur de copies | Écrit le compte rendu à l'écran de l'auteur ([croquis 05](../analyse/croquis/05-compte-rendu.md)) : d'abord ce qui demande d'agir, puis les nombres et chaque page nouvelle par son chemin (H70, H73). Il dit « envoyé », pas « en ligne » (H96) |

Les commandes :

| Commande | Où | Ce qu'elle fait |
| --- | --- | --- |
| `make publier POUSSER=1` | Coffre | Publie, puis met les copies à jour et les envoie |
| `make publier` | Coffre | Simule : construit, prépare les copies, dit ce qui changerait, n'envoie rien (H22). Le traducteur automatique ne traduit rien en simulation : les copies anglaises à venir n'y figurent pas |
| `make traduire=anglais DOSSIER=… POUSSER=1` | Coffre | Traduit, publie les traductions, puis met les copies à jour dès que leur envoi a réussi, même si la traduction est incomplète (H24) |
| `make copies POUSSER=1` | Coffre | Reprise : ne publie rien, met les copies à jour à partir du dépôt public tel qu'il est sur GitHub, dans l'exemplaire réservé (scénario 13) |
| `make copies` | Dépôt du site | Pour qui travaille sur le site : refait les copies dans le dossier de travail, n'enregistre rien, n'envoie rien (scénarios 15 et 19, H25) |
| `make copies POUSSER=1` | Dépôt du site | Envoi de ce que l'auteur a préparé et relu : refait la mise à jour sur place ; n'enregistre et n'envoie que si cette passe n'a rien changé (scénarios 15 et 19, H106) |
| `make copies POUSSER=1 SUPPRIMER=73` | Coffre | Confirme une suppression massive : l'auteur répète le nombre que le compte rendu lui a donné (scénario 21, H72). Ne vaut que pour la liste annoncée. Quand une annonce en a remplacé une autre, le compte rendu donne aussi son rang, à répéter de même : `SUPPRIMER=13/2` |
| `make copies JOUR=2026-12-01` | Dépôt du site | Impose le jour qui sert de date de copie : pour les essais (H89) |
| `make copies EN_LIGNE=1` | Coffre ou dépôt du site | Ne fabrique rien : dit si le site sert le registre de la dernière mise à jour envoyée, puis si ce que les derniers envois ont écrit ou supprimé l'est aussi sur le site (H96) |

Seule la valeur `1` de `POUSSER` fait envoyer : toute autre valeur vaut une absence.

Les échecs :

- **la publication reste acquise** quoi qu'il arrive ensuite (H23). La mise à jour ne défait rien ;
- un envoi refusé, une alerte, un arrêt, une note écartée, deux notes pour une même adresse ou un même identifiant, une note impossible à mettre en forme : la commande se termine en erreur et le compte rendu dit quoi faire (H70) ;
- une note impossible à mettre en forme n'arrête pas les autres ; sa copie précédente est gardée (H63), **sauf si elle a été faite d'un fichier qui n'est plus, dans le dépôt public, le même fichier public** : elle est alors supprimée, et le compte rendu le dit en tête (H94). Le retrait passe avant la conservation. Tant que la note n'a pas de copie, les autres pages ne mènent plus à elle sur le site, mais sur GitHub (H109) ;
- un arrêt ou un envoi refusé, alors qu'une note a cessé d'être publique : le compte rendu commence par dire qu'un retrait attend, et que la copie est encore sur le site (H94) ;
- si le dépôt public ou la branche du site ont bougé pendant la mise à jour, le générateur jette ce qu'il a fabriqué et recommence une fois à l'étape 3, **à partir du dépôt public tel que GitHub le donne à ce moment-là** ; puis il renonce (H95). La première version de cette fiche reprenait avec les notes dont la mise à jour était partie : une commande lente aurait ainsi refait la copie d'une note qu'une publication plus récente venait de retirer ;
- **sur un même poste, une commande qui trouve un tour en cours attend le sien** (H107). Elle le dit, et ne renonce qu'au bout de dix minutes : en erreur, en donnant la commande de reprise. La version du 17 décembre la faisait s'arrêter aussitôt, et comptait sur la première pour voir le changement. Mais si la seconde publiait juste après la dernière question de la première à GitHub, la première envoyait ses pages, et plus rien n'était prévu pour ce que la seconde venait de publier.

## Le tour

Un tour de publication, « tour » dans la suite de cette fiche, c'est tout ce qui va de la construction du dépôt public au compte rendu des copies. Le moyen : un verrou du poste, le même pour les commandes du coffre et pour celles du dépôt du site, posé sur un fichier d'un emplacement convenu, hors des deux dépôts. Il tombe de lui-même quand la commande qui le tient meurt : un tour interrompu ne bloque rien.

| Commande | Prend le tour |
| --- | --- |
| `make publier`, `make traduire` | Oui, avant de construire ce qu'elles vont envoyer au dépôt public, et jusqu'au compte rendu des copies. **C'est une modification dans le coffre** ([mise en place](../mise-en-place.md)) |
| `make copies POUSSER=1`, dans le coffre ou dans le dépôt du site | Oui |
| La mise à jour lancée par la chaîne | Seulement si la chaîne ne le tient pas déjà : c'est ce qui la protège tant que le coffre n'a pas été modifié |
| `make copies` sans envoi, `make copies EN_LIGNE=1` | Non : elles n'envoient rien et ne touchent pas à l'exemplaire réservé |

Ce que le tour change se calcule sur un modèle réduit, où une seconde commande publie un retrait pendant que la première finit sa mise à jour (`make ordres`, depuis le dossier `docs/`) :

| Règle | Ordres de passage | Le site finit en retard, sans que rien le dise | Un envoi porte des pages déjà périmées |
| --- | ---: | ---: | ---: |
| La seconde s'arrête (version du 17 décembre) | 10 | 3 | 3 |
| La seconde publie, puis attend le tour pour mettre à jour | 4 | 0 | 1 |
| La seconde attend le tour avant de publier | 1 | 0 | 0 |
| Deux postes, sans tour commun | 63 | 0 | 14 |

Le modèle ne dit rien des fréquences. Il dit ce que chaque règle rend impossible : l'attente supprime le retard muet ; seul le tour pris avant de publier supprime l'envoi périmé. D'où la demande faite au coffre. Entre deux postes, l'état final est toujours le bon, parce qu'un envoi qui n'est pas forcé est refusé dès que la branche a bougé ; l'envoi périmé, lui, reste possible pendant les quelques secondes qui séparent deux envois.

## Quand c'est l'auteur qui envoie

Deux fois, l'auteur prépare les copies dans son propre exemplaire du dépôt du site, pour les regarder avant de les montrer : à la mise en service (scénario 19) et quand il retouche le modèle de page (scénario 15). La version du 17 décembre le laissait ensuite enregistrer et envoyer lui-même. Or, entre la préparation et l'envoi, une note peut être retirée sans que rien ne bouge sous ses yeux : le premier jour, la chaîne de publication n'est pas encore reliée au site, et la branche du site ne change pas.

L'auteur enregistre donc ce qu'il a écrit lui-même, et laisse la commande faire le reste : `make copies POUSSER=1`, dans son exemplaire (H106).

| Pas | Ce que fait la commande |
| --- | --- |
| 1 | Prend le tour (H107) |
| 2 | Refuse de partir si l'exemplaire n'est pas sur la branche que l'hébergeur sert, s'il est en retard sur GitHub, ou si le modèle de page, le périmètre ou le programme y portent une retouche qui n'est pas enregistrée : ce qui partirait ne serait pas ce qui a servi à fabriquer |
| 3 | Refait la mise à jour sur place, étapes 3 bis à 5, à partir du dépôt public que GitHub donne à cet instant |
| 4 | Si cette passe a changé quoi que ce soit, une copie, un sommaire, le registre ou le plan du site : elle s'arrête. Le compte rendu dit que les copies ont changé depuis leur préparation et donne les nombres ; rien n'est enregistré ni envoyé. L'auteur relit, puis relance |
| 5 | Sinon : enregistre les fichiers de sa zone comme à l'étape 6, redemande à GitHub où en sont les deux dépôts comme à l'étape 7, envoie sans forcer, et écrit le compte rendu. Le message de l'enregistrement et la dernière ligne du compte rendu donnent les nombres de ce qui part, comptés depuis le dernier enregistrement : ce sont ceux de la préparation, puisque la passe de contrôle, elle, n'a rien changé |

Ce qui part est donc, fichier pour fichier, ce que le générateur fabrique du dépôt public du moment, et l'auteur l'a eu sous les yeux. **Ce que la règle ne peut pas empêcher** : que l'auteur enregistre et envoie ce dossier avec ses propres outils. C'est une consigne, pas une serrure. Deux filets : la mise à jour suivante remet la zone dans l'état que donne le dépôt public (étape 5), et `make copies EN_LIGNE=1` compare ce que le site sert à ce que le générateur a envoyé.

## Options écartées

| Option | Pourquoi |
| --- | --- |
| Une fabrique automatique chez GitHub, déclenchée par l'arrivée des notes | Indépendante du poste de l'auteur. Mais elle demande des secrets et des réglages entre deux dépôts, elle échoue loin des yeux de l'auteur, et la réponse Q1 demande l'inverse : une seule commande, un seul compte rendu. De plus, un enregistrement qu'une telle fabrique envoie avec le jeton que GitHub lui prête ne déclenche pas la mise en ligne du site (documentation de l'hébergeur, relevée le 17 décembre 2026) : il lui faudrait une clé à elle |
| Une commande séparée, lancée à la main après la publication | C'est le geste de plus que la réponse Q1 écarte. Elle existe quand même, pour la reprise |
| Travailler dans l'exemplaire du dépôt du site où l'auteur écrit | Il peut contenir un travail en cours ; le jour de cette analyse, il en contenait. Un enregistrement automatique l'emporterait avec lui |
| Passer par une demande de fusion, relue avant mise en ligne | Les copies sont fabriquées, pas rédigées. Ce qui se relit est le compte rendu. Et ce serait encore un geste de plus. **C'est pourtant ce que la méthode demande** pour tout ce qui va sur la branche principale : l'écarter ici est une décision du porteur du projet, d'où l'étoile de H26 |
| Mettre les copies à jour avant l'envoi des notes | Une copie existerait avant son original : le lien du bandeau mènerait à une page absente |
| Laisser l'auteur enregistrer et envoyer lui-même ce qu'il a relu | C'était la version du 17 décembre : voir « Quand c'est l'auteur qui envoie » |
| Avant un envoi par l'auteur, vérifier seulement que le dépôt public n'a pas bougé depuis la préparation, d'après un numéro gardé sur le poste (proposé par la contre-lecture) | Plus léger quand rien n'a bougé. Mais il faut garder ce numéro hors des copies, et prouver encore que les fichiers à envoyer sont bien ceux de cette préparation. Refaire prend moins d'une minute (H60) et répond aux deux questions d'un coup |
| Faire s'arrêter la seconde commande quand un tour est en cours | C'était la version du 17 décembre : trois ordres de passage sur dix laissaient le site en retard d'un retrait, sans un mot |
| Garder la demande de la seconde commande, et la faire traiter par la première avant de rendre le tour (proposé par la contre-lecture) | Même état final que l'attente. Mais la première commande finirait le travail d'une autre : l'auteur lirait dans un terminal le résultat d'une commande tapée dans un autre. L'attente laisse à chaque commande son compte rendu |
| Un constat de plus après l'envoi : redemander à GitHub où en est le dépôt public, et recommencer s'il a bougé | Il ne change rien à l'état final, que l'attente garantit déjà, et il n'empêche pas l'envoi périmé qu'il constate. Seul le tour pris avant de publier l'empêche |

## Conséquences

- Le poste de l'auteur doit avoir Node, et un accès en écriture au dépôt du site. L'envoi doit être fait au nom d'un compte qui administre ce dépôt et dont l'adresse de courriel est vérifiée : sinon l'hébergeur reçoit l'envoi sans mettre le site en ligne (documentation relevée le 17 décembre 2026 ; à constater à la mise en service). Un poste sans l'un des deux publie quand même : les copies sont en retard, et le compte rendu le dit.
- L'historique du dépôt du site reçoit un enregistrement par publication qui change quelque chose. Une mise à jour qui ne change aucun fichier n'enregistre rien : le registre des copies ne porte aucune date qui changerait d'elle-même. Le registre peut changer seul, sans qu'aucune copie change : il est alors enregistré et envoyé ([D05](D05-ne-reecrire-que-ce-qui-change.md)).
- Cet historique est public et garde le texte de toutes les copies passées, y compris celles des notes retirées : la réponse Q2 l'accepte, et H87 dit ce qui reste à faire pour une note sensible.
- **Le compte rendu est le dernier rempart contre une publication faite par erreur.** Le garde-fou lit la déclaration de l'auteur ; il ne peut pas la contredire. D'où la ligne qui nomme chaque page nouvelle (H73).
- La chaîne de publication, dans le coffre, reçoit une étape, un réglage, l'emplacement de l'exemplaire réservé, et le tour. Avec les corrections que liste la [mise en place](../mise-en-place.md), ce sont les seules modifications demandées hors du dépôt du site.
- Chaque envoi fait reconstruire le site par l'hébergeur : quelques minutes pendant lesquelles les anciennes copies sont encore servies. Le compte rendu dit donc « envoyé », pas « en ligne », et `make copies EN_LIGNE=1` dit si l'hébergeur a suivi (H96).
- **La mise à jour n'envoie que si la chaîne a envoyé.** La chaîne lui dit ce qu'elle a fait ; la mise à jour ne relit pas l'option `POUSSER`. Constat du 17 décembre 2026, dans l'outillage du coffre : la chaîne envoie dès que cette option n'est pas vide, `POUSSER=0` compris. **Corriger ce défaut est un préalable à l'enchaînement** : sinon `make publier POUSSER=0` enverrait les notes, puis les copies ([lots](../lots.md), lot 7).
- Une mise à jour fabrique tout à blanc avant d'écrire quoi que ce soit : c'est ce qui lui permet de s'arrêter sans avoir rien touché, et de compter ce qu'elle supprimerait vraiment (H72).
- Quand l'auteur envoie, il attend une fabrication de plus, moins d'une minute. S'il a retouché une copie à la main, la commande la refait et s'arrête : une copie ne se corrige pas, on corrige la note ou le modèle de page.

## Ce qui la ferait changer

- Publier depuis plusieurs postes, ou vouloir que des traductions produites ailleurs mettent les copies à jour sans passer par ce poste : la fabrique chez GitHub deviendrait préférable. Entre deux postes, il n'y a pas de tour : la question posée avant l'envoi protège l'état final, pas chaque envoi (H95). Et un coffre en retard sur un autre poste peut republier, par son envoi en force, une note retirée depuis : c'est dans le coffre que cela se règle ([mise en place](../mise-en-place.md)).
- Le rejet de H26 : si les copies doivent être relues avant d'être servies, l'étape 7 s'arrête à une demande de fusion.
- Le refus de modifier le coffre pour le tour : l'attente reste, avec ce qu'elle laisse possible.
