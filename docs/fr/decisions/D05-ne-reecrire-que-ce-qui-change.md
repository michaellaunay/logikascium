---
titre: "CF Décision D05 : ne réécrire que ce qui change"
type: decision
numero: 5
statut_decision: proposee
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-22
metadata_verifiees: false
---
# D05 : une copie n'est réécrite que si elle a changé

**Statut** : proposée. **Fonde** : scénarios 12, 13, 14, 15, 16, 17, 21 ; hypothèses H17, H65, H72, H79, H80, H86, H89, H94, H103, H106, H109, H115, H116, H118, H121, H124.

## Contexte

La date de copie doit rester vraie : « ce texte était celui de la note ce jour-là ». Si chaque mise à jour réécrivait toutes les copies, toutes porteraient la date du jour, l'historique du site grossirait d'autant de fichiers qu'il y a de copies à chaque publication, et un moteur de recherche croirait que tout a changé.

Mais la date est écrite dans la copie. Comparer les fichiers ne suffit donc pas : deux copies du même texte faites à deux dates diffèrent.

## Décision proposée

**Le générateur produit toujours les mêmes octets à partir des mêmes entrées. Il compare ce qu'il vient de produire, date mise à part, à ce que le registre des copies a retenu, et ne réécrit que ce qui diffère.**

- **Mêmes entrées, mêmes octets.** Les entrées sont : le dépôt public, le périmètre, le modèle de page, le programme et ses bibliothèques. Rien d'autre ne doit compter : pas d'heure, pas de nombre tiré au hasard, pas d'ordre ni d'écriture des dates qui dépende de la machine, de sa langue ou de son fuseau (H79). C'est ce que montre le scénario 15 : la seconde exécution répond « 168 inchangées ».
- **Le jour est une entrée à part** : celui du poste de l'auteur, que la commande permet d'imposer (H89). Il n'entre que dans les copies réécrites.
- **Comparaison hors date** : le générateur calcule l'empreinte de la page telle qu'elle serait sans sa date de copie. Si le registre n'a pas la même, la copie est réécrite, à la date du jour. S'il a la même, la copie est inchangée et garde sa date.
- **Inchangée ne veut pas dire « pas regardée »** : le fichier en place doit être, à l'octet près, celui que le générateur écrirait avec la date que le registre garde. Un fichier retouché à la main, abîmé ou absent est remis en état sous cette même date, et le compte rendu le nomme ([D04](D04-mise-a-jour-a-la-publication.md), étape 5). C'est ce qui permet de dire, avant un envoi, que ce qui part est bien ce que le dépôt public donne ce jour-là (H106).
- **Gardée ne veut pas dire « laissée en place »** : une copie que le générateur ne peut pas refaire, et qu'il a le droit de garder (H94), est reprise de la branche que l'hébergeur sert, avec la ligne que le registre de cette branche lui donne. Un fichier du dossier de travail qui en diffère est remplacé par elle ; une note qui n'a pas encore de copie sur le site n'en reçoit pas (H115). Quatre conditions de plus, écrites après la quatrième et la cinquième contre-lecture : le fichier de la branche est, à l'octet près et date de copie comprise, celui que sa ligne de registre décrit ; la note est au même chemin, et son adresse est celle que le plan lui donne ; les fichiers de la zone que la copie montre, ou auxquels elle mène par un lien, seront sur la branche après la mise à jour, chacun aux octets que son nom annonce : ils y sont déjà, intacts, ou la même mise à jour les y écrit pour une copie qu'elle a su mettre en forme ; ce que la copie déclare de son autre langue est vrai une fois les deux langues décidées ensemble (H121). Sinon la note reste sans copie (H109). Les fichiers qu'une copie gardée montre ou désigne, images et dessins tracés à part, sont gardés avec elle dans la version qu'elle montre, aussi longtemps qu'une copie les utilise : corriger n'est pas retirer (H118). Un fichier absent ou abîmé n'est rétabli d'aucune autre façon : la copie n'est alors pas gardée, et sa suppression est comptée. Deux précisions viennent de la sixième contre-lecture. La ligne du registre est comparée à ce que la page dit d'elle-même ([D06](D06-verification-et-remplacement.md)) : une ligne qui oublie une source ne décrit pas cette page, et la copie n'est pas gardée. La septième contre-lecture y ajoute deux témoins : comparer deux listes ne voit pas un oubli qu'elles partagent. Le générateur rattache donc aussi chaque passage, chaque image et chaque dessin marqué dans la page à une source de la liste, et chaque fichier de la zone à l'usage que le registre en donne ; une page qui ne porte pas ces marques n'est pas gardée : elle est à refaire. Et l'ordre de la décision est fixe : d'abord les copies qui se mettent en forme, avec les fichiers qu'elles écrivent ; puis les copies candidates à être gardées ; puis le choix des deux langues (H121) ; enfin le compte des suppressions (H72). Il ne dépend pas de l'ordre dans lequel les notes sont lues.
- **Aucune adresse n'est donnée deux fois** : le contrôle porte sur le plan complet de la mise à jour, copies gardées et pages relais comprises. Une copie passe avant une page relais (H66) ; une copie gardée ne change pas d'adresse, et cède la sienne à la note qui la reçoit (H115) ; deux notes pour une adresse arrêtent la mise à jour (H11).
- **Ce qui fait changer une copie** : le texte de la note ou son en-tête ; une note, un dessin ou une image qu'elle inclut ; la façon dont un de ses liens se résout (la note visée est publiée, retirée, renommée, traduite) ; son autre langue ; le retard de sa traduction ; le modèle de page ; le programme ou une de ses bibliothèques, s'ils changent ce qu'ils produisent.
- **Quand tout change à la fois, le compte rendu dit pourquoi.** Le registre retient l'empreinte du modèle de page et celle du programme avec ses bibliothèques : si l'une a changé, le compte rendu l'annonce d'une ligne avant de compter les copies refaites (scénario 15).
- **Ce qui ne la fait pas changer** : les couleurs et les caractères, rangés dans un fichier commun à toutes les copies (H65).

Le **registre des copies** est un fichier du site, `/note/registre.json`. Il porte :

| Pour chaque copie | À quoi cela sert |
| --- | --- |
| L'identifiant de la note, sa langue, son chemin dans le dépôt public, et les chemins qu'elle y a portés | Reconnaître une note renommée ; trouver les copies orphelines ; conduire un ancien lien du lecteur de notes à sa copie sans interroger GitHub (H103) |
| Son adresse et ses anciennes adresses | Pages relais ; conduire un ancien lien à la copie |
| Sa date de copie, son empreinte hors date, et l'empreinte du fichier entier | Ne pas la réécrire ; pour une copie gardée, s'assurer que le fichier de la branche est le sien jusqu'à sa date (H115) |
| **La liste de ses sources** : une ligne par fichier public dont elle a été faite, en cinq champs. Ses rôles, un même fichier pouvant en tenir plusieurs, comme une image que la note montre et cite aussi par un lien : la note de la copie ; une note ou un dessin à en-tête inclus, directement ou à travers une autre inclusion ; la note française d'une traduction, celle de la copie ou celle d'une traduction incluse ; une image ou un dessin sans en-tête qu'elle montre ; un fichier auquel elle renvoie par un lien (H100). Son chemin dans le dépôt public, le jour de la copie. Son identifiant, s'il a un en-tête. L'empreinte que GitHub en donne ce jour-là. Et, pour une traduction, celle des sources qui est sa note française | Ne pas garder une copie dont une source n'est plus le même fichier public, le jour où elle ne peut pas être refaite (H94) ; dire quel fichier une copie gardée montre ou désigne encore dans son ancienne version (H118). **La page porte la même liste, champ pour champ** ([D06](D06-verification-et-remplacement.md)) : avant de garder une copie, le générateur compare les deux (H115) |
| Les fichiers de la zone qu'elle montre, ou auxquels elle mène par un lien : images, dessins tracés à part, chacun avec ses usages, montré, désigné, ou les deux | Les garder avec une copie gardée, et s'assurer qu'ils sont intacts : chacun porte le nom de son contenu ([D02](D02-adresses.md), H115) ; ne supprimer un fichier qu'avec la dernière copie qui l'utilise (H118) |
| Son poids | Le compte rendu |

**Ce que la liste des sources n'est pas.** Elle dit de quels fichiers publics la copie a été faite, et où ils étaient ce jour-là : le chemin qu'une source porte aujourd'hui, dans la liste générale des notes, ne le dit pas, et un passage inclus peut venir d'une note hors périmètre. Elle ne dit pas vers quoi chaque lien a été résolu, ni où chaque passage inclus se trouve dans la page, ni quels fichiers de la zone la copie montre : ce sont trois autres choses, que la page et le registre gardent à part. Un lien vers une autre copie n'est pas une source : cette copie peut disparaître sans que celle-ci cesse d'être gardée (H115). Un lien vers un fichier en est une. La version d'avant la septième contre-lecture disait les deux listes égales « terme pour terme » sans dire leurs termes, et les deux fiches n'en donnaient pas les mêmes. Celle d'avant la huitième ne donnait qu'un rôle à chaque fichier : une image à la fois montrée et citée par un lien n'aurait eu qu'une des deux suites que [D06](D06-verification-et-remplacement.md) prévoit, le message d'un fichier introuvable ou le lien mort.

Il porte aussi :

- pour chaque note publique du dépôt public, même hors périmètre : son chemin, son identifiant et ses autres noms, pour que le navigateur résolve les liens comme le générateur (H80) ;
- l'empreinte du modèle de page, et celle du programme avec ses bibliothèques.

Il ne porte **aucune date qui change d'elle-même** : relancer une mise à jour quand rien n'a changé ne le modifie pas. **Mais il peut changer seul** : un autre nom donné à une note hors périmètre le modifie sans toucher à une seule copie. La règle « rien n'a changé, rien n'est enregistré » porte donc sur tout ce que la mise à jour écrit, registre et plan du site compris, et non sur les seules copies. La première version de cette fiche disait l'inverse (contre-lecture du 17 décembre 2026). Il ne garde rien d'une note retirée, anciens chemins compris. D'une note publique du périmètre restée sans copie (H109), il garde l'identifiant, les chemins et les anciennes adresses, sans date ni empreinte : ses pages relais reviendront avec sa copie. Le lecteur de notes, la page d'accueil et la page introuvable le lisent ([D10](D10-anciennes-adresses.md), H69).

**Les copies orphelines** : à la fin d'une mise à jour, tout fichier du préfixe `/note/` que la mise à jour n'a ni écrit ni gardé est supprimé. Cela vaut pour les copies, les sommaires vides, les pages relais sans objet, les images et les dessins que plus aucune copie, refaite ou gardée, ne montre ni ne désigne. Une page relais dont la note n'a plus de copie est sans objet : elle est enlevée avec la copie (H109).

**Un garde-fou sur le volume** (H72) : si la mise à jour s'apprête à supprimer plus du quart des copies, elle s'arrête avant d'avoir rien écrit dans sa zone et le dit. Le compte porte sur le plan complet de la mise à jour, établi une fois tout fabriqué à blanc ([D04](D04-mise-a-jour-a-la-publication.md), étapes 4 et 4 bis), **quelle que soit la raison de chaque suppression** : original sorti du périmètre, note qui n'est plus publique, copie que le générateur ne peut ni refaire ni garder (H94). La version du 17 décembre ne comptait que les copies sans original, avant de rien fabriquer : une note retirée, incluse dans trois copies qui ne se mettaient plus en forme, faisait quatre suppressions pour une seule comptée. Si la suppression est voulue, l'auteur relance en répétant le nombre que le compte rendu lui a donné, suivi de six caractères de contrôle (`SUPPRIMER=73/4f9c2a`) : on ne confirme pas ce qu'on n'a pas lu. **La confirmation ne vaut que pour la liste annoncée, sur le site d'où elle a été annoncée** : ces caractères sont tirés de la liste des copies à supprimer et de l'état du dépôt du site dont la mise à jour part. À la relance, le générateur refait son plan et les recalcule. Autre liste, ou site qui a bougé depuis : ils ne sont plus les bons ; il s'arrête de nouveau et annonce ce qu'il trouve. Le nombre seul est refusé. **L'auteur peut lire ce qu'il confirme** : le compte rendu donne le chemin d'un relevé, écrit sur le poste, hors des deux dépôts, qui nomme chaque copie à supprimer et dit pourquoi. Aucune commande ne lit ce relevé : le perdre ne change rien à ce qui est confirmé. **Rien n'est retenu sur le poste** : il n'y a ni annonce à oublier, ni fichier à perdre. La version du 18 décembre retenait la liste annoncée et donnait un rang à l'annonce qui en remplaçait une autre ; mais elle oubliait l'annonce après une mise à jour menée à son terme, et un ancien `SUPPRIMER=13`, resté dans un terminal, confirmait alors une autre liste de treize copies, que l'auteur n'avait pas lue (troisième contre-lecture). Un dépôt public mal lu, ou un périmètre qui n'a pas suivi le renommage d'un dossier, ne doit pas vider le site (scénario 21).

**Deux notes pour un identifiant** (H86) : la mise à jour s'arrête de la même façon et les nomme. Elle reconnaît une note par son identifiant ; avec deux candidates, elle prendrait l'une pour l'ancien nom de l'autre.

## Options écartées

| Option | Pourquoi |
| --- | --- |
| Tout réécrire à chaque fois | Simple. Mais la date de copie ne dirait plus rien, et toutes les copies changeraient à chaque publication |
| Dater la copie du jour de modification de la note | Cette date est tenue par l'auteur, à la main ou par ses outils : elle ne dit pas quand la copie a été faite, et une note incluse peut changer sans que la date bouge |
| Se fier au numéro d'enregistrement du dépôt public | Le dépôt public est reconstruit et poussé en force à chaque publication : ses numéros ne survivent pas (constat C1). Les empreintes des fichiers, elles, ne dépendent que de leur contenu |
| Ne pas écrire la date dans la page, seulement dans le registre | Sans JavaScript, le bandeau ne pourrait plus dire de quand date la copie : c'est le cœur du brief |
| Retenir sur le poste la liste annoncée, et donner un rang à l'annonce qui en remplace une autre | C'était la version du 18 décembre : l'auteur ne recopiait qu'un nombre. Mais cette mémoire s'effaçait après une mise à jour menée à son terme, et une ancienne commande confirmait alors une autre liste de même taille ; il aurait fallu ne jamais rien oublier, et dire quoi faire d'un fichier perdu. Des caractères de contrôle tirés de la liste, que la contre-lecture proposait dès le 17 décembre sous le nom d'empreinte et que cette fiche écartait alors, ne demandent aucune mémoire : l'auteur en recopie six, que le compte rendu lui donne dans la commande à relancer |
| Rétablir, depuis l'historique du dépôt du site, le fichier abîmé ou absent que montre une copie gardée (proposé par la cinquième contre-lecture, quand l'ancienne version est disponible et vérifiable) | La copie serait gardée un jour de plus. Mais la version qu'elle montrait n'est plus forcément dans le dépôt public, et la reprendre de l'historique serait un second chemin d'écriture dans la zone, avec ses propres contrôles, pour un cas que la mise à jour suivante répare dès que la note se met en forme. La copie n'est pas gardée, et sa suppression est comptée (H115) |

## Conséquences

- **Une exception à « n'enregistrer que ce qui change »** : quand un envoi est resté sans réponse, la mise à jour suivante, lancée depuis le coffre, commence par envoyer un enregistrement qui ne change rien, fait de l'état même de la branche, pour que cet envoi ne puisse plus aboutir. C'est une relecture de la branche, et non le sort de cet enregistrement, qui dit si l'envoi est fermé ([D04](D04-mise-a-jour-a-la-publication.md), H116). Aucun fichier n'est réécrit pour autant.
- Un changement du modèle de page refait toutes les copies, et leur donne à toutes la date du jour (scénario 15). C'est exact : toutes ont bien été refaites ce jour-là.
- Le registre est public, comme le reste du site. Il ne dit rien que les copies ne disent déjà, à une réserve près : il garde les chemins qu'une note a portés. Un ancien nom de fichier reste donc lisible tant que la note est publique ; c'était déjà vrai de son ancienne adresse, que garde la page relais ([D10](D10-anciennes-adresses.md)). Pour faire oublier un ancien nom, il faut retirer la note le temps d'une mise à jour.
- La recette vérifie la règle « mêmes entrées, mêmes octets » en lançant deux fois la mise à jour, puis une troisième fois sous un autre fuseau horaire et une autre langue de poste.
- Une copie ne se corrige pas à la main : la mise à jour suivante la remet en état, et le dit. On corrige la note, le périmètre ou le modèle de page.
- Une retouche du programme ou une bibliothèque mise à jour peut redater beaucoup de copies d'un coup. C'est exact, et annoncé ; mais cela veut dire qu'une date de copie récente ne prouve pas que la note a changé.

## Ce qui la ferait changer

- Un seuil d'un quart jugé trop bas ou trop haut : c'est un réglage.
- Le rejet de H17 : si la date du bandeau doit être celle de la dernière mise à jour, et non celle de la dernière écriture, la comparaison hors date tombe et toutes les copies sont réécrites à chaque fois.
