---
titre: "CF Contre-lecture : rapport sur la méthode, la recette et les programmes"
type: contre-lecture
statut: brouillon
auteurs:
  - "Claude (agent contre-lecteur, en lecture seule)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-16
metadata_verifiees: false
---
# Rapport du contre-lecteur : la méthode, la recette, les lots, les programmes

> [!NOTE]
> Ce rapport est reproduit tel que le contre-lecteur l'a rendu, le 16 décembre 2026. Il décrit la spécification **dans l'état où elle était ce jour-là à 17 h 44** : les numéros de ligne, plusieurs noms de fichiers et beaucoup de nombres ne sont plus ceux d'aujourd'hui. Ce qui a été fait de chacune de ses 30 remarques est dans [README.md](README.md).

## Ce qui a été changé dans cette copie

Le texte du rapport n'a pas été retouché. Seuls ont changé :

- les chemins, dans la demande comme dans le rapport. Le contre-lecteur citait chaque fichier par son chemin complet sur le poste de l'auteur. Ils sont ramenés à des chemins qui partent de `docs/fr/` ; ceux qui commencent par `docs/`, `js/`, `notes.html` ou `index.html` partent de la racine du dépôt du site ;
- les liens. Ceux que le rapport cite entre guillemets sont ceux des fichiers qu'il a lus : depuis ce dossier, ils ne mènent nulle part ;
- le titre du rapport, écrit en gras au lieu d'être un titre ;
- une expression de programme citée à la remarque 26. Elle contenait la suite de caractères que ce contrôle interdit dans `docs/` : elle est remplacée par des points de suspension.

## La demande faite au contre-lecteur

```text
Tu es un CONTRE-LECTEUR HOSTILE, en LECTURE SEULE. Tu n'as pas assisté à la conversation qui a produit ces
fichiers, et c'est voulu : tu juges ce qui est écrit, pas ce qu'on voulait dire. Tu ne modifies AUCUN fichier.
Tu ne lances PAS make et tu n'exécutes PAS les scripts de docs/scripts/ (ils écrivent des fichiers) : tu les
lis. Tu n'appelles aucun service extérieur. Tu rends une liste ; tu ne corriges rien.

Contexte : le dépôt du site est un site web. Le dossier docs/ contient une spécification en
français (docs/fr/), écrite par un autre agent, pour un projet de « copies froides » de notes Markdown, plus
des programmes de contrôle (docs/Makefile, docs/scripts/). Le porteur du projet a demandé que cette
spécification suive SA méthode, décrite dans neuf notes : (le dossier des notes de méthode) (fichiers « MU26
00 … » à « MU26 08 … »). Lis ces neuf notes d'abord, en entier : elles sont la référence.

Ton périmètre :
- les neuf notes de méthode (lecture seule) ;
- docs/fr/README.md, recette.md, lots.md, mise-en-place.md ;
- docs/Makefile et docs/scripts/ (suivi_glossaire.py, crud.py, croquis_svg.js, verifier.py) ;
- docs/fr/analyse/analyse.md, controles.md, suivi.md, crud.md, objets.md, glossaire.md ;
- docs/fr/analyse/scenarios/ (19 fichiers) ; docs/fr/analyse/qqoqcp/README.md et deux ou trois fiches au choix
; docs/fr/analyse/croquis/README.md ;
- docs/fr/elicitation/ (journal.md, besoin.md, hypotheses.md) et docs/fr/brief.md.

Ce que tu cherches :
1. CONFORMITÉ À LA MÉTHODE. Pour chaque étape et chaque règle des notes MU26 (chaîne des livrables, gabarit
d'un scénario, format d'une entrée de glossaire et ses trois listes, tableau de suivi fabriqué par un
programme et vérifié à la main sur trois termes, QQOQCP, champ crud dans l'en-tête, « pas d'étape, pas de
lettre », description d'un écran avant son dessin, tableau croquis × scénarios, hypothèses numérotées, un
auteur et un contre-lecteur, fichier de consignes, permissions, messages d'enregistrement) : ce que la méthode
exige et que la spécification ne fait pas, fait autrement sans le dire, ou fait en apparence seulement. Cite
la note de méthode et le fichier de la spécification.
2. RECETTE. Pour chaque scénario, les étapes qu'aucun essai de recette.md ne constate. Pour chaque essai, ce
qu'un programme faux pourrait faire tout en le faisant passer. Un essai impossible à jouer tel qu'il est
écrit.
3. LOTS. Un scénario qui n'est dans aucun lot ou dans deux ; un lot qui dépend d'un lot placé après lui ; un
lot que l'on ne peut pas montrer ; une affirmation d'ordre (« le lot 6 ne vient pas avant le lot 5 ») que le
tableau contredit.
4. PROGRAMMES. En lisant le code : un cas où suivi_glossaire.py, crud.py, croquis_svg.js ou verifier.py
conclurait « tout va bien » à tort (faux négatif), ou planterait ; une vérification annoncée dans la
documentation que le code ne fait pas.
5. NOMBRES. Compte toi-même (avec des commandes en lecture seule : ls, wc, grep) et compare à ce qu'annoncent
README.md, analyse.md, controles.md, qqoqcp/README.md, croquis/README.md, hypotheses.md : nombre de scénarios,
de termes du glossaire, d'objets, d'hypothèses, d'hypothèses marquées d'une étoile, de fiches, de décisions,
de croquis, de « non dit ». Signale tout écart.
6. LISIBILITÉ. Un passage qu'un lecteur qui découvre le projet ne peut pas comprendre sans avoir lu autre
chose ; un terme technique employé dans un scénario alors que la méthode demande des scénarios lisibles par un
non-informaticien.

Format de ta réponse (en français) : une liste numérotée, de la trouvaille la plus grave à la moins grave, 30
au plus. Pour chacune : gravité (bloquant, important, mineur) ; fichier et numéro de ligne ; citation exacte ;
ce qui ne va pas, en une à trois phrases ; la catégorie (1 à 6). Ne propose pas de correction rédigée. Termine
par « Ce que je n'ai pas pu vérifier » et « Ce qui m'a paru solide » (trois lignes au plus). Une trouvaille
sans citation exacte ne vaut rien. N'invente pas de problème pour remplir la liste.
```

## Le rapport, tel qu'il a été rendu

**Contre-lecture hostile de la spécification « copies froides »**

Lecture seule : aucun fichier modifié, ni `make` ni les programmes de `docs/scripts/` lancés, aucun service extérieur appelé. Les recomptes sont faits avec mon propre code. Les citations et numéros de ligne correspondent aux fichiers dans leur état depuis 17 h 44, dernière modification.

## Trouvailles, de la plus grave à la moins grave

1. **Bloquant, cat. 2. L'essai de la fuite ne joue pas la fuite.**
   - `recette.md:41` : « Une note `cours/Privée.md` apparaît avec `confidentialite: interne`. »
   - `recette.md:80` : « Aucune copie de la note. »
   - `analyse/scenarios/14-le-generateur-refuse-une-note.md:42` : « Le site porte une copie froide de cette note, faite quand elle était publique. »
   - La note de l'essai est nouvelle, donc il n'y a aucune copie à supprimer ; le scénario 14 porte pourtant sur la copie déjà en ligne (étape 4, l.48), et la recette dit elle-même vouloir « en rendre une privée » (l.20). Un programme qui laisse en ligne la copie d'une note devenue non publique passe R14 et T5. Ne sont essayés ni la seconde propriété du garde-fou, ni la traduction dont la note source n'est pas publique (l.69), ni l'étape 5.

2. **Important, cat. 2. Trois essais « lancent la publication » sans coffre d'essai.**
   - `recette.md:20` : « On fabrique donc un petit dépôt public d'essai, et un dépôt de site d'essai. »
   - `recette.md:78` : « Lancer la publication avec envoi »
   - `analyse/scenarios/12-michael-publie.md:56` : « Michaël tape `make publier POUSSER=1` dans son coffre. »
   - La publication part du coffre et reconstruit le dépôt public ; le dépôt public d'essai est fabriqué à la main, sans coffre. Rien ne dit ce qu'est « la publication » sur les dépôts d'essai ni comment la chaîne les vise. R12, R13 (« Les notes sont publiées. », l.79) et R16 ne peuvent pas être joués tels qu'ils sont écrits.

3. **Important, cat. 2. Des essais demandent ce que le dépôt d'essai ne contient pas.**
   - `recette.md:20` : « Chaque fichier y est là pour une raison. »
   - `recette.md:67` : « ouvrir le sommaire des cours, puis « Alpha » ; suivre le lien vers « Bêta », le lien hors périmètre, le lien du bandeau »
   - `recette.md:76` : « Dans la copie anglaise de « Zêta », suivre un lien vers une note non traduite »
   - `recette.md:82` : « État 1, où « Zêta » a déjà été renommée une fois »
   - Le tableau met le lien hors périmètre dans Delta (l.27), pas dans Alpha. Il ne donne à Zêta (l.31) ni lien, ni image, ni note qui la cite. L'état « déjà renommée une fois » n'est pas parmi les quatre états.

4. **Important, cat. 2. Rien ne fixe le jour de l'essai : la règle des dates ne peut pas être constatée.**
   - `recette.md:35` : « Quatre états du dépôt d'essai, que l'on enchaîne : »
   - `recette.md:78` : « Seules les copies touchées sont réécrites ; les autres gardent leur date. »
   - `recette.md:81` : « toutes les copies refaites, à la date du jour ; seuls le pied de page et la date ont changé »
   - Joué le même jour, un programme qui redate toutes les copies à chaque passage produit des fichiers identiques et passe R12 et T2 (l.51). R15, lui, attend un changement de date qu'un programme juste ne produit pas ce jour-là. R12 ne nomme pas les copies « touchées » : oublier Delta, qui inclut Alpha, ne se voit pas.

5. **Important, cat. 6. La date de copie a deux lectures selon le scénario.**
   - `analyse/scenarios/19-michael-met-en-service.md:53` : « Nous sommes le 1er décembre 2026. » (et l.61 : « Il crée les 164 copies froides »)
   - `analyse/scenarios/12-michael-publie.md:61` : « Il écrit les 7 copies, avec pour date de copie le 6 décembre 2026. Il ne touche pas aux 159 autres : elles gardent leur date. »
   - `analyse/scenarios/01-ines-lit-un-cours.md:42` : « **Copie du 6 décembre 2026.** Cette page est une copie de la note « Docker » » (l.43 : « modifiée le 31 août 2026 »)
   - `analyse/scenarios/13-la-mise-a-jour-echoue.md:41` : « Les copies froides du site datent de la mise à jour du 6 décembre (scénario 12). »
   - Docker était public en novembre (scénario 3, l.33) et n'a pas changé (scénario 5, l.32). Selon le scénario 12 et le glossaire (l.111), sa copie date donc du 1er décembre, pas du 6. Les scénarios 1, 4, 5, 6 et 13 affichent la date de la dernière mise à jour, alors que la règle veut celle de la dernière écriture.

6. **Important, cat. 3. Des lots annoncent des essais qui dépendent d'un lot postérieur.**
   - `lots.md:25` : `| 1, 2, 14, 15 | R01, R02, R14, R15, T2 à T6, T8, T9, T10 |`
   - `lots.md:29` : « La mise à jour enchaînée à la publication ; le compte rendu ; l'échec et la reprise ; le retrait | 12, 13, 16 | R12, R13, R16 | »
   - `lots.md:16` : « Chaque lot est petit, se termine par quelque chose que l'on peut montrer, et dit quels essais de la [recette](recette.md) il fait passer. »
   - R14 et T6 constatent le compte rendu (et R14 l'envoi), livrés au lot 7 ; T4 constate les déclarations du lot 4 ; le scénario 15 lit deux fois le compte rendu. R16 supprime une copie anglaise et un sommaire anglais, livrés au lot 8 (l.30). Les lots 0 et 2 ne citent aucun essai (l.22, l.24), et le lot 0 n'a pas de ligne de démonstration.

7. **Important, cat. 3. Les affirmations d'ordre contredisent le tableau.**
   - `lots.md:39` : « **L'anglais en dernier** »
   - `lots.md:40` : « **La mise en service peut se faire après le lot 7**, sans attendre le lot 8. »
   - `lots.md:38` : « Tant que la page ne sait pas se remplacer, conduire les visiteurs du lecteur vers les copies leur ferait perdre la note du jour qu'ils lisent aujourd'hui. »
   - `analyse/scenarios/19-michael-met-en-service.md:55` : « Le site n'a ni plan du site, ni consignes aux robots, ni page introuvable. »
   - Le tableau range la mise en service (lot 9) après l'anglais (lot 8), contre ces deux phrases. Le lot 4 livre « plan du site, consignes aux robots, page introuvable, liens de la page d'accueil » (l.26). S'il n'est pas en ligne, la ligne 37 est fausse ; s'il l'est, le prérequis du scénario 19 tombe et la page d'accueil conduit aux copies avant le lot 5, ce que la ligne 38 refuse au lot 6.

8. **Important, cat. 1. La contre-lecture est annoncée comme faite ; son rapport est vide.**
   - `mise-en-place.md:130` : « Une première contre-lecture a été faite par un second agent de la même famille : son rapport et ses limites sont dans [contre-lecture/](contre-lecture/README.md). »
   - `contre-lecture/README.md:14` : « (en cours) »
   - Le README promet aussi « Le rapport d'un contre-lecteur, et ce qui en a été fait » (`README.md:62`). `controles.md` (l.93) et `qqoqcp/README.md` (l.60) renvoient à ce fichier vide pour couvrir leurs propres limites.

9. **Important, cat. 1. La définition de « Mise à jour des copies » ne vaut que pour un scénario.**
   - `analyse/glossaire.md:161` : « Dernière étape de la publication. Elle crée les copies froides qui manquent, refait celles qui ont changé, supprime les copies orphelines, refait les sommaires et le plan du site, puis envoie le tout au dépôt du site. »
   - `analyse/scenarios/13-la-mise-a-jour-echoue.md:52` : « Cette commande ne publie rien : elle ne fait que la mise à jour des copies »
   - `analyse/scenarios/19-michael-met-en-service.md:43` : « lance la première mise à jour des copies dans son exemplaire du dépôt du site, relit le résultat avant de l'envoyer »
   - Les scénarios 13, 15 (« Rien n'a été envoyé. », l.49) et 19 emploient le terme pour une opération qui n'est pas une étape de la publication, ou qui n'envoie rien. Le terme central du projet n'a pas de sens stable.

10. **Important, cat. 1. Le journal propose des solutions tout en disant le contraire.**
    - `elicitation/journal.md:20` : « aucune solution n'est proposée dans ce journal »
    - `elicitation/journal.md:83` : « Réponses proposées et écartées, pour mémoire : »
    - `elicitation/journal.md:85` : « - Q1 : une commande à part, lancée quand l'auteur le décide ; une tâche automatique chez GitHub. »
    - Les six réponses sont des options rédigées par l'agent, et ce sont des solutions ; la méthode dit « Ne propose aucune solution » (MU26 03). Ce que le README compte comme `| Décidé par le porteur du projet | 6 réponses |` (l.68) est un choix entre des propositions de l'agent.

11. **Important, cat. 1. L'élicitation s'arrête avant son critère, et besoin.md dit plus que le journal.**
    - `elicitation/journal.md:107` : « Aucune question n'a été posée sur ces points, parce qu'un choix par défaut raisonnable existait. »
    - `elicitation/besoin.md:73` : « 1. **Les brouillons.** 56 des 59 notes de `projets/` ont le statut « brouillon ». »
    - `elicitation/besoin.md:45` : « Le brief ne le dit pas, et la question n'a pas été posée. Les critères ci-dessous sont une proposition (hypothèse H44). »
    - La question que besoin.md classe première « de la plus structurante à la moins structurante » (l.71) n'a jamais été posée. Les critères de réussite et plusieurs chiffres ne viennent pas du journal, contre la ligne 14 (« Rien n'y figure qui ne soit dans le journal »).

12. **Important, cat. 1. Les « trois termes vérifiés à la main » l'ont été par l'agent, sur les termes les plus sûrs, et sont périmés.**
    - `analyse/controles.md:51` : « trois termes ont été recomptés autrement : en lisant chaque occurrence (`python3 scripts/suivi_glossaire.py fr --detail "Terme"`), puis par une recherche indépendante »
    - `analyse/controles.md:55` : `| Page relais | 8 (scénario 17) | 9 |`
    - `analyse/suivi.md:51` : `| Page relais | 10 | 2 | 16, 17 |`
    - `analyse/suivi.md:23` : `| Projet | 12 | 7 | 03, 08, 10, 12, 14, 16, 18 |`
    - La méthode fait vérifier par l'humain ; ici c'est l'agent, en partie avec le programme lui-même, et ses chiffres ne sont plus ceux du tableau. Les trois termes sont des groupes de mots sans double sens. Le piège que la méthode nomme est dans le tableau : le scénario 12 compte pour « Projet » à cause de « comme avant ce projet » (l.57), et le verbe de « Il copie les images » (l.62) compte pour « Copie froide ».

13. **Important, cat. 1. « Une action par anomalie » est faux, et le mot écarté par le glossaire est dans quatre scénarios.**
    - `analyse/controles.md:14` : « Il consigne, pour chaque anomalie, **une action**, y compris quand l'action est de ne rien faire. »
    - `analyse/controles.md:32` : « Liste des mots manquants : vide »
    - `analyse/suivi.md:112` : `| index | 4 | 02, 16, 17, 19 |`
    - `analyse/glossaire.md:55` : « On dit « sommaire » pour la liste, et l'on évite le mot ailleurs »
    - Le tableau fabriqué liste « index » et « renvoie » (l.113) sans action consignée ; le scénario 2 (l.47) dit « l'index des cours » pour une page qui n'est pas le sommaire des cours. « Consignes aux robots » et « Page introuvable », jamais modifiées (`crud.md`, l.53-54), n'ont pas de ligne non plus. Rien ne montre que le porteur ait coché les actions ; la méthode dit « je coche, puis tu appliques ».

14. **Important, cat. 1. Les scénarios d'échec sont facultatifs, et des règles d'échec n'existent qu'en hypothèses.**
    - `analyse/analyse.md:90` : « quand il y a lieu, un scénario où quelque chose manque, casse ou se conteste »
    - `analyse/scenarios/16-michael-retire-une-note.md:7` : `nature: "nominal"` (de même au scénario 17, l.7)
    - `elicitation/hypotheses.md:140` : « La mise à jour s'arrête, avant d'avoir rien écrit, si elle s'apprête à supprimer plus du quart des copies. L'auteur la relance en confirmant »
    - La méthode veut un scénario d'échec par cas d'utilisation ; les cas 2, 6 et 7 n'en ont pas. H72, H63 (l.131) et H54 (l.122) n'ont ni étape de scénario ni essai. H72 n'a ni ligne de compte rendu ni commande pour « confirmer ».

15. **Important, cat. 1. Des lettres CRUD manquent ou sont fausses, et la conclusion « seulement lus » ne tient pas.**
    - `analyse/controles.md:80` : `| **Dessin**, **Diagramme**, **Lien mort** : seulement lus | Ne rien faire. Ils naissent et disparaissent avec la note, dans le coffre : le logiciel ne fait que les montrer |`
    - `analyse/scenarios/14-le-generateur-refuse-une-note.md:49` : « Dans les copies froides qui citaient la note, le lien devient un lien mort. »
    - `analyse/scenarios/02-ines-lit-une-note-illustree.md:45` : « il a été tracé dans un fichier à part »
    - `analyse/scenarios/10-sarah-suit-un-lien-non-traduit.md:17` : `R: [1, 2, 6]` (l.41 : « Cette copie n'existe pas : l'hébergeur lui sert la page introuvable. »)
    - Le générateur crée des liens morts (scénarios 14 et 16) et un fichier de dessin (scénario 2) sans aucune lettre, et aucun scénario ne supprime ce fichier. Le scénario 14 n'a pas le U que le scénario 16 donne au même fait. Le scénario 10 déclare lue une copie qui n'existe pas et n'a pas de lettre pour la page introuvable.

16. **Important, cat. 4. crud.py : le contrôle « l'étape nomme l'objet » ne refuse presque rien, et le programme a trois failles.**
    - `analyse/objets.md:22` : « Se reconnaît à : copie, bandeau, fiche de la note, texte, page. »
    - `analyse/crud.md:81` : « ## Étapes citées qui ne nomment pas l'objet » (l.83 : « Aucune. »)
    - `docs/scripts/crud.py:104` : `if lettre not in LETTRES:`
    - `docs/scripts/crud.py:110` : `for n in cites:`
    - Recomptées par moi avec le seul nom de l'objet et ses variantes, 25 des 171 citations d'étapes ne le nomment pas : au scénario 2, « elle voit le dessin, tracé dans la page » (l.42) vaut lecture d'une copie froide. La ligne 104 teste une sous-chaîne (« CR » passe pour une lettre), `R: 2` sans crochets fait planter la ligne 110, et un scénario sans champ `crud` laisse la sortie à 0 (l.164). Le programme ne cherche pas l'étape qui touche un objet sans lettre.

17. **Important, cat. 4. croquis_svg.js : 55 des 205 textes ne sont comparés à rien.**
    - `docs/scripts/croquis_svg.js:41` : `if (!autour) continue;`
    - `analyse/croquis/README.md:33` : « six croquis, 205 textes, aucun débordement »
    - `docs/scripts/croquis_svg.js:26` : `if (!m) throw new Error("pas de bloc json");`
    - Un texte dont l'origine n'est dans aucun rectangle est sauté : par mon décompte, 55 textes, dont 18 phrases ou titres (11 dans le croquis 02). Le calcul ne voit que la droite et le bas, sur une largeur estimée et non sur l'image tracée. Un croquis réenregistré au format compressé arrête tout, sans nom de fichier dans le message.

18. **Important, cat. 2. R18 ne joue pas « la première traduction ».**
    - `recette.md:84` : « État 1 sans la traduction de « Zêta » » (et : « les sommaires anglais existent »)
    - `recette.md:32` : « `locale/en/cours/Alpha.md`, avec une empreinte de note source fausse »
    - `analyse/scenarios/18-le-traducteur-livre-une-traduction.md:47` : « Aucune note du périmètre n'a de traduction : le site n'a aucune copie froide anglaise. »
    - L'état de départ garde la traduction d'Alpha : une copie anglaise, le sommaire anglais des cours et le sommaire général anglais existent avant le geste. Un programme qui ne sait pas créer le premier sommaire anglais passe.

19. **Important, cat. 2. R07 n'essaie que le silence de GitHub.**
    - `recette.md:73` : « État 1 ; GitHub rendu injoignable depuis le poste »
    - `analyse/scenarios/07-karim-lit-sans-github.md:21` : « Le résultat est le même quand GitHub est en panne, ou quand il refuse de répondre à un poste qui l'a trop interrogé. »
    - Un programme qui lit un refus ou une erreur de GitHub comme « la note n'est plus là », et masque les copies sous le bandeau 5, passe R07 et R08.

20. **Important, cat. 2. Des règles et des étapes qu'aucun essai ne constate.**
    - `analyse/scenarios/06-karim-lit-une-note-modifiee.md:62` : « Une copie change aussi quand ce qu'elle inclut a changé, ou quand un de ses liens ne mène plus au même endroit : la vérification porte sur tout cela. »
    - `recette.md:26` : « Citée « Gamma » et « Troisième lettre » par Alpha : les deux liens doivent être retrouvés (H47) »
    - `analyse/scenarios/11-sarah-lit-une-traduction-en-retard.md:71` : « La copie anglaise a été refaite le 5 janvier alors que la traduction n'avait pas bougé, parce que son avis de traduction devait changer. »
    - `analyse/scenarios/08-karim-ouvre-une-note-retiree.md:41` : « Il masque le titre, la fiche de la note, la table des matières et le texte. »
    - Aucun essai n'ouvre Delta (qui inclut Alpha) à l'état 2, ni ne suit les deux liens vers gamma : l'inclusion modifiée et H47 ne sont constatés nulle part. R11 part d'une traduction déjà en retard, donc le passage de « à jour » à « en retard » n'est jamais joué ; R08 ne constate que « le texte est masqué » (recette, l.74). Les liens de la page d'accueil vers des notes (scénarios 10, étape 5 ; 19, étape 6) et le lecteur qui doit encore afficher une note hors périmètre n'ont aucun essai.

21. **Important, cat. 1. objets.md n'a pas ce que la méthode demande.**
    - `analyse/objets.md:14` : « rien n'est ajouté ici qui ne s'y trouve »
    - `analyse/scenarios/15-michael-change-la-presentation.md:46` : « Michaël reformule le pied de page des copies, dans le modèle de page du site. »
    - La méthode demande pour chaque objet « qui le crée », « les objets auxquels il renvoie », les données demandées par un seul scénario et les objets sans donnée : rien de cela n'y est. Le « modèle de page », que l'auteur modifie et que le générateur lit, n'est ni un objet ni un terme du glossaire.

22. **Important, cat. 1. « Deux écarts » : trois lignes, et les écarts de fond n'y sont pas.**
    - `mise-en-place.md:52` : « ## Deux écarts par rapport à la méthode, et pourquoi »
    - `mise-en-place.md:90` : « - Les scénarios : docs/fr/analyse/scenarios/, gabarit dans analyse.md. »
    - Le tableau a trois lignes, toutes de rangement. Manquent : l'élicitation arrêtée, les listes du glossaire tranchées par l'agent, le contre-lecteur de la même famille, les titres de scénarios qui ne sont pas à l'infinitif (`analyse.md`, l.96), aucun scénario signalé comme hésitant, et aucun enregistrement (`git status` : `?? docs/`, aucun fichier suivi, sur `main`). Le gabarit que la consigne proposée situe dans `analyse.md` n'y est pas.

23. **Important, cat. 1. L'analyse cite le coffre comme source, et dit que rien ne le lit.**
    - `elicitation/journal.md:60` : « `scripts/README.md`, `osia/traduction.py` et `schema.yaml` du coffre »
    - `analyse/glossaire.md:75` : « Rien de ce projet ne le lit : on n'en connaît que ce que la publication a rendu public. »
    - `mise-en-place.md:110` : « - Ne lis jamais le coffre privé. Tout ce dont tu as besoin est dans le »
    - Les constats C1 (l.56), C5 et C6 du journal ont des fichiers du coffre pour source. Un agent qui suit la consigne proposée ne peut pas les revérifier.

24. **Mineur, cat. 1. Des « non dit » sans hypothèse.**
    - `elicitation/hypotheses.md:111` : « Chaque « non dit » d'une fiche a reçu ici une réponse par défaut. »
    - `analyse/qqoqcp/06.md:31` : « - **Le temps du remplacement.** Non dit ; il dépend du poids de la note. »
    - `analyse/qqoqcp/03.md:24` : « Le nombre de liens déjà diffusés est **non dit** : personne ne le connaît »
    - De même aux fiches 05, 08, 10 et 19 (l.24 chacune). La fiche 16 a trois points repris et aucune hypothèse (`qqoqcp/README.md`, l.46 : « — »).

25. **Mineur, cat. 2. Des essais contredisent ou dépassent les scénarios, et l'en-tête des essais communs est faux.**
    - `analyse/scenarios/04-le-robot-retient-une-copie.md:38` : « une adresse par copie froide »
    - `recette.md:70` : « ni page relais, ni copie de dessin »
    - `recette.md:83` : « Après le second renommage, les deux anciennes adresses mènent directement à la troisième »
    - `recette.md:46` : « Ils se jouent après chaque mise à jour des copies, par programme. »
    - Le scénario 4 met toutes les copies dans le plan du site, R04 en retire celles des dessins. R17 essaie une règle dont `controles.md` (l.83) dit « un scénario est à écrire ». T1 se joue une fois, T9 et T10 sur le réel (l.59 : la copie d'un fichier du dépôt d'essai sur le site réel), et aucun fichier d'essai ne dépasse 2 Mo, donc T6 (l.55) passe sans rien signaler.

26. **Mineur, cat. 4. verifier.py contrôle moins que ce que le texte annonce.**
    - `mise-en-place.md:225` : « aucun fichier ne contient les suites de caractères réservées ; `make verifier` le contrôle »
    - `docs/scripts/verifier.py:45` : `fichiers = sorted(base.rglob("*.md"))`
    - `docs/scripts/verifier.py:31` : `ACCOLADES = re.compile(…)`
    - `elicitation/hypotheses.md:78` : `| S02, D09 |`
    - Seuls les `.md` de `fr/` sont lus, et la ligne 31 contient elle-même, dans `docs/`, une accolade suivie d'un pour-cent. Les numéros de scénarios, d'essais et de lots cités ne sont pas contrôlés : H31 « pèse sur » S02 alors que le lien hors périmètre est au scénario 1 (l.47), et H32 (l.79) omet le scénario 8.

27. **Mineur, cat. 4. suivi_glossaire.py se tait sur ce qu'il ignore ; la « langue en paramètre » ne change que le dossier.**
    - `docs/scripts/suivi_glossaire.py:53` : `v = re.search(r"Variantes : ([^.]+)\.\s*$", definition)`
    - `docs/scripts/suivi_glossaire.py:123` : `if len(mot) < 4 or mot in MOTS_VIDES or cle in courants:`
    - `mise-en-place.md:56` : « les programmes prennent la langue en paramètre »
    - `docs/scripts/crud.py:68` : `^## Étapes du scénario`
    - Une entrée mal écrite (l.49-50) ou des variantes sans point final sont ignorées sans message. Un groupe qui contient un mot courant (« modèle de page », « fichier de réglages ») n'est jamais proposé, et `--detail` sans argument plante (l.150). Titres de sections, « Variantes », « Se reconnaît à » et textes fabriqués sont en français dans le code.

28. **Mineur, cat. 5. Chiffres qui ne tombent pas juste.**
    - `elicitation/hypotheses.md:108` : « Les deux programmes de contrôle et leur `Makefile` » (`docs/Makefile:8` : « les quatre »)
    - `elicitation/journal.md:24` : « mélange cinq choses de nature différente »
    - `analyse/qqoqcp/02.md:21` : « Dans la copie froide pour seize dessins » (l.24 : « Quatorze dessins et un diagramme dans une note »)
    - `analyse/controles.md:30` : « **Ajouter cinq entrées** : Cours, Projet, Lien, Site, Envoi »
    - Il y a quatre programmes et non deux. Le tableau du journal porte six natures (désir, besoin, contrainte, solution, règle, consigne) et non cinq. Le scénario 2 a quatorze dessins, sa fiche seize ; cinq entrées sont ajoutées pour quatre mots relevés.

29. **Mineur, cat. 6. Un terme en deux sens et des mots hors glossaire.**
    - `analyse/glossaire.md:131` : « Elle ne s'oublie pas : une page relais y reste. »
    - `analyse/scenarios/16-michael-retire-une-note.md:66` : « Un visiteur ouvre l'ancienne adresse, `/note/fr/projets/lulilo/lulilo-sujet-de-stage.html`. L'hébergeur lui sert la page introuvable »
    - `analyse/analyse.md:31` : « Les scénarios n'emploient que ses mots. »
    - Au scénario 16, « l'ancienne adresse » est la dernière adresse de la copie retirée, alors que la note a aussi une ancienne adresse au sens du glossaire (l.57) ; R16 reprend le mot sans dire laquelle. « Modèle de page » (scénario 15), « fichier de réglages » et « HTTPS » (scénario 19, l.59 et l.67) n'ont pas d'entrée. La recette parle de « texte 2 » à « texte 5 » (l.71 à 75) sans dire que ces numéros sont ceux du croquis 02.

30. **Mineur, cat. 6. Scénarios 8 et 18 : une chronologie et une commande qui ne se suivent pas.**
    - `analyse/scenarios/08-karim-ouvre-une-note-retiree.md:34` : « Michaël a retiré la note « Lulilo : sujet de stage » et publié (début du scénario 16). » (l.42 : « le sommaire, qui date lui aussi du 6 décembre »)
    - `analyse/scenarios/15-michael-change-la-presentation.md:48` : « Chaque copie reçoit pour date de copie le 12 janvier 2027. »
    - `analyse/scenarios/18-le-traducteur-livre-une-traduction.md:51` : « Michaël tape `make traduire=anglais DOSSIER=cours POUSSER=1` dans son coffre. »
    - Le scénario 16 est daté du 18 janvier 2027, après le scénario 15 qui redate tout au 12 janvier : le sommaire du scénario 8 ne peut pas dater du 6 décembre. Son second prérequis renvoie au scénario 13, qui raconte une autre panne. Au scénario 18, la commande vise tout le dossier `cours` et un seul cours est traduit (l.52), sans que rien dise pourquoi.

## Ce que je n'ai pas pu vérifier

- Les mesures de l'existant (473 notes, 44 liens sur 56, 983 diagrammes, 16 dessins sur 17, poids) et tout ce qui est affirmé sur GitHub, Google, Bing et l'outil de l'hébergeur.
- Le comportement réel des quatre programmes, que j'ai lus et recomptés sans les lancer, ainsi que le rendu des six images et la justesse de l'estimation de largeur.
- `etat-des-lieux.md` et les douze fiches de `decisions/`, hors périmètre et non lus en entier ; je ne sais pas non plus si les fichiers « du coffre » cités par le journal sont aussi publics.

## Ce qui m'a paru solide

- Les comptes annoncés sont justes : 62 termes, 17 objets, 72 hypothèses sans trou dont 6 étoilées, 19 scénarios, 19 fiches, 20 « non dit », 50 points repris, 80 mots courants, 205 textes. `suivi.md` est identique à mon recomptage indépendant des 62 termes.
- Les 19 scénarios suivent le gabarit, chaque lettre CRUD cite une étape qui existe, et chaque scénario comme chaque essai R et T est dans un lot et un seul. Les nombres de copies se tiennent d'un scénario à l'autre (164, 166, 167, 168, 166).
- Les libellés que j'ai comparés sont les mêmes, mot pour mot, entre scénarios, descriptions de croquis et dessins. `controles.md` (section 4) dit lui-même ce que ses contrôles ne voient pas.
