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
date_modification: 2026-12-17
metadata_verifiees: false
---
# D04 : la mise à jour des copies est la dernière étape de la publication

**Statut** : proposée. **Fonde** : scénarios 12 à 19, 21, 22 ; hypothèses H21 à H25, H26 ★, H61, H62, H63, H70, H72, H73, H85, H89, H94, H95, H96 ; réponse Q1.

## Contexte

Réponse Q1 : les copies se refont « avec `make publier` », sans geste de plus. Deux dépôts sont en jeu : le dépôt public des notes, que la chaîne de publication reconstruit depuis le coffre, et le dépôt du site, d'où l'hébergeur sert les pages.

## Décision proposée

**`make publier POUSSER=1` enchaîne sur la mise à jour des copies, après l'envoi des notes. La mise à jour travaille dans un exemplaire du dépôt du site qui lui est réservé, y enregistre son résultat et l'envoie.**

Le déroulement :

| Étape | Qui | Ce qui se passe |
| --- | --- | --- |
| 1 | Chaîne de publication | Contrôles, construction et envoi du dépôt public : rien ne change |
| 2 | Chaîne de publication | Lance la mise à jour des copies, en lui donnant le dépôt public qu'elle vient de construire |
| 3 | Générateur de copies | Vérifie qu'aucune autre mise à jour ne travaille sur ce poste. Remet son exemplaire du dépôt du site dans l'état de la branche que l'hébergeur sert. Note de quelle publication du dépôt public et de quel état du dépôt du site il part (H95) |
| 3 bis | Générateur de copies | Compare le dépôt public au registre des copies. S'arrête là, sans rien écrire, si deux notes ont la même adresse ou le même identifiant (H11, H86), ou si plus du quart des copies seraient supprimées (H72) |
| 4 | Générateur de copies | Fabrique : copies, sommaires, pages relais, fichiers, plan du site, registre ([D05](D05-ne-reecrire-que-ce-qui-change.md)) |
| 5 | Générateur de copies | Se contrôle : chaque copie a son bandeau et son adresse de référence ; aucun lien d'une copie ne mène à une page absente |
| 6 | Générateur de copies | Ajoute ses fichiers sans tenir compte des règles d'exclusion du dépôt, vérifie que chacun est bien pris (H85), puis enregistre le tout en une fois, au nom de l'auteur. Le message dit que l'enregistrement est fabriqué et ne donne que des nombres : jamais le nom ni le chemin d'une note (H61, H62) |
| 7 | Générateur de copies | Redemande à GitHub où en sont le dépôt public et la branche du site. Si rien n'a bougé, envoie sur la branche que l'hébergeur sert, sans jamais forcer l'envoi (H26, H95) |
| 8 | Générateur de copies | Écrit le compte rendu à l'écran de l'auteur ([croquis 05](../analyse/croquis/05-compte-rendu.md)) : d'abord ce qui demande d'agir, puis les nombres et chaque page nouvelle par son chemin (H70, H73). Il dit « envoyé », pas « en ligne » (H96) |

Les commandes :

| Commande | Où | Ce qu'elle fait |
| --- | --- | --- |
| `make publier POUSSER=1` | Coffre | Publie, puis met les copies à jour et les envoie |
| `make publier` | Coffre | Simule : construit, prépare les copies, dit ce qui changerait, n'envoie rien (H22). Le traducteur automatique ne traduit rien en simulation : les copies anglaises à venir n'y figurent pas |
| `make traduire=anglais DOSSIER=… POUSSER=1` | Coffre | Traduit, publie les traductions, puis met les copies à jour dès que leur envoi a réussi, même si la traduction est incomplète (H24) |
| `make copies POUSSER=1` | Coffre | Reprise : ne publie rien, met les copies à jour à partir du dépôt public tel qu'il est sur GitHub (scénario 13) |
| `make copies` | Dépôt du site | Pour qui travaille sur le site : refait les copies dans le dossier de travail, n'enregistre rien, n'envoie rien (scénarios 15 et 19, H25) |
| `make copies POUSSER=1 SUPPRIMER=73` | Coffre | Confirme une suppression massive : l'auteur répète le nombre que le compte rendu lui a donné (scénario 21, H72). Ne vaut que pour la liste annoncée |
| `make copies JOUR=2026-12-01` | Dépôt du site | Impose le jour qui sert de date de copie : pour les essais (H89) |
| `make copies EN_LIGNE=1` | Coffre ou dépôt du site | Ne fabrique rien : compare le registre des copies que le site sert à celui de la dernière mise à jour envoyée, et dit si l'hébergeur a suivi (H96) |

Les échecs :

- **la publication reste acquise** quoi qu'il arrive ensuite (H23). La mise à jour ne défait rien ;
- un envoi refusé, une alerte, un arrêt, une note écartée, deux notes pour une même adresse ou un même identifiant, une note impossible à mettre en forme : la commande se termine en erreur et le compte rendu dit quoi faire (H70) ;
- une note impossible à mettre en forme n'arrête pas les autres ; sa copie précédente est gardée (H63), **sauf si elle montre le texte d'une note qui n'est plus publique** : elle est alors supprimée, et le compte rendu le dit en tête (H94). Le retrait passe avant la conservation ;
- si le dépôt public ou la branche du site ont bougé pendant la mise à jour, le générateur jette ce qu'il a fabriqué et recommence une fois à l'étape 3, **à partir du dépôt public tel que GitHub le donne à ce moment-là** ; puis il renonce (H95). La première version de cette fiche reprenait avec les notes dont la mise à jour était partie : une commande lente aurait ainsi refait la copie d'une note qu'une publication plus récente venait de retirer ;
- une seule mise à jour à la fois sur un même poste : une seconde s'arrête en le disant. La première, au moment d'envoyer, voit que le dépôt public a bougé et repart de son nouvel état (H95).

## Options écartées

| Option | Pourquoi |
| --- | --- |
| Une fabrique automatique chez GitHub, déclenchée par l'arrivée des notes | Indépendante du poste de l'auteur. Mais elle demande des secrets et des réglages entre deux dépôts, elle échoue loin des yeux de l'auteur, et la réponse Q1 demande l'inverse : une seule commande, un seul compte rendu. De plus, un enregistrement qu'une telle fabrique envoie avec le jeton que GitHub lui prête ne déclenche pas la mise en ligne du site (documentation de l'hébergeur, relevée le 17 décembre 2026) : il lui faudrait une clé à elle |
| Une commande séparée, lancée à la main après la publication | C'est le geste de plus que la réponse Q1 écarte. Elle existe quand même, pour la reprise |
| Travailler dans l'exemplaire du dépôt du site où l'auteur écrit | Il peut contenir un travail en cours ; le jour de cette analyse, il en contenait. Un enregistrement automatique l'emporterait avec lui |
| Passer par une demande de fusion, relue avant mise en ligne | Les copies sont fabriquées, pas rédigées. Ce qui se relit est le compte rendu. Et ce serait encore un geste de plus. **C'est pourtant ce que la méthode demande** pour tout ce qui va sur la branche principale : l'écarter ici est une décision du porteur du projet, d'où l'étoile de H26 |
| Mettre les copies à jour avant l'envoi des notes | Une copie existerait avant son original : le lien du bandeau mènerait à une page absente |

## Conséquences

- Le poste de l'auteur doit avoir Node, et un accès en écriture au dépôt du site. L'envoi doit être fait au nom d'un compte qui administre ce dépôt et dont l'adresse de courriel est vérifiée : sinon l'hébergeur reçoit l'envoi sans mettre le site en ligne (documentation relevée le 17 décembre 2026 ; à constater à la mise en service). Un poste sans l'un des deux publie quand même : les copies sont en retard, et le compte rendu le dit.
- L'historique du dépôt du site reçoit un enregistrement par publication qui change quelque chose. Une mise à jour qui ne change aucun fichier n'enregistre rien : le registre des copies ne porte aucune date qui changerait d'elle-même. Le registre peut changer seul, sans qu'aucune copie change : il est alors enregistré et envoyé ([D05](D05-ne-reecrire-que-ce-qui-change.md)).
- Cet historique est public et garde le texte de toutes les copies passées, y compris celles des notes retirées : la réponse Q2 l'accepte, et H87 dit ce qui reste à faire pour une note sensible.
- **Le compte rendu est le dernier rempart contre une publication faite par erreur.** Le garde-fou lit la déclaration de l'auteur ; il ne peut pas la contredire. D'où la ligne qui nomme chaque page nouvelle (H73).
- La chaîne de publication, dans le coffre, reçoit une étape et un réglage : l'emplacement de l'exemplaire réservé. C'est la seule modification faite hors du dépôt du site.
- Chaque envoi fait reconstruire le site par l'hébergeur : quelques minutes pendant lesquelles les anciennes copies sont encore servies. Le compte rendu dit donc « envoyé », pas « en ligne », et `make copies EN_LIGNE=1` dit si l'hébergeur a suivi (H96).
- **La mise à jour n'envoie que si la chaîne a envoyé.** La chaîne lui dit ce qu'elle a fait ; la mise à jour ne relit pas l'option `POUSSER`. Constat du 17 décembre 2026, dans l'outillage du coffre : la chaîne envoie dès que cette option n'est pas vide, `POUSSER=0` compris.

## Ce qui la ferait changer

- Publier depuis plusieurs postes, ou vouloir que des traductions produites ailleurs mettent les copies à jour sans passer par ce poste : la fabrique chez GitHub deviendrait préférable. Entre deux postes, rien n'empêche deux mises à jour de travailler en même temps : seule la vérification faite avant l'envoi protège (H95).
- Le rejet de H26 : si les copies doivent être relues avant d'être servies, l'étape 7 s'arrête à une demande de fusion.
