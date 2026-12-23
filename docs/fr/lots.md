---
titre: "CF Lots de réalisation"
type: lots
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-23
metadata_verifiees: false
---
# Lots de réalisation

L'analyse est une proposition ; rien de ce qui suit ne commençait avant que le porteur du projet ait tranché les huit hypothèses marquées d'une étoile ([hypothèses](elicitation/hypotheses.md)). Elles ont toutes reçu une réponse le 22 décembre 2026. Ses réponses ont fait écrire huit hypothèses de plus, H128 à H135, et récrire H126 : il ne les a pas encore lues, et les lui faire confirmer ou corriger est la première tâche du lot 0. **L'une de ces confirmations verrouille la mise en service** : ce qui fait un brouillon, le dossier ou le statut, décide de 114 pages sur 316 (question 28 du [besoin](elicitation/besoin.md), H126).

Chaque lot est petit, se termine par quelque chose que l'on peut montrer, et dit quels essais de la [recette](recette.md) il fait passer. **Un essai n'est cité que dans le lot qui livre tout ce qu'il constate** : la première version de ce plan annonçait des essais qui dépendaient d'un lot postérieur, et la [contre-lecture](contre-lecture/README.md) l'a relevé. Un programme le contrôle désormais : chaque essai est dans un lot, et un seul ; un essai tiré d'un scénario est dans le lot de ce scénario ; chaque lot a sa démonstration (`make verifier`).

## Vue d'ensemble

| Lot | Ce qu'il livre | Scénarios | Essais | Décisions |
| --- | --- | --- | --- | --- |
| 0 | Les préalables : ce que l'analyse a lu dans les réponses du porteur du projet, confirmé ou corrigé ; le site servi tel quel, ses deux CV compris ; la note en double renommée, ou son exception déclarée ; les dépôts d'essai, le faux GitHub et la publication d'essai ; les consignes des agents ; trois mesures | Aucun | T10 | D11 |
| 1 | La mise en forme sortie du lecteur de notes, **sans rien changer à ce qu'elle produit** ; les bibliothèques rangées dans le dépôt du site | Aucun | T1 | D03 |
| 2 | Les corrections du lecteur de notes, une par une : liens retrouvés, dates en clair, code en couleurs, note sans en-tête refusée, dessins nettoyés, table des matières renommée, garde-fou étendu aux dessins et aux brouillons, liens vers une partie de la même note, lien vers une image | Aucun en entier | T18 | D03 |
| 3 | Les copies françaises, lisibles sans JavaScript ; les sommaires à chaque niveau ; le registre des copies ; le compte rendu ; `make copies`, sans envoi ; l'arrêt quand le périmètre manque à un site qui a des copies | 1, 2, 15 | R01, R02, R15, T2, T3, T5, T6, T7, T9, T11, T13, T14, T15, T21, T26, T34, T38 | D01, D02, D05, D09, D12 |
| 4 | Ce que le site dit aux moteurs de recherche : déclarations, plan du site, consignes aux robots, page introuvable, liens de la page d'accueil | 4 | R04, T4, T16, T29 | D07, D12 |
| 5 | La vérification et le remplacement ; les cinq textes du bandeau ; le sommaire qui se corrige ; rien ne sort d'un dossier `brouillons`, pas même une image | 5, 6, 7, 8 | R05, R06, R07, R08, T12, T28, T32, T46 | D06 |
| 6 | Les anciennes adresses : le lecteur qui conduit à la copie, les pages relais, le dossier renommé ; l'adresse dont la copie manque, que la page introuvable conduit au lecteur ; la décision d'adresse essayée seule | 3, 17 | R03, R17, T17, T20, T44, T45 | D02, D10 |
| 7 | La mise à jour enchaînée à la publication : l'exemplaire réservé, l'envoi, le message public, l'échec et la reprise, l'alerte, le retrait, l'arrêt, le tour de publication et deux commandes qui se croisent, l'envoi par l'auteur de ce qu'il a relu, le contrôle de ce que le site sert, la chaîne qui n'écrit rien tant que le site n'a pas de périmètre, l'envoi resté sans réponse, le refus qui ne ferme rien, l'état noté au moment d'envoyer et le contrôle qui le prouve, l'envoi des notes resté sans réponse, la branche qui ne revient pas à un enregistrement déjà porté, l'exemplaire de l'auteur repris après un envoi qui n'a pas abouti, la lecture en retard que le poste ne croit pas | 12, 13, 14, 16, 21 | R12, R13, R14, R16, R21, T8, T19, T27, T30, T33, T35, T37, T39, T40, T41, T42, T43 | D04, D05, D12 |
| 8 | Le relevé de départ, la mise en service, puis le constat à un mois et à trois mois | 19, 20 | R19, R20, T23 | D07, D11 |
| 9 | L'anglais : copies, avis de traduction, sommaires, lecteur bilingue, liens de la page d'accueil, traduction écartée, traduction corrigée à la main | 9, 10, 11, 18, 22 | R09, R10, R11, R18, R22, T22, T24, T25, T31, T36, T47 | D08 |

Les essais T3 à T7 et T21 se rejouent après chaque mise à jour des copies, dans tous les lots suivants : ils sont comptés dans le lot où ils passent pour la première fois. La recette nomme ce lot dans sa colonne « Quand », et le même programme compare les deux.

## Ce qui est en ligne, et quand

| Étape | Ce que le visiteur voit changer |
| --- | --- |
| Lot 0 | Rien, sinon qu'une page que rien ne liait au site ne répond plus |
| Lots 1 et 2 | Le lecteur de notes est mis en ligne après chacun. Le lot 1 ne change rien à l'écran. Le lot 2 change neuf choses, annoncées une par une. Une seule attend en partie : retrouver une note par un de ses autres noms demande le registre des copies, qui n'est en ligne qu'à la mise en service. D'ici là, le lecteur retrouve les notes sans tenir compte des majuscules, ce qui rend 5 liens sur 43. Une autre ne change rien à l'écran aujourd'hui : le lecteur cesse d'afficher un brouillon, et le dépôt public n'en porte aucun (H126) |
| Lots 3 à 7 | **Rien.** Les copies sont fabriquées et montrées sur le site d'essai, pas sur le site réel |
| Lot 8 | La mise en service : les copies, les sommaires, le plan du site, les liens de la page d'accueil, le lecteur qui conduit aux copies. Tout arrive le même jour |
| Lot 9 | Les pages anglaises, à la première traduction publiée. **Aucune copie anglaise n'est en ligne avant que ce lot soit livré en entier** (H104). Si une note du périmètre est traduite le jour de la mise en service, il passe avant le lot 8 : l'anglais est alors en ligne dès le premier jour. S'il n'est pas prêt ce jour-là, la mise en service se fait en français seulement, et le compte rendu dit combien de traductions attendent |

La première version de ce plan mettait les copies en ligne dès le lot 3, avant que la page sache se remplacer : un visiteur conduit vers une copie aurait perdu la note du jour qu'il lit aujourd'hui.

## Pourquoi cet ordre

- **Le lot 0 avant tout le reste**, parce qu'il coûte peu et lève trois doutes : ce que le porteur du projet veut vraiment (les étoiles ont reçu leur réponse ; restent neuf lectures de ces réponses à confirmer, dont une verrouille la mise en service), ce que l'hébergeur fait d'un site servi tel quel, et si les essais peuvent se jouer.
- **Le lot 1 ensuite**, parce que c'est le seul qui touche à un programme qui marche. S'il se passe mal, tout le reste est à repenser ([D03](decisions/D03-un-seul-programme-de-mise-en-forme.md) dit par quoi). Il ne change rien pour le visiteur : il peut être mis en ligne seul.
- **Le lot 2 à part**, parce qu'il change ce que le lecteur affiche aujourd'hui. Un changement visible se relit seul, et chacune des neuf corrections peut être refusée sans toucher aux autres.
- **Le compte rendu dès le lot 3**, parce que trois essais du lot 3 le lisent. La première version le livrait au lot 7.
- **Le lot 6 ne vient pas avant le lot 5.** Tant que la page ne sait pas se remplacer, conduire les visiteurs du lecteur vers les copies leur ferait perdre la note du jour.
- **Pas de mise en service avant la réponse à la question 28.** Les lots 1 à 7 se jouent sur des dépôts d'essai, et ne mettent en ligne aucune copie d'une note : ils n'attendent pas cette réponse. Le lot 8, lui, propose les copies aux moteurs de recherche, et une page proposée se retire mal : il ne commence qu'une fois dit si les 57 notes au statut `brouillon` et leurs 57 traductions en sont (H126, neuvième contre-lecture).
- **La mise en service après le lot 7**, pas avant : le premier jour, les copies doivent déjà suivre la publication. Sinon elles vieilliraient dès le lendemain. Et la chaîne de publication est reliée au site **avant** le premier envoi des copies, pas après : la version du 18 décembre le faisait en dernier, et une note retirée entre les deux aurait gardé sa copie en ligne (H113, scénario 19, étape 8).
- **L'anglais en dernier, sauf si une traduction arrive.** Aucune note du périmètre n'est traduite le 17 décembre 2026 : rien n'attend ce lot pour être mis en ligne. Mais les traductions sont en cours, et la chaîne de publication peut en produire une à tout moment. **C'est arrivé le 19 décembre 2026** : le dépôt public porte une traduction de chaque note des deux dossiers ([état des lieux](etat-des-lieux.md), section 9). Si rien ne change d'ici là, c'est donc la suite de ce paragraphe qui s'applique, et non l'ordre du tableau. Le constat se fait le jour de la mise en service, sur ce que la première mise à jour trouve dans le dépôt public, et non à la fin du lot 7 comme le disait la version du 17 décembre : une traduction arrivée entre les deux aurait eu une copie que la page ne savait ni vérifier ni remplacer. Si une note du périmètre est traduite ce jour-là, le lot 9 entier passe avant la mise en service : copies anglaises, avis de traduction, sommaires et lecteur bilingue sont en ligne dès le premier jour (H104). Dans l'ordre prévu, une traduction publiée avant le lot 9 n'a pas de copie : le générateur ne lit encore que les dossiers du périmètre, et son compte rendu dit combien de traductions attendent.

## Le lot 0, en détail

| Tâche | Qui | Ce que l'on doit pouvoir montrer |
| --- | --- | --- |
| Confirmer ou corriger ce que l'analyse a lu dans les réponses du 22 décembre 2026 : les hypothèses H126 et H128 à H135, que soumettent les questions 28 et 30 à 37 du [besoin](elicitation/besoin.md). **La question 28 d'abord** : sans sa réponse, le lot 8 ne commence pas | Le porteur du projet | La colonne « Tranché » de ces neuf lignes remplie, et les fichiers de leur colonne « Pèse sur » repris si une réponse déplace quelque chose. Les huit hypothèses étoilées ont reçu leur réponse le 22 décembre 2026 : H01, H04, H09, H15, H16, H26, H28, H35 ; H87 aussi |
| Poser `.nojekyll` à la racine du site ([D11](decisions/D11-servir-le-site-tel-quel.md)) | Le porteur du projet | L'essai T10, joué d'abord sur une copie du dépôt : la liste des adresses du site, avec leur réponse avant et après, et les deux CV comparés octet par octet |
| Renommer l'une des deux notes qui recevraient la même adresse, ou déclarer son exception ([D02](decisions/D02-adresses.md)) | Le porteur du projet | Le comptage refait : 166 copies, 166 adresses (H11) |
| Fabriquer les dépôts d'essai, le faux GitHub et la publication d'essai ([recette](recette.md)) | Un agent, relu | L'état A mis en place par une commande ; le faux GitHub rendu muet par une autre |
| Créer les consignes des agents ([mise en place](mise-en-place.md)) | Le porteur du projet | Le fichier, relu |
| Mesurer le poids des bibliothèques à ranger dans le dépôt du site | Un agent | Un tableau : bibliothèque, version, poids, pages qui la chargent |
| Demander à GitHub, depuis un robot qui exécute JavaScript, la liste des fichiers du dépôt public | Un agent | Une réponse ou un refus : on saura ce que lit un tel robot (H74) |
| Sur un dépôt d'essai chez GitHub, faire se croiser deux envois non forcés, en relevant pour chacun l'état de la branche que GitHub annonce dans l'échange : le premier est ralenti après cette annonce, le second aboutit avant lui. Puis essayer le contrôle fait au moment d'envoyer. Enfin relire la branche aussitôt après chaque envoi accepté, par chacune des voies que la commande emploie | Un agent, sur un dépôt que le porteur du projet lui ouvre | Le premier envoi, refusé, **avec le motif du refus** : un refus de GitHub, pour une demande partie d'un état que la branche a quitté, et non un refus de Git sur le poste, avant tout envoi. GitHub suit alors la règle sur laquelle repose l'envoi en suspens (H116). Puis la branche changée entre la question et l'envoi : l'envoi ne part pas, et la preuve que le contrôle laisse dit l'état que GitHub annonçait (H119). **Ce que l'essai ne peut pas provoquer** : une demande que GitHub a reçue, et qu'il écrit plus tard ; ralentir un envoi sur le poste ne dit pas quand GitHub l'a reçu, et le résultat le note. Si GitHub accepte le premier envoi, la décision [D04](decisions/D04-mise-a-jour-a-la-publication.md) est à reprendre. Enfin le relevé des relectures : une seule qui rende l'état d'avant l'envoi suffit à dire que la lecture en retard de H125 existe chez GitHub ; aucune ne prouve qu'elle n'existe pas, et le résultat le note |

## Le lot 7, et ce qu'il attend du coffre

Le lot 7 est le seul qui demande de modifier la chaîne de publication. Sept choses, que seul le porteur du projet peut faire ; le détail est dans la [mise en place](mise-en-place.md).

| Dans le coffre | Sans elle |
| --- | --- |
| `POUSSER` ne fait envoyer qu'à la valeur `1` | **L'enchaînement n'est pas branché** : `make publier POUSSER=0` enverrait les notes, puis les copies ([D04](decisions/D04-mise-a-jour-a-la-publication.md)) |
| L'étape qui lance la mise à jour des copies, en lui remettant le nom de l'enregistrement que GitHub vient d'accepter, et l'emplacement de l'exemplaire réservé. L'emplacement se règle avant le premier envoi des copies (H113) | Rien ne s'enchaîne, **et la commande de reprise ne part pas non plus** : le poste ne croit, du dépôt public, que ce qu'il y a publié, et c'est cette étape qui le lui apprend (H125). La version d'avant la huitième contre-lecture laissait les copies se mettre à jour à la main, d'après une première lecture crue sur parole |
| Le tour de publication, pris par `make publier` et `make traduire` avant de construire ce qu'elles envoient, et gardé tant que vit un programme qu'elles ont lancé : chaque programme qui lance un client Git lui passe le fichier du verrou (H107) | L'enchaînement peut être branché quand même. La mise à jour attend son tour, ce qui garantit l'état final du site ; un envoi peut porter des pages plus anciennes que le dépôt public, que le constat après l'envoi fait refaire aussitôt (H111). C'est le deuxième cas de l'essai T27 |
| La liste des envois du poste : en prenant le tour, la chaîne écrit son nom et l'heure ; avant d'envoyer les notes, elle ajoute cet envoi à la liste, avec l'état de la branche publique que GitHub annonce à ce moment-là ; après la réponse, elle note qu'il est accepté, et du même geste que l'enregistrement envoyé est l'état acquis du dépôt public ; en rendant le tour, elle efface son nom, pas la note d'un envoi qui n'est pas fermé (H114, H125) | Une publication arrêtée entre l'envoi des notes et la mise à jour des copies laisse le poste sur son ancien état acquis : la commande suivante ne croit pas ce qu'elle lit du dépôt public, s'arrête, et la publication est à refaire. Et une trace écrite seulement après l'envoi ferait dire « aucun envoi » d'un envoi parti |
| Un envoi des notes resté sans réponse : la chaîne relit la branche publique avant de conclure, et garde la note tant que la publication n'est pas acquise (H120) | La mise à jour des copies le dit à chaque commande, et se termine en erreur : elle ne ferme un tel envoi que si elle le trouve acquis, ou suivi d'un envoi des notes accepté |
| Chaque publication se termine par un enregistrement fait à l'instant, qui porte un jeton tiré au hasard : la branche publique ne revient jamais à un enregistrement qu'elle a déjà porté (H123 ; [besoin](elicitation/besoin.md), question 26) | Une publication qui ne change rien, ou qui reconstruit un état passé, ramène la branche à l'enregistrement d'où partait un envoi resté sans réponse : il aboutit alors, même après que sa note a quitté le poste, et une note retirée peut revenir dans le dépôt public après un compte rendu qui disait le retrait fait |
| L'envoi en force des notes ne part que si la branche publique est encore dans l'état que la chaîne a lu avant de construire ([mise en place](mise-en-place.md) ; [besoin](elicitation/besoin.md), question 26) | Un envoi retardé avant son échange avec GitHub remplace, en aboutissant, une publication plus récente : rejoué, il ramène dans le dépôt public ce qu'elle venait d'en retirer. Le jeton ne l'empêche pas : il rend les enregistrements distincts, il ne les ordonne pas |

## Ce que chaque lot doit montrer avant d'être accepté

| Lot | Démonstration |
| --- | --- |
| 0 | Le tableau ci-dessus, rempli |
| 1 | Le rapport de comparaison à trois : 473 fichiers Markdown, aucune différence hors la liste fixée d'avance. Une note affichée dans le lecteur avant et après. Le navigateur ne demande plus rien à un service tiers |
| 2 | Pour chaque correction : la liste de ce qu'elle change sur le dépôt public réel, et une note avant et après |
| 3 | Un navigateur sans JavaScript, le sommaire des cours, trois copies, sur le site d'essai. Deux mises à jour à deux jours imposés : la seconde ne touche à rien. Un site d'essai dont le réglage du périmètre a été retiré : la mise à jour s'arrête, et dit quel retrait attend |
| 4 | Le plan du site et une copie passés dans un contrôleur de données structurées |
| 5 | Les cinq textes du bandeau, provoqués un par un avec le faux GitHub |
| 6 | Un ancien lien, avec et sans JavaScript ; une note renommée deux fois ; l'adresse d'une note publique qui n'a pas encore sa copie : la page introuvable cherche la note, et le lecteur l'affiche |
| 7 | Une publication d'essai complète, puis une dont l'envoi échoue, puis une avec une note devenue non publique, puis deux qui se croisent, avec le tour de publication et sans lui. Un envoi fait par l'auteur après un retrait : la commande s'arrête, puis envoie. Un retrait publié depuis un autre exemplaire, qui ne change rien au site : la première commande repart après son envoi. Une mise en service d'essai où le retrait suit le premier envoi : la copie ne reste pas en ligne. Un envoi que le dépôt distant retient sans répondre : la publication suivante fait avancer la branche, et l'envoi relâché est refusé. Le même, quand le dépôt distant refuse l'enregistrement sans changement : la mise à jour ne dit pas l'envoi fermé, et le dit en suspens jusqu'à ce qu'une relecture le ferme. Un envoi dont le départ change entre la question et l'envoi : il ne part pas. Une branche ramenée aux fichiers d'un état passé par un enregistrement neuf : l'envoi retenu, relâché, est refusé. L'exemplaire de l'auteur repris après un envoi qui n'a pas abouti : `make copies JETER=1`, qui s'arrête tant qu'un fichier est préparé hors de la zone, puis donne la commande de la mise à jour, `make copies FUSIONNER=`, qui enregistre une fusion calculée à part ; un fichier d'un côté et un dossier de l'autre, où elle s'arrête sans rien changer, un fichier de travail de l'auteur gardant ses octets ; un réglage de Git qui fausse une fusion tapée à la main, et ne change rien à celle-ci ; ce que l'auteur avait retouché, resté en place ; un fichier de travail que Git ne suit pas, toujours là ; et un travail mis de côté auparavant, resté intact. Une lecture en retard du dépôt public, sans aucun envoi en suspens : la commande s'arrête, dit ce qu'elle a lu, et la copie d'une note retirée ne revient pas ; de même quand l'état rendu est d'avant la mémoire du poste. Un poste qui n'a encore rien publié qu'il ait noté : la commande s'arrête, et dit de publier d'abord. Un client Git qui survit à sa commande : la suivante attend qu'il ait fini, depuis chaque point d'entrée. L'historique du dépôt du site d'essai : des nombres, aucun nom |
| 8 | Le relevé de départ. Le scénario 19, joué pour de bon, la chaîne reliée au site avant le premier envoi. Puis, à un mois et à trois mois, le constat du scénario 20 |
| 9 | Le parcours de Sarah, du sommaire anglais à la copie française et retour. Une copie anglaise dont la copie française manque, puis revient |

## Règles de travail pour la réalisation

Elles reprennent celles de la méthode ; le texte proposé pour les agents est dans la [mise en place](mise-en-place.md).

- Un lot, une branche. Des enregistrements petits, un par changement qui se relit seul.
- Un agent n'envoie jamais sur la branche que l'hébergeur sert : il laisse un diff à relire. La seule exception sera, une fois réalisée, la mise à jour des copies elle-même ([D04](decisions/D04-mise-a-jour-a-la-publication.md), hypothèse H26, acceptée le 22 décembre 2026).
- Personne n'enregistre ni n'envoie à la main le dossier des copies, agent ou non : il ne part que par la commande qui le refait d'abord (H106).
- Un scénario, une hypothèse ou une décision qui se révèle faux en cours de route est corrigé **dans la spécification d'abord**, puis dans le programme.
- Chaque lot est contre-lu avant d'être fusionné, par un modèle d'une autre famille que celui qui l'a écrit.

## Ce qui n'est dans aucun lot

- Tracer les diagrammes à l'avance ([D09](decisions/D09-ce-qui-est-trace-a-l-avance.md)) : écarté par la réponse Q8 du porteur du projet, le 22 décembre 2026. Sans JavaScript, un diagramme se lit en texte ; la mesure que le lot 0 prévoyait est retirée.
- Faire publier la liste des fichiers par la chaîne de publication ([D06](decisions/D06-verification-et-remplacement.md)) : première évolution à envisager si les bandeaux « non vérifiée » sont fréquents. La contre-lecture du 17 décembre 2026 la recommande sans attendre, et l'a mesurée : 92 ko pour 472 notes et traductions.
- Servir les copies depuis un dépôt à part, sans historique, ou ne plus les enregistrer et les faire mettre en ligne par un programme lancé chez l'hébergeur ([D12](decisions/D12-ce-que-le-generateur-lit-et-ecrit.md), hypothèses H87 et H134) : ce sont les voies à reprendre si le texte d'une copie supprimée ne doit pas rester dans l'historique du site ([besoin](elicitation/besoin.md), question 36). Le choix se fait avant le lot 8 : après, des copies sont déjà dans une branche publique.
- Rendre la page d'accueil lisible sans JavaScript : hors périmètre.
- Les autres dossiers publics : le périmètre est un réglage, mais chaque dossier ajouté demande de relire ses notes comme on l'a fait pour ces deux-là.
- Retirer les restes de la première visionneuse du site ([D11](decisions/D11-servir-le-site-tel-quel.md)) : au porteur du projet de le décider.
- Servir un dossier publiable plutôt que la branche ([D11](decisions/D11-servir-le-site-tel-quel.md)) : à reprendre si l'essai T10 montre que les deux CV ne passent pas.
- Ce que la contre-lecture a relevé dans l'outillage du coffre ([mise en place](mise-en-place.md)) : c'est au porteur du projet d'y toucher.
- Un verrou commun à plusieurs postes de publication ([D04](decisions/D04-mise-a-jour-a-la-publication.md), hypothèse H112) : à ne construire que si l'auteur publie de plusieurs postes ([besoin](elicitation/besoin.md), question 24).
