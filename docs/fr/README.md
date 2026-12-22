---
titre: "Copies froides des notes : spécification"
type: specification
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-22
metadata_verifiees: false
---
# Copies froides des notes : spécification

> [!NOTE]
> Pour comprendre comment le site affiche **aujourd'hui** les notes Markdown, lire [Le lecteur de notes](lecteur/README.md). On y suit un cours de l'index jusqu'à une partie précise, avec les fichiers qui interviennent et les essais pour le vérifier.

Cette spécification répond à une demande du 16 décembre 2026 ([le brief](brief.md)) : donner aux notes des dossiers `cours` et `projets` une page que les moteurs de recherche peuvent retenir et qui se lit sans JavaScript, tout en disant très clairement qu'il s'agit d'une copie, pas forcément à jour, de la note publiée sur GitHub ; et relier les traductions anglaises à l'affichage anglais du site.

Elle suit la méthode des notes « MU26 00 » à « MU26 08 » : brief, élicitation, glossaire, scénarios, tableau de suivi, QQOQCP, CRUD, croquis, puis fiches de décision.

> [!WARNING]
> **Les copies froides sont une proposition.** Rien n'est réalisé, rien n'est validé. Chaque fichier a été écrit par un agent et porte `metadata_verifiees: false`. Le porteur du projet a répondu à quinze questions : six le 16 décembre 2026, puis, le 22, les huit que la spécification marquait d'une étoile, et une neuvième. Tout le reste a été supposé, y compris ce que l'agent a lu dans ses réponses, et chaque supposition est numérotée dans les [hypothèses](elicitation/hypotheses.md).

## En une phrase

Chaque note publique des cours et des projets reçoit sur le site une page qui se lit sans JavaScript, que les moteurs de recherche peuvent retenir, qui dit qu'elle est une copie et de quand elle date, et qui s'efface devant la note du jour dès que le navigateur le permet.

## Lire en dix minutes

| Ordre | Fichier | Ce qu'on y trouve |
| --- | --- | --- |
| 1 | [Le besoin](elicitation/besoin.md) | La demande reformulée en douze lignes, et trente-six questions, dont neuf ont reçu leur réponse |
| 2 | [Les hypothèses](elicitation/hypotheses.md), les huit lignes marquées ★, puis les lignes H126 et H128 à H134 | Ce qu'il fallait trancher en premier, et qui l'est depuis le 22 décembre 2026 ; puis ce que l'agent a lu dans les réponses, et qui reste à confirmer |
| 3 | [L'analyse](analyse/analyse.md) | Les acteurs, sept cas d'utilisation, vingt-deux scénarios, et ce que leur écriture a fait apparaître |
| 4 | [Les croquis](analyse/croquis/README.md) | Six écrans, avec le texte exact de chaque libellé, en français et en anglais |
| 5 | [Les décisions proposées](decisions/README.md) | Douze fiches : ce qui est proposé, et surtout ce qui a été écarté |
| 6 | [La contre-lecture](contre-lecture/README.md) | Ce que quatre contre-lecteurs ont trouvé, dont un d'un autre modèle, qui a lu huit fois, et ce qui a été fait de chaque remarque |

## Ce que l'analyse a trouvé, et qui n'était pas dans le brief

Sept faits changent le projet :

1. **Les deux dossiers sont traduits depuis le 19 décembre 2026**, alors qu'aucune de leurs notes ne l'était le 17 : le dépôt public porte une traduction de chacune. L'anglais n'est donc plus un lot que rien n'attend. Il est livré avant la mise en service, ou le site ouvre en français seulement, car aucune copie anglaise n'est mise en ligne sans ce qui la vérifie (hypothèse H104, [décision D08](decisions/D08-anglais.md) ; [besoin](elicitation/besoin.md), question 16).
2. **Deux notes recevraient la même adresse** : `KR Analyse.md` et `KR _Analyse.md`, dans `projets/Kunereti/Analyse/`. L'une des deux est à renommer, ou à déclarer comme une exception, avant la mise en service ([décision D02](decisions/D02-adresses.md), hypothèse H11).
3. **Sans JavaScript, 972 diagrammes se liront en texte**, dans 94 notes. C'était le point faible de la proposition, et la raison de l'étoile de H04. Le porteur du projet l'a accepté le 22 décembre 2026 : c'est le lecteur de notes qui met les diagrammes en forme, et ce qu'il ne peut pas lire s'affiche en texte ([décision D09](decisions/D09-ce-qui-est-trace-a-l-avance.md), réponse Q8).
4. **Le site peut être servi tel quel.** Il n'emploie aucune fonction de l'outil que l'hébergeur applique à ses fichiers ; s'en passer supprime la règle la plus fragile du projet ([décision D11](decisions/D11-servir-le-site-tel-quel.md), hypothèse H91).
5. **Retirer une note est la promesse la plus difficile à tenir.** Une seconde contre-lecture, faite par un autre modèle, a trouvé deux enchaînements où une note retirée restait lisible, ou revenait en ligne, alors que tous les essais prévus réussissaient. Relisant la reprise, elle en a trouvé deux autres : des copies envoyées à la main après une relecture, et deux commandes qui se croisent. Relisant la seconde reprise, deux encore : deux postes qui publient en même temps, et le jour de la mise en service, où les copies partaient avant que la chaîne de publication soit reliée au site. Relisant la troisième, deux encore, sur un seul poste cette fois : un envoi resté sans réponse, que la commande disait échoué et que le serveur pouvait écrire après le retrait suivant ; et un site dont le réglage du périmètre avait disparu, où chaque publication réussissait sans toucher aux copies. Relisant la quatrième, deux encore, dans la fermeture que cette reprise venait d'écrire : un enregistrement sans changement refusé, dont la commande déduisait à tort que l'envoi resté sans réponse ne pouvait plus aboutir ; et un envoi parti d'un autre état de la branche que celui que le poste venait de noter. Relisant la cinquième, trois encore : les gestes écrits pour que l'auteur reprenne son exemplaire pouvaient emporter un travail qu'il avait mis de côté ; une commande arrêtée entre deux écritures y préparait le retour d'une copie retirée ; et une branche revenue à un état qu'elle avait déjà porté laissait aboutir un envoi que le poste avait dit sans suite. Relisant la sixième, deux encore : sans aucun envoi en suspens, une lecture en retard du dépôt public faisait refaire, puis envoyer, la copie d'une note retirée ; et mettre son exemplaire à jour pouvait changer ce que l'auteur avait préparé pour son prochain enregistrement. Relisant la septième, deux encore, dans ce que cette reprise venait d'écrire : une publication plus ancienne que la mémoire du poste, où une note retirée figurait encore, était crue parce qu'il ne l'avait jamais vue ; et mettre son exemplaire à jour pouvait effacer un fichier de travail de l'auteur, que Git ne suit pas. Le retrait passe désormais avant tout le reste ; aucune page ne part sans avoir été refaite ; les commandes passent une par une ; la mise à jour repose la question à GitHub après son envoi ; la chaîne de publication est reliée avant le premier envoi ; un envoi resté sans réponse est en suspens tant qu'une relecture de la branche du site ne l'a pas fermé, et rien ne part par-dessus lui ; un envoi ne part que si GitHub annonce la branche dans l'état que le poste vient de noter ; un site qui a des copies doit avoir un périmètre ; un envoi n'est dit sans suite que sur une avance prouvée de la branche ; aucune branche ne revient à un enregistrement qu'elle a déjà porté ; l'auteur reprend son exemplaire par une commande qui ne touche à rien d'autre qu'aux copies, et le met à jour par une fusion, qui ne rejoue aucun de ses enregistrements et ne met rien de côté ; et le poste ne croit, du dépôt public, que ce qu'il y a publié lui-même, et de la branche du site, rien qui le ferait revenir en arrière (hypothèses H94, H95, H106, H107, H111, H113, H116, H117, H119, H122, H123 et H125, [décision D04](decisions/D04-mise-a-jour-a-la-publication.md)). **La spécification suppose qu'un seul poste publie** (H112) : c'est la question 24 du [besoin](elicitation/besoin.md). **Ce projet ne ferme pas un envoi des notes resté sans réponse** : la mise à jour des copies le dit, ne change alors aucune copie, et se termine en erreur, mais seule la chaîne de publication, dans le coffre, peut le fermer ; et il faut pour cela que la branche publique ne revienne jamais à un état qu'elle a déjà porté, et que son envoi en force soit conditionné, ce qui est demandé au coffre aussi (H120, H123, question 26). **Et rien de ce qui touche à l'envoi n'a été essayé chez GitHub** : les deux règles sur lesquelles repose l'envoi en suspens ont été rejouées avec Git, sur un poste. GitHub n'écrit que sur l'état qu'il a annoncé ; un contrôle fait au moment d'envoyer retient l'envoi. Une lecture en retard, qui rend un état ancien d'une branche, n'a été que simulée : ce que le poste en fait est écrit et essayé, pas le fait que GitHub en rende. Les constater chez GitHub est une tâche du premier lot.
6. **Un brouillon ne doit jamais être publié, et aucun ne l'est.** C'est la réponse du porteur du projet, le 22 décembre 2026, à la première question ouverte. L'analyse a d'abord lu « brouillon » comme un statut : 67 notes publiques le portent, dont 57 dans les deux dossiers, soit un cours et les 56 notes de Kunereti, qui perdaient leur copie. Le même jour, la chaîne de publication a été renforcée dans le coffre, et c'est à son dossier qu'elle reconnaît un brouillon : rien de ce qui est rangé sous un dossier `brouillons` n'est publié, et le statut n'est pas lu. L'analyse la suit. Le dépôt public ne porte aucun dossier de ce nom : les 150 notes des deux dossiers gardent leur copie, et plus rien n'est demandé au coffre sur ce point. **Cette lecture est celle de l'agent, et reste à confirmer** (hypothèses H01, H98, H126 et H127 ; [état des lieux](etat-des-lieux.md), sections 9 et 11 ; [besoin](elicitation/besoin.md), question 28).
7. **Le texte d'une copie supprimée reste dans l'historique public du site.** Interrogé sur une note sensible, le porteur du projet a répondu le 22 décembre 2026 que `make publier` s'en charge, puisqu'il ne copie que les notes publiques. C'est exact du dépôt public, d'où la chaîne retire une note avec tout son historique. Mais les copies seront enregistrées dans le dépôt du site, que cette chaîne ne réécrit pas : une note publiée par erreur, puis retirée, y laisserait le texte de sa copie. C'était accepté le 16 décembre ; l'analyse suppose que cela l'est toujours, et le demande (hypothèses H87 et H134 ; [décision D12](decisions/D12-ce-que-le-generateur-lit-et-ecrit.md) ; [besoin](elicitation/besoin.md), question 36).

L'[état des lieux](etat-des-lieux.md) a aussi relevé, dans le site d'aujourd'hui, des défauts que la demande ne mentionnait pas. Une copie froide les figerait : chacun a donc sa règle.

| Constaté du 16 au 18 décembre 2026 | Ce que la spécification propose |
| --- | --- |
| Le lecteur de notes grise à tort 44 des 53 liens qu'il affiche comme « note non publiée » : il ne retrouve une note ni par ses autres noms, ni sans tenir compte des majuscules, et il prend un lien vers une image pour un lien vers une note. Trente de ces liens sont le même | Retrouver une note comme Obsidian le fait (H47) ; mener à l'image (H100) |
| Il laisse tels quels, crochets compris, 268 liens vers une partie de la même note. Dans 31 cours, des parties de même titre partagent une adresse : la table des matières mène toujours à la première | Des liens vers les parties, et une adresse par partie (H99) |
| Quatre des huit liens vers une partie d'une autre note n'y atteignent aucun titre | Mener à la note, sans la partie, et nommer ces liens à l'auteur dans le compte rendu (H108) |
| Il affiche une note qui n'a pas d'en-tête, ou dont l'en-tête ne se lit pas : son garde-fou ne s'applique que si l'en-tête a été lu | Sans en-tête lisible, ni copie ni affichage (H81) |
| Il trace un dessin dans la page sans le nettoyer | Nettoyer le dessin, dans le lecteur comme dans les copies (H81) |
| Il trace un dessin demandé par son adresse sans lire son en-tête, et se contente, pour la propriété de publication, d'un texte qui contient le mot attendu | Le même garde-fou de publication partout, au mot près (H98) |
| Il écrit 296 des 300 dates sous une forme brute, avec l'heure et le fuseau du poste | Des dates en clair, écrites par le programme (H79) |
| La coloration du code ne fonctionne pas | La réparer (H78) |
| Avant d'exécuter le moindre programme, sa page demande ses caractères et deux feuilles de style à deux services tiers | Tout servir depuis le site (H77) |
| L'hébergeur publie une page que rien ne lie au site (`/principal.html`) ; la première visionneuse du site répond toujours | Servir le site tel quel ; le sort de ces fichiers est laissé à leur propriétaire (D11) |
| HTTPS n'est pas imposé ; le site n'a ni plan, ni consignes aux robots, ni page introuvable | La mise en service (scénario 19) |
| Les deux CV du site ne sont pas des fichiers, mais des liens vers d'autres fichiers. La documentation de l'hébergeur demande une fabrique pour un dépôt qui en contient ; ils sont pourtant servis aujourd'hui | Les remplacer par de vrais fichiers, ce qui revient à leur propriétaire ; à défaut, les comparer octet pour octet avant et après tout changement de la mise en ligne (H91, D11, essai T10) |
| Le fichier d'exclusions du dépôt est un modèle fait pour un autre langage : il écarte tout dossier nommé `lib`, `build`, `dist`, `var`, `env` ou `target` | Enregistrer les copies sans en tenir compte, et le vérifier (H85) |
| Aucune note des deux dossiers ne montre aujourd'hui une image qui existe | La règle est écrite quand même (H06), et essayée sur le dépôt d'essai |
| GitHub n'accepte que 60 questions par heure d'un même poste : une salle de cours les partage | Une page qui n'a pas pu vérifier le dit, et garde sa copie ([décision D06](decisions/D06-verification-et-remplacement.md)) |
| Dans le coffre, rien ne fait passer deux publications l'une après l'autre ; le dépôt public est envoyé en force ; `POUSSER=0` envoie | Un tour de publication (H107), et sept corrections demandées au coffre ([mise en place](mise-en-place.md)) |

## Ce que le porteur du projet a répondu

Le 22 décembre 2026, le porteur du projet a répondu aux huit questions que la spécification marquait d'une étoile, puis à une neuvième. Ses réponses sont mot pour mot dans le [journal](elicitation/journal.md), entrées 16, 17 et 18. Ce tableau les résume. Sa dernière colonne dit ce que l'agent a dû supposer pour les appliquer : c'est ce qui reste à confirmer en premier.

| Question | Sa réponse, résumée | Ce qui change | À confirmer |
| --- | --- | --- | --- |
| Les brouillons (H01) | Un brouillon ne doit jamais être publié | Aucune copie pour un brouillon ; le garde-fou de publication le refuse ; la chaîne de publication n'en envoie plus, depuis le même jour. Est un brouillon ce qui est rangé sous un dossier `brouillons` : aucune note publique n'en est un | Question 28 : est-ce bien le dossier, et non le statut, qui fait un brouillon ? Les 57 notes des deux dossiers dont le statut est `brouillon` gardent alors leur copie (H126) |
| Les diagrammes sans JavaScript (H04) | Le lecteur de notes les met en forme ; s'il ne le peut pas, ils s'affichent en texte | Aucun diagramme n'est tracé à l'avance ; la mesure que le lot 0 prévoyait est retirée | Question 31 : les dessins et les images restent tracés à l'avance (H133) |
| La forme des adresses (H09) | Oui, si un essai vérifie qu'une telle adresse aboutit, que la page soit déjà en cache ou non | Une adresse dont la copie manque mène, avec JavaScript, à la note elle-même ; un essai de plus, T44 | Question 30 : le chemin proposé, par la page introuvable puis le lecteur de notes (H128). Question 35 : ce que la page télécharge à chaque visite (H129) |
| Le bandeau après le remplacement (H15) | Il donne simplement la source de la note sur GitHub, sa date de création et celle de sa mise à jour | Le texte de l'état 3 est le sien, à quatre retouches près ; la date de copie n'est plus à l'écran | Question 32 : les retouches, les dates et le texte anglais (H130). Question 33 : les quatre autres textes et le sommaire, inchangés (H131) |
| Une note retirée ou renommée, vue avec JavaScript (H16) | Oui pour masquer : une note renommée reçoit sa copie | Rien : c'est ce que proposait la [décision D06](decisions/D06-verification-et-remplacement.md) | Rien |
| Écrire sur le site sans relecture (H26) | La relecture a lieu quand les notes sont publiées ; il vérifiera lui-même les traductions | L'avis de traduction sait dire qu'une traduction a été relue | Question 34 : à quoi une traduction relue se reconnaît (H132) |
| Un ancien lien vers le lecteur de notes (H28) | Oui, si la copie s'affiche puis va chercher la note | Rien : c'est ce que proposait la [décision D10](decisions/D10-anciennes-adresses.md) | Rien de plus que la question 35 |
| L'anglais dans le lecteur de notes (H35) | Nécessaire, lui semble-t-il | Rien : c'est ce que proposait la [décision D08](decisions/D08-anglais.md) | Rien |
| Une note sensible retirée (H87) | C'est fait par `make publier`, qui ne copie que les notes publiques dans le dépôt public | Rien : aucune façon d'effacer une copie de l'historique du site n'est spécifiée | Question 36 : la chaîne efface l'historique du dépôt public, pas celui du site, où le texte d'une copie supprimée reste lisible (H134) |

Huit hypothèses sont acceptées : sept des huit étoilées, dont H01 selon une lecture qui reste à confirmer, et H87. Une est rejetée en partie : H15, pour une note remplacée.

## Tous les fichiers

| Étape de la méthode | Fichier | Nature |
| --- | --- | --- |
| Brief | [brief.md](brief.md) | La demande, mot pour mot |
| Existant | [etat-des-lieux.md](etat-des-lieux.md) | Ce qui a été mesuré, et comment |
| Élicitation | [elicitation/journal.md](elicitation/journal.md) | Questions, réponses, dates |
| | [elicitation/besoin.md](elicitation/besoin.md) | Le besoin reformulé |
| | [elicitation/hypotheses.md](elicitation/hypotheses.md) | 134 hypothèses, à trancher ; neuf le sont |
| Glossaire | [analyse/glossaire.md](analyse/glossaire.md) | 68 termes |
| Scénarios | [analyse/analyse.md](analyse/analyse.md), [analyse/scenarios/](analyse/analyse.md) | 22 scénarios, 7 cas d'utilisation |
| Tableau de suivi | [analyse/suivi.md](analyse/suivi.md) | **Fabriqué** par `make suivi` |
| QQOQCP | [analyse/qqoqcp/](analyse/qqoqcp/README.md) | 22 fiches |
| Objets, CRUD | [analyse/objets.md](analyse/objets.md), [analyse/crud.md](analyse/crud.md) | 18 objets ; matrice **fabriquée** par `make crud` |
| Ce que les contrôles ont montré | [analyse/controles.md](analyse/controles.md) | Ce que chaque passage a montré, et ce qui en a été fait |
| Croquis | [analyse/croquis/](analyse/croquis/README.md) | 6 écrans ; images **fabriquées** par `make croquis` |
| Décisions | [decisions/](decisions/README.md) | 12 fiches, statut « proposée » |
| Après l'analyse | [recette.md](recette.md), [lots.md](lots.md) | 66 essais, dont un par scénario ; dix lots |
| Outillage | [mise-en-place.md](mise-en-place.md) | Rangement, contrôles, consignes proposées pour les agents |
| Contre-lecture | [contre-lecture/](contre-lecture/README.md) | Onze rapports, dont huit d'un autre modèle : 90 remarques, puis 41, puis sept relectures de ce qu'elles avaient fait écrire (13 remarques, puis 16, puis 21, puis 23, puis 19, puis 22, puis 26), et ce qui a été fait de chacune |

## Ce qui est décidé, ce qui est supposé

| | Combien | Où |
| --- | --- | --- |
| Décidé par le porteur du projet | 15 réponses | [Journal](elicitation/journal.md), entrées 3, 4, 16, 17 et 18 |
| Constaté dans l'existant | 29 constats, et les mesures de l'état des lieux | [Journal](elicitation/journal.md), entrées 2, 16, 17 et 18 ; [état des lieux](etat-des-lieux.md) |
| Supposé par l'agent | 134 hypothèses. Les 8 qui étaient à trancher en premier le sont, et H87 aussi ; 8 disent ce que l'agent a lu dans les réponses, et sont à confirmer avant les autres | [Hypothèses](elicitation/hypotheses.md) |
| Proposé par l'agent | 12 décisions | [Décisions](decisions/README.md) |

## Ce qu'il reste à faire, et par qui

| Quoi | Qui |
| --- | --- |
| Confirmer ou corriger ce que l'agent a lu dans les réponses du 22 décembre 2026 : les hypothèses H126 et H128 à H134, que soumettent les questions 28 et 30 à 36 du [besoin](elicitation/besoin.md). Puis trancher les quatorze que les rapports de l'autre modèle ont ajoutées (questions 14 à 27), et les autres. Les quatre dernières de ces quatorze : les notes sont-elles publiées depuis plusieurs postes ? Remplacer une image, est-ce la retirer ? La chaîne de publication doit-elle noter chaque envoi des notes avant qu'il parte, relire le dépôt public avant de conclure, terminer chaque publication par un enregistrement neuf, et conditionner son envoi en force ? L'auteur met-il son exemplaire du site à jour par une fusion, comme il est proposé, ou en replaçant ses enregistrements, pour garder à son site un historique en ligne droite ? Le sixième rapport, le septième, puis le huitième répondent oui à la troisième : c'est un avis | Le porteur du projet |
| Recompter trois termes, relire les listes du glossaire et de la matrice | Le porteur du projet ([controles.md](analyse/controles.md)) |
| Relire les libellés des croquis | Le porteur du projet |
| Faire contre-lire ce que le huitième rapport de l'autre modèle a fait réécrire, et ce que les neuf réponses du 22 décembre 2026 ont fait reprendre | Le porteur du projet ; la treizième demande est prête dans la [mise en place](mise-en-place.md) |
| Constater chez GitHub, sur un dépôt d'essai, les deux règles sur lesquelles repose l'envoi en suspens, et ce que GitHub rend à une relecture faite juste après un envoi | Un agent, sur un dépôt que le porteur du projet lui ouvre ([lots](lots.md), lot 0) |
| Ajouter à la chaîne de publication sa dernière étape, qui lance la mise à jour des copies en lui remettant le nom de l'enregistrement que GitHub vient d'accepter : sans elle, aucune commande des copies ne part avec envoi. Et corriger sept choses dans le coffre : faire passer les commandes une par une, en passant le fichier du verrou à chaque programme qu'elles lancent, leur faire tenir la liste des envois du poste, où l'envoi des notes est noté avant de partir, fermer un envoi des notes resté sans réponse, terminer chaque publication par un enregistrement que la branche publique n'a jamais porté, ne plus écraser sans regarder ce qu'un autre poste a publié, n'envoyer que sur `POUSSER=1`, ne plus perdre de traductions quand ce qui est publié ne se relit pas | Le porteur du projet ([mise en place](mise-en-place.md)) |
| Remplacer les deux CV, qui sont des liens, par de vrais fichiers | Le propriétaire du site ([décision D11](decisions/D11-servir-le-site-tel-quel.md)) |
| Passer `metadata_verifiees` à `true`, fichier par fichier | Un humain, et lui seul |
| Décider si cette spécification reste servie par le site : elle l'est depuis le 19 décembre 2026, où la branche principale l'a reçue ([mise en place](mise-en-place.md)). | Le propriétaire du site ([décision D11](decisions/D11-servir-le-site-tel-quel.md)) |
| Relire ce qui est enregistré. La branche `spec/copies-froides` a été envoyée le 19 décembre 2026, et la branche principale avancée jusqu'à elle, à sa demande ; ce qui est repris depuis s'enregistre et s'envoie de même, quand il le demande | Le porteur du projet |
| Réaliser, lot par lot. Le premier lot commence par faire confirmer ce que l'agent a lu dans les réponses, puis par des mesures, dont une chez GitHub : un envoi ralenti est-il refusé quand un autre a abouti avant lui ? | Après tout ce qui précède ([lots](lots.md)) |

## Contrôler cette spécification

Depuis le dossier `docs/` : `make controle`. Il faut Python 3 avec PyYAML et, depuis le 21 décembre 2026, markdown-it-py : les contrôles font lire le Markdown par un lecteur de Markdown. Cette dépendance est proposée, comme le reste. Le détail est dans la [mise en place](mise-en-place.md).
