---
titre: "CF Croquis 02 : les textes du bandeau de copie"
type: croquis
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-26
metadata_verifiees: false
---
# Croquis 02 : les textes du bandeau de copie

![Croquis du bandeau de copie dans ses cinq états](02-bandeau.svg)

Source du dessin : [02-bandeau.excalidraw.md](02-bandeau.excalidraw.md). L'image est refaite par `make croquis`.

## Ce que montre l'écran

Le bandeau de copie est la zone de la page qui dit ce qu'elle est. Il est dessiné ici seul, dans ses cinq états. Le deuxième et le troisième ont le même texte depuis le 26 décembre 2026 : le dessin le montre deux fois, sous les dates de chaque cas. Le quatrième a deux textes, selon ce que la page sait : le dessin montre le premier, et le second, ajouté le 24 décembre 2026, n'est pas dessiné. Cinq états, donc, et cinq textes. Le reste de la page est celui du [croquis 01](01-copie-froide.md).

Règles communes aux cinq états :

- le bandeau ne disparaît jamais (hypothèse H15) ;
- il ne dit que ce que la page a pu constater. Il ne donne la source de la note, à la place du jour de la copie, qu'après une vérification réussie ;
- tant que la vérification n'a pas réussi, le bandeau garde le jour de la copie : les états 1 et 4 commencent par les mêmes mots, et sont suivis du même lien, le texte 4 bis comme les autres. Dès qu'elle a réussi, il ne parle plus de la copie : les états 2 et 3 disent où est la source de la note, que la copie soit restée à l'écran ou que la page se soit refaite (réponses Q10, Q39 et Q40) ;
- les textes qui parlent de la copie sont courts : une phrase après la date, puis un lien. C'est la rédaction que le porteur du projet a retenue le 23 décembre 2026 (réponse Q23) ; ce qu'elle laissait à écrire est une proposition de l'agent (hypothèse H138) ;
- le bandeau ne donne plus le jour ni l'heure d'une vérification : le seul texte qui les portait, celui d'une copie identique à l'original, a été remplacé le 26 décembre 2026 (réponse Q40). La mention de date d'un sommaire les donne encore ([croquis 04](04-sommaire.md), hypothèse H53) ;
- le changement de texte est annoncé à un lecteur d'écran, sans déplacer ce que le visiteur est en train de lire. Le texte des états 2 et 3 est pourtant plus long que celui de l'arrivée : le bandeau gagne une ligne sur un écran large, et plusieurs sur un téléphone. Il passe à la ligne sans rien couper ; l'adresse, plus longue qu'une ligne, est la seule chose qui se coupe d'une ligne à l'autre, comme sur le dessin ;
- le bandeau est écrit dans le fichier de la page, avant le titre de la note : il ne dépend d'aucun programme ;
- sans JavaScript, seul le premier état existe : c'est son texte, et son lien, que lit un moteur de recherche dont le programme n'exécute rien. Un robot qui exécute JavaScript voit les mêmes états qu'un visiteur : rien n'est fait pour le traiter à part (hypothèse H74).

## Les cinq états

| N° | Quand | Texte exact, en français | Ce que devient le texte de la page |
| --- | --- | --- | --- |
| 1 | À l'arrivée, avant toute vérification (scénario 1). C'est ce que lit tout programme qui n'exécute pas JavaScript | « **Copie du 1er décembre 2026.** Elle peut être périmée. », puis le lien « Consulter l'original sur GitHub » | C'est celui de la copie froide |
| 2 | La vérification a réussi, et la copie est identique à l'original (scénario 5) | « La source de cette note est sur mon dépôt GitHub : `https://github.com/michaellaunay/NotesPubliques/blob/master/cours/Docker.md`, créée le 27 janvier 2023 et mise à jour le 31 août 2026. » | Il n'est pas retouché ; la page ne saute pas. Les deux dates sont celles que la copie porte déjà dans sa fiche. Le pied de page garde le jour de la copie : c'est encore elle que la page montre |
| 3 | La vérification a réussi, et l'original a changé : remplacement (scénario 6). Ou bien l'original n'est plus à sa place, mais la page l'a retrouvé ailleurs par son nom de fichier, sous le même identifiant (scénario 21, étape 6) | « La source de cette note est sur mon dépôt GitHub : `https://github.com/michaellaunay/NotesPubliques/blob/master/cours/Docker.md`, créée le 27 janvier 2023 et mise à jour le 14 décembre 2026. » | Il est remplacé par la note à jour. La page reste sur la partie que le visiteur lisait, repérée par son titre et par son rang quand ce titre se répète (hypothèse H99). La fiche de la note est refaite elle aussi, comme le pied de page, qui ne rappelle plus la date de copie, et ce que la page déclare aux moteurs de recherche |
| 4 | La vérification n'a pas abouti, et la page ne sait pas si l'original a changé : GitHub n'a pas répondu au bout de huit secondes, a refusé de répondre, ou a donné une liste incomplète (scénario 7) | « **Copie du 1er décembre 2026.** Elle n'a pas pu être vérifiée. », puis le même lien | C'est toujours celui de la copie froide. La page ne réessaie pas tant qu'elle reste ouverte (hypothèse H55) |
| 4 bis | La vérification n'a pas abouti, et la page sait que l'original a changé : une liste fraîche l'a montré, puis la note à jour, ou l'un des fichiers qu'elle montre, n'a pas pu être lu ou mis en forme (hypothèse H54) | « **Copie du 1er décembre 2026.** La source a changé. Impossible d'afficher la nouvelle version. », puis le même lien | C'est celui de la copie froide, moins ce dont le retrait est établi : un passage retiré le reste, sous le message qui le remplace ([décision D06](../../decisions/D06-verification-et-remplacement.md)). La page ne réessaie pas tant qu'elle reste ouverte. Ce texte n'est pas dessiné |
| 5 | L'original n'est plus dans le dépôt public et la page ne l'a pas retrouvé (scénario 8) ; ou bien il y est encore, mais n'y est plus déclaré public (hypothèse H82) ; ou bien c'est une autre note, d'un autre identifiant, qui a pris sa place (hypothèse H97) ; ou bien, sur une copie anglaise, c'est la note française qui n'est plus dans le dépôt public, n'y est plus déclarée publique, ou n'est plus celle que la traduction désigne (hypothèse H110) | « **Cette note n'est plus publiée à cette adresse.** Son auteur l'a retirée ou renommée ; la copie qui se trouvait ici a été masquée. », puis le lien « Sommaire des projets » | Le titre, la fiche de la note, la table des matières et le texte sont masqués. Rien d'autre ne nomme plus la note : ni le titre de l'onglet, ni le dernier niveau du fil d'Ariane, ni le lien du pied de page vers l'original, ni ce que la page déclare aux moteurs de recherche, ni, sur une copie anglaise, l'avis de traduction ([décision D06](../../decisions/D06-verification-et-remplacement.md)). Le lien mène au sommaire du dossier de la note |

Dans les états 1 et 4, texte 4 bis compris, le lien « Consulter l'original sur GitHub » suit le texte et mène à la note sur GitHub : il ne change ni de mots ni de place d'un de ces textes à l'autre. Dans les états 2 et 3, c'est l'adresse elle-même, écrite en entier, qui est le lien.

Dans le reste de la spécification, les états gardent le nom de ce que la page a constaté : copie « identique » pour l'état 2, « remplacée » pour l'état 3, « non vérifiée » pour l'état 4. Ce sont des noms d'état, pas les mots affichés : le bandeau de l'état 4 n'écrit pas « non vérifiée ». Cet état a deux textes : le 4, quand la page ne sait pas si l'original a changé ; le 4 bis, quand elle le sait.

**Le texte des états 2 et 3 vient de trois réponses du porteur du projet** ([journal](../../elicitation/journal.md), entrées 17 et 27). Le 22 décembre 2026, il a donné la phrase d'une note remplacée (réponse Q10) : `"Source de cette note sur github.com $SOURCE_URL crée $CREATION_DATE et mise à jour le $UPDATE_DATE"`. Le 26, il en a changé les premiers mots, pour qu'un lecteur et un moteur de recherche comprennent ce qui lie la page au dépôt public (réponse Q39) : `"La source de cette note est sur mon dépot github :"`, « tout en conservant les données suivant les deux points ». Et il a donné ce texte à une copie identique à l'original (réponse Q40). Ce croquis les lit ainsi (hypothèses H130, H131 et H145) :

- la première variable est l'adresse de l'original dans le dépôt public ; les deux autres sont la date de création et la date de modification que l'en-tête de la note du jour déclare, écrites en clair comme dans la fiche de la note (hypothèse H79). Sur une copie identique à l'original, ce sont celles que la copie porte déjà : son en-tête est celui de la note du jour ;
- une date que l'en-tête ne porte pas est omise, avec les mots qui l'introduisent, et la phrase reste une phrase. La copie d'un croquis de Kunereti, qui n'en déclare aucune, dit seulement « La source de cette note est sur mon dépôt GitHub : », suivi de l'adresse et d'un point. Avec la seule date de création, la phrase finit par « , créée le 27 janvier 2023. » ; avec la seule date de modification, par « , mise à jour le 14 décembre 2026. », sans « et » (neuvième contre-lecture) ;
- quatre retouches de la première phrase étaient de l'agent : « créée », accordé avec « note » ; « le » devant la date de création ; un deux-points avant l'adresse et une virgule après elle ; un point final. La réponse Q39 garde ce qui suit les deux-points, tel que la question le lui montrait : elles restent. Deux retouches de plus sont de l'agent, et à confirmer : l'accent de « dépôt » et les capitales de « GitHub », comme dans le lien des autres textes ([besoin](../../elicitation/besoin.md), question 54) ;
- l'adresse est écrite comme elle se lit, espaces et lettres accentuées comprises ; le lien, lui, la porte sous la forme codée que les navigateurs échangent. Le chemin de 214 des 318 fichiers à copier change une fois codé : 212 portent une espace ou une lettre accentuée, et deux un signe plus ([état des lieux](../../etat-des-lieux.md), section 20). C'est une proposition de l'agent (hypothèse H145 ; question 54) ;
- la date de mise à jour est celle que la note déclare elle-même, comme dans sa fiche : une note qui en inclut une autre, modifiée plus récemment, garde la sienne ;
- le texte ne commence pas par des mots en gras, à la différence des autres : les réponses n'en demandent pas.

Jusqu'à la réponse Q10, l'état 3 disait : « **Note à jour.** Vous lisez la note relue sur GitHub le 15 décembre 2026 à 9 h 12. La copie de cette page datait du 1er décembre 2026. » L'hypothèse H15 y gardait la date de copie ; elle est rejetée sur ce point. Du 22 au 26 décembre 2026, ce texte commençait par les mots « Source de cette note sur github.com », et l'état 2 disait la copie conforme, avec le jour et l'heure de la vérification : ces deux rédactions sont rappelées à la fin de cette page.

Le texte 4 ne donne pas la raison de l'échec : le visiteur n'y peut rien, et il trouve la note en suivant le lien vers l'original (scénario 7, étape 7). **Le texte 4 bis dit la seule chose que la page sait de plus : que la source a changé.** La rédaction d'avant n'avait qu'un texte pour les deux cas : d'une copie dont le changement était établi, elle disait encore qu'elle « n'a pas pu être vérifiée », et taisait ce que la page savait (onzième contre-lecture). Quand un retrait est établi et que la page ne parvient pas à se refaire, c'est aussi le texte 4 bis : le passage retiré reste masqué. Quand c'est la note elle-même qui est retirée, la page entière est masquée, et c'est l'état 5 qui l'emporte.

**« La source », dans le texte 4 bis, est tout ce dont la page est faite** (douzième contre-lecture) : sa note, les notes, les traductions, les images et les dessins qu'elle inclut ou montre, et la place de chacun dans le dépôt public. Le texte sert dès qu'une liste fraîche a établi que l'un d'eux a changé, de contenu ou de place, ou qu'un autre est venu s'y ajouter, et que la page n'a pas pu se refaire. Deux cas où la note elle-même est peut-être restée la même : sur une copie anglaise, la traduction d'un passage inclus vient d'arriver, et son fichier ne répond pas ; une note a été déplacée sans que son texte change, et sa lecture échoue. La contre-lecture propose pour eux un texte plus précis, « Un élément de cette page a changé. Impossible d'afficher la nouvelle version. » ; l'analyse s'en tient à un texte, et le choix est posé au porteur du projet ([besoin](../../elicitation/besoin.md), question 40).

## Les mêmes textes sur une copie anglaise

| N° | Texte exact, en anglais |
| --- | --- |
| 1 | "**Copy made on 20 December 2026.** It may be out of date.", puis le lien "View the published translation on GitHub" |
| 2 | "The source of this note is in my GitHub repository: `https://github.com/michaellaunay/NotesPubliques/blob/master/locale/en/cours/Docker.md`, created on 27 January 2023 and updated on 31 August 2026." |
| 3 | "The source of this note is in my GitHub repository: `https://github.com/michaellaunay/NotesPubliques/blob/master/locale/en/cours/Docker.md`, created on 27 January 2023 and updated on 7 January 2027." |
| 4 | "**Copy made on 20 December 2026.** It could not be checked.", puis le même lien |
| 4 bis | "**Copy made on 20 December 2026.** The source has changed. The new version could not be displayed.", puis le même lien |
| 5 | "**This note is no longer published at this address.** Its author has withdrawn or renamed it; the copy that was here has been hidden.", puis le lien "Courses index" ou, à défaut de sommaire anglais, "Courses (in French)" |

Le texte anglais ne dit ni « original » ni « reference » : ces deux mots sont pris, sur la même page, par l'avis de traduction ([croquis 03](03-copie-anglaise.md)). Sur une copie anglaise, « the published translation » et « the source of this note » désignent la traduction rangée dans le dépôt public. Le bandeau n'y parle que de cette traduction ; c'est l'avis de traduction qui dit si elle est en retard sur la note française (hypothèse H83).

Le texte anglais des états 2 et 3 est une proposition de l'agent : aucune des trois réponses ne le donne ([besoin](../../elicitation/besoin.md), question 54). « Source » y désigne le fichier de la traduction, dans le dépôt public, et l'adresse est la sienne ; les deux dates sont celles que son en-tête déclare. Le traducteur automatique les recopie de la note française : elles ne disent ni le jour de la traduction, ni celui d'une relecture. Avec une seule date, la phrase finit par ", created on 27 January 2023." ou par ", updated on 7 January 2027.", sans "and" ; sans aucune, elle s'arrête après l'adresse. La note française, que le [glossaire](../glossaire.md) appelle « note source », reste désignée par l'avis de traduction, et par lui seul.

## D'où vient cette rédaction

Jusqu'au 23 décembre 2026, ce croquis portait une rédaction plus longue, et la question était ouverte ([besoin](../../elicitation/besoin.md), question 17). Le contre-lecteur du 17 décembre 2026 en proposait une plus courte, où le lien est une action. **Le porteur du projet a retenu la courte** (réponse Q23 du [journal](../../elicitation/journal.md), entrée 21 ; hypothèse H14, rejetée). Elle n'écrivait en entier que trois des textes qui parlent de la copie, et le début d'un quatrième : les autres sont de l'agent, ou viennent de la onzième contre-lecture (hypothèse H138). Trois jours plus tard, deux réponses de plus ont remplacé le texte de l'état 2 et les premiers mots de celui de l'état 3 (réponses Q39 et Q40, entrée 27) : le second tableau le dit. Le dessin montre les textes d'aujourd'hui, moins le texte 4 bis.

| État | Rédaction d'avant | Rédaction retenue le 23 décembre 2026 | D'où elle vient |
| --- | --- | --- | --- |
| 1 | « **Copie du 1er décembre 2026.** Cette page est une copie de la note « Docker » que son auteur publie sur GitHub. Elle n'est pas forcément à jour : l'original sur GitHub fait foi. » | « **Copie du 1er décembre 2026.** Elle peut être périmée. », puis le lien « Consulter l'original sur GitHub » | La contre-lecture, mot pour mot |
| 2 | « **Copie du 1er décembre 2026, à jour.** Vérifié le 8 décembre 2026 à 15 h 32 : cette page est identique à l'original sur GitHub. » | « **Copie du 1er décembre 2026.** Conforme à la version GitHub vérifiée le 8 décembre 2026 à 15 h 32. », puis le même lien | La contre-lecture, qui écrivait « **Copie du 1er décembre.** Conforme à la version GitHub vérifiée le 8 décembre à 15 h 32. » L'année et le lien étaient de l'agent. **Remplacée le 26 décembre 2026** |
| 4 | « **Copie du 1er décembre 2026, non vérifiée.** Cette page n'a pas pu vérifier qu'elle est à jour. L'original sur GitHub fait foi. » | « **Copie du 1er décembre 2026.** Elle n'a pas pu être vérifiée. », puis le même lien | L'agent |
| 1, en anglais | "**Copy made on 20 December 2026.** This page is a copy of the note “Docker”, which its author publishes on GitHub. It may be out of date: the latest version is on GitHub." | "**Copy made on 20 December 2026.** It may be out of date.", puis le lien "View the published translation on GitHub" | La contre-lecture, mot pour mot |
| 2, en anglais | "**Copy made on 20 December 2026, up to date.** Checked on 22 December 2026 at 3:32 pm: this page is identical to the note on GitHub." | "**Copy made on 20 December 2026.** Matches the English version checked on GitHub on 22 December 2026 at 3:32 pm.", puis le même lien | La contre-lecture en avait écrit le début : « Matches the English version checked on GitHub on … ». L'agent l'avait remplacé, le 23 décembre 2026, par "Matches the GitHub version checked on …" ; il le reprend le 24, complété de la date et de l'heure. **Remplacée le 26 décembre 2026** |
| 4, en anglais | "**Copy made on 20 December 2026, not checked.** This page could not check that it is up to date. The latest version is on GitHub." | "**Copy made on 20 December 2026.** It could not be checked.", puis le même lien | L'agent |
| 4 bis | Aucune : l'état 4 n'avait qu'un texte | « **Copie du 1er décembre 2026.** La source a changé. Impossible d'afficher la nouvelle version. », puis le même lien | La onzième contre-lecture, mot pour mot ; le gras et le lien suivent les autres textes |
| 4 bis, en anglais | Aucune | "**Copy made on 20 December 2026.** The source has changed. The new version could not be displayed.", puis le même lien | La onzième contre-lecture, mot pour mot |

**Le 26 décembre 2026, deux textes ont changé** (réponses Q39 et Q40 du [journal](../../elicitation/journal.md), entrée 27). Le porteur du projet a voulu une phrase plus humaine, qui dise où est la source de la note, et l'a donnée aussi à une copie identique à l'original.

| État | Texte du 23 au 26 décembre 2026 | Texte d'aujourd'hui | D'où il vient |
| --- | --- | --- | --- |
| 2 | « **Copie du 1er décembre 2026.** Conforme à la version GitHub vérifiée le 8 décembre 2026 à 15 h 32. », puis le lien « Consulter l'original sur GitHub » | Celui de l'état 3, sous les dates que la copie porte | Réponse Q40 : « On peut rendre plus humain comme proposé en 32 ». Que ce soit le même texte est la lecture de l'agent |
| 3 | « Source de cette note sur github.com : `https://github.com/michaellaunay/NotesPubliques/blob/master/cours/Docker.md`, créée le 27 janvier 2023 et mise à jour le 14 décembre 2026. », depuis le 22 décembre | « La source de cette note est sur mon dépôt GitHub : », suivi de la même adresse et des mêmes dates | Réponse Q39, pour les premiers mots ; l'accent de « dépôt » et les capitales de « GitHub » sont de l'agent |
| 2, en anglais | "**Copy made on 20 December 2026.** Matches the English version checked on GitHub on 22 December 2026 at 3:32 pm.", puis le lien "View the published translation on GitHub" | Celui de l'état 3 | L'agent |
| 3, en anglais | "Source of this note on github.com: `https://github.com/michaellaunay/NotesPubliques/blob/master/locale/en/cours/Docker.md`, created on 27 January 2023 and updated on 7 January 2027." | "The source of this note is in my GitHub repository:", suivi de la même adresse et des mêmes dates | L'agent |

**Quatre points restent à confirmer dans la rédaction courte** ([besoin](../../elicitation/besoin.md), question 40). Deux autres portaient sur le texte de l'état 2, l'année et la fin de sa phrase anglaise : ils sont tombés avec lui.

- le lien, répété sous les mêmes mots à la suite de l'état 4 : la rédaction proposée ne le plaçait qu'après l'état 1. Il ne change pas de place quand le texte change, et l'état 4 est celui où le visiteur en a le plus besoin (scénario 7, étape 7) ;
- le texte de l'état 4, que personne n'avait écrit, et son pendant anglais ;
- le texte 4 bis, dans les deux langues : la onzième contre-lecture le propose, et l'agent le reprend, parce que le texte 4 disait moins que ce que la page savait ;
- le texte de l'état 5, qui ne change pas. La onzième contre-lecture relève qu'il prête à l'auteur un geste que la page ne connaît pas : une traduction dont l'en-tête ne remplit plus les conditions de l'hypothèse H102 est masquée de même, sans avoir été retirée ni renommée. Elle propose « Cette copie a été masquée. La source ne remplit plus les conditions de publication à cette adresse. » L'agent garde le texte que le porteur du projet a accepté avec le masquage (réponse Q11), et lui pose la question.

Ce que la rédaction courte gagne : elle se lit d'un coup d'œil, et tient sur un téléphone. Ce qu'elle perd : le bandeau ne dit plus de quelle note la page est la copie, ni que l'original fait foi. Le titre de la note, juste en dessous, dit de laquelle ; le lien mène à l'original ; et ce que la page déclare aux moteurs de recherche dit d'où elle vient ([décision D07](../../decisions/D07-moteurs-de-recherche.md)). Le brief demande que ce soit « très clair » : c'est au porteur du projet d'en juger, et il a choisi.

Le 23 décembre, le texte d'une note remplacée (état 3), celui d'une note qui n'est plus publiée (état 5) et les mentions de date des sommaires ([croquis 04](04-sommaire.md)) n'avaient pas changé : la réponse choisissait entre deux rédactions du bandeau d'une copie, et ces textes-là n'en avaient qu'une. Les réponses du 26 ne touchent ni au texte de l'état 5, ni aux mentions des sommaires.

## Ce que le bandeau ne dit pas

- Il ne dit plus de quelle note la page est la copie, ni que l'original fait foi : c'est le prix de la rédaction courte, dit plus haut.
- Tant qu'il parle de la copie, il ne dit pas depuis quand la note a changé : la fiche de la note donne la date de modification. Après une vérification réussie, il la donne lui aussi (réponses Q10 et Q40).
- Après une vérification réussie, il ne dit plus de quand date la copie, ni quand la vérification a eu lieu (hypothèses H130 et H131 ; réponses Q10 et Q40). Sur une copie identique à l'original, le pied de page garde le jour de la copie ; après un remplacement, il le perd aussi. **Rien n'écrit plus que la page a été vérifiée, ni quand** : c'est le texte lui-même qui le montre, en prenant la place du premier. Une page qui s'en tient à une liste gardée, vieille de cinq minutes au plus, l'affiche sans dire de quand date ce qu'elle sait ([décision D06](../../decisions/D06-verification-et-remplacement.md) ; [besoin](../../elicitation/besoin.md), questions 35 et 54).
- Dans le fichier de la page, il ne dit pas en toutes lettres où est la source de la note : le premier texte donne le jour de la copie, et un lien. Or le porteur du projet veut qu'un lecteur et un moteur de recherche comprennent ce qui lie la page au dépôt public (réponse Q39), et un programme qui n'exécute pas JavaScript ne lit que ce premier texte. La question lui est posée (question 54).
- Il ne distingue pas une note retirée d'une note renommée : la page ne peut pas le savoir (hypothèse H16). **C'est le point le plus discutable de ce croquis** : une note seulement renommée est masquée jusqu'à la mise à jour des copies, alors que son texte est toujours public. L'autre choix, laisser le texte sous un bandeau qui dit que l'original a quitté cette adresse, est décrit dans la [décision D06](../../decisions/D06-verification-et-remplacement.md). **Le porteur du projet a accepté de masquer la copie le 22 décembre 2026** (réponse Q11) : une note renommée reçoit sa copie à la mise à jour suivante.
- Il ne dit pas pourquoi une copie est masquée : le texte de l'état 5 dit « retirée ou renommée » dans tous les cas, y compris celui d'une traduction que ses propres déclarations font écarter (hypothèse H110).
- Il ne propose pas de revenir à la copie une fois la note à jour affichée (hypothèse H19).

## Scénarios

5, 6, 7, 8 ; 9 et 11 pour l'anglais ; 13 (étape 6) et 21 (étape 6) pour ce que lisent les visiteurs pendant une panne.
