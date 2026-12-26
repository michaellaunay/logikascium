---
titre: "CF Fiches QQOQCP"
type: qqoqcp
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-26
metadata_verifiees: false
---
# Fiches QQOQCP

Une fiche par scénario. On pose au scénario sept questions : qui, quoi, où, quand, comment, combien, pourquoi. Pour chacune, trois colonnes :

1. ce que **dit** le scénario, avec le numéro de l'étape qui répond ;
2. l'**objet** concerné, qui est un terme du [glossaire](../glossaire.md) ;
3. ce que cet objet **doit porter** pour que l'étape soit possible.

Deux règles :

- quand le scénario ne répond pas, la fiche écrit « **non dit** », sans inventer. Le point est repris sous « Non dit », et une réponse par défaut est rangée dans les [hypothèses](../../elicitation/hypotheses.md) ;
- une phrase à la voix passive cache souvent son acteur (« la copie est supprimée » : par qui ?). Chaque fiche les relève.

Tous les « non dit » n'appellent pas un choix. Six sont des grandeurs que personne ne connaît à l'avance : le nombre de liens déjà diffusés (fiche 03), le temps d'une vérification (05) et d'un remplacement (06), la durée d'une panne (08), le nombre de liens signalés dans une copie anglaise (10), le délai d'un moteur de recherche (19, 20). Ceux-là n'ont pas d'hypothèse : ils se mesureront à la recette ou à l'usage.

La troisième colonne, mise bout à bout, donne [objets.md](../objets.md).

## Les fiches

| Fiche | Scénario | « Non dit » dans le tableau | Points repris | Hypothèses concernées |
| --- | --- | ---: | ---: | --- |
| [01](01.md) | Lire un cours sans JavaScript | 3 | 4 | H08, H48, H49, H108 |
| [02](02.md) | Lire une note illustrée sans JavaScript | 2 | 3 | H04, H05, H50, H133 |
| [03](03.md) | Ouvrir un ancien lien vers le lecteur de notes | 1 | 3 | H51, H103, H128 |
| [04](04.md) | Retenir la copie d'un cours | 3 | 4 | H08, H40, H42, H52, H105 |
| [05](05.md) | Lire une copie identique à l'original | 1 | 3 | H53, H145, H146 |
| [06](06.md) | Lire une note modifiée depuis sa copie | 1 | 6 | H54, H99, H130, H143, H145 |
| [07](07.md) | Lire une copie quand GitHub ne répond pas | 0 | 2 | H55 |
| [08](08.md) | Ouvrir la copie d'une note retirée entre-temps | 1 | 4 | H16, H20, H110 |
| [09](09.md) | Lire un cours en anglais | 0 | 4 | H53, H56, H57, H79, H130, H145, H146 |
| [10](10.md) | Suivre un lien vers une note non traduite | 1 | 3 | H58, H68, H128 |
| [11](11.md) | Lire une traduction en retard sur sa note source | 1 | 3 | H59 |
| [12](12.md) | Publier des notes et mettre à jour leurs copies | 1 | 6 | H25, H60, H61, H62, H107, H111, H112 |
| [13](13.md) | Reprendre une mise à jour des copies qui a échoué | 0 | 8 | H63, H94, H95, H107, H114, H116, H120, H125 |
| [14](14.md) | Refuser une note qui n'est pas publique | 0 | 5 | H64, H81, H94, H109, H126, H127, H140 |
| [15](15.md) | Changer la présentation des copies | 0 | 4 | H65, H106, H116, H119, H122 |
| [16](16.md) | Retirer une note du domaine public | 0 | 5 | H87, H96, H128, H134 |
| [17](17.md) | Renommer une note déjà copiée | 1 | 2 | H66, H67 |
| [18](18.md) | Livrer la traduction d'un cours | 0 | 4 | H24, H68, H102, H141 |
| [19](19.md) | Mettre les copies froides en service | 3 | 12 | H41, H96, H104, H106, H113, H116, H117, H122, H125, H126, H127, H137, H140 |
| [20](20.md) | Constater quelle adresse un moteur de recherche a retenue | 3 | 3 | H44, H92 |
| [21](21.md) | Arrêter une mise à jour qui supprimerait trop de copies | 1 | 4 | H16, H72 |
| [22](22.md) | Écarter une traduction dont l'en-tête ne se lit pas | 1 | 4 | H63, H81, H94, H98, H102 |
| [23](23.md) | Lire une note qui n'a pas encore sa copie | 2 | 4 | H128, H143 |

Les deux colonnes de nombres sont recomptées dans les fiches par `make verifier`, depuis le 17 décembre 2026 : tenues à la main, elles étaient fausses pour deux fiches (11 et 22) dès le premier enregistrement. La dernière colonne n'est pas contrôlée : c'est l'auteur qui dit quelles hypothèses une fiche concerne.

## Ce que les fiches ont fait changer

- **22 hypothèses nouvelles**, de H47 à H68, rangées dans la section I des hypothèses.
- **Trois fiches de plus**, 20 à 22, pour les trois scénarios d'échec que la contre-lecture a fait ajouter.
- **Le texte d'un bandeau.** La fiche 08 demandait qui avait retiré la note, et comment la page le savait. Réponse : elle ne le sait pas. Quand une note n'est plus à sa place dans le dépôt public, la page ne peut pas distinguer un retrait d'un renommage. Le bandeau dit donc « retirée ou renommée » ; le scénario 8 et l'hypothèse H16 ont été repris.
- **Une ligne du compte rendu.** La fiche 11 demandait combien de traductions étaient en retard : personne ne le disait à l'auteur. Le compte rendu les compte désormais (hypothèse H61).
- **Une dépendance cachée.** La fiche 07 a relevé que « mettre le code en couleurs ne dépend pas de GitHub » est vrai, mais que cela dépend d'un autre tiers. La décision D09 en tient compte.
- **Six points de plus, le 17 décembre 2026.** La contre-lecture d'un autre modèle a fait reprendre seize scénarios, et douze fiches avec eux. Six « non dit » que les fiches n'avaient pas relevés y sont entrés : si le lecteur de notes interroge GitHub avant de suivre un ancien lien (fiche 03, hypothèse H103), ce qui a changé pendant une panne (13, H95), ce que devient une copie qui montrait une note refusée (14, H94), quand un retrait est effectif (16, H96), comment se reconnaît la note source d'une traduction (18, H102), ce que devient une traduction qui se trompe de note source (22, H102 et H98).
- **Dix points de plus, le 18 décembre 2026.** La contre-lecture de la reprise a fait reprendre huit scénarios, et dix fiches avec eux. Les deux plus lourds étaient cachés derrière un sujet qui semblait dit : « il envoie » (fiches 15 et 19). Qui envoie était dit ; ce qui avait pu changer entre la relecture et l'envoi ne l'était pas (hypothèse H106). Les autres : une commande qui en croise une autre (12 et 13, H107), un lien vers une partie qui n'existe pas (01, H108), deux parties de même titre (06, H99), la copie anglaise d'une note retirée (08, H110), les pages qui menaient à une copie supprimée (14, H109), l'anglais du premier jour (19, H104), ce que compte l'arrêt (21, H72).
- **Sept points de plus, le 19 décembre 2026.** Cinq après la troisième contre-lecture : le délai pendant lequel une liste gardée confirme encore (fiche 08, hypothèse H20), d'où l'on publie (12, H111 et H112), un envoi sans réponse et une commande interrompue (13, H95 et H114), ce qui a pu changer après le premier envoi (19, H113). Deux après la quatrième, dans la fiche 19 : ce que vaut le dernier constat avant la soumission (H96), et ce que veut dire l'absence de périmètre après la mise en service (H117). Deux points existants ont été repris avec elle : l'envoi sans réponse, qui est en suspens (13, H116), et la confirmation, dont la liste se lit (21, H72).
- **Trois points de plus, le 20 décembre 2026**, après la cinquième contre-lecture : la publication des notes, acquise ou non, quand c'est leur envoi qui reste sans réponse (fiche 13, hypothèse H120) ; l'envoi de l'auteur qui n'aboutit pas (15, H106, H116 et H119) ; le premier envoi, s'il n'aboutit pas (19, H116). Un point existant a été repris avec eux : seule une relecture de la branche ferme un envoi (13, H116). Cette ligne a été écrite le 21 : la reprise du 20 avait mis l'index à jour, pas cette liste.
- **Aucun point de plus, le 21 décembre 2026**, après la sixième : quatre points existants ont été repris. Un envoi n'est dit sans suite que si l'état relu descend de celui d'où il est parti, et la mise à jour des copies ne ferme un envoi des notes que sur une preuve (13, H116 et H120) ; l'exemplaire de Michaël qui a changé pendant l'envoi (15 et 19, H106).
- **Un point de plus, le 22 décembre 2026**, après la septième : une lecture en retard du dépôt public, que le poste ne croit pas (fiche 13, hypothèse H125). Trois points existants ont été repris : la preuve du départ d'un envoi passe avant ce que la branche montre (13, H116) ; et l'exemplaire de Michaël, dont la commande constate après coup qu'il a changé pendant qu'elle y écrivait, et qu'il ne met à jour que lorsque rien n'y est préparé hors des copies (15 et 19, H106 et H122).
- **Aucun point de plus, le même jour**, après la huitième : cinq points existants ont été repris. L'étape 8 de la mise en service est une publication, parce que le poste ne croit, du dépôt public, que ce qu'il y a publié (19, H125) ; une lecture que le poste ne croit pas n'est plus seulement une lecture en retard, et tant qu'un envoi des notes attend sa réponse aucune copie ne change (13, H120 et H125) ; et Michaël met son exemplaire à jour par une fusion (15 et 19, H122).
- **Trois points de plus, le même jour**, après ses sept autres réponses : ce que dit le bandeau d'une note remplacée, dont il a donné le texte (fiche 06, hypothèse H130) ; et ce que fait la page introuvable quand JavaScript fonctionne, pour une note sans traduction et pour une note retirée (fiches 10 et 16, H128). Un point existant a été repris : que le texte d'un diagramme suffise sans JavaScript n'est plus à trancher (fiche 02, hypothèses H04 et H133).
- **Deux points de plus, le 22 décembre 2026**, après la réponse du porteur du projet sur les brouillons : le brouillon, que le scénario 14 dit refusé comme une note qui n'est pas déclarée publique, et qu'aucune étape ne joue (fiche 14, hypothèses H126 et H127) ; et ce qui se passe s'il en reste un le jour de la mise en service (19, H127). La fiche 14 dit aussi que la note porte son statut, en plus de ses deux propriétés de publication.
- **Aucun point de plus, le même jour**, après sa réponse sur la note sensible : trois points existants ont été repris. L'historique du dépôt du site, où le texte d'une copie supprimée reste lisible, et que la chaîne de publication n'efface pas (fiche 16, hypothèses H87 et H134) ; et le brouillon, qui se reconnaît à son dossier et non plus à son statut (14 et 19, H126 et H127). La fiche 14 ne dit plus que la note porte son statut : le garde-fou lit les dossiers par lesquels passe son chemin.
- **Aucun point de plus, le 23 décembre 2026**, après la neuvième contre-lecture : trois points existants ont été repris. L'historique : pour une note publiée par erreur, plus rien n'est supposé accepté, et le scénario ne dit plus ce que la chaîne de publication fait de l'historique du dépôt public (fiche 16, hypothèses H87 et H134). Et le brouillon, le jour de la mise en service : un prérequis de plus, la confirmation de ce qui en fait un (19, H126). Et la liste gardée : la limite de cinq minutes est proposée, non acceptée (08, H20). La fiche 08 dit aussi, à la question « Comment ? », que plus rien dans la page ne nomme la note masquée.
- **Aucun point de plus, le même jour**, après la dixième : un point existant a été repris. Le brouillon, le jour de la mise en service : le scénario ne joue qu'une des deux réponses que Michaël peut donner sur ce qui en fait un, et son commentaire dit maintenant ce que l'autre change, sans qu'aucune étape le joue (fiche 19, hypothèse H126).
- **Un point de plus, le même jour**, après quinze réponses de plus du porteur du projet : deux notes qui donnent la même adresse le jour de la mise en service (fiche 19, hypothèse H137). Le prérequis du scénario ne demande plus à Michaël de renommer une note, ni de lui déclarer une exception (réponse Q21). Deux fiches ont été reprises sans point nouveau, pour le texte court du bandeau, qui ne dit plus « à jour » mais « conforme » (07 et 11, hypothèse H138, réponse Q23).
- **Aucun point de plus, le 24 décembre 2026**, après la onzième contre-lecture et ce que le porteur du projet a dit de ses statuts : un point existant a été repris. Le brouillon, le jour de la mise en service : les deux notes de l'analyse de Kunereti qui donnent la même adresse portaient ce statut le 19 décembre 2026 ; depuis la publication du 24, plus aucune note du dépôt public ne le porte, et les deux réponses que Michaël peut donner sur ce qui fait un brouillon donnent les mêmes copies froides (fiche 19, hypothèse H126).
- **Aucun point de plus, le même jour**, après cinq réponses de plus du porteur du projet : sept points existants ont été repris. D'où l'on publie : de plusieurs postes, sans verrou commun (fiche 12, hypothèse H112, réponse Q32). Une commande interrompue, et la publication des notes, acquise ou non : la chaîne de publication ne note pas ses envois, et la mise à jour des copies n'en suit aucun (13, H114 et H120, réponse Q33). Le brouillon : c'est son statut qui le fait, et celui que l'auteur publie a sa copie froide (14 et 19, H126 et H140, réponse Q35) ; le prérequis du scénario 19 qui attendait cette réponse est retiré. Et Michaël met lui-même son exemplaire à jour, avec Git (15 et 19, H122, réponse Q34).
- **Un point de plus, le 25 décembre 2026**, après la douzième contre-lecture : d'où part la traduction que le scénario 18 livre. Il joue une traduction qui part de ce que le poste a publié en dernier, et rien ne disait ce qui se passe sinon : elle est publiée, les copies ne suivent pas, et la commande dit de publier d'abord (fiche 18, hypothèse H141 ; question 49 du [besoin](../../elicitation/besoin.md)). Un point existant a été repris. D'où l'on publie : que chaque publication soit menée à son terme avant la suivante est une supposition de l'analyse, que la réponse Q32 ne dit pas (fiche 12, hypothèse H112 ; question 46).
- **Cinq points de plus, le soir du 25 décembre 2026**, après la réponse du porteur du projet à la question 30. Ce qu'est une note prête, pour celle qui remplace une copie (fiche 06, hypothèse H143, réponse Q36). Et les quatre points de la fiche 23, écrite avec le scénario que cette réponse a fait ajouter : l'adresse du lecteur de notes, gardée ; GitHub qui ne répond pas ; la note hors périmètre ; l'ordre de l'affichage (H128, H143). Un point existant a été repris : le temps du remplacement, qui compte maintenant celui des tracés (06, H143).
- **Aucun point de plus, le 26 décembre 2026**, après la réponse du porteur du projet à la question 51 : trois points existants ont été repris. Ce qu'est une note prête : le texte, les passages inclus et les formules, et non plus les tracés (fiche 06, hypothèse H143, réponse Q37). Le temps du remplacement, qui ne compte plus celui des tracés, et dont la borne est acceptée (06, H143). Et l'ordre de l'affichage d'une note sans copie, que la réponse confirme (23, H143). La fiche 06 suit le scénario, qui a une étape de plus : le code en couleurs et les diagrammes viennent après le remplacement.
- **Aucun point de plus, le même jour**, après ses réponses aux questions 31 à 33 : dans deux fiches, un point en remplace un autre, et quatre sont repris. Dans les fiches 05 et 09, l'heure de la vérification, que le bandeau ne donne plus, laisse sa place aux deux dates qu'il donne maintenant, sans que le scénario dise où la page les prend (hypothèse H145, réponse Q40). Le dessin, que le porteur du projet garde tracé à l'avance (fiche 02, hypothèse H133, réponse Q38). Ce que dit le bandeau d'une note remplacée, dont les premiers mots changent (06, H130 et H145, réponse Q39). Et le mot « conforme », que le bandeau n'écrit plus : les fiches 07 et 11 disent la copie identique à l'original.
- **Deux points reviennent, l'après-midi du même jour**, après sa réponse à la question 54 : l'heure de la vérification, que le bandeau d'une copie identique à l'original donne de nouveau (fiches 05 et 09, hypothèse H53, réponse Q41). Les deux dates qui avaient pris sa place y restent, à côté d'elle (hypothèses H145 et H146). Cinq fiches sont reprises sans point nouveau, pour la phrase qui donne la source de la note, écrite désormais dans chaque texte du bandeau, et pour ce que la réponse confirme : 01, 04, 06, 07 et 11.

## Limite

Ces fiches ont été écrites par l'agent qui a écrit les scénarios. Un auteur qui se relit retrouve ce qu'il a voulu dire, pas ce qu'il a écrit : c'est le rôle de la [contre-lecture](../../contre-lecture/README.md) d'y remédier. Elle a eu lieu : cinq fiches ont été reprises (02, 04, 11, 15, 18). Celle d'un autre modèle, le 17 décembre 2026, en a fait reprendre douze (03, 04, 11 à 14, 16, 18 à 22). Sa contre-lecture de la reprise, traitée le 18, en a fait reprendre dix : 01, 06, 08, 12 à 16, 19 et 21. La troisième, traitée le 19, cinq : 08, 12, 13, 19 et 21. La quatrième, le même jour, trois : 13, 19 et 21. La cinquième, traitée le 20, trois : 13, 15 et 19. La sixième, traitée le 21, les trois mêmes. La septième, traitée le 22, les trois mêmes encore. La huitième, traitée le même jour, les trois mêmes toujours. La neuvième, traitée le 23, trois : 08, 16 et 19. La dixième, traitée le même jour, une seule : la 19. Les quinze réponses du porteur du projet, traitées le même jour encore, trois : 07, 11 et 19. La onzième contre-lecture, traitée le 24, une seule : la 19. Les cinq réponses du même jour, cinq : 12 à 15, et 19. La douzième contre-lecture, traitée le 25, deux : 12 et 18. La réponse du porteur du projet à la question 30, traitée dans la nuit du 25 au 26, une : la 06 ; la fiche 23 a été écrite avec son scénario. Ni l'une ni l'autre n'a été contre-lue.
