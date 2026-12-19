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
date_modification: 2026-12-19
metadata_verifiees: false
---
# D04 : la mise à jour des copies est la dernière étape de la publication

**Statut** : proposée. **Fonde** : scénarios 12 à 19, 21, 22 ; hypothèses H21 à H25, H26 ★, H61, H62, H63, H70, H72, H73, H85, H89, H94, H95, H96, H106, H107, H109, H111, H112, H113, H114, H115 ; réponse Q1.

## Contexte

Réponse Q1 : les copies se refont « avec `make publier` », sans geste de plus. Deux dépôts sont en jeu : le dépôt public des notes, que la chaîne de publication reconstruit depuis le coffre, et le dépôt du site, d'où l'hébergeur sert les pages.

Trois contre-lectures ont montré où cette fiche laissait repartir le texte d'une note retirée. La première : une commande lente reprenait avec des notes périmées. La seconde, sur la fiche reprise : l'auteur envoyait lui-même des pages préparées avant un retrait, et une demande de mise à jour se perdait quand deux commandes se croisaient. La troisième, sur la seconde reprise : entre deux postes, un retrait qui ramène le site à son état de départ laissait partir sans un mot l'envoi que l'autre poste avait préparé ; et la chaîne de publication n'était reliée au site qu'après le premier envoi. Les règles en gras ci-dessous en viennent.

## Décision proposée

**`make publier POUSSER=1` enchaîne sur la mise à jour des copies, après l'envoi des notes. La mise à jour travaille dans un exemplaire du dépôt du site qui lui est réservé, y enregistre son résultat et l'envoie.**

**Publier et mettre à jour forment un tour de publication, et les tours passent un par un (H107). Aucune page fabriquée ne part sans avoir été refaite, dans la même commande, à partir du dépôt public tel que GitHub le donne à cet instant (H106). Avant de rendre le tour, la mise à jour redemande à GitHub où en est le dépôt public, et repart s'il a bougé (H111).**

**Cette fiche suppose un seul poste de publication (H112), et une chaîne reliée au site avant le premier envoi des copies (H113).**

Le déroulement :

| Étape | Qui | Ce qui se passe |
| --- | --- | --- |
| 0 | Chaîne de publication | Prend le tour. Si un autre tour est en cours sur le poste, elle le dit et attend le sien ; au bout de dix minutes, elle se termine en erreur, sans avoir rien publié, et dit de relancer la commande d'origine. Elle ne rend le tour qu'après l'étape 8 (H107). En le prenant, elle écrit sur le poste ce qu'elle fait ; elle l'efface en le rendant (H114) |
| 1 | Chaîne de publication | Contrôles, construction et envoi du dépôt public : rien ne change |
| 2 | Chaîne de publication | Lance la mise à jour des copies, en lui donnant le dépôt public qu'elle vient de construire |
| 3 | Générateur de copies | Prend le tour, si la commande qui le lance ne le tient pas déjà. Remet son exemplaire du dépôt du site dans l'état de la branche que l'hébergeur sert. Si cette branche ne porte pas encore de périmètre, il le dit en une ligne et s'arrête là, sans erreur (H113). Note de quelle publication du dépôt public et de quel état du dépôt du site il part (H95) |
| 3 bis | Générateur de copies | Lit le dépôt public et le registre des copies. S'arrête là si deux notes ont la même adresse ou le même identifiant (H11, H86) |
| 4 | Générateur de copies | Fabrique à blanc, dans un dossier provisoire : copies, sommaires, pages relais, fichiers, plan du site, registre ([D05](D05-ne-reecrire-que-ce-qui-change.md)). Il en tire le plan de la mise à jour : ce qui sera créé, refait, gardé ou supprimé, y compris les copies qu'il ne peut ni refaire ni garder (H94). Une copie qu'il garde est le fichier que porte la branche servie, jamais celui du dossier de travail (H115) |
| 4 bis | Générateur de copies | S'arrête là, sans avoir rien écrit dans sa zone, si le plan supprime plus du quart des copies, quelle qu'en soit la raison (H72). Sinon il applique le plan |
| 5 | Générateur de copies | Se contrôle : chaque copie a son bandeau et son adresse de référence ; aucun lien d'une copie qu'il vient de fabriquer ne mène à une page absente (H109) ; les liens d'une copie gardée qui mènent à une copie supprimée depuis sont comptés (H115) ; **chaque fichier de sa zone est, à l'octet près, celui que le plan y met**. Un fichier retouché à la main, ou resté d'un autre état, est refait ou supprimé, et compté |
| 6 | Générateur de copies | Ajoute ses fichiers sans tenir compte des règles d'exclusion du dépôt, vérifie que chacun est bien pris (H85), puis enregistre le tout en une fois, au nom de l'auteur. Le message dit que l'enregistrement est fabriqué et ne donne que des nombres : jamais le nom ni le chemin d'une note (H61, H62). **Puis il compare l'enregistrement au plan** : dans sa zone, les mêmes fichiers aux mêmes octets, les mêmes suppressions, et rien d'autre ; hors de sa zone, rien. Au moindre écart, il défait l'enregistrement et s'arrête en erreur |
| 7 | Générateur de copies | Redemande à GitHub où en sont le dépôt public et la branche du site. Si rien n'a bougé, envoie sur la branche que l'hébergeur sert, sans jamais forcer l'envoi (H26, H95). Si l'envoi reste sans réponse, redemande à GitHub où en est la branche avant de conclure |
| 7 bis | Générateur de copies | **Constat après l'envoi**, qu'il ait envoyé ou n'ait rien eu à envoyer : redemande à GitHub où en est le dépôt public. S'il a bougé depuis l'étape 3, repart de l'étape 3 (H111) |
| 8 | Générateur de copies | Écrit le compte rendu à l'écran de l'auteur ([croquis 05](../analyse/croquis/05-compte-rendu.md)) : d'abord ce qui demande d'agir, puis les nombres et chaque page nouvelle par son chemin (H70, H73). Il dit « envoyé », pas « en ligne » (H96). Note sur le poste de quelle publication la mise à jour menée à son terme est partie, et quel envoi elle a fait. Rend le tour |

Les commandes :

| Commande | Où | Ce qu'elle fait |
| --- | --- | --- |
| `make publier POUSSER=1` | Coffre | Publie, puis met les copies à jour et les envoie |
| `make publier` | Coffre | Simule : construit, prépare les copies, dit ce qui changerait, n'envoie rien (H22). Le traducteur automatique ne traduit rien en simulation : les copies anglaises à venir n'y figurent pas |
| `make traduire=anglais DOSSIER=… POUSSER=1` | Coffre | Traduit, publie les traductions, puis met les copies à jour dès que leur envoi a réussi, même si la traduction est incomplète (H24) |
| `make copies POUSSER=1` | Coffre | Reprise : ne publie rien, met les copies à jour à partir du dépôt public tel qu'il est sur GitHub, dans l'exemplaire réservé (scénario 13). Avant la mise en service, elle répond que le site n'a pas encore de périmètre, et n'écrit rien (scénario 19, H113) |
| `make copies` | Dépôt du site | Pour qui travaille sur le site : refait les copies dans le dossier de travail, n'enregistre rien, n'envoie rien (scénarios 15 et 19, H25). Elle prend le tour : elle écrit dans le dossier d'où part l'envoi de l'auteur (H107) |
| `make copies POUSSER=1` | Dépôt du site | Envoi de ce que l'auteur a préparé et relu : refait la mise à jour sur place ; n'enregistre et n'envoie que si cette passe n'a rien changé (scénarios 15 et 19, H106) |
| `make copies POUSSER=1 SUPPRIMER=73/4f9c2a` | Coffre | Confirme une suppression massive : l'auteur répète le nombre et les six caractères de contrôle que le compte rendu lui a donnés (scénario 21, H72). Ces caractères sont tirés de la liste annoncée et de l'état du dépôt du site dont la mise à jour part : la confirmation ne vaut que pour cette liste et pour ce site-là. Le nombre seul est refusé |
| `make copies JOUR=2026-12-01` | Dépôt du site | Impose le jour qui sert de date de copie : pour les essais (H89) |
| `make copies EN_LIGNE=1` | Coffre ou dépôt du site | Ne fabrique rien : dit si le site sert le registre du dernier envoi, puis si chaque chemin que les envois ont touché depuis le dernier constat réussi est servi comme le dernier envoi le porte. Dit à part si le dépôt public a changé depuis la dernière mise à jour menée à son terme sur ce poste, et si un tour ne s'y est pas terminé (H96, H114) |

Seule la valeur `1` de `POUSSER` fait envoyer : toute autre valeur vaut une absence.

Les échecs :

- **la publication reste acquise** quoi qu'il arrive ensuite (H23). La mise à jour ne défait rien ;
- un envoi refusé, une alerte, un arrêt, une note écartée, deux notes pour une même adresse ou un même identifiant, une note impossible à mettre en forme : la commande se termine en erreur et le compte rendu dit quoi faire (H70) ;
- une note impossible à mettre en forme n'arrête pas les autres ; sa copie précédente est gardée (H63), **sauf si elle a été faite d'un fichier qui n'est plus, dans le dépôt public, le même fichier public** : elle est alors supprimée, et le compte rendu le dit en tête (H94). Le retrait passe avant la conservation. Tant que la note n'a pas de copie, les autres pages ne mènent plus à elle sur le site, mais sur GitHub (H109). Une copie gardée est le fichier que le site sert déjà, repris tel quel : si l'un de ses liens mène à une copie supprimée depuis, il mène à la page introuvable, et le compte rendu le compte (H115) ;
- un arrêt ou un envoi refusé, alors qu'une note a cessé d'être publique : le compte rendu commence par dire qu'un retrait attend, et que la copie est encore sur le site (H94) ;
- si le dépôt public ou la branche du site ont bougé pendant la mise à jour, ou si l'envoi est refusé parce que la branche a bougé, le générateur jette ce qu'il a fabriqué et repart de l'étape 3, **à partir du dépôt public tel que GitHub le donne à ce moment-là**, en repassant par tous les contrôles. Il fait de même si le constat après l'envoi trouve que le dépôt public a bougé (H111). Toutes causes confondues, il repart deux fois au plus ; puis il renonce, en erreur, en disant que les copies sont en retard (H95). La première version de cette fiche reprenait avec les notes dont la mise à jour était partie : une commande lente aurait ainsi refait la copie d'une note qu'une publication plus récente venait de retirer ;
- **sur un même poste, une commande qui trouve un tour en cours attend le sien** (H107). Elle le dit, et ne renonce qu'au bout de dix minutes : en erreur, en donnant la commande de reprise. La version du 17 décembre la faisait s'arrêter aussitôt, et comptait sur la première pour voir le changement. Mais si la seconde publiait juste après la dernière question de la première à GitHub, la première envoyait ses pages, et plus rien n'était prévu pour ce que la seconde venait de publier. Ce que la commande donne à relancer dépend de ce qu'elle a fait : la commande d'origine, avec ses options, si elle n'a rien publié ; la reprise des copies si les notes sont parties ;
- **un envoi resté sans réponse n'est ni fait ni refusé** : le générateur redemande à GitHub où en est la branche du site. Elle porte son enregistrement : l'envoi est fait. Elle n'a pas bougé : c'est un échec d'envoi comme un autre. GitHub ne répond pas : le compte rendu dit « résultat inconnu », la commande se termine en erreur, et la reprise dira ce qu'il en est (H95) ;
- **une commande interrompue laisse une trace sur le poste** : la commande suivante commence par dire qu'un tour ne s'est pas terminé, et ce qu'il avait déjà envoyé (H114).

## Le tour

Un tour de publication, « tour » dans la suite de cette fiche, c'est tout ce qui va de la construction du dépôt public au compte rendu des copies. Le moyen : un verrou du poste, le même pour les commandes du coffre et pour celles du dépôt du site, posé sur un fichier d'un emplacement convenu, hors des deux dépôts. Il tombe de lui-même quand la commande qui le tient meurt : un tour interrompu ne bloque rien. La commande qui prend le tour écrit à côté du verrou ce qu'elle fait : son nom, l'heure, puis le fait que les notes sont envoyées. Elle l'efface en rendant le tour. Une commande qui trouve cette trace sans tour en cours sait que le tour précédent ne s'est pas terminé, et le dit (H114).

| Commande | Prend le tour |
| --- | --- |
| `make publier`, `make traduire` | Oui, avant de construire ce qu'elles vont envoyer au dépôt public, et jusqu'au compte rendu des copies. **C'est une modification dans le coffre** ([mise en place](../mise-en-place.md)) |
| `make copies POUSSER=1`, dans le coffre ou dans le dépôt du site | Oui |
| La mise à jour lancée par la chaîne | Seulement si la chaîne ne le tient pas déjà : c'est ce qui la protège tant que le coffre n'a pas été modifié |
| `make copies` sans envoi, dans le dépôt du site | Oui : elle écrit dans le dossier d'où part l'envoi de l'auteur. La version du 18 décembre la laissait écrire sans tour : une préparation lente pouvait y remettre un ancien fichier entre le contrôle et l'enregistrement d'un envoi |
| `make copies EN_LIGNE=1` | Non : elle n'écrit dans aucun exemplaire |

Ce que ces règles changent se calcule sur un modèle réduit, où une seconde commande publie un retrait pendant que la première finit sa mise à jour (`make ordres`, depuis le dossier `docs/`). Chaque règle y est jouée deux fois : quand le retrait change le site, parce que la note retirée y avait déjà sa copie ; et quand il le ramène à son état de départ, parce que la note retirée venait d'être publiée et que sa copie n'était pas encore partie. Sur un même poste, les deux départs donnent les mêmes nombres.

| Règle | Site de départ | Ordres de passage | Le site finit en retard, sans que rien le dise | Un envoi porte des pages déjà périmées | Une commande renonce, en le disant |
| --- | --- | ---: | ---: | ---: | ---: |
| La seconde s'arrête (version du 17 décembre) | L'un ou l'autre | 11 | 3 | 3 | 0 |
| La seconde publie, puis attend le tour pour mettre à jour | L'un ou l'autre | 5 | 0 | 1 | 0 |
| La seconde attend le tour avant de publier | L'un ou l'autre | 1 | 0 | 0 | 0 |
| Deux postes, sans constat après l'envoi (version du 18 décembre) | Le retrait change le site | 99 | 0 | 15 | 18 |
| Deux postes, sans constat après l'envoi (version du 18 décembre) | Le retrait le ramène à son état de départ | 94 | 3 | 18 | 0 |
| Deux postes, avec le constat après l'envoi | Le retrait change le site | 2128 | 0 | 1260 | 0 |
| Deux postes, avec le constat après l'envoi | Le retrait le ramène à son état de départ | 1967 | 0 | 1288 | 0 |

Les deux versions passées sont jouées comme elles étaient écrites : sans constat après l'envoi, avec une seule reprise. Les trois autres lignes sont les règles de cette fiche : le constat, et deux reprises au plus.

**Le modèle ne dit rien des fréquences** : un même défaut y compte autant de fois qu'il y a de façons de placer les pas qui le suivent. Il ne joue ni une commande qui meurt en route, ni un envoi dont la réponse se perd, ni l'hébergeur. Il dit ce que chaque règle rend impossible. L'attente supprime le retard muet ; seul le tour pris avant de publier supprime l'envoi périmé : d'où la demande faite au coffre.

**Entre deux postes, la version du 18 décembre disait l'état final toujours bon : c'était faux.** Son modèle partait d'un site où la note retirée avait déjà sa copie, et une reprise y allait droit à l'envoi, sans repasser par la question posée à GitHub. Quand la note retirée n'a pas encore de copie, la mise à jour qui suit le retrait n'a rien à envoyer : la branche du site ne bouge pas, et l'envoi de l'autre poste, qui porte la copie, est accepté. C'est la ligne du tableau où le retard muet reparaît ; la troisième contre-lecture l'a relevée en changeant le seul site de départ du modèle. Le constat après l'envoi la ramène à zéro (H111). Il ne supprime pas l'envoi périmé : entre cet envoi et la reprise, le temps d'une mise à jour, la copie d'une note retirée est en ligne. Et il ne vaut que si la commande va à son terme. La version du 18 décembre rangeait ce constat parmi les options écartées, au motif qu'il ne changeait rien à l'état final : ce n'était vrai que du cas qu'elle jouait.

## Quand c'est l'auteur qui envoie

Deux fois, l'auteur prépare les copies dans son propre exemplaire du dépôt du site, pour les regarder avant de les montrer : à la mise en service (scénario 19) et quand il retouche le modèle de page (scénario 15). La version du 17 décembre le laissait ensuite enregistrer et envoyer lui-même. Or, entre la préparation et l'envoi, une note peut être retirée sans que rien ne bouge sous ses yeux : le premier jour, la branche que l'hébergeur sert n'a pas encore de périmètre, et une publication n'y change rien, même une fois la chaîne reliée au site (H113).

L'auteur enregistre donc ce qu'il a écrit lui-même, et laisse la commande faire le reste : `make copies POUSSER=1`, dans son exemplaire (H106).

| Pas | Ce que fait la commande |
| --- | --- |
| 1 | Prend le tour (H107) |
| 2 | Refuse de partir si l'exemplaire n'est pas sur la branche que l'hébergeur sert, s'il est en retard sur GitHub, ou si le modèle de page, le périmètre ou le programme y portent une retouche qui n'est pas enregistrée : ce qui partirait ne serait pas ce qui a servi à fabriquer |
| 3 | Refait la mise à jour sur place, étapes 3 bis à 5, à partir du dépôt public que GitHub donne à cet instant. **Elle ne remet pas l'exemplaire dans l'état de GitHub**, comme l'étape 3 le fait de l'exemplaire réservé : ce dossier est celui de l'auteur, et peut porter ses propres enregistrements. Une copie gardée faute de pouvoir être refaite y est reprise de la branche servie (H115) |
| 4 | Si cette passe a changé quoi que ce soit, une copie, un sommaire, le registre ou le plan du site : elle s'arrête. Le compte rendu dit que les copies ont changé depuis leur préparation et donne les nombres ; rien n'est enregistré ni envoyé. L'auteur relit, puis relance |
| 5 | Sinon : enregistre les fichiers de sa zone et compare l'enregistrement au plan, comme à l'étape 6 ; redemande à GitHub où en sont les deux dépôts, comme à l'étape 7 ; envoie sans forcer, et écrit le compte rendu. Le message de l'enregistrement et la dernière ligne du compte rendu donnent les nombres de ce qui part, comptés depuis le dernier enregistrement : ce sont ceux de la préparation, puisque la passe de contrôle, elle, n'a rien changé |
| 6 | Si l'un des deux dépôts a bougé, ou si l'envoi est refusé : elle retire l'enregistrement qu'elle vient de fabriquer, laisse les fichiers du dossier comme ils sont, le dit et s'arrête en erreur. Elle ne repart pas d'elle-même : l'auteur met son exemplaire à jour, puis relance |
| 7 | Après l'envoi, elle fait le constat de l'étape 7 bis. Si le dépôt public a bougé, elle le dit en tête du compte rendu et se termine en erreur : les copies envoyées sont en retard, et la commande à relancer est la même (H111) |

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
| Faire s'arrêter la seconde commande quand un tour est en cours | C'était la version du 17 décembre : dans le modèle, trois ordres de passage laissaient le site en retard d'un retrait, sans un mot |
| Garder la demande de la seconde commande, et la faire traiter par la première avant de rendre le tour (proposé par la contre-lecture) | Même état final que l'attente. Mais la première commande finirait le travail d'une autre : l'auteur lirait dans un terminal le résultat d'une commande tapée dans un autre. L'attente laisse à chaque commande son compte rendu |
| Un verrou ou une file communs à plusieurs postes, par où passeraient tous les envois, y compris les mises à jour qui n'écrivent rien (proposé par la troisième contre-lecture) | C'est la seule réponse complète à deux postes. Mais un verrou commun demande un service commun, ou un fichier dans un dépôt, avec ses propres pannes ; et rien ne dit que l'auteur publie de plusieurs postes ([besoin](../elicitation/besoin.md), question 24). Tant qu'il ne le fait pas, le tour du poste suffit, et le constat après l'envoi tient lieu de filet (H111, H112) |
| Relier la chaîne au site dans le tour même du premier envoi, avant de le rendre (proposé par la troisième contre-lecture) | Même effet que de la relier avant : tant que la branche servie n'a pas de périmètre, la mise à jour n'écrit rien. La relier avant se constate d'une commande, et n'ajoute aucun geste au milieu d'un envoi (H113) |
| Supprimer aussi toute copie gardée dont un lien mène à une copie supprimée, puis recommencer jusqu'à ce que plus rien ne change (proposé par la troisième contre-lecture) | Aucun lien ne mènerait plus à une page absente. Mais un jour où beaucoup de notes ne se mettent pas en forme, un seul retrait ferait tomber de proche en proche les copies qui se citent, jusqu'à passer le quart : la mise à jour s'arrêterait, et la copie de la note retirée resterait en ligne. Le retrait passe avant la propreté des liens : la copie gardée reste, son lien mène à la page introuvable, et le compte rendu le compte (H115) |

## Conséquences

- Le poste de l'auteur doit avoir Node, et un accès en écriture au dépôt du site. L'envoi doit être fait au nom d'un compte qui administre ce dépôt et dont l'adresse de courriel est vérifiée : sinon l'hébergeur reçoit l'envoi sans mettre le site en ligne (documentation relevée le 17 décembre 2026 ; à constater à la mise en service). Un poste sans l'un des deux publie quand même : les copies sont en retard, et le compte rendu le dit.
- L'historique du dépôt du site reçoit un enregistrement par publication qui change quelque chose. Une mise à jour qui ne change aucun fichier n'enregistre rien : le registre des copies ne porte aucune date qui changerait d'elle-même. Le registre peut changer seul, sans qu'aucune copie change : il est alors enregistré et envoyé ([D05](D05-ne-reecrire-que-ce-qui-change.md)).
- Cet historique est public et garde le texte de toutes les copies passées, y compris celles des notes retirées : la réponse Q2 l'accepte, et H87 dit ce qui reste à faire pour une note sensible.
- **Le compte rendu est le dernier rempart contre une publication faite par erreur.** Le garde-fou lit la déclaration de l'auteur ; il ne peut pas la contredire. D'où la ligne qui nomme chaque page nouvelle (H73).
- La chaîne de publication, dans le coffre, reçoit une étape, un réglage, l'emplacement de l'exemplaire réservé, et le tour. Elle reçoit ce réglage avant la mise en service, pas après (H113). Avec les corrections que liste la [mise en place](../mise-en-place.md), ce sont les seules modifications demandées hors du dépôt du site.
- Chaque envoi fait reconstruire le site par l'hébergeur : quelques minutes pendant lesquelles les anciennes copies sont encore servies. Le compte rendu dit donc « envoyé », pas « en ligne », et `make copies EN_LIGNE=1` dit si l'hébergeur a suivi (H96).
- **La mise à jour n'envoie que si la chaîne a envoyé.** La chaîne lui dit ce qu'elle a fait ; la mise à jour ne relit pas l'option `POUSSER`. Constat du 17 décembre 2026, dans l'outillage du coffre : la chaîne envoie dès que cette option n'est pas vide, `POUSSER=0` compris. **Corriger ce défaut est un préalable à l'enchaînement** : sinon `make publier POUSSER=0` enverrait les notes, puis les copies ([lots](../lots.md), lot 7).
- Une mise à jour fabrique tout à blanc avant d'écrire quoi que ce soit : c'est ce qui lui permet de s'arrêter sans avoir rien touché, et de compter ce qu'elle supprimerait vraiment (H72).
- Le poste garde, à côté du verrou, trois choses que rien d'autre ne garde : la trace du tour en cours, la dernière mise à jour menée à son terme, et le repère du dernier constat réussi. Les perdre ne casse rien : la commande suivante refait tout, et `make copies EN_LIGNE=1` constate alors toute la zone (H96, H114).
- Chaque mise à jour pose une question de plus à GitHub, après l'envoi (H111).
- Quand l'auteur envoie, il attend une fabrication de plus, moins d'une minute. S'il a retouché une copie à la main, la commande la refait et s'arrête : une copie ne se corrige pas, on corrige la note ou le modèle de page.

## Ce qui la ferait changer

- Publier depuis plusieurs postes (H112 ; [besoin](../elicitation/besoin.md), question 24), ou vouloir que des traductions produites ailleurs mettent les copies à jour sans passer par ce poste : un verrou commun, ou la fabrique chez GitHub, deviendrait préférable. Entre deux postes, il n'y a pas de tour : le constat après l'envoi rattrape l'état final quand la commande va à son terme, pas chaque envoi (H111). Et un coffre en retard sur un autre poste peut republier, par son envoi en force, une note retirée depuis : c'est dans le coffre que cela se règle ([mise en place](../mise-en-place.md)).
- Le rejet de H26 : si les copies doivent être relues avant d'être servies, l'étape 7 s'arrête à une demande de fusion.
- Le refus de modifier le coffre pour le tour : l'attente reste, avec ce qu'elle laisse possible.
