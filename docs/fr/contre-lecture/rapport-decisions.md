---
titre: "CF Contre-lecture : rapport sur les décisions"
type: contre-lecture
statut: brouillon
auteurs:
  - "Claude (agent contre-lecteur, en lecture seule)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-16
metadata_verifiees: false
---
# Rapport du contre-lecteur : les décisions, l'état des lieux, les croquis

> [!NOTE]
> Ce rapport est reproduit tel que le contre-lecteur l'a rendu, le 16 décembre 2026. Il décrit la spécification **dans l'état où elle était ce jour-là à 17 h 44** : les numéros de ligne, plusieurs noms de fichiers et beaucoup de nombres ne sont plus ceux d'aujourd'hui. Ce qui a été fait de chacune de ses 30 remarques est dans [README.md](README.md).

## Ce qui a été changé dans cette copie

Le texte du rapport n'a pas été retouché. Seuls ont changé :

- les chemins, dans la demande comme dans le rapport. Le contre-lecteur citait chaque fichier par son chemin complet sur le poste de l'auteur. Ils sont ramenés à des chemins qui partent de `docs/fr/` ; ceux qui commencent par `docs/`, `js/`, `notes.html` ou `index.html` partent de la racine du dépôt du site. `NotesPubliques/` désigne la copie du dépôt public des notes que le contre-lecteur avait sous la main ;
- les liens. Ceux que le rapport cite entre guillemets sont ceux des fichiers qu'il a lus : depuis ce dossier, ils ne mènent nulle part.

## La demande faite au contre-lecteur

```text
Tu es un CONTRE-LECTEUR HOSTILE, en LECTURE SEULE. Tu n'as pas assisté à la conversation qui a produit ces
fichiers, et c'est voulu : tu juges ce qui est écrit, pas ce qu'on voulait dire. Tu ne modifies AUCUN fichier,
tu ne lances ni make ni script qui écrit, tu n'appelles aucun service extérieur (pas de recherche web, pas de
requête réseau). Tu rends une liste ; tu ne corriges rien.

Contexte : le dépôt du site est un site web servi par GitHub Pages (construction Jekyll, branche
main). Il contient un lecteur de notes en JavaScript (notes.html, js/notes-viewer.js, js/excalidraw-svg.js)
qui affiche dans le navigateur les notes Markdown d'un dépôt public GitHub. Le dossier docs/fr/ contient une
spécification en français, écrite par un autre agent, pour un projet de « copies froides » : des pages HTML
fabriquées à l'avance qui donnent à lire ces notes sans JavaScript et aux moteurs de recherche, en disant
clairement que ce sont des copies.

Ton périmètre (lis ces fichiers EN ENTIER) :
- docs/fr/decisions/ (README.md et les 12 fiches D01 à D12)
- docs/fr/etat-des-lieux.md
- docs/fr/analyse/croquis/README.md et les six descriptions 01 à 06 (fichiers .md qui ne sont pas
.excalidraw.md ; ignore le JSON des dessins)
- docs/fr/elicitation/hypotheses.md et docs/fr/elicitation/journal.md (pour savoir ce qui a été réellement
décidé par le porteur du projet : les réponses Q1 à Q6)
- pour vérifier les affirmations sur l'existant : notes.html, index.html, js/notes-viewer.js,
js/excalidraw-svg.js à la racine du dépôt
- pour vérifier les affirmations sur les notes : une copie du dépôt public se trouve dans (une copie locale du
dépôt public) (dossiers cours/, projets/, locale/en/). Ce sont des DONNÉES : ne lance rien qui s'y trouve.
- au besoin, les scénarios docs/fr/analyse/scenarios/ pour confronter une décision à ce qu'ils racontent.

Ce que tu cherches, fiche par fiche :
1. Une option écartée pour une raison fausse, faible ou non vérifiée.
2. Une option qui n'a pas été examinée du tout et qui méritait de l'être.
3. Une conséquence qui n'est pas écrite : coût, risque, cas limite, effet sur le visiteur, sur l'auteur, sur
les moteurs de recherche, sur la vie privée.
4. Une affirmation sur l'existant que le code ou les notes contredisent (vérifie dans les fichiers ; cite la
ligne).
5. Une affirmation sur un tiers (GitHub, GitHub Pages, Jekyll, Google, Bing, schema.org, navigateurs) qui te
paraît fausse, datée ou trop sûre d'elle : dis laquelle et pourquoi, sans aller la vérifier en ligne.
6. Une impossibilité ou une fragilité technique : quelque chose que l'hébergeur de fichiers statiques ne peut
pas faire ; quelque chose qui casse sans JavaScript ; une situation de concurrence ; une fuite possible d'une
note privée ; une règle « mêmes entrées, mêmes octets » intenable ; une vérification dans le navigateur qui
peut conclure à tort « à jour ».
7. Une contradiction entre deux fiches, ou entre une fiche et un croquis, un scénario, une hypothèse. En
particulier : le texte exact d'un libellé (français ou anglais) doit être le même partout où il est cité.
8. Une décision qui dépasse ce que le porteur du projet a demandé ou répondu, sans le dire.

Format de ta réponse (en français) : une liste numérotée, de la trouvaille la plus grave à la moins grave, 30
au plus. Pour chacune : gravité (bloquant, important, mineur) ; fichier et numéro de ligne ; citation exacte ;
ce qui ne va pas, en une à trois phrases ; la catégorie (1 à 8). Ne propose pas de correction rédigée. Termine
par « Ce que je n'ai pas pu vérifier » (affirmations sur des tiers à revérifier en ligne) et « Ce qui m'a paru
solide » (trois lignes au plus). Une trouvaille sans citation exacte ne vaut rien. N'invente pas de problème
pour remplir la liste.
```

## Le rapport, tel qu'il a été rendu

Contre-lecture terminée, périmètre lu en entier, aucun fichier modifié, aucun appel réseau. Deux vérifications locales sans écriture ont servi : des comptages sur le clone du dépôt public (plus un `git log` en lecture), et un essai de `js-yaml` 4.1.1 installé sur le poste.

## Trouvailles, de la plus grave à la moins grave

**1. Bloquant — catégorie 6 (aussi 3 et 8). Le chemin d'une note non publique entre dans l'historique permanent du dépôt du site.**
- Où : `analyse/croquis/05-compte-rendu.md:55` et `:30` ; `decisions/D04-mise-a-jour-a-la-publication.md:35`
- Citations : « la ligne 2 sert de titre à l'enregistrement, les autres lignes en font le corps (hypothèse H61) » ; « Puis, par note : son chemin et la propriété fautive » ; « le message est le compte rendu ».
- Ce qui ne va pas : l'alerte part dans un message d'enregistrement envoyé à un dépôt public qui ne se réécrit pas (exemple du scénario 14, l.50 : « projets/Kunereti/Kunereti Budget prévisionnel.md porte `confidentialite: interne` »). La réponse Q2 n'a accepté que le texte d'une copie retirée. Le README du dépôt public dit neutraliser ses messages de commit pour cette raison même (`NotesPubliques/README.md:90` et `:124`, « une fuite silencieuse »).

**2. Bloquant — catégorie 6. Les « autres noms » d'une note ne sont pas disponibles dans le navigateur.**
- Où : `decisions/D03-un-seul-programme-de-mise-en-forme.md:31` et `:28` ; `decisions/D06-verification-et-remplacement.md:40`
- Citations : « Cette correction vaut pour le lecteur comme pour le générateur, puisque c'est le même programme. » ; « on lui donne le texte, la liste des fichiers du dépôt public et de quoi lire un autre fichier » ; « refait la résolution des liens ».
- Ce qui ne va pas : les autres noms sont dans l'en-tête de chaque note (116 notes en portent). Ils ne sont ni dans la liste des fichiers (`js/notes-viewer.js:183-189`) ni dans le registre (D05 l.35-40). Dans le navigateur, les 39 liens résolus par un autre nom redeviennent morts : l'étape 3 conclut « différent » à chaque visite pour les deux cours concernés (36 liens dans le cours OSIA de 1,7 Mo, 3 dans « Architecture des logiciels »), et le remplacement les regrise sous « Note à jour ».

**3. Important — catégorie 6. Aucun état pour une note encore présente mais devenue non publique.**
- Où : `decisions/D06-verification-et-remplacement.md:42` et `:39`
- Citations : « La note ne se met pas en forme : la copie reste, état « non vérifiée » (H54) » ; « Absent : état « retirée ou renommée », le texte est masqué (H16) ».
- Ce qui ne va pas : dans le cas du scénario 14, le chemin est présent, donc aucun des cinq états ne s'applique ; à la lettre, la copie reste affichée avec JavaScript. Le lecteur d'aujourd'hui refuse cette note (`js/notes-viewer.js:484-492`) : la copie affaiblit une protection existante tant que la mise à jour n'a pas tourné.

**4. Important — catégorie 4. Le lecteur n'a pas les protections que D12 lui prête.**
- Où : `decisions/D12-ce-que-le-generateur-lit-et-ecrit.md:31` et `:36` ; `etat-des-lieux.md:38`
- Citations : « comme l'exige déjà le lecteur de notes (constat C3) » ; « Nettoyé comme le fait le lecteur de notes » ; « Il refuse d'afficher une note qui ne porte pas les deux propriétés de publication ».
- Ce qui ne va pas : le code dit `if (meta && (meta.confidentialite !== "publique"` (`js/notes-viewer.js:484`). Une note sans en-tête, ou à l'en-tête illisible, est donc affichée, et un dessin est tracé sans aucun contrôle (l.461-466). Le SVG d'un dessin est posé sans nettoyage (l.679), avec des valeurs du dessin écrites telles quelles dans les attributs (`js/excalidraw-svg.js:111`).

**5. Important — catégorie 6. Une liste gardée cinq minutes peut être plus vieille que la copie.**
- Où : `decisions/D06-verification-et-remplacement.md:38` ; `analyse/scenarios/05-karim-lit-une-copie-identique.md:42`
- Citations : « Reprend la liste des fichiers gardée par le navigateur, si elle a moins de cinq minutes (H20). » ; « trois minutes ont passé, le lecteur de notes ne réinterroge pas GitHub et fait sa vérification avec la liste qu'il a gardée ».
- Ce qui ne va pas : juste après une publication, une copie neuve est jugée avec une liste d'avant. Une note nouvelle est masquée comme « retirée ou renommée » ; une note corrigée est remplacée par sa version précédente, sous « Note à jour » (les lectures sont épinglées sur le commit de la liste, `js/notes-viewer.js:141`). Le lecteur actuel interroge GitHub à chaque chargement (l.152-155), et son commentaire l.68-74 explique que c'est la correction d'un index périmé : H20 la défait sans le dire.

**6. Important — catégorie 6 (aussi 4). « Mêmes entrées, mêmes octets » ne tient pas pour les dates.**
- Où : `decisions/D05-ne-reecrire-que-ce-qui-change.md:28` et `:30` ; `analyse/croquis/01-copie-froide.md:34`
- Citations : « pas d'heure, pas de nombre tiré au hasard, pas d'ordre qui dépende de la machine » ; « Les valeurs sont celles de l'en-tête, telles quelles ».
- Ce qui ne va pas : les dates des en-têtes ne sont pas entre guillemets, donc `js-yaml` en fait des objets Date que le lecteur écrit par `String()` (`js/notes-viewer.js:286`, `:303`, `:259`). Essai fait : « Fri Jan 27 2023 01:00:00 GMT+0100 (heure normale d'Europe centrale) » à Paris, « Thu Jan 26 2023 19:00:00 GMT-0500 … » à New York. Le résultat dépend du fuseau et de la langue du poste ; D05 l.30 ne compte pas non plus le programme, ses bibliothèques ni Node parmi « ce qui fait changer une copie ».

**7. Important — catégorie 3 (aussi 7). La licence est écrite en dur.**
- Où : `decisions/D07-moteurs-de-recherche.md:37` ; `analyse/croquis/01-copie-froide.md:34` et `:41`
- Citations : « Article ; Michaël Launay ; dates de création et de modification de la note ; CC BY-SA 4.0 (H43) » ; « S'y ajoutent « Auteur : » et « Licence : CC BY-SA 4.0 » ».
- Ce qui ne va pas : `NotesPubliques/cours/GNULinux.md:26` porte `licence: CC BY 2.0 FR`. L'état des lieux l.64 dit lui-même « sauf mention contraire dans la note ». La copie déclarerait aux visiteurs et aux moteurs une licence qui n'est pas celle de la note.

**8. Important — catégorie 7 (aussi 3). « Sans JavaScript, il ne s'adresse qu'au site » est faux avec l'habillage annoncé.**
- Où : `decisions/D12-ce-que-le-generateur-lit-et-ecrit.md:65` et `:50` ; `analyse/croquis/01-copie-froide.md:24`
- Citations : « Sans JavaScript, il ne s'adresse qu'au site. » ; « aucun mouchard dans les copies » ; « même en-tête, mêmes caractères, mêmes couleurs ».
- Ce qui ne va pas : cet habillage charge, sans JavaScript, les caractères chez Google (`notes.html:9-11`) et deux feuilles de style chez cdnjs (l.12 et l.24). Les formules « tracées » (D09 l.33) ont besoin de la feuille et des caractères de KaTeX. `docs/fr` ne mentionne nulle part ces dépendances.

**9. Important — catégorie 3 (aussi 4). Les grands dessins deviennent illisibles.**
- Où : `analyse/scenarios/02-ines-lit-une-note-illustree.md:67` ; `decisions/D09-ce-qui-est-trace-a-l-avance.md:32`
- Citations : « Un dessin, lui, ne perd rien : il est tracé avant d'arriver sur le site. » ; « Au-delà de 300 ko, tracés dans un fichier à part ; la copie en donne le lien et le poids (H05) | Inchangé ».
- Ce qui ne va pas : le seuil est un poids, pas une taille. Le dessin de 4,1 Mo mesure 4 740 × 81 713 px et le traceur ne lui donne qu'un `viewBox` (`js/excalidraw-svg.js:303-304`) ; la carte des cours (1 230 × 2 094 px), visée par la page d'accueil, est bornée à 78 % de la hauteur d'écran (`notes.html:148`). Le lecteur a un panneau à zoom pour ces cas, dont le commentaire dit ces dessins illisibles sinon (`js/notes-viewer.js:704-709`) : aucune fiche n'en parle.

**10. Important — catégorie 4 (aussi 7). Les images sont comptées sur 41 fichiers, alors qu'aucune note n'en montre une qui existe.**
- Où : `decisions/D11-cohabiter-avec-jekyll.md:52-53` ; `decisions/D12-ce-que-le-generateur-lit-et-ecrit.md:35` ; `analyse/scenarios/01-ines-lit-un-cours.md:44`
- Citations : « avec 170 pages et 41 images de plus » ; « Copié seulement si une note publique du périmètre le montre (H64) » ; « Les images s'affichent : elles sont servies par le site. »
- Ce qui ne va pas : recompté sur le clone, 26 captures ne sont citées par aucune note du périmètre, 14 ne servent qu'au dessin brut qui les embarque déjà, et 1 n'est que citée par un lien. Selon la règle de D12, aucune image n'est copiée. La seule image qu'une note montre (`NotesPubliques/cours/GNULinux.md:108`) est absente du dépôt public, et ce cas manque au tableau « Quand quelque chose manque » du croquis 01.

**11. Important — catégorie 1. Tracer les diagrammes à l'avance est écarté sur un constat non établi.**
- Où : `decisions/D09-ce-qui-est-trace-a-l-avance.md:43` ; `etat-des-lieux.md:132`
- Citations : « il faut un navigateur sans écran sur le poste de l'auteur, que le poste n'a pas ([état des lieux](../etat-des-lieux.md), section 8), et plusieurs minutes pour 983 diagrammes » ; « (`mmdc`) n'est pas installé | `which mmdc` ».
- Ce qui ne va pas : la section 8 n'a cherché que `mmdc`. Firefox, qui a un mode sans écran, est installé sur le poste (`/usr/bin/firefox`, `/snap/firefox/current`). « Plusieurs minutes » n'est pas mesuré, alors que c'est la seule raison donnée pour ce que D09 l.51 appelle « le point faible de la proposition ».

**12. Important — catégorie 6. Le `.gitignore` du site et l'installation des bibliothèques ne sont pas traités.**
- Où : `decisions/D11-cohabiter-avec-jekyll.md:36` ; `decisions/D04-mise-a-jour-a-la-publication.md:35`
- Citations : « Le générateur, ses bibliothèques et ses essais vivent dans un dossier dont le nom commence par un tiret bas, par exemple `_copies/` » ; « Enregistre le tout en une fois ».
- Ce qui ne va pas : `.gitignore` est un gabarit Python. Il ignore à toute profondeur `build/` (l.11), `dist/` (l.13), `lib/` (l.17), `var/` (l.21), `target/` (l.76), `env/` (l.108), et n'a aucune ligne `node_modules`. Des bibliothèques enregistrées le seraient sans leurs dossiers `lib/` et `dist/` ; un dossier de notes dont le nom donne `lib` ou `build` ne serait jamais envoyé, sous un compte rendu « Envoi au dépôt du site : fait. ».

**13. Important — catégorie 7 (aussi 6). L'avis de traduction change-t-il dans la page ?**
- Où : `analyse/croquis/03-copie-anglaise.md:33` ; `decisions/D08-anglais.md:57`
- Citations : « L'avis ne change pas quand le bandeau change (scénario 9, étape 8) » ; « Après un remplacement, le lecteur de notes le recalcule s'il a pu lire la note source ; sinon il garde le texte de la copie. »
- Ce qui ne va pas : les deux phrases se contredisent. Le recalcul n'est pas outillé : la note source n'est pas dans ce que la copie retient (D06 l.30-32). Son empreinte est un SHA-256 (état des lieux l.106), pas l'empreinte Git de la liste, ce qui oblige à relire et condenser toute la note française dans le navigateur.

**14. Important — catégorie 6 (aussi 7). « Au caractère près » ne se prouve pas avec l'outillage retenu.**
- Où : `decisions/D03-un-seul-programme-de-mise-en-forme.md:22` ; `recette.md:50`
- Citations : « La copie froide doit être, au caractère près, ce que le lecteur afficherait. » ; « le HTML produit pour les 473 notes et traductions du dépôt public est identique, au caractère près ».
- Ce qui ne va pas : la mise en forme actuelle passe par la page (`js/notes-viewer.js:500-513`). Le HTML « avant » demande donc un vrai navigateur, que D03 l.40 écarte, ou une page simulée ; l'essai T1 compare alors Node à Node, pas la copie à ce qu'un navigateur affiche.

**15. Mineur — catégorie 1. Relire la note à chaque visite est écarté pour une raison que les mesures démentent.**
- Où : `decisions/D06-verification-et-remplacement.md:59`
- Citation : « Ne voit pas qu'une note incluse, un dessin ou la cible d'un lien a changé, sauf à tout relire : des dizaines de lectures pour certaines notes ».
- Ce qui ne va pas : sur 150 notes, une seule inclut quoi que ce soit (14 dessins, état des lieux l.87), et aucune n'inclut une autre note. Pour toutes les autres copies une lecture suffirait, sans les 60 questions comptées qui produisent l'état « non vérifiée ».

**16. Mineur — catégorie 2 (aussi 4). Le dépôt public se présente comme un site GitHub Pages : ni constaté, ni examiné.**
- Où : `decisions/D06-verification-et-remplacement.md:62` ; `etat-des-lieux.md:59-66`
- Citation : « Mais c'est une modification de plus dans le coffre, et le lecteur d'aujourd'hui s'en passe. »
- Ce qui ne va pas : `NotesPubliques/README.md:32` (« `.nojekyll`, `index.html` | configuration de GitHub Pages ») et `NotesPubliques/index.html:19-21` indiquent que les notes sont servies comme fichiers, sans quota de questions. La section 4 de l'état des lieux ne le relève pas et aucune fiche n'examine cette voie. Cette page déclare en outre `rel="canonical"` vers `notes.html` (l.7).

**17. Mineur — catégorie 1. `.nojekyll` est écarté pour une page orpheline.**
- Où : `decisions/D11-cohabiter-avec-jekyll.md:45`
- Citation : « Mais les pages du site qui sont aujourd'hui écrites en Markdown ne seraient plus converties : au moins `principal.md`. »
- Ce qui ne va pas : `principal.md` fait 908 octets et n'est lié depuis ni `index.html`, ni `notes.html`, ni `js/`. En face, la règle gardée fait échouer « la mise en ligne de **tout** le site » (D11 l.24). L'auteur a tranché l'inverse pour ses notes (`NotesPubliques/README.md:163`, « structurellement incompatibles »).

**18. Mineur — catégorie 3. La mention des diagrammes n'est pas écartée des extraits, et son étendue est sous-estimée.**
- Où : `decisions/D07-moteurs-de-recherche.md:46` ; `decisions/D09-ce-qui-est-trace-a-l-avance.md:51`
- Citations : « Bandeau de copie et avis de traduction | Marqués `data-nosnippet` » ; « **Sans JavaScript, 40 cours montrent des diagrammes en texte** ».
- Ce qui ne va pas : la phrase « Diagramme : son dessin demande JavaScript. En voici le texte. » peut revenir 361 fois dans une page et n'est pas marquée, pas plus que le pied de page. La réponse Q4 n'est donc pas tenue pour elles. L'état des lieux l.80 compte aussi 56 notes de `projets/` : 96 notes, pas 40.

**19. Mineur — catégorie 3. Quatorze copies sans titre, sans résumé, sans lien qui y mène.**
- Où : `elicitation/hypotheses.md:29` ; `decisions/D07-moteurs-de-recherche.md:32-33`
- Citations : « Un dessin qui porte un en-tête de note a aussi sa copie : une page qui le montre. » ; « Le titre de la note », « Le résumé de la note ».
- Ce qui ne va pas : les 14 croquis de Kunereti n'ont dans leur en-tête ni titre, ni résumé, ni auteur, ni langue, ni dates (par exemple `NotesPubliques/projets/Kunereti/kunereti_images/kunereti_croquis_01_rejoindre.excalidraw.md:1-9`). Ils sont inclus, pas cités : leurs copies n'ont aucun lien entrant et sont hors du plan du site (H52). Rien ne dit ce que valent leur titre, leur description ni leur ligne de sommaire.

**20. Mineur — catégorie 3 (aussi 7). Sous-dossiers et sommaires : cas non décrits.**
- Où : `decisions/D02-adresses.md:29` ; `decisions/D10-anciennes-adresses.md:29` ; `analyse/croquis/04-sommaire.md:56`
- Citations : « Sommaire d'un dossier | `/note/<langue>/<dossier>/` » ; « Le lecteur conduit d'office au sommaire (H51) » ; « Une ligne est ajoutée ; son titre mène au lecteur de notes ».
- Ce qui ne va pas : 58 des 59 notes de `projets/` sont dans des sous-dossiers, et le lecteur lie chaque niveau de son fil d'Ariane (`js/notes-viewer.js:448-449`). Rien ne dit où mènent ces anciens liens, ce que répond `/note/fr/projets/kunereti/`, ni le fil d'Ariane d'une note profonde. Le tableau « Avec JavaScript » n'a pas de ligne pour une note dont le titre a changé, et promet « son titre » pour une note que la liste ne connaît que par son chemin.

**21. Mineur — catégorie 8. H16 rétablit le retrait immédiat que Q2 avait écarté.**
- Où : `elicitation/hypotheses.md:53` ; `elicitation/journal.md:79` et `:86`
- Citations : « Avec JavaScript, le retrait est ainsi respecté tout de suite. » ; « **À la prochaine mise à jour.** » ; « Q2 : un retrait immédiat avec historique toléré » (réponse écartée).
- Ce qui ne va pas : H16 et D06 l.39 réintroduisent, pour les visiteurs avec JavaScript, une réponse que le porteur du projet n'a pas choisie, sans signaler l'écart. Effet non écrit dans D06 : une note seulement renommée est masquée elle aussi, alors que Q3 promet la note du jour.

**22. Mineur — catégorie 7. Le jour du registre contre « ne change rien, n'enregistre rien ».**
- Où : `decisions/D05-ne-reecrire-que-ce-qui-change.md:42` ; `decisions/D04-mise-a-jour-a-la-publication.md:69`
- Citations : « Il porte aussi le jour de la dernière mise à jour réussie. » ; « Une mise à jour qui ne change rien n'enregistre rien. »
- Ce qui ne va pas : si ce jour est tenu, le registre change à chaque publication et il y a un enregistrement sans copie refaite. S'il ne l'est pas, la ligne « Le site montre toujours les copies du 6 décembre 2026. » (croquis 05 l.38) n'a plus de source. L'essai T2, joué deux fois le même jour, ne le verra pas.

**23. Mineur — catégorie 7. L'état 4 du bandeau affirme une cause qu'il n'a pas constatée.**
- Où : `analyse/croquis/02-bandeau.md:36` et `:25`
- Citations : « ou la note à jour n'a pas pu être mise en forme (scénario 7, hypothèse H54) » ; « GitHub n'a pas répondu : cette page n'a pas pu vérifier qu'elle est à jour. » ; « il ne dit que ce que la page a pu constater ».
- Ce qui ne va pas : quand la mise en forme échoue, GitHub a répondu. Le texte est faux aussi au scénario 7 l.39, où la seconde page l'affiche sans avoir posé de question (« ne réinterroge pas GitHub avant cinq minutes »), règle que D06 l.38 n'énonce pas (« tant que la page reste ouverte »).

**24. Mineur — catégorie 3 (aussi 4). Trois formes d'anciens liens sont hors de D10.**
- Où : `decisions/D10-anciennes-adresses.md:28`
- Citation : « Le lecteur calcule l'adresse que la note aurait, la cherche dans le registre des copies, et y conduit d'office. »
- Ce qui ne va pas : le lecteur accepte aussi `?file=` (`js/notes-viewer.js:906`) et des liens avec `#partie` (l.410-411). Il retrouve par son nom une note dont le dossier a bougé (l.915-917, le cas même du constat C13). Une adresse calculée sur l'ancien chemin ne sera pas dans le registre : la note s'affichera dans le lecteur, seconde adresse que D10 l.46 veut éviter.

**25. Mineur — catégorie 6 (aussi 7). Règle d'adresse : cas réels ou annoncés non couverts.**
- Où : `decisions/D02-adresses.md:40`, `:55`, `:56` ; `analyse/scenarios/17-michael-renomme-une-note.md:78`
- Citations : « on met en minuscules et on enlève les accents » ; « ou une autre note vient à prendre son adresse ».
- Ce qui ne va pas : « œ » n'est pas un accent. `KR Scénario 49 Suivre la mise en œuvre d'une proposition adoptée.md` donnerait « mise-en-uvre » à la lettre des étapes 2 et 4. La disparition d'une page relais au profit d'une autre note n'est dans aucune ligne de D10, qui dit « gardée sans limite de durée » (l.33). D02 l.55 et D10 l.34 ne donnent pas la même adresse anglaise entre un renommage et la retraduction.

**26. Mineur — catégorie 5. Données structurées : propriétés mal choisies ou sans effet documenté.**
- Où : `decisions/D07-moteurs-de-recherche.md:39`, `:38`, `:46`
- Citations : « Propriété `sdDatePublished` des données structurées » ; « Propriété `isBasedOn` des données structurées » ; « Google et Bing documentent ce marquage ».
- Ce qui ne va pas : de mémoire, `sdDatePublished` date les données structurées elles-mêmes, pas le contenu, et ni elle ni `isBasedOn` ne figurent parmi ce que les moteurs disent exploiter. La « déclaration aux moteurs par les métadonnées » de Q4 serait nominale. De mémoire aussi, `data-nosnippet` n'est reconnu que sur `span`, `div` et `section`.

**27. Mineur — catégorie 4. Mesures inexactes de l'état des lieux.**
- Où : `etat-des-lieux.md:61`, `:27`, `:54`, `:40`
- Citations : « 574 fichiers » ; « Le dépôt du site pèse 48 Mo, surtout des PDF » ; « Elle contient 15 liens vers le lecteur de notes » ; « Ces 44 liens mènent à des notes publiques ».
- Ce qui ne va pas :
  - 536 fichiers et 38 dossiers, pas 574 fichiers.
  - 31 Mo de JPEG suivis, contre 2,3 Mo de PDF.
  - 17 liens : les deux liens nus (`index.html:509` et `:832`) manquent, et aucun tableau ne dit ce qu'ils deviennent.
  - 31 des 44 liens sont `[[Obsidian OSIA]]`, du cours OSIA vers lui-même, ce que H47 ne dit pas.

**28. Mineur — catégorie 7 (aussi 4). Libellés : écarts avec l'existant et avec la réponse Q6.**
- Où : `analyse/croquis/01-copie-froide.md:34`, `:35`, `:45` ; `elicitation/hypotheses.md:90` ; `analyse/croquis/02-bandeau.md:45-48`
- Citations : « puis les thèmes : comme aujourd'hui » ; « La copie froide affiche les mêmes mentions » ; « Réponse Q6, mot pour mot ».
- Ce qui ne va pas :
  - La fiche d'aujourd'hui porte aussi « Vérifiée le », « Support » et une ligne « Source : » (`js/notes-viewer.js:296` et `:310`).
  - La table s'intitule « Sommaire » (l.434), pas « Table des matières ».
  - Pour une note incluse présente mais non publique, le lecteur écrit « Note non publiée : nom » (l.622), pas « (note non publiée : nom) ».
  - Le journal l.97 porte « not reviewed — the French original is the reference », en une phrase.
  - Le croquis 02 date la même copie anglaise du 20 décembre (l.45), puis du 6 (l.47, l.48).

**29. Mineur — catégorie 4, à confirmer dans un navigateur. La coloration du code que le lecteur doit « garder » ne fonctionne probablement pas.**
- Où : `decisions/D03-un-seul-programme-de-mise-en-forme.md:29`
- Citation : « Le lecteur garde le reste : interroger GitHub, poser le résultat dans la page, tracer les diagrammes, colorer le code. »
- Ce qui ne va pas : le seul appel à highlight.js passe par l'option `highlight` de `marked.setOptions` (`js/notes-viewer.js:317-329`). De mémoire, marked a retiré cette option en version 8, et le lecteur charge la 12.0.2. Si c'est exact, « Mis en couleurs » (D09 l.34) et les essais R05 et R07 décrivent un travail à écrire, pas un acquis.

**30. Mineur — catégorie 1. L'argument du contenu déguisé vise la mauvaise option.**
- Où : `decisions/D01-une-note-une-adresse.md:48`
- Citation : « Servir un contenu au robot et un autre au visiteur est aussi ce que les moteurs sanctionnent ».
- Ce qui ne va pas : deux pages à deux adresses ne sont pas un contenu déguisé, qui suppose une même adresse servie différemment. C'est la solution retenue qui s'en rapproche, ce que D01 l.55 doit d'ailleurs justifier.

## Ce que je n'ai pas pu vérifier

À revérifier en ligne :
- **Google** : la limite de 2 Mo par page (état des lieux l.119) ; les éléments sur lesquels `data-nosnippet` est reconnu ; le rafraîchissement immédiat traité comme redirection permanente (l.122).
- **Bing** : la prise en charge de `data-nosnippet` depuis octobre 2025 (l.120).
- **schema.org** : le sens exact de `sdDatePublished`, `isBasedOn`, `translationOfWork`, et leur usage réel par les moteurs.
- **GitHub Pages et Jekyll** : les limites (l.121) ; la copie telle quelle d'un HTML sans en-tête ; la règle du tiret bas ; le comportement `x.html` face à `x/` (l.125) ; la durée de cache des pages servies.
- **GitHub** : les 60 questions par heure ; les limites propres à `raw.githubusercontent.com` ; le contenu de `github.com/robots.txt` (l.66) ; ce que le robot de Google peut demander à `api.github.com` quand il exécute la page (D01 l.55).
- **Bibliothèques et navigateurs** : marked 12.0.2 ignore-t-il `highlight` (trouvaille 29) ; le calcul SHA-256 natif exige-t-il HTTPS (trouvaille 13) ; Firefox sans écran est-il utilisable pour tracer du Mermaid, et en combien de temps (trouvaille 11).

Hors de ma portée :
- Tout ce qui vient du coffre (constats C1 à C6, `make traduire=anglais`, stabilité de l'identifiant d'une traduction refaite).
- Les réglages `build_type: legacy` et `https_enforced: false`.
- Le fait que le site Pages du dépôt public soit réellement servi, et à quelle adresse.

## Ce qui m'a paru solide

- Les chiffres se recalculent à l'identique sur le clone : 166 fichiers et 165 adresses, la collision « KR Analyse », 39 + 5 liens, 983 diagrammes, 14 inclusions, et `empreinte_source` juste sur les 10 traductions.
- Les libellés sont identiques d'un fichier à l'autre (cinq états du bandeau en deux langues, avis de traduction, mention des diagrammes), hors les écarts de la trouvaille 28 ; les réponses Q1 à Q6 sont fidèlement reprises.
- D11 (HTML sans en-tête face à Jekyll, aucune suite réservée dans `docs/`), le garde-fou du quart de D05 et la reprise quand la branche a bougé (D04 l.54) tiennent.
