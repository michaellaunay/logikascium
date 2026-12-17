---
titre: "CF Contre-lecture : rapport sur l'analyse"
type: contre-lecture
statut: brouillon
auteurs:
  - "Claude (agent contre-lecteur, en lecture seule)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-16
metadata_verifiees: false
---
# Rapport du contre-lecteur : l'analyse

> [!NOTE]
> Ce rapport est reproduit tel que le contre-lecteur l'a rendu, le 16 décembre 2026. Il décrit la spécification **dans l'état où elle était ce jour-là à 17 h 44** : les numéros de ligne, plusieurs noms de fichiers et beaucoup de nombres ne sont plus ceux d'aujourd'hui. Ce qui a été fait de chacune de ses 30 remarques est dans [README.md](README.md).

## Ce qui a été changé dans cette copie

Le texte du rapport n'a pas été retouché. Seuls ont changé :

- les chemins, dans la demande comme dans le rapport. Le contre-lecteur citait chaque fichier par son chemin complet sur le poste de l'auteur. Ils sont ramenés à des chemins qui partent de `docs/fr/` ; ceux qui commencent par `docs/`, `js/`, `notes.html` ou `index.html` partent de la racine du dépôt du site ;
- les liens. Ceux que le rapport cite entre guillemets sont ceux des fichiers qu'il a lus : depuis ce dossier, ils ne mènent nulle part.

## La demande faite au contre-lecteur

```text
Tu es un CONTRE-LECTEUR HOSTILE, en LECTURE SEULE. Tu n'as pas assisté à la conversation qui a produit ces
fichiers, et c'est voulu : tu juges ce qui est écrit, pas ce qu'on voulait dire. Tu ne modifies AUCUN fichier,
tu ne lances ni make ni script qui écrit, tu n'appelles aucun service extérieur. Tu rends une liste ; tu ne
corriges rien.

Contexte : le dépôt du site est un site web (GitHub Pages). Le dossier docs/fr/ contient une
spécification en français, écrite par un autre agent, pour un projet de « copies froides » : des pages HTML
fabriquées à l'avance qui donnent à lire, sans JavaScript et aux moteurs de recherche, les notes Markdown des
dossiers cours/ et projets/ d'un dépôt public de notes, en disant clairement que ce sont des copies. La
spécification suit une méthode d'analyse (brief, élicitation, glossaire, scénarios, tableau de suivi, QQOQCP,
CRUD, croquis, décisions).

Ton périmètre (lis ces fichiers EN ENTIER, pas des extraits) :
- docs/fr/brief.md
- docs/fr/elicitation/journal.md, besoin.md, hypotheses.md
- docs/fr/analyse/glossaire.md, analyse.md, objets.md, controles.md, crud.md, suivi.md
- docs/fr/analyse/scenarios/ (19 fichiers)
- docs/fr/analyse/qqoqcp/ (19 fiches et README.md)

Ce que tu cherches, dans cet ordre :
1. BESOIN CONTRE JOURNAL : une affirmation de besoin.md que le journal ne justifie pas ; deux réponses du
journal qui se contredisent ; une hypothèse de hypotheses.md qui contredit une réponse du porteur du projet
(Q1 à Q6) ou qui est en réalité une décision déguisée.
2. GLOSSAIRE : une définition qui emploie un terme précis non défini ; deux entrées qui disent la même chose ;
une entrée qui contredit le journal ; un mot employé dans deux sens dans les scénarios.
3. SCÉNARIOS ENTRE EUX : contradictions de dates, de nombres (copies créées, refaites, supprimées, inchangées
; nombre de cours, de projets), d'adresses, de textes de libellés cités entre guillemets (le même libellé doit
être identique partout) ; une étape qu'aucun acteur ne peut accomplir avec ce qu'il sait à ce moment-là ; un
prérequis jamais établi ; une étape au passif qui cache son acteur.
4. CRUD : dans l'en-tête de chaque scénario, le champ crud associe objet, lettre (C, R, U, D) et numéros
d'étapes. Signale une lettre que l'étape citée ne justifie pas, et une étape qui crée, modifie ou supprime
manifestement un objet sans que la lettre figure.
5. RÔLES HOSTILES. Tu es tour à tour : (a) un auteur étourdi qui publie une note qu'il croyait privée ; (b) un
visiteur de mauvaise foi qui veut faire passer une copie périmée pour la parole actuelle de l'auteur ; (c) un
concurrent qui veut que les moteurs de recherche retiennent autre chose que le site ; (d) un visiteur
anglophone qui ne lit pas un mot de français. Pour chaque rôle : ce que tu fais, le scénario qui le permet, le
scénario qui devrait l'empêcher et ne le fait pas.
6. TROUS : une situation plausible qu'aucun scénario ne couvre et qu'aucune hypothèse ne mentionne.

Format de ta réponse (en français) : une liste numérotée, de la trouvaille la plus grave à la moins grave, 30
au plus. Pour chacune : gravité (bloquant, important, mineur) ; fichier et numéro de ligne ; citation exacte
du passage ; ce qui ne va pas, en une ou deux phrases ; la catégorie (1 à 6). Ne propose pas de correction
rédigée. Termine par deux courtes listes : « Ce que je n'ai pas pu vérifier » et « Ce qui m'a paru solide »
(trois lignes au plus). Sois précis et vérifiable : une trouvaille sans citation exacte ne vaut rien.
N'invente pas de problème pour remplir la liste.
```

## Le rapport, tel qu'il a été rendu

Contre-lecture terminée : périmètre lu en entier, aucun fichier modifié, aucun script d'écriture lancé. Les fichiers n'ont pas changé depuis ma lecture (dernière modification à 17 h 44) et les 179 citations ci-dessous ont été revérifiées ligne à ligne.

Abréviations : « sc. NN » désigne `analyse/scenarios/NN-….md`, « fiche NN » désigne `analyse/qqoqcp/NN.md`, tous sous `docs/fr/`.

## Trouvailles

1. **Bloquant — la date de copie affichée dans les scénarios contredit la règle de date** (cat. 3)
   - `analyse/scenarios/12-michael-publie.md:61` : « Il écrit les 7 copies, avec pour date de copie le 6 décembre 2026. Il ne touche pas aux 159 autres : elles gardent leur date. »
   - sc. 01 l.42-43 : « **Copie du 6 décembre 2026.** Cette page est une copie de la note « Docker » », puis « modifiée le 31 août 2026 ». sc. 04 l.41 : « modifié le 29 août 2026 » et « elle a été copiée le 6 décembre 2026 ». sc. 19 l.53 et l.61 : « Nous sommes le 1er décembre 2026 », « Il crée les 164 copies froides ».
   - Docker et SEO n'ont pas été corrigés en décembre (une correction change la date de modification, sc. 06 l.41). Selon H17 et cette étape 6, leur copie date donc du 1er décembre, pas du 6.
   - Les scénarios 1, 4, 5, 6, 7 et le compte rendu du 13 (l.50 : « Le site montre toujours les copies du 6 décembre 2026. ») illustrent la règle inverse de celle qu'on demande au porteur de valider.

2. **Important — rôle (a), l'auteur étourdi : rien ne l'arrête, et le « second contrôle » refait le premier** (cat. 5)
   - `analyse/scenarios/14-le-generateur-refuse-une-note.md:69` : « Deux contrôles indépendants valent mieux qu'un quand l'erreur est une fuite. »
   - Ce que je fais : je laisse `confidentialite: publique` et `notes-publiques` sur une note de `projets/` que je croyais privée, puis je tape `make publier POUSSER=1`.
   - Le scénario 12 le permet : mise en ligne « dans les minutes qui suivent » (l.64), « sans relecture » (H26, hypotheses.md l.68), inscription au plan du site, et un compte rendu qui compte sans nommer (« 2 créées », l.65).
   - Le scénario 14 devrait l'empêcher : il réapplique le même garde-fou sur les deux mêmes propriétés (l.46), donc n'attrape qu'une panne de la chaîne, jamais mon erreur.
   - Le scénario 19 juge pourtant la relecture nécessaire le premier jour (l.91 : « pour que Michaël relise 164 pages nouvelles avant de les montrer »).
   - Après coup, le texte reste dans l'historique du site (sc. 16 l.87), et le masquage du scénario 8 n'opère que dans le navigateur.

3. **Important — l'alerte du scénario 14 inscrit la fuite dans l'historique public du site** (cat. 5, 3)
   - `analyse/scenarios/14-le-generateur-refuse-une-note.md:50` : « **ALERTE : 1 note non publique dans le dépôt public.** projets/Kunereti/Kunereti Budget prévisionnel.md porte `confidentialite: interne`. »
   - glossaire.md l.169 : « son message reprend le compte rendu ». Le chemin, donc le titre, de la note devenue interne part dans le message d'enregistrement du dépôt du site (confirmé par le croquis 05, hors périmètre).
   - L'alerte dit « **La note est encore lisible sur GitHub.** » mais tait que le texte de la copie supprimée (l.42 : « faite quand elle était publique ») reste dans l'historique du site. C'est « le jour où la note à retirer est sensible » du journal (l.113), et aucun scénario ne le traite.

4. **Important — rôle (b) : le bandeau le plus fréquent affirme « Note à jour » sans jour ni date de copie** (cat. 5, 1)
   - `analyse/scenarios/05-karim-lit-une-copie-identique.md:40` : « **Note à jour.** Vérifié à 15 h 32 : cette page est identique à l'original sur GitHub. »
   - Ce que je fais : j'ouvre la copie le 6, je garde l'onglet ou j'en fais une capture. Le 14 l'auteur corrige ; ma page affirme toujours « Note à jour », avec une heure (celle de mon poste, H53) et aucun jour.
   - Le scénario 5 le permet : rien ne revérifie une page restée ouverte (H55, l.123, ne parle que d'un échec). L'analyse n'a vu le problème qu'« au bout d'une heure de lecture » (analyse.md l.216).
   - Le scénario 7 devrait servir de garde (l.57 : « Le bandeau ne prétend rien ») et ne s'applique pas ici.
   - Ce texte contredit aussi la réponse Q4 (journal.md l.81 : « Bandeau en tête de page (date de la copie, lien vers l'original sur GitHub) ») et le glossaire (l.113), alors que la page affiche encore la copie. D01, hors périmètre, garde la date en pied de page ; le bandeau la perd.

5. **Important — trou : le robot qui exécute JavaScript** (cat. 6)
   - `analyse/glossaire.md:179` : « On ne suppose pas qu'il exécute JavaScript. » sc. 04 l.28 : « n'exécute pas JavaScript ».
   - Le robot de Google, seul moteur nommé par le brief, exécute JavaScript. Aucun scénario ni hypothèse ne dit ce qu'il retient alors : un bandeau portant une heure, l'état « non vérifiée » si GitHub lui refuse ses soixante questions, ou le texte masqué d'une note seulement renommée (sc. 08). Seule une phrase de D01 (hors périmètre) l'évoque.

6. **Important — rôle (c) : la copie plaide pour GitHub, et le cas d'utilisation 2 n'a aucun scénario d'échec** (cat. 5)
   - `analyse/scenarios/04-le-robot-retient-une-copie.md:65` : « c'est le moteur qui choisit laquelle des deux adresses il propose ».
   - Ce que je fais : rien, ou je republie les notes (CC BY-SA) sans bandeau.
   - Le scénario 4 le permet : chaque copie déclare qu'« elle est tirée d'un original dont l'adresse sur GitHub est donnée » (l.41), donne au robot le lien « qui mène à l'original » (l.43), et écrit que cet original fait foi.
   - Ce même scénario devrait l'empêcher : il pose le succès comme acquis à l'étape 8 et concède l'inverse en commentaire. analyse.md l.90 promet « quand il y a lieu, un scénario où quelque chose manque, casse ou se conteste » ; il n'y en a pas ici.
   - Aucune étape ne fait constater à l'auteur quelle adresse est retenue (critère de besoin.md l.53). La question « Quelle adresse doit ressortir : celle du site, ou celle de GitHub ? » (journal.md l.28) a été relevée et jamais posée.

7. **Important — rôle (d) : l'anglophone est conduit dans des impasses françaises** (cat. 5, 3)
   - `analyse/scenarios/10-sarah-suit-un-lien-non-traduit.md:37` : « elle ne propose pas de lien « English », puisqu'il n'y a pas de copie anglaise ».
   - Ce que je fais : je suis un lien « (in French) ». J'arrive sur une page entièrement française, mention de copie comprise, sans autre retour vers l'anglais que le bouton du navigateur (l.38 : « Elle revient en arrière »).
   - Le scénario 11 devrait me secourir : son remède est de lire le français (l.45), et l'avis ne dit ni quoi ni depuis quand (H59).
   - Son étape 5 (« au même endroit du cours ») est démentie par sa propre fiche (fiche 11 l.31 : « une traduction ne garde pas les titres. Supposition fragile »).
   - Sur la copie anglaise, deux phrases se disputent l'autorité (sc. 09 l.46-47) : « the note on GitHub prevails » et « The French original is the reference. »
   - Aucun scénario ne fait lire en anglais sans JavaScript (sc. 09 l.39), cas où H69 renvoie au français.

8. **Important — H16 rétablit le « retrait immédiat » que la réponse Q2 a écarté** (cat. 1)
   - `elicitation/hypotheses.md:53` : « Avec JavaScript, le retrait est ainsi respecté tout de suite. »
   - journal.md l.79 : « **À la prochaine mise à jour.** » et « Le plus simple. » ; l.86 range parmi les réponses écartées « Q2 : un retrait immédiat avec historique toléré ».
   - Le prix n'est écrit nulle part : toute note simplement renommée est masquée à tous les visiteurs avec JavaScript jusqu'à la mise à jour suivante (un jour dans le scénario 13). Ce « retrait » n'est qu'un masquage dans le navigateur (sc. 08 l.41).

9. **Important — la « note sensible retirée » est à la fois écartée, ouverte, et sans réponse par défaut** (cat. 1)
   - `elicitation/besoin.md:67` : « Effacer une note retirée de l'historique du site | Écarté par la réponse Q2 ». l.79 : « **Une note sensible retirée.** ». l.71 : « Chacune a une réponse par défaut dans [hypotheses.md](hypotheses.md) ».
   - La question 7 est la seule sans numéro d'hypothèse, et aucune des 72 hypothèses n'y répond : la ligne 71 est fausse pour elle.

10. **Important — décisions présentées comme hypothèses** (cat. 1)
    - `elicitation/hypotheses.md:68` : « La mise à jour écrit directement sur la branche que l'hébergeur sert, sans relecture ». Sa justification (« Réponse Q1 : pas de geste de plus ») cite des mots que la réponse Q1 ne contient pas.
    - Aussi l.115 (H47 : « La correction touche le lecteur actuel : elle sort du brief ») et l.107 (H45 : « Rien n'a été fait pour l'empêcher »). Le fichier pose pourtant (l.14) : « Une hypothèse n'est pas une décision ».
    - La commande `make copies` du dépôt du site n'a aucune hypothèse : analyse.md l.217 la rattache à H23, qui ne parle que de la reprise. Elle travaille dans l'exemplaire de l'auteur (sc. 15 l.47), ce que H25 exclut (l.67 : « pas dans celui où l'auteur travaille »).

11. **Important — scénario 19 : une vérification impossible à ce moment, et personne ne branche la chaîne de publication** (cat. 3)
    - `analyse/scenarios/19-michael-met-en-service.md:65` : « Il ouvre aussi un ancien lien vers le lecteur de notes, et se trouve conduit à la copie. » Cette étape précède l'étape 8 (l.66 : « Il enregistre le tout et l'envoie à GitHub. ») : le lecteur modifié et le registre ne sont pas encore en ligne.
    - l.69 : « À partir de ce jour, `make publier POUSSER=1` enchaîne sur la mise à jour des copies (scénario 12). » L'étape n'a pas d'acteur.
    - Le prérequis du scénario 12 (l.53 : « La chaîne de publication sait où se trouve le dépôt du site. ») n'est établi nulle part. besoin.md l.38 dit de cette chaîne « Rien de neuf pour elle », le glossaire (l.187) « ce projet lui ajoute une étape ».
    - l.91 annonce 164 pages relues ; l'étape 7 en ouvre trois.

12. **Important — le comportement du traducteur sur lequel reposent les scénarios 11 et 18 n'est établi nulle part** (cat. 3, 1)
    - `elicitation/journal.md:61` : « ou par chaque publication ».
    - sc. 11 l.38 : « publié sans refaire les traductions ». sc. 18 l.51-52 : la commande vise tout le dossier `cours`, et « Le traducteur automatique traduit le cours « Docker ». »
    - Si chaque publication lance le traducteur, on ne voit ni comment publier sans traduire, ni pourquoi les publications des 6 et 14 décembre ne traduisent rien. Ce que deviennent les 90 autres cours n'est dit ni par l'étape ni par le compte rendu.

13. **Important — trou : une note déplacée hors du périmètre, ou vers lui** (cat. 6)
    - `analyse/glossaire.md:119` : « Copie froide dont l'original n'existe plus dans le dépôt public ». sc. 17 l.78 : « La même mécanique vaut pour une note déplacée d'un dossier à un autre. »
    - Une note publique déplacée de `cours/` vers un dossier hors périmètre n'est ni retirée ni orpheline au sens du glossaire, et sa « nouvelle adresse » n'existe pas. Le cas est réel : le constat C13 (journal.md l.68) cite justement « un dossier déplacé ».

14. **Important — « habillage » : H65 promet qu'on ne refait rien, le scénario 15 refait tout** (cat. 2, 3)
    - `elicitation/hypotheses.md:133` : « Changer les couleurs ou les caractères ne refait aucune copie : l'habillage est dans un fichier commun à toutes ». analyse.md l.176 : « Michaël modifie l'habillage des copies et les refait toutes ».
    - Le mot, absent du glossaire comme « modèle de page » et « pied de page », désigne deux choses aux effets opposés.
    - Conséquence laissée sans hypothèse (fiche 15 l.30 : « c'est une conséquence du scénario 12, pas une règle écrite ») : une retouche du modèle redate toutes les copies à la publication suivante, sans que rien ne l'annonce.

15. **Mineur — scénario 8 : deux calendriers à la fois** (cat. 3)
    - `analyse/scenarios/08-karim-ouvre-une-note-retiree.md:42` : « qui date lui aussi du 6 décembre ».
    - Le scénario se place au « (début du scénario 16) » (l.34), soit le 18 janvier 2027 (sc. 16 l.53), après que tout a été redaté du 12 janvier (sc. 15 l.48). Il invoque de plus l'échec du « scénario 13 » (l.35), daté du 14 décembre.

16. **Mineur — plan du site : « une adresse par copie froide » contre H52** (cat. 3)
    - `analyse/scenarios/04-le-robot-retient-une-copie.md:38` : « une adresse par copie froide ». hypotheses.md l.120 : « Les copies des dessins ne figurent pas dans le plan du site. »
    - Les 16 copies de dessins sont des copies froides (sc. 19 l.54 et l.61).
    - La fiche 04 se contredit sur ce point : l.24 « Une adresse par copie froide dans le plan (2) », l.32 « Le scénario ne dit pas si elles figurent dans le plan du site. » objets.md l.116 suit le scénario.

17. **Mineur — « Langue d'affichage » : le glossaire contredit le constat C8 et le scénario 9** (cat. 2)
    - `analyse/glossaire.md:145` : « Le site ne la change jamais d'office ; le visiteur la choisit par un lien. »
    - journal.md l.63 : « à défaut c'est la langue du navigateur ». sc. 09 l.42 : « la page d'accueil prend celle du navigateur, l'anglais », puis l.72 : « Sarah choisit, par un lien » alors qu'elle n'a rien choisi. H37 (l.89) dit comme le glossaire ; objets.md l.161 dit l'inverse.

18. **Mineur — six définitions du glossaire que les scénarios démentent** (cat. 2)
    - `analyse/glossaire.md:161` : « Dernière étape de la publication. » Or sc. 13 l.52 : « Cette commande ne publie rien », et les scénarios 15 et 19 la lancent seule.
    - l.167 : « C'est la seule étape de la mise à jour des copies qui dépend du réseau ». Or sc. 12 l.58 : « se procure un exemplaire à jour du dépôt du site », et sc. 15 l.48 : « lit le dépôt public tel qu'il est sur GitHub à cet instant ».
    - l.169 : « son message reprend le compte rendu ». Or le compte rendu est écrit « quand elle se termine » (l.163) et dit si l'envoi a réussi, alors que l'enregistrement précède l'envoi (sc. 12 l.64).
    - l.199 : « ne sait pas rediriger ». Or sc. 19 l.67 : « toute adresse du site demandée en HTTP y est désormais renvoyée ».
    - l.121 : « Il y en a un par dossier et par langue », contre H33 (l.85).
    - l.131 : « Elle ne s'oublie pas : une page relais y reste. », contre sc. 16 l.63.

19. **Mineur — le tableau des synonymes range le même mot sous deux termes** (cat. 2)
    - `analyse/glossaire.md:31` : « note disponible sur GitHub, source, note d'origine | **original** ». l.45 : « note française, note d'origine, original français | **note source** ».
    - « note d'origine » vaut deux termes ; « source » en vaut trois avec la l.58 (« Pour le premier sens, on dit « le texte de la note » »).

20. **Mineur — « index », mot banni, employé dans quatre scénarios ; anomalie du suivi sans action consignée** (cat. 2)
    - `analyse/glossaire.md:55` : « On dit « sommaire » pour la liste, et l'on évite le mot ailleurs ».
    - sc. 02 l.47 (« Elle ouvre enfin l'index des cours »), sc. 16 l.60 (« refait les index »), sc. 17 l.47, sc. 19 l.56.
    - suivi.md l.112-113 liste « index » et « renvoie » comme absents du glossaire. controles.md annonce pourtant « Liste des mots manquants : vide » (l.32) et une action « pour chaque anomalie » (l.14).

21. **Mineur — deux mots à deux sens dans un même scénario, et un nombre que le scénario ne dit pas** (cat. 2, 3)
    - `analyse/scenarios/16-michael-retire-une-note.md:66` : « Un visiteur ouvre l'ancienne adresse, `/note/fr/projets/lulilo/lulilo-sujet-de-stage.html` ». C'est l'adresse que la l.57 appelle « l'actuelle ».
    - sc. 02 l.43 : « son dessin demande JavaScript ». « Dessin » y désigne le tracé d'un diagramme, alors que le terme est réservé à Excalidraw (glossaire l.97).
    - fiche 02 l.21 : « Dans la copie froide pour seize dessins », dans la colonne « Ce que dit le scénario » ; le scénario en montre quatorze (l.35) et la carte.

22. **Mineur — « Note à jour » et « Lecteur de notes » ont chacun deux sens** (cat. 2)
    - `analyse/glossaire.md:85` : « Ce que la page affiche quand elle a relu l'original sur GitHub pendant la visite. » Le bandeau du scénario 5 (l.40) le dit d'une page qui n'a rien relu, seulement comparé des empreintes.
    - l.53 : « « Lecteur de notes » désigne la page. » l.183 : « C'est aussi le programme qui, dans une copie froide, fait la vérification et le remplacement. »

23. **Mineur — la vérification « porte sur » les liens, sans que le glossaire ni les objets le permettent** (cat. 3)
    - `analyse/scenarios/06-karim-lit-une-note-modifiee.md:62` : « ou quand un de ses liens ne mène plus au même endroit : la vérification porte sur tout cela ».
    - glossaire.md l.115 ne connaît que des empreintes comparées. objets.md l.76 ne fait retenir à la copie que « sa note, ce qu'elle inclut, ses dessins ». La donnée n'apparaît que dans D01 et D06, hors périmètre.

24. **Mineur — CRUD, scénario 10 : une lecture attribuée à une copie qui n'existe pas** (cat. 4)
    - `analyse/scenarios/10-sarah-suit-un-lien-non-traduit.md:17` : « R: [1, 2, 6] » pour Copie froide. Étape 6, l.41 : « Cette copie n'existe pas : l'hébergeur lui sert la page introuvable. »
    - Le R de l'étape 6 revient à « Page introuvable », absente du champ et de la matrice (crud.md l.28). La fiche 10 (l.20) la nomme pourtant, et le scénario 16 la compte pour le même geste.

25. **Mineur — CRUD, scénario 14 : une modification sans lettre, et des liens morts que le logiciel crée** (cat. 4)
    - `analyse/scenarios/14-le-generateur-refuse-une-note.md:49` : « Dans les copies froides qui citaient la note, le lien devient un lien mort. »
    - Le champ ne porte pour Copie froide que « D: [4] » (l.19). Le U de l'étape 5 manque, alors que le scénario 16 le note pour le même geste.
    - Cette étape et sc. 16 l.64 créent un lien mort. controles.md l.80 soutient l'inverse (« le logiciel ne fait que les montrer »), et crud.md l.42 le range parmi les objets jamais créés.

26. **Mineur — CRUD : lettres que l'étape citée ne justifie pas** (cat. 4, 3)
    - `analyse/scenarios/18-le-traducteur-livre-une-traduction.md:60` : « Sur la page d'accueil affichée en anglais, le lien vers les cours vise désormais le sommaire anglais. » Codée « R: [10] » (l.34), l'étape décrit un changement, sans acteur, vrai seulement avec JavaScript (H69). La fiche 18 le relève (l.29) sans que l'étape ait changé.
    - Compte rendu : « C: [10] » au scénario 12 (l.36) pour une étape qui dit seulement « Michaël lit le compte rendu » (l.65). Même défaut aux scénarios 13, 15, 16, 17, 18 et 19 ; seul le 14 nomme qui l'écrit.

27. **Mineur — libellés : « (in French) » et « in French » ; un « mot pour mot » qui ne l'est pas** (cat. 3, 1)
    - `analyse/scenarios/10-sarah-suit-un-lien-non-traduit.md:36` : « suivi de la mention « (in French) » ». l.40 : « y porte la mention « in French » ». analyse.md l.149 et fiche 10 l.20 citent le premier lien sous la seconde forme.
    - hypotheses.md l.90 : « Réponse Q6, mot pour mot ». La réponse (journal.md l.97) porte un tiret et une minuscule, et demande « un lien vers la note française » quand H38 pose « un lien vers la copie française ».

28. **Mineur — colonne « Pèse sur » et renvois : des scénarios qui ne jouent pas la règle** (cat. 1, 3)
    - `elicitation/hypotheses.md:78` : « | S02, D09 | » pour H31, que joue le scénario 1 (analyse.md l.215). l.79 : « | S01, S10, D06 | » pour H32, que jouent les scénarios 1 et 8 (analyse.md l.210). l.139 : H71 renvoie à S03, qui ne montre pas la page d'accueil.
    - H63 (l.131) et H72 (l.140) ne sont jouées nulle part ; la fiche 13 le dit (l.29 : « Le scénario ne décrit qu'un envoi refusé. »).
    - sc. 13 l.75 : « La commande de reprise sert aussi au scénario 18 », qui ne l'emploie pas.

29. **Mineur — la page d'accueil sans JavaScript est hors périmètre, et H71 la modifie** (cat. 1)
    - `elicitation/besoin.md:62` : « La page d'accueil sans JavaScript », au tableau « Hors périmètre ». hypotheses.md l.139 : « Le message que la page d'accueil affiche sans JavaScript donne les liens vers les sommaires ».
    - Aucun scénario ne montre ce message ; l'étape 6 du scénario 19 ne corrige que des liens.

30. **Mineur — deux trous de moindre portée** (cat. 6)
    - `analyse/glossaire.md:87` : « c'est par lui qu'on reconnaît une note d'une publication à l'autre ». Deux notes portant le même identifiant (un en-tête recopié) ne sont prévues ni par un scénario ni par H11, qui ne traite que deux notes pour une même adresse.
    - sc. 11 l.38 : « La mise à jour des copies a réussi. » Si elle échoue, la copie anglaise d'une traduction dépassée affiche « **Up to date.** » (l.46) sans la phrase de retard, que seul le générateur écrit.

## Ce que je n'ai pas pu vérifier

- Les chiffres tirés de l'existant (91 et 59 notes, 17 dessins, 983 diagrammes, 44 et 103 liens, 4,1 Mo, 2,3 Mo) et le comportement réel de la chaîne de publication et du traducteur : aucun accès au dépôt public ni au coffre, aucun appel extérieur.
- Que `suivi.md` et `crud.md` sont bien ce que produiraient `make suivi` et `make crud` aujourd'hui : je n'ai lancé aucun script.
- Si la page à part du dessin de 4,1 Mo (sc. 02, étape 5) porte un bandeau. Les croquis 02, 04, 05, 06 et les décisions D01, D04 à D08, D10 n'ont été lus que pour écarter de faux positifs, pas contre-lus.

## Ce qui m'a paru solide

- Les nombres se recoupent d'un compte rendu à l'autre (164, 166, 167, 168, puis 166 copies ; 91 cours ; 59 puis 58 projets), et les adresses citées sont identiques partout.
- Les textes du bandeau et de l'avis de traduction sont identiques entre H14, H38 et les scénarios 1, 5, 6, 7, 9, 11. Les décomptes du README des fiches (20 « non dit », 50 points repris) sont exacts.
- Les scénarios de panne ne trichent pas : bandeau « non vérifiée » du 7, aveu final du 4, double distance copie et traduction du 11.
