---
titre: "CF Croquis"
type: croquis
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-26
metadata_verifiees: false
---
# Croquis

Un croquis par écran. La méthode demande de **décrire l'écran avant de le dessiner** : ses zones, le texte exact de chaque libellé, l'effet de chaque lien, ce qui s'affiche quand quelque chose manque. Le dessin vient ensuite, et ne montre rien que la description ne dise.

Les libellés sont des **propositions**. Ce sont eux que le porteur du projet relira le plus volontiers : un mot qui sonne faux se voit mieux sur un écran que dans un scénario.

## Les six croquis

| N° | Écran | Description | Dessin |
| --- | --- | --- | --- |
| 01 | Une copie froide, sans JavaScript | [01-copie-froide.md](01-copie-froide.md) | [source](01-copie-froide.excalidraw.md), [image](01-copie-froide.svg) |
| 02 | Les textes du bandeau de copie | [02-bandeau.md](02-bandeau.md) | [source](02-bandeau.excalidraw.md), [image](02-bandeau.svg) |
| 03 | Une copie froide anglaise | [03-copie-anglaise.md](03-copie-anglaise.md) | [source](03-copie-anglaise.excalidraw.md), [image](03-copie-anglaise.svg) |
| 04 | Les sommaires, en français et en anglais | [04-sommaire.md](04-sommaire.md) | [source](04-sommaire.excalidraw.md), [image](04-sommaire.svg) |
| 05 | Le compte rendu | [05-compte-rendu.md](05-compte-rendu.md) | [source](05-compte-rendu.excalidraw.md), [image](05-compte-rendu.svg) |
| 06 | Page relais, page introuvable, lecteur de notes sans JavaScript | [06-pages-de-secours.md](06-pages-de-secours.md) | [source](06-pages-de-secours.excalidraw.md), [image](06-pages-de-secours.svg) |

## Comment ils sont faits

- Les sources sont des fichiers Excalidraw au format du greffon Obsidian : elles s'ouvrent et se retouchent dans le coffre.
- Les images sont tracées par `make croquis` (dossier `docs/`), avec le traceur du site, `js/excalidraw-svg.js`, exécuté hors d'un navigateur. C'est le même traceur que la [décision D03](../../decisions/D03-un-seul-programme-de-mise-en-forme.md) propose de faire tourner dans le générateur de copies : ces six images en sont un premier essai.
- La méthode demande de vérifier qu'aucun texte ne dépasse de son cadre. Ici, c'est un calcul : les croquis n'emploient que des caractères à chasse fixe, et `make croquis` s'arrête en erreur si un texte dépasse du cadre qui le contient. Résultat du 22 décembre 2026 : six croquis, 393 textes, aucun débordement. Le calcul est une estimation : les six images ont aussi été regardées, après chaque retouche.
- Les croquis montrent la disposition et les textes. Ils ne décident ni des couleurs ni des caractères : la présentation reste celle du lecteur de notes.

## Tableau croquis × scénarios

Chaque scénario a-t-il ses écrans ? Trois réponses possibles : dessiné, écran réutilisé, rien à voir. Une quatrième serait une anomalie : « écran manquant ». Il n'y en a pas.

| Scénario | Écrans que le scénario fait voir | Croquis | Verdict |
| ---: | --- | --- | --- |
| 1 | Sommaire ; copie froide | [04](04-sommaire.md), [01](01-copie-froide.md) | Dessiné |
| 2 | Copie froide : dessin, diagramme, lien mort, dessin trop lourd ; copie d'un dessin | [01](01-copie-froide.md) | Dessiné. La copie d'un dessin réutilise l'écran 01. Le dessin seul, à sa taille, est un fichier d'image : rien à dessiner |
| 3 | Lecteur de notes sans JavaScript ; puis sommaire | [06](06-pages-de-secours.md) C, [04](04-sommaire.md) | Dessiné. Avec JavaScript, le visiteur est conduit ailleurs : rien à voir |
| 4 | Aucun : le robot lit la page, il ne la regarde pas | — | Rien à voir. Ce que la page déclare est dans la [décision D07](../../decisions/D07-moteurs-de-recherche.md) |
| 5 | Bandeau, état 2 | [02](02-bandeau.md) | Dessiné |
| 6 | Bandeau, état 3 | [02](02-bandeau.md) | Dessiné |
| 7 | Bandeau, état 4 | [02](02-bandeau.md) | Dessiné |
| 8 | Bandeau, état 5 ; sommaire corrigé | [02](02-bandeau.md), [04](04-sommaire.md) | Dessiné |
| 9 | Page d'accueil en anglais ; sommaire anglais ; copie anglaise | [04](04-sommaire.md), [03](03-copie-anglaise.md) | Dessiné. Page d'accueil : écran existant, retouché |
| 10 | Copie anglaise ; copie française ; sommaire anglais ; page d'accueil ; page introuvable | [03](03-copie-anglaise.md), [01](01-copie-froide.md), [04](04-sommaire.md), [06](06-pages-de-secours.md) B | Dessiné. Page d'accueil : écran existant, retouché |
| 11 | Copie anglaise, avis de traduction à trois phrases | [03](03-copie-anglaise.md) | Dessiné |
| 12 | Compte rendu | [05](05-compte-rendu.md) A, G | Dessiné |
| 13 | Compte rendu d'échec, puis de reprise | [05](05-compte-rendu.md) B | Dessiné |
| 14 | Compte rendu avec alerte ; message public de l'enregistrement | [05](05-compte-rendu.md) C, G, I | Dessiné. L'exemple I montre le cas où la mise à jour s'arrête avant d'avoir supprimé la copie |
| 15 | Compte rendu ; copies relues dans le navigateur | [05](05-compte-rendu.md) F, J, [01](01-copie-froide.md) | Écrans réutilisés. L'exemple J montre l'autre issue de l'étape 8 : les copies ont changé depuis la relecture, et rien ne part |
| 16 | Compte rendu ; réponse de la commande qui dit si l'hébergeur a suivi ; page introuvable | [05](05-compte-rendu.md) H, [06](06-pages-de-secours.md) B | Dessiné pour la commande ; écrans réutilisés pour le reste |
| 17 | Compte rendu ; page relais | [05](05-compte-rendu.md) F, [06](06-pages-de-secours.md) A | Dessiné |
| 18 | Compte rendu ; copie anglaise ; sommaire anglais ; page d'accueil | [05](05-compte-rendu.md) F, [03](03-copie-anglaise.md), [04](04-sommaire.md) | Écrans réutilisés. Page d'accueil : écran existant, retouché |
| 19 | Compte rendu ; réponse de la commande qui dit si l'hébergeur a suivi ; réglages de l'hébergeur ; outils des moteurs de recherche | [05](05-compte-rendu.md) H, J | Dessiné pour la commande. L'exemple J montre l'autre issue de l'étape 9 ; la réponse de l'étape 8, quand le site n'a pas encore de périmètre, est la ligne 7 du croquis. Les deux derniers sont des écrans de tiers : rien à dessiner |
| 20 | Outil d'un moteur de recherche | — | Rien à voir : c'est l'écran d'un tiers |
| 21 | Compte rendu d'arrêt, puis de reprise ; bandeau, état 3 ; page relais d'un sommaire | [05](05-compte-rendu.md) D, [02](02-bandeau.md), [06](06-pages-de-secours.md) A | Dessiné. La page relais d'un sommaire réutilise l'écran 06 A |
| 22 | Compte rendu avec note écartée ; sommaire anglais | [05](05-compte-rendu.md) E, G, [04](04-sommaire.md) | Dessiné |
| 23 | Page introuvable, pendant sa recherche ; lecteur de notes, avec JavaScript ; copie froide | [06](06-pages-de-secours.md) B, [01](01-copie-froide.md) | Écrans réutilisés. La recherche est une ligne de texte à la place de celui de la page introuvable ; le lecteur de notes est un écran existant, qui garde son message de chargement |

## Écrans existants, retouchés sans croquis

Deux écrans existent déjà. Le projet n'en change pas la disposition : il n'y a rien à dessiner, mais il y a des textes et des liens à fixer.

### La page d'accueil

Elle porte aujourd'hui dix-sept liens vers le lecteur de notes ([état des lieux](../../etat-des-lieux.md)).

| Ce qui change | Avant | Après |
| --- | --- | --- |
| Les neuf liens vers des notes du périmètre | Visent le lecteur de notes | Visent les copies froides (hypothèse H30) |
| Les deux liens vers les dossiers `cours` et `projets` | Visent le lecteur de notes | Visent les sommaires (hypothèse H51) |
| Les quatre liens vers d'autres dossiers | Visent le lecteur de notes | Inchangés : ces dossiers sont hors périmètre |
| Les deux liens nus vers le lecteur de notes | Visent le lecteur de notes | Inchangés (hypothèse H30) |
| En affichage anglais, un lien vers une note traduite | N'existe pas | Vise la copie anglaise, dès que le registre des copies la connaît (hypothèse H68) |
| En affichage anglais, un lien vers une note sans traduction | Porte déjà, par endroits, la mention « (in French) » | Porte toujours la mention « (in French) », et vise la copie française (scénario 10, étape 5) |
| Le message affiché sans JavaScript | Renvoie à GitHub | Donne aussi les liens « sommaire des cours » et « sommaire des projets » (hypothèse H71) |

### Le lecteur de notes, avec JavaScript

| Ce qui change | Avant | Après |
| --- | --- | --- |
| Une note du périmètre est demandée | Il l'affiche | Il conduit d'office à sa copie froide, en gardant la partie visée (hypothèse H28, acceptée par la réponse Q13) |
| Un dossier du périmètre est demandé | Il en affiche la liste | Il conduit d'office à son sommaire (hypothèse H51) |
| Une note hors périmètre est demandée | Il l'affiche | Inchangé |
| Une note publique dont la copie manque, confiée par la page introuvable | Sans objet | Il l'affiche comme avant les copies froides, sous son message « Chargement… » d'abord, puis le texte dès qu'il est mis en forme et le reste à mesure, sans faire attendre (réponse Q37) ; il ne reconduit pas à l'adresse de la copie (hypothèse H128, acceptée dans sa règle par la réponse Q36 ; scénario 23) |
| Sur une copie froide | Sans objet | Il fait la vérification et, s'il le faut, le remplacement ; il change le texte du bandeau ; il met le code en couleurs et trace les diagrammes. Quand il remplace, le texte de la page refaite, ses passages inclus et ses formules sont calculés à part avant de prendre la place de la copie ; les dessins, le code en couleurs et les diagrammes viennent ensuite, dans la page affichée (hypothèse H143, réponses Q36 et Q37) |
| Sur une copie anglaise | Sans objet | Il relit la traduction dans le dépôt public, écrit ses libellés en anglais (hypothèse H35, acceptée par la réponse Q14) et dit si la traduction est en retard (hypothèse H83) |
| Un lien vers une note connue sous un autre nom, ou écrite avec d'autres majuscules | Affiché à tort comme un lien mort | Retrouvé (hypothèse H47) |
| Une note sans en-tête, ou dont l'en-tête ne se lit pas | Il l'affiche | Il la refuse (hypothèse H81) |
| Un dessin | Tracé tel quel | Nettoyé avant d'être tracé (hypothèse H81) |
| Les dates de la fiche de la note | Écrites sous une forme brute, qui dépend du poste | Écrites en clair (hypothèse H79) |
| Le code | Sans couleurs : la coloration prévue ne fonctionne pas | En couleurs (hypothèse H78) |
| La liste des titres d'une note | Intitulée « Sommaire » | Intitulée « Table des matières » (hypothèse H90) |

Les six dernières lignes changent ce que le lecteur de notes affiche aujourd'hui, pour toutes les notes et pas seulement pour celles du périmètre. Aucune n'est dans le brief : chacune est à valider ([décision D03](../../decisions/D03-un-seul-programme-de-mise-en-forme.md)).

## Ce que les croquis ont fait apparaître

| Constat | Ce qui a été fait |
| --- | --- |
| Sur une copie anglaise, le bandeau disait « the original on GitHub is the reference » et l'avis de traduction, deux lignes plus bas, « The French original is the reference ». Deux originaux, deux références | Le bandeau anglais ne dit plus ni l'un ni l'autre : « the latest version is on GitHub ». Scénarios 9 et 11 repris ; glossaire complété à l'article des mots à deux sens |
| Les scénarios citaient le compte rendu sous des formes différentes | Une seule forme, treize lignes dans un ordre fixe (hypothèse H70, croquis 05). Scénarios 12 à 19, 21 et 22 alignés |
| Le scénario 15 comptait 166 copies un jour où il y en avait 168 | Corrigé |
| La page introuvable est écrite à la main, une fois : elle ne peut pas savoir si un sommaire anglais existe | Règle commune aux pages que le générateur n'écrit pas (hypothèse H69). Scénario 10 repris |
| La fiche de la note d'aujourd'hui ne montre ni l'auteur ni la licence | Les deux sont ajoutés (hypothèse H43, déjà posée). Glossaire complété |
| Le lien « Notes » de l'en-tête mène aujourd'hui au lecteur de notes, qui n'affiche rien sans JavaScript | Sur une copie froide, il mène au sommaire général |
| Sans JavaScript, la page d'accueil n'affiche qu'un message : ses liens n'ont pas de texte | Ce message reçoit les liens vers les sommaires (hypothèse H71) |

## Ce que la contre-lecture a changé

Les croquis ont été repris le 16 décembre 2026, après la [contre-lecture](../../contre-lecture/README.md).

| Constat de la contre-lecture | Ce qui a changé dans les croquis |
| --- | --- |
| Le bandeau « Note à jour » ne donnait qu'une heure, sans jour, et oubliait le jour de la copie quand la copie était identique | États 2 et 4 : le jour de la copie reste en tête ; la vérification donne son jour et son heure (croquis 02) |
| L'état 4 affirmait « GitHub n'a pas répondu » quand la page n'en savait rien | Le texte ne donne plus de raison (croquis 02) |
| Une alerte nommait une note dans un message public | Le compte rendu complet reste à l'écran de l'auteur ; l'historique public ne reçoit que des nombres (croquis 05, exemple G) |
| Rien ne montrait à l'auteur qu'une note venait d'être mise en ligne | Ligne « Pages nouvelles » (croquis 05, ligne 8) |
| Une commande qui réussit toujours ne dit rien | Ce qui demande d'agir vient en tête, et termine la commande en erreur (croquis 05) |
| Un grand dessin réduit à la largeur d'une page ne se lit pas sans le panneau d'agrandissement, qui demande JavaScript | Chaque dessin est un lien vers le dessin seul, à sa taille (croquis 01, zone 9) |
| Les sous-dossiers n'avaient pas de sommaire : une adresse dont on retirait la fin ne menait à rien | Un sommaire à chaque niveau, et un fil d'Ariane dont chaque niveau est un lien (croquis 04, zone 8 ; croquis 01, zone 2) |
| « Sommaire » nommait deux choses | « Table des matières » pour la liste des titres d'une note (croquis 01, zone 6) |
| Le scénario 13 plaçait l'échec de l'envoi après les nombres, contre la règle d'ordre | Scénario 13 repris en dessinant l'exemple B |
| Le scénario 22 nommait un dossier que le scénario 21 venait de renommer | Scénario 22 repris en dessinant l'exemple E |

## Ce que la contre-lecture d'un autre modèle a changé

Le 17 décembre 2026, après le [rapport de Codex](../../contre-lecture/rapport-codex.md). Seul le croquis 05 a été redessiné ; les descriptions des croquis 02 et 04 ont été reprises sans que leur dessin change.

| Constat de la contre-lecture | Ce qui a changé dans les croquis |
| --- | --- |
| Le compte rendu disait « fait » d'un envoi, et le lecteur comprenait « en ligne » | Une commande dit si l'hébergeur a suivi ; le compte rendu la rappelle après une alerte ou une suppression (croquis 05, exemples C et H) |
| Une mise à jour arrêtée pour une autre raison laissait en ligne la copie d'une note qui n'est plus publique, sans le dire | Le compte rendu commence par dire qu'un retrait attend (croquis 05, exemple I) |
| Une copie gardée faute de pouvoir être refaite pouvait montrer une note retirée | Elle est supprimée, et le compte rendu le dit (croquis 05, exemple F) |
| Le sommaire qui se corrige ajoutait une ligne d'après le seul nom d'un fichier | Il lit l'en-tête et applique le garde-fou de publication avant d'écrire (croquis 04, description) |
| Une liste gardée pouvait faire dire au bandeau une heure qui n'était pas celle de la vérification ; une autre note au même chemin pouvait s'afficher sous la date d'une copie | L'heure est celle de la réponse de GitHub ; une note d'un autre identifiant est traitée comme un retrait (croquis 02, description) |
| Les textes du bandeau sont longs | Une rédaction plus courte est proposée à côté de la première, sans être dessinée : le choix revient au porteur du projet (croquis 02) |

## Ce que la contre-lecture de la reprise a changé

Le 18 décembre 2026, après le [second rapport de Codex](../../contre-lecture/rapport-codex-reprise.md). Seul le croquis 05 a été redessiné : il gagne deux exemples, J et K, et trente-trois textes. Les descriptions des croquis 02, 03 et 04 ont été reprises sans que leur dessin change.

| Constat de la contre-lecture | Ce qui a changé dans les croquis |
| --- | --- |
| Les copies que l'auteur avait préparées et relues partaient telles quelles, même si une note avait été retirée entre-temps | La commande d'envoi refait les copies ; si quelque chose a changé, elle s'arrête, le dit, et rien ne part (croquis 05, exemple J) |
| Une commande qui trouvait une mise à jour en cours renonçait, et plus rien n'était prévu pour ce qu'elle venait de publier | Elle attend son tour de publication, et le dit avant tout compte rendu ; le compte rendu donne la durée de l'attente. Au-delà de dix minutes, elle s'arrête (croquis 05, exemple K) |
| Le garde-fou sur le volume ne comptait pas toutes les suppressions ; un nombre lu dans un terminal pouvait confirmer l'annonce d'un autre | Le compte porte sur tout ce qui serait supprimé ; une annonce qui en remplace une autre porte un rang, et le nombre seul est refusé (croquis 05, ligne 3) |
| La commande qui dit si l'hébergeur a suivi comparait deux registres : cela ne prouve pas qu'une page retirée a disparu | Deux constats, et une réponse de plus : « en partie » (croquis 05, exemple H) |
| Quatre liens vers une partie d'une autre note n'atteignent aucun titre | Le lien mène à la note ; le compte rendu nomme la note qui le porte et la partie cherchée (croquis 05, ligne 12 bis et exemple F) |
| Sur une copie anglaise, quand seule la traduction avait changé, l'avis gardait sa phrase de retard | La page refait le calcul dès que la traduction ou la note française a changé (croquis 03, description) |
| Une copie anglaise ne regardait pas si sa note française était encore publique | Elle le vérifie, et se masque comme elle (croquis 02, état 5 ; croquis 03, description) |
| Après un remplacement, la partie lue était repérée par son seul titre ; 36 cours répètent un titre | Par son titre et par son rang (croquis 02, état 3) |
| Un sommaire gardait la ligne d'une note qui avait perdu le droit d'y figurer sans changer de place | Il relit l'en-tête d'une note listée dès qu'elle a changé, vingt au plus par visite (croquis 04, description) |

L'exemple K ne vient d'aucun scénario : c'est l'essai T27 de la [recette](../../recette.md) qui joue deux commandes qui se croisent. Le tableau croquis × scénarios ne le cite donc pas.

Ce que l'auteur a vu en redessinant : une copie retouchée à la main restait comptée « inchangée », et serait partie telle quelle. La ligne 7 du compte rendu la nomme maintenant, « 1 copie remise en état » (croquis 05, exemple F).

## Ce que la troisième contre-lecture a changé

Le 19 décembre 2026, après le [troisième rapport de Codex](../../contre-lecture/rapport-codex-troisieme.md). Seul le croquis 05 a été redessiné : il gagne un exemple, L, et vingt-neuf textes. La description du croquis 04 a été reprise sans que son dessin change.

| Constat de la contre-lecture | Ce qui a changé dans les croquis |
| --- | --- |
| Une ancienne confirmation, restée dans un terminal, pouvait confirmer une autre liste de même taille | Le nombre est suivi de six caractères de contrôle, tirés de la liste annoncée et de l'état du site ; le nombre seul est refusé (croquis 05, ligne 3 et exemple D) |
| Une commande qui renonçait après dix minutes d'attente donnait toujours la reprise des copies, même quand elle n'avait rien publié | Elle donne à relancer la commande d'origine quand rien n'a été publié (croquis 05, ligne 3 et exemple K) |
| Rien ne disait qu'une commande s'était arrêtée entre l'envoi des notes et la mise à jour des copies ; un envoi sans réponse passait pour refusé | La commande suivante commence par dire qu'un tour ne s'est pas terminé ; un envoi sans réponse se dit « résultat inconnu » (croquis 05, exemple L) |
| Entre deux postes, un envoi préparé avant un retrait pouvait partir sans un mot | La mise à jour repose la question à GitHub après l'envoi, repart s'il le faut, et le dit (croquis 05, ligne 13 et exemple L) |
| La commande qui dit si l'hébergeur a suivi mêlait trois cas, et ne disait rien des notes | Deux textes distincts, pour une adresse retirée qui répond encore et pour un fichier qui n'est pas servi tel quel ; une ligne « Notes », à part ; une dernière ligne, qui nomme ce qui a été examiné (croquis 05, exemple H) |
| La chaîne de publication n'était reliée au site qu'après le premier envoi | Reliée avant, elle répond que le site n'a pas encore de périmètre (croquis 05, ligne 7) |
| Une copie gardée faute de pouvoir être refaite pouvait mener à une copie supprimée | Le lien reste, et le compte rendu le compte (croquis 05, ligne 5) |
| Un sommaire anglais gardait la ligne d'une traduction dont la note française avait cessé d'être publique | Il retient les deux empreintes et relit les deux en-têtes (croquis 04, description) |

L'exemple L ne vient d'aucun scénario non plus : ce sont les essais T27, T35 et R13 de la [recette](../../recette.md) qui le jouent.

Ce que l'auteur a vu en redessinant : dans l'exemple K, une copie était supprimée et le compte rendu ne rappelait pas la commande qui dit si l'hébergeur a suivi, contre la règle de la ligne 13. Le rappel y est maintenant.

## Ce que la quatrième contre-lecture a changé

Le même jour, après le [quatrième rapport de Codex](../../contre-lecture/rapport-codex-quatrieme.md). Seul le croquis 05 a été redessiné : il gagne deux exemples, M et N, et trente-six textes. Les descriptions des croquis 03 et 04 ont été reprises sans que leur dessin change.

| Constat de la contre-lecture | Ce qui a changé dans les croquis |
| --- | --- |
| Un envoi resté sans réponse était dit échoué quand la branche du site n'avait pas changé ; il pouvait aboutir après le retrait suivant | Il est dit en suspens ; la mise à jour qui envoie commence par faire avancer la branche, et le dit (croquis 05, lignes 6 et 13, texte qui précède le compte rendu, exemple M) |
| Un site dont le réglage du périmètre avait disparu passait pour un site qui n'a pas encore ouvert | C'est un arrêt, qui commence par dire quel retrait attend (croquis 05, ligne 3 et exemple N) |
| La trace d'un tour interrompu était écrite après coup : « Rien n'avait été envoyé. » pouvait être faux | Chaque envoi est noté avant de partir ; la commande suivante dit, pour les notes puis pour les copies, ce que la trace porte et ce qu'elle vient de relire (croquis 05, exemple L) |
| La commande qui dit si l'hébergeur a suivi réussissait sur « à confirmer », et ne voyait pas qu'une branche avait reçu autre chose | Elle ne réussit que si ses deux lignes sont affirmatives ; une quatrième réponse dit que la branche n'est plus celle que la dernière mise à jour a laissée (croquis 05, exemple H) |
| Une commande qui renonçait après deux reprises disait les copies en retard, alors qu'une autre avait pu tout rattraper | Elle dit qu'elle ne le sait pas, et donne la reprise (croquis 05, ligne 3) |
| La confirmation d'une suppression massive donnait un nombre, pas la liste | Le compte rendu donne le chemin d'un relevé qui nomme chaque copie (croquis 05, ligne 3 et exemple D) |
| Une copie gardée pouvait montrer l'ancienne version d'une image ; le compte rendu comptait des copies là où la règle comptait des liens | Le compte rendu nomme le fichier resté dans son ancienne version, et compte les liens et les copies (croquis 05, ligne 5 et exemple F) |
| Sur un sommaire anglais, rien ne disait si la borne des lectures comptait des lignes ou des fichiers | Des fichiers : une ligne anglaise à relire en demande deux (croquis 04, description) |

Les exemples M et N ne viennent d'aucun scénario : ce sont les essais T37 et T38 de la [recette](../../recette.md) qui les jouent.

Ce que l'auteur a vu en redessinant : la ligne 5 disait « un fichier qu'elle montrait a été remplacé » pour deux cas que la règle sépare. Une note ou un dessin à en-tête qui laisse son chemin à un autre est un retrait ; une image remplacée au même chemin est une correction (hypothèse H118). La description les distingue maintenant. Et l'exemple M a été redessiné une seconde fois : l'auteur, relisant sa règle, a fait fermer l'envoi en suspens avant toute autre chose, et non à la fin de la mise à jour ; le compte rendu le dit donc avant ses nombres, et la commande qui ne fait que constater dit d'où lancer la reprise.

## Ce que la cinquième contre-lecture a changé

Le 20 décembre 2026, après le [cinquième rapport de Codex](../../contre-lecture/rapport-codex-cinquieme.md). Seul le croquis 05 a été redessiné : aucun exemple de plus, et dix-huit textes, dans les exemples F, I, M et N. Cette section a été écrite le 21 décembre 2026 : la reprise du 20 ne l'avait pas ajoutée.

| Constat de la contre-lecture | Ce qui a changé dans les croquis |
| --- | --- |
| Un enregistrement sans changement refusé passait pour la preuve que l'envoi en suspens ne pouvait plus aboutir | Seule une relecture de la branche ferme un envoi : la ligne 6 le dit, et l'exemple M montre la branche relue (croquis 05, ligne 6 et exemple M) |
| Une reprise des copies ne ferme pas un envoi des notes resté sans réponse | La ligne 6 nomme la commande de publication à reprendre, et la commande se termine en erreur (croquis 05, ligne 6) |
| Quand la question posée après l'envoi restait sans réponse, « envoi accepté » inventait un envoi | Ce qui est parti se dit de trois façons : les copies, le seul enregistrement sans changement, rien (croquis 05, ligne 6) |
| L'alerte disait du site ce que seule la branche porte | Elle dit « sa copie est encore au dépôt du site » : ce que l'hébergeur sert, une autre commande le dit (croquis 05, ligne 2, exemples I et N) |
| Un arrêt peut suivre l'enregistrement sans changement, et le compte rendu ne le disait pas | L'arrêt dit qu'il est parti ; la dernière ligne compte les enregistrements partis, ceux qui ne changent rien à part (croquis 05, lignes 3 et 13, exemple N) |
| Une copie gardée pouvait mener à l'ancienne version d'une image, ou porter un avis de traduction plus ancien que la copie française | La ligne 5 nomme le fichier auquel la copie mène encore, et dit de quel jour est l'avis de traduction d'une copie anglaise gardée (croquis 05, ligne 5 et exemple F) |

## Ce que la sixième contre-lecture a changé

Le 21 décembre 2026, après le [sixième rapport de Codex](../../contre-lecture/rapport-codex-sixieme.md). Seul le croquis 05 a été redessiné : aucun exemple ni aucun texte de plus, et deux phrases reprises, une dans l'exemple B, une dans l'exemple N. Sa description a été reprise aux lignes 3, 5, 6, 7 et 13, dans le texte qui précède le compte rendu, et dans le tableau de ce qui suit une erreur.

| Constat de la contre-lecture | Ce qui a changé dans les croquis |
| --- | --- |
| Après un refus, « Le site n'a pas changé » pouvait être faux : des copies avaient pu partir plus tôt dans la même commande, et ce que le site montre, la commande ne le sait pas | La ligne 6 dit ce qui est parti pendant la commande, de trois façons : rien, le seul enregistrement sans changement, des copies parties avant le refus (croquis 05, ligne 6 et exemple B) |
| Après un arrêt, « aucun fichier du site n'a changé » pouvait être faux de même | L'arrêt dit ce qui est parti, de trois façons lui aussi (croquis 05, ligne 3 et exemple N) |
| Un état relu plus ancien que le départ faisait dire « sans suite » d'un envoi qui pouvait aboutir ; et rien ne prouvait qu'un envoi dit « pas parti » ne l'était pas | Deux lignes de plus dans le tableau de ce que le poste a noté : la branche relue ne suit pas l'état d'où l'envoi est parti ; le départ n'est pas sûr. Dans les deux cas, l'envoi reste en suspens (croquis 05, texte qui précède le compte rendu) |
| La mise à jour des copies disait un envoi des notes sans suite dès que le dépôt public portait autre chose | Elle ne le dit que si une publication plus récente du même poste a été acceptée ; sinon l'envoi reste en suspens, et la ligne 7 n'annonce plus une réussite (croquis 05, lignes 6 et 7) |
| Une copie anglaise gardée pouvait montrer une traduction incluse qui n'est plus retenue | Un motif de plus : « Sa copie est supprimée : elle montrait une traduction qui n'est plus retenue. » (croquis 05, ligne 5) |
| Quand l'exemplaire de l'auteur avait changé pendant l'envoi, l'enregistrement envoyé y était placé quand même | La commande dit que l'exemplaire a changé, que l'enregistrement n'y a pas été placé, et comment le reprendre (croquis 05, ligne 13) |
| Après un arrêt dans son exemplaire, l'auteur reprenait par des mises de côté, qui pouvaient emporter un travail plus ancien | Le tableau dit : il jette les copies préparées, met son exemplaire à jour, puis relance (croquis 05, « Quand la commande se termine en erreur ») |

Ce que l'auteur a vu en redessinant : rien de plus. Les deux phrases changées tiennent dans leur cadre ; l'image a été regardée aux exemples B et N.

## Ce que la septième contre-lecture a changé

Le 22 décembre 2026, après le [septième rapport de Codex](../../contre-lecture/rapport-codex-septieme.md). Seul le croquis 05 a été redessiné : aucun exemple ni aucun texte de plus, et une phrase reprise, dans l'exemple B. Sa description a été reprise aux lignes 3, 5, 6 et 13, dans le texte qui précède le compte rendu, dans le tableau de ce que le poste a noté, dans celui de ce qui suit une erreur, dans celui des réponses de `make copies EN_LIGNE=1`, et dans « Où va le compte rendu ». **Elle a gagné une section**, « La commande qui jette ce qui a été préparé » : huit cas, et ce que la commande répond dans chacun, que le dessin ne montre pas.

| Constat de la contre-lecture | Ce qui a changé dans les croquis |
| --- | --- |
| Après un refus dû à l'avance de la branche, « il porte les copies d'avant cette commande » affirmait ce que la commande ne sait pas | La ligne 6 ne dit plus que ce que la commande a envoyé : rien, le seul enregistrement sans changement, ou des copies parties avant ce refus (croquis 05, ligne 6 et exemple B) |
| Sans aucun envoi en suspens, une lecture en retard du dépôt public faisait refaire la copie d'une note retirée ; du site, elle faisait dire qu'il n'y avait rien à changer | Trois arrêts de plus, pour une lecture que le poste ne croit pas : ce qu'il a lu, le dernier état qu'il connaît et, pour une branche du site réécrite exprès, le geste qui l'admet. Deux phrases de plus avant le compte rendu : la première lecture d'un poste qui n'a encore rien d'acquis, et l'état qui vient d'être admis (croquis 05, ligne 3 et texte qui précède le compte rendu) |
| Deux lignes du classement d'un envoi resté sans réponse pouvaient s'appliquer à la fois | La ligne 6 renvoie à l'ordre de la décision D04, et ne conclut que d'une relecture que le poste croit (croquis 05, ligne 6) |
| Mettre son exemplaire à jour changeait ce que l'auteur avait préparé, et la précaution donnée pour les fichiers que Git ne suit pas en manquait | La commande qui jette ce qui a été préparé dit ce qu'elle a remis, ce qu'elle trouve préparé hors de la zone, ce que l'état reçu remplacerait, et ne donne le geste de la mise à jour que si rien n'est à perdre (croquis 05, « La commande qui jette ce qui a été préparé ») |
| Un enregistrement de l'auteur pouvait emporter une copie ; un conflit pouvait rester dans son exemplaire après une mise à jour que Git dit réussie | Deux refus de plus pour les commandes des copies lancées dans l'exemplaire de l'auteur, chacun avec sa sortie (croquis 05, ligne 3) |
| L'exemplaire de l'auteur peut changer pendant que la commande y écrit, et le croquis conseillait alors un geste que la commande refuse ailleurs que sur la branche servie | La ligne 13 dit ce que la commande constate après coup, et dit d'abord quelle branche retrouver (croquis 05, ligne 13) |
| Une page et sa ligne du registre pouvaient oublier ensemble la même source | Un motif de plus pour une copie qui n'est pas gardée : « ce qu'elle montre ne se rattache pas à ses sources. » (croquis 05, ligne 5) |
| L'enregistrement qui ferme un envoi pouvait être, octet pour octet, un enregistrement déjà fait | Son message porte une ligne de plus, « Jeton : », suivie de trente-deux caractères tirés au hasard (croquis 05, « Où va le compte rendu ») |

Ce que l'auteur a vu en redessinant : rien de plus. La phrase changée est plus courte que l'ancienne, et tient dans son cadre ; l'image a été regardée à l'exemple B. Les cinq autres croquis n'ont pas été touchés : ce que la page retire d'elle-même dans le navigateur, depuis cette contre-lecture, s'écrit avec des libellés que les croquis 01 et 03 donnaient déjà.

## Ce que la huitième contre-lecture a changé

Le 22 décembre 2026, après le [huitième rapport de Codex](../../contre-lecture/rapport-codex-huitieme.md). **Aucun croquis n'a été redessiné** : les six dessins sont ceux de la reprise précédente. La description du croquis 05 a été reprise aux lignes 3, 5 et 6, dans le texte qui précède le compte rendu, dans le tableau de ce qui suit une erreur, dans celui des réponses de `make copies EN_LIGNE=1`, et dans la section « La commande qui jette ce qui a été préparé », qui compte neuf cas au lieu de huit.

| Constat de la contre-lecture | Ce qui a changé dans les croquis |
| --- | --- |
| Une publication que le poste n'avait jamais vue était crue, et pouvait faire revenir la copie d'une note retirée | Les arrêts d'une lecture que le poste ne croit pas passent de trois à cinq. Pour le dépôt public, l'arrêt dit ce que le poste a publié en dernier, et donne deux suites : relancer, si la lecture est en retard ; publier d'ici, si le dépôt public a été publié d'ailleurs. Un poste qui n'a encore noté aucune publication s'arrête, et dit de publier d'abord ; une préparation sans envoi continue, et dit d'après quoi elle prépare (croquis 05, ligne 3 et texte qui précède le compte rendu) |
| L'admission d'une réécriture du site tenait au début d'un nom, et oubliait les états déjà quittés | L'arrêt écrit en entier le nom de l'état acquis et celui de l'état lu, puis la commande à recopier, qui les porte tous les deux. Un arrêt de plus, pour un état que le poste a déjà quitté ; et quatre refus d'admission au lieu de deux (croquis 05, ligne 3) |
| Pendant qu'un envoi des notes attendait sa réponse, une lecture en retard suffisait pour créer la copie d'une note que cet envoi retirait | La ligne 6 dit qu'aucune copie n'a été mise à jour, que la publication des notes passe d'abord et, quand l'état lu est celui que le poste a publié, ce qui attend (croquis 05, ligne 6 et « Quand la commande se termine en erreur ») |
| Un enregistrement sans changement, parti sans avoir pu être relu, laissait « en suspens » l'envoi qu'il fermait | Une phrase de plus à la ligne 6, pour l'envoi qu'un tel enregistrement, retrouvé ensuite, ne laisse plus aboutir (croquis 05, ligne 6) |
| Une copie anglaise pouvait être gardée alors qu'arrivait, pour une note qu'elle montre en français, une traduction que la règle écarte ; une marque pouvait manquer à l'un de deux passages ; une ancienne page pouvait se contredire | Trois motifs de plus pour une copie qui n'est pas gardée : elle montrait en français une note dont la traduction n'est pas retenue ; une inclusion n'a pas sa marque, ou une marque pas son inclusion ; son lien et ses déclarations ne désignent pas la même copie (croquis 05, ligne 5) |
| La sortie donnée quand un enregistrement de l'auteur emporte une copie emportait aussi un autre fichier, s'il était préparé | Les quatre gestes ne sont donnés que si rien n'est préparé ; sinon la commande dit de cesser d'abord de préparer, puis de la relancer (croquis 05, ligne 3) |
| Mettre son exemplaire à jour pouvait effacer un fichier de travail que Git ne suit pas | Le geste donné est une fusion, et non plus le replacement des enregistrements de l'auteur. La commande annonce l'enregistrement de fusion quand il y en aura un, nomme tout chemin que l'état reçu a changé et que l'exemplaire tient hors de Git, et dit en erreur qu'un exemplaire n'a aucun enregistrement en commun avec l'état reçu (croquis 05, « La commande qui jette ce qui a été préparé ») |

Ce que l'auteur a vu en reprenant : aucun de ces textes n'est dessiné. Le croquis montre quatorze exemples de compte rendu, et aucun n'est celui d'une lecture que le poste ne croit pas, ni celui de la commande qui jette ce qui a été préparé : ces réponses sont des tableaux de la description. Les exemples M et N, qui montrent un envoi en suspens, sont ceux d'un envoi au dépôt du site, que cette reprise ne change pas : ils ont été relus, texte par texte. **Les libellés nouveaux sont donc à relire dans la description, pas sur l'image.**

## Ce que les réponses du porteur du projet ont changé

Le 22 décembre 2026, le porteur du projet a répondu aux huit questions étoilées du [besoin](../../elicitation/besoin.md), puis à la neuvième. **Un croquis a été redessiné, le 02** : les deux lignes de son état 3. Les descriptions des croquis 01, 03, 05 et 06 ont été reprises sans que leur dessin change.

| Réponse | Ce qui a changé dans les croquis |
| --- | --- |
| Un brouillon ne doit jamais être publié (réponse Q7) | L'alerte du compte rendu dit d'un brouillon qu'il est rangé sous un dossier `brouillons` (croquis 05, ligne 2). Elle nommait d'abord son statut : le texte a été repris le même jour, avec la lecture de la réponse (hypothèse H126) |
| Effacer le texte d'une note sensible est fait par la chaîne de publication (réponse Q15) | Rien. L'alerte du croquis 05 dit déjà que l'ancienne copie d'une note refusée reste dans l'historique du dépôt du site ; la ligne 7, qui compte les copies supprimées, ne le dit pas. Faut-il qu'elle le rappelle : c'est la question 36 du besoin (hypothèse H134) |
| Après un remplacement, le bandeau donne la source de la note et ses deux dates (réponse Q10) | L'état 3 porte son texte, à quatre retouches près ; l'adresse, écrite en entier, y est le lien. Le pied de page ne rappelle plus la date de copie (croquis 02, état 3 ; croquis 01, zone 12) |
| Une adresse de la forme retenue doit aboutir, que la copie existe ou non (réponse Q9) | Avec JavaScript, la page introuvable cherche la note et conduit au lecteur de notes : un texte d'attente, « Recherche de la note… », et cinq étapes, qui s'écrivent sans être dessinés (croquis 06, section B) |
| L'auteur vérifie lui-même ses traductions (réponse Q12) | L'avis d'une traduction relue commence par "Machine translation, reviewed by the author." (croquis 03). Depuis la neuvième contre-lecture, ces mots attendent que l'auteur ait dit par quoi il atteste une relecture : d'ici là, l'avis perd seulement "not reviewed" |
| Sans JavaScript, un diagramme se lit en texte (réponse Q8) | Rien : c'est ce que montrait déjà la zone 10 du croquis 01 |

Ce que l'auteur a vu en redessinant : l'adresse de la note est plus longue qu'une ligne du bandeau. Elle est coupée après une barre oblique, et les deux lignes tiennent dans leur cadre ; le dessin a été comparé à celui d'avant, élément par élément, et l'image a été regardée. Sur un téléphone, l'adresse se coupera plus souvent : c'est l'un des points de la question 32 du besoin.

## Ce que la neuvième contre-lecture a changé

Le 23 décembre 2026, le contre-lecteur a relu la huitième reprise, et ce que les réponses du porteur du projet avaient fait reprendre. **Aucun croquis n'a été redessiné** : ce qui change s'écrit dans les tableaux des descriptions, et aucun des six dessins ne portait un texte repris, ce qu'une recherche dans leurs fichiers a confirmé. Les descriptions des croquis 02, 03, 05 et 06 ont été reprises.

| Remarque de la [contre-lecture](../../contre-lecture/README.md) | Ce qui a changé dans les croquis |
| --- | --- |
| Une copie masquée ne nomme plus la note (remarque 5) | Croquis 02, état 5 : rien d'autre ne nomme plus la note, ni le titre de l'onglet, ni le dernier niveau du fil d'Ariane, ni le lien du pied de page vers l'original, ni ce que la page déclare aux moteurs de recherche, ni l'avis de traduction d'une copie anglaise. Le dessin montre le bandeau, dont le texte ne change pas |
| Une seule date dans l'en-tête ; ce que valent les dates d'une traduction (remarque 4) | Croquis 02, état 3 : la phrase avec la seule date de création, puis avec la seule date de modification, dans les deux langues. Les dates d'une traduction sont recopiées de la note française, et la description le dit. Le dessin montre la phrase à deux dates |
| Dire qu'une traduction a été relue (remarque 6) | Croquis 03, zone 3 : quand l'en-tête d'une traduction déclare `metadata_verifiees: true`, l'avis perd "not reviewed" ; les mots "reviewed by the author" attendent la réponse à la question 34 du [besoin](../../elicitation/besoin.md). Le dessin montre l'avis d'une traduction non relue |
| Ce qui attend derrière un envoi des notes (remarque 31) | Croquis 05, ligne 6 : trois nombres tirés du registre des copies et de la liste des fichiers, sans qu'aucune note soit mise en forme, et ce que ce décompte ne voit pas |
| Entre deux postes, le retard se dit sans se corriger (remarque 35) | Croquis 05 : quand une lecture que le poste ne croit pas arrive après un envoi de la même commande, le compte rendu dit de relancer la mise à jour depuis l'autre poste |
| La mise à jour de l'exemplaire de l'auteur (remarques 27 et 28) | Croquis 05, la commande qui jette ce qui a été préparé : quatre arrêts de plus avant d'écrire, pour un fichier retouché sans être enregistré, un conflit prévu, avec ses chemins, une zone des copies qui ne serait pas celle de l'état reçu, et un Git trop ancien ; le geste donné devient `make copies FUSIONNER=`, suivi du nom entier de l'état reçu ; quatre lignes disent ce que cette commande répond : la réussite, un état qui n'est pas le dernier reçu, une branche qui n'a pas bougé, un enregistrement sorti de la branche |
| La page introuvable et le lecteur de notes (remarques 5, 8, 16, 18 et 20) | Croquis 06, la recherche d'une note qui n'a pas encore sa copie : la page retire d'abord de la liste les chemins qui passent par un dossier `brouillons` ; elle remet au lecteur de notes le chemin exact, la langue, l'identifiant, le nom de la publication, et le fait que la copie manque ; le lecteur ne cherche rien d'autre, et son refus ne nomme rien ; une adresse anglaise n'est cherchée qu'une fois le lot 9 livré ; la page n'est pas servie quand un fichier répond encore à l'adresse ; ne rien nommer s'entend des adresses que le site fabrique. Cette recherche n'est pas dessinée |

Ce que l'auteur a vu en relisant : le croquis 05 donnait encore, pour ce qui attend derrière un envoi des notes, les trois nombres de la version d'avant, alors que la décision D04 venait d'être reprise. Aucun contrôle ne compare le texte d'un croquis à la décision qu'il illustre : c'est une relecture qui l'a montré.

## Ce que la dixième contre-lecture a changé

Le 23 décembre 2026, le contre-lecteur a relu la neuvième reprise. **Aucun croquis n'a été redessiné** : une recherche dans les fichiers des six dessins s'est assurée qu'aucun ne portait un texte repris. Les descriptions des croquis 03, 05 et 06 ont été reprises.

| Remarque de la [contre-lecture](../../contre-lecture/README.md) | Ce qui a changé dans les croquis |
| --- | --- |
| Ce que l'alerte nomme d'un dossier `brouillons` (remarque 3) | Croquis 05, ligne 2 : une alerte par dossier, qui dit combien de fichiers il porte et n'en nomme aucun ; la version d'avant donnait le chemin de chaque fichier |
| Une traduction relue qui en inclut une qui ne l'est pas (remarque 12) | Croquis 03, zone 3 : son avis s'en tient à "**Machine translation.**", que la convention de relecture soit confirmée ou non. Le dessin montre l'avis d'une traduction non relue |
| Le lecteur de notes vérifie sur la publication du moment ; l'adresse rouverte (remarques 14 et 16) | Croquis 06, la recherche d'une note qui n'a pas encore sa copie : à chaque ouverture, le lecteur de notes demande où en est le dépôt public ; rouverte après un changement de publication, l'adresse ne mène qu'à la copie de la note qu'elle nomme. Cette recherche n'est pas dessinée |
| La réserve de la réponse sur le téléchargement (remarque 17) | Croquis 06 : l'hypothèse H28 est dite acceptée sous la réserve de la question 35 du [besoin](../../elicitation/besoin.md) |
| Le règlement d'un conflit dans un second exemplaire (remarque 28) | Croquis 05, la commande qui jette ce qui a été préparé : l'arrêt sur un conflit donne le geste entier à taper dans l'autre exemplaire, et ce qu'il faut lire avant d'enregistrer |
| Un fichier seulement annoncé à Git (remarque 29) | Croquis 05, même tableau : un arrêt de plus, avec son texte |

Ce que l'auteur a vu en relisant : la description du croquis 05 donnait encore, pour un fichier rangé sous un dossier `brouillons`, son chemin, alors que l'hypothèse H127 venait de dire que l'alerte ne nomme aucun fichier. C'est le défaut de la reprise précédente, au même croquis, et c'est encore une relecture qui l'a montré.

## Ce que les réponses du 23 décembre 2026 ont changé

Le porteur du projet a répondu à quinze questions de plus ([journal](../../elicitation/journal.md), entrée 21). **Quatre dessins ont été repris** : 01, 02 et 03 pour le texte du bandeau, 05 pour une ligne du compte rendu. Les descriptions des croquis 01, 02, 03, 05 et 06 ont suivi.

| Réponse | Ce qui a changé dans les croquis |
| --- | --- |
| Le bandeau prend la rédaction courte (réponse Q23) | Croquis 02 : les états 1, 2 et 4 tiennent en une phrase après la date, suivie du lien « Consulter l'original sur GitHub » ; l'état 2 dit la copie « conforme », et non plus « à jour » ; le tableau des textes anglais suit. La section qui comparait les deux rédactions dit maintenant d'où vient chaque texte, et ce qui est de l'agent (hypothèse H138 ; [besoin](../../elicitation/besoin.md), question 40). Croquis 01, zone 3, et croquis 03, zone 2 : le même texte d'arrivée. Les trois dessins sont refaits |
| Deux notes de même adresse n'arrêtent plus la mise à jour (réponse Q21) | Croquis 05 : la ligne 3 ne porte plus cet arrêt, et donne le texte des deux arrêts que l'hypothèse H11 garde ; une ligne 12 ter nomme la note qui n'a pas de copie et celle qui a reçu l'adresse ; l'exemple F du dessin la montre. Croquis 06 : la page introuvable retient la même note que la mise à jour (hypothèse H137 ; question 39) |

Ce que l'auteur a vu en relisant : dans les dessins, le retrait des lignes d'un compte rendu est fait de deux espaces insécables, que le traceur garde ; une ligne ajoutée avec deux espaces ordinaires se traçait sans retrait. Aucun contrôle ne le voit : c'est l'image, relue, qui l'a montré.

## Ce que la onzième contre-lecture a changé

Codex a relu la reprise du 23 décembre 2026, et rendu un [onzième rapport](../../contre-lecture/rapport-codex-onzieme.md). **Un dessin a été repris, pour son titre seul** : celui du croquis 02, qui annonçait cinq textes. Les descriptions des croquis 02, 04, 05 et 06 ont suivi.

| Remarque | Ce qui a changé dans les croquis |
| --- | --- |
| Le bandeau d'une copie dont le changement est établi ne disait que son échec | Croquis 02 : l'état 4 a deux textes. Le texte 4 reste celui d'une page qui ne sait pas si l'original a changé ; le texte 4 bis, celui d'une page qui le sait et n'a pas pu se refaire. Il est dans les deux tableaux, et n'est pas dessiné : le dessin montre un texte par état. Le texte anglais de l'état 2 reprend le début que la première contre-lecture avait écrit. La ligne de l'état 4 ne dit plus que le texte de la page est toujours celui de la copie : ce dont le retrait est établi en est ôté |
| Le texte de l'état 5 prête à l'auteur un geste que la page ne connaît pas | Croquis 02 : le texte ne change pas, et la remarque est soumise au porteur du projet, avec le texte que le contre-lecteur propose ([besoin](../../elicitation/besoin.md), question 40) |
| À une adresse anglaise que deux notes donnent, la page introuvable pouvait conduire à la traduction de l'autre note | Croquis 06 : la page part de la note française dans les deux langues, et ne cherche que la traduction de cette note, à son chemin exact |
| Le sommaire qui se corrige ajoute la note qu'une autre prive de son adresse, que l'hypothèse H109 écartait des sommaires | Croquis 04 : le sommaire que le site sert ne la liste pas ; celui qui se corrige l'ajoute, par un lien qui porte son chemin exact et son identifiant |
| Un lien d'une copie gardée peut mener à une autre note | Croquis 05 : la ligne 5 du compte rendu le signale à part, avec la note visée et celle qui répond (hypothèse H139). Cette ligne n'est pas dessinée. La ligne 12 ter dit que la note retenue est celle dont le chemin est le plus petit |

Ce que l'auteur a vu en relisant : deux fichiers suffisent à dire les textes du bandeau, la description du croquis 02 et son dessin ; tous les autres les citent. Un contrôle compare désormais chaque citation aux deux tableaux de cette description ([contrôles](../controles.md)).

## Ce que les réponses du 24 décembre 2026 ont changé

Le porteur du projet a répondu à cinq questions de plus ([journal](../../elicitation/journal.md), entrée 23). **Un dessin a été repris**, celui du croquis 05, dans deux exemples : il compte 208 textes au lieu de 209. Les descriptions des croquis 01 et 05 ont suivi.

| Réponse | Ce qui a changé dans les croquis |
| --- | --- |
| Le coffre tient le tour de publication (réponse Q31) | Croquis 05 : `make publier` et `make traduire` attendent et renoncent avec les mots de la chaîne de publication, que la description donne comme ils ont été relevés dans le coffre ; la seconde commande de l'exemple K les montre, avec le code 75. L'arrêt après dix minutes d'attente n'est plus que celui d'une commande des copies. La date d'un tour interrompu est écrite comme la trace du poste la garde (exemple L) |
| Plusieurs postes publient, l'un après l'autre (réponse Q32) | Croquis 05 : `make copies EN_LIGNE=1`, devant un dépôt public que ce poste n'a pas publié, répond « Notes : à confirmer. », puis dit de relancer si la lecture est en retard, et de publier d'ici sinon ; elle renvoyait à une commande qui s'arrêtait à son tour sur la même lecture |
| Aucun envoi des notes n'est suivi (réponse Q33) | Croquis 05 : le tableau de la trace perd ses sept lignes « Notes » ; la ligne 6 perd le bloc « ENVOI DES NOTES : EN SUSPENS » ; la commande qui dit si l'hébergeur a suivi perd un cas ; l'exemple L perd la ligne « Notes » du tour interrompu, et sa phrase d'une mise à jour repartie devient celle du dépôt du site, celle du dépôt public n'ayant plus de cas connu |
| L'auteur met lui-même son exemplaire à jour (réponse Q34) | Croquis 05 : `make copies JETER=1` a cinq réponses au lieu de dix-huit, et rappelle `git pull --rebase` ; `make copies FUSIONNER=` n'y est plus ; la sortie d'un enregistrement qui touche à la zone tient en trois gestes au lieu de quatre ; la reprise après un envoi refusé ne commence plus par `git fetch` |
| Un brouillon est une note qui en porte le statut (réponse Q35) | Croquis 01 : la fiche de la note dit ce statut à la ligne « Statut », et rien d'autre ne le marque (hypothèse H140 ; [besoin](../../elicitation/besoin.md), question 48). Aucun dessin n'a changé pour cela : aucune note du dépôt public ne porte ce statut ce jour-là |

Ce que l'auteur a vu en relisant : la description du croquis 05 disait encore que le dépôt public « fait déjà de même », à la fin d'un passage sur le jeton de l'enregistrement sans changement. La phrase datait d'avant ce passage, et parlait des messages d'enregistrement, qui ne nomment aucune note ; les reprises l'en avaient éloignée, et elle faisait dire au texte que la chaîne de publication marque ses enregistrements d'un jeton. Elle ne le fait pas, et ce ne lui est plus demandé.

## Ce que la douzième contre-lecture a changé

Codex a relu les deux reprises du 24 décembre 2026, et rendu un [douzième rapport](../../contre-lecture/rapport-codex-douzieme.md). **Aucun dessin n'a été repris.** Les descriptions des croquis 01, 02, 04, 05 et 06 ont suivi ; celle du croquis 03 n'a pas changé.

| Remarque | Ce qui a changé dans les croquis |
| --- | --- |
| Une note déjà publique qui repasse au statut `brouillon` reste publiée sans que l'auteur ait rien forcé | Croquis 05 : une ligne de plus au compte rendu, la 12 quater, nomme à chaque mise à jour les notes publiées qui portent ce statut ; c'est une information, et la commande réussit. Croquis 01 : la fiche reste le seul endroit de la page où ce statut se lit, et la description dit que le compte rendu, lui, nomme la note ([besoin](../../elicitation/besoin.md), questions 29 et 48) |
| La commande qui jette ce qui a été préparé pouvait supprimer un dépôt Git rangé dans la zone, et partait sous une fusion ouverte | Croquis 05 : deux réponses de plus. Devant un dépôt Git, ou un dossier qui ne se lit pas, elle s'arrête avant d'écrire, et nomme chaque chemin ; devant une opération de Git inachevée, elle la nomme. Son tableau a six lignes au lieu de cinq |
| Après le retour d'une note retirée au dépôt public, la traduction d'une autre note en faisait refaire la copie | Croquis 05 : un arrêt de plus à la ligne 3, quand la mise à jour suit une traduction qui n'est pas partie de ce que le poste a publié en dernier (hypothèse H141), et sa ligne dans le tableau de ce que chaque arrêt laisse |
| Un essai confondait le code du programme qui renonce à attendre le tour, et celui de `make` | Croquis 05 : le programme du coffre rend le code 75, et `make`, qui l'a lancé, une erreur de code 2 qui cite ce 75 |
| La ligne 12 du compte rendu ne nommait pas le robot que sa limite concerne | Croquis 05 : c'est celui de Google, quand il explore pour son moteur de recherche ; rien n'est su des autres robots |
| Le lien d'une copie gardée peut changer de langue sans changer de note, et se trouver dans un passage inclus ou dans un dessin | Croquis 05 : le changement de langue est dit à part, et n'est pas compté parmi les liens qui mènent à une autre note ; un lien que porte un passage inclus, ou le fichier d'un dessin tracé à part, est compté une fois, et chaque copie gardée qui le porte est nommée (hypothèses H67 et H139) |
| Le second texte d'une copie non vérifiée affirme que la source a changé, quand c'est peut-être un passage inclus, ou la place de la note | Croquis 02 : « la source » y est tout ce dont la page est faite ; le texte plus précis que propose le contre-lecteur est cité, et le choix posé au porteur du projet (question 40). La ligne de l'état 1 nomme le scénario qui en montre le texte |
| Le sommaire n'avait qu'un texte d'échec, même après avoir établi des retraits | Croquis 04 : deux textes, dans les deux langues. Le second dit que la liste a changé sans avoir pu être mise à jour en entier ; c'est une proposition de l'agent (question 40). Une ligne de plus dit ce que devient un sommaire dont un en-tête à relire n'a pas pu être lu. Ces textes ne sont pas dessinés : le dessin montre un sommaire tel que le site le sert |
| L'ancienne adresse anglaise d'une note renommée menait encore à elle, quand une autre note avait pris son ancienne adresse française | Croquis 06 : la page relais est supprimée dans les deux langues dès qu'une autre note prend l'adresse, dans l'une ou dans l'autre ; cette reprise est définitive (hypothèse H142 ; question 50) |

Ce que l'auteur a vu en relisant : le texte anglais d'une copie masquée n'était écrit qu'à un endroit de toute la spécification, la description du croquis 02. Il l'est une seconde fois, dans la question qui le soumet au porteur du projet, et un contrôle compare désormais les deux ([contrôles](../controles.md)).

## Ce que la réponse du 25 décembre 2026 a changé

Le soir du 25 décembre 2026, le porteur du projet a répondu à la question 30 du [besoin](../../elicitation/besoin.md) ([journal](../../elicitation/journal.md), entrée 25). **Aucun dessin n'a été repris.** La description du croquis 06 a suivi ; celles des cinq autres n'ont pas changé.

| Ce que dit la réponse | Ce qui a changé dans les croquis |
| --- | --- |
| Une note publique sans copie s'affiche comme avant les copies froides, avec le message qui dit le chargement | Croquis 06 : la recherche de la page introuvable dit ce que le visiteur lit ensuite, « Chargement… », que le lecteur de notes écrit déjà aujourd'hui ; ce n'est pas un texte nouveau. Le tableau des scénarios reçoit le scénario 23, qui réutilise trois écrans |
| La copie reste à l'écran tant que la note du jour n'est pas entièrement mise en forme | Croquis 02 : aucun texte ne change, et sa description non plus. Pendant que la page se refait, le bandeau garde son premier texte ; le tableau du lecteur de notes, plus haut, dit que la page refaite est calculée à part (hypothèse H143) |

## Ce que la réponse du 26 décembre 2026 a changé

Le 26 décembre 2026, le porteur du projet a répondu à la question 51 du [besoin](../../elicitation/besoin.md) ([journal](../../elicitation/journal.md), entrée 26). **Aucun dessin n'a été repris**, et aucune description : seul le tableau du lecteur de notes, plus haut, a suivi.

| Ce que dit la réponse | Ce qui a changé dans les croquis |
| --- | --- |
| La copie n'attend que le texte de la note du jour, ses passages inclus et ses formules ; les dessins, le code en couleurs et les diagrammes s'affichent à mesure | Croquis 02 : aucun texte ne change. Pendant que la page se refait, le bandeau garde son premier texte ; le tableau du lecteur de notes dit ce que la page refaite attend, et ce qui vient ensuite, dans la page affichée (hypothèse H143) |
| Une note sans copie s'affiche dès qu'il y a du texte, sans faire attendre | Croquis 06 : rien ne change. « Chargement… » reste le seul texte que le visiteur lit avant la note ; le tableau du lecteur de notes dit que le reste vient à mesure |
| « Plus récente » s'entend au sens de git | Aucun croquis ne le montre : la vérification compare des empreintes, et ses textes sont ceux du croquis 02, qui ne changent pas (hypothèse H144) |

## Ce que les trois réponses du même jour ont changé

Le 26 décembre 2026 encore, le porteur du projet a répondu aux questions 31, 32 et 33 du [besoin](../../elicitation/besoin.md) ([journal](../../elicitation/journal.md), entrée 27). **Un dessin a été repris, celui du croquis 02**, avec sa description ; trois autres descriptions ont suivi, sans que leur dessin change.

| Ce que dit la réponse | Ce qui a changé dans les croquis |
| --- | --- |
| Après un remplacement, la phrase du bandeau commence par d'autres mots, et garde ce qui suit ses deux-points | Croquis 02 : le texte de l'état 3 est récrit, en français et en anglais. L'anglais est une proposition de l'agent (hypothèse H145) |
| Une copie identique à l'original prend la même phrase | Croquis 02 : le texte de l'état 2 devient celui de l'état 3, avec les dates que la copie porte ; le bandeau a cinq textes pour cinq états. Les cinq cadres du dessin sont élargis, pour que la première ligne de la phrase y tienne : `make croquis` compte six croquis, 394 textes, aucun débordement, et l'image a été regardée. La section qui dit d'où vient la rédaction garde les textes d'avant, dans un second tableau |
| Le pied de page n'est pas nommé par la réponse | Croquis 01 et 03 : sur une copie trouvée identique, il garde le jour de la copie, que le bandeau ne donne plus. C'est une lecture de l'agent (hypothèse H145) |
| Un SVG ne se donne jamais en texte | Croquis 01 : la zone du dessin dit qu'il est tracé en SVG, que le navigateur affiche sans JavaScript (hypothèse H133, acceptée). Aucun dessin ne change |
| Les sommaires gardent leurs textes | Croquis 04 : rien ne change. Sa mention de date est désormais le seul texte qui donne le jour et l'heure d'une vérification (hypothèse H53) |

## Ce que la réponse de l'après-midi du 26 décembre 2026 a changé

L'après-midi du 26 décembre 2026, le porteur du projet a répondu à la question 54 du [besoin](../../elicitation/besoin.md), point par point ([journal](../../elicitation/journal.md), entrée 28). **Trois dessins ont été repris**, ceux des croquis 01, 02 et 03, avec leur description ; la description du croquis 04 a suivi, sans que son dessin change.

| Ce que dit la réponse | Ce qui a changé dans les croquis |
| --- | --- |
| La source doit toujours être présente | Croquis 02 : les textes des états 1, 4 et 4 bis finissent par la phrase qui donne la source, à la place du lien de cinq mots ; elle s'arrête après l'adresse, sans les dates de la note, ce qui est une lecture de l'agent (hypothèse H146). Le tableau des textes anglais suit. Croquis 01, zone 3, et croquis 03, zone 2 : le même texte d'arrivée, sur trois lignes ; tout ce qui est sous le bandeau descend d'une ligne |
| Le jour de la copie et le moment de la vérification reviennent sur une copie identique à l'original | Croquis 02 : l'état 2 retrouve un texte à lui, et le bandeau a de nouveau six textes pour cinq états. Ses mots sont de l'agent (hypothèse H146). Le dessin lui donne trois lignes. La section qui dit d'où vient la rédaction garde les textes du matin, dans un troisième tableau |
| Les deux retouches, la phrase anglaise et l'adresse écrite en entier sont gardées | Croquis 02 : rien ne change dans le texte de l'état 3 ; sa description dit ce que la réponse confirme |
| Le pied de page n'est pas nommé par la réponse | Croquis 01 et 03 : sur une copie trouvée identique, il garde le jour de la copie, comme le bandeau, qui le donne de nouveau |
| Les sommaires ne sont pas nommés par la réponse | Croquis 04 : rien ne change. La description dit que la source n'y est pas écrite, et que c'est une lecture de l'agent (hypothèse H146 ; question 55 du besoin) |

Ce que l'auteur a vu en redessinant : la phrase et l'adresse ne tiennent plus sur la ligne du jour de la copie. Sur les croquis 01 et 03, dont le bandeau est plus étroit, l'adresse se coupe après une barre oblique et le nom du fichier passe seul à la troisième ligne. `make croquis` compte six croquis, 397 textes, aucun débordement ; les trois images ont été regardées. Sur un téléphone, le même texte prend de cinq à huit lignes : c'est un calcul, que garde l'[état des lieux](../../etat-des-lieux.md), section 21.
