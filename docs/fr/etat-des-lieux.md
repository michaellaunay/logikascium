---
titre: "Copies froides des notes : état des lieux"
type: constat
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-23
metadata_verifiees: false
---
# État des lieux

Ce fichier ne contient que des constats : ce qui a été lu ou mesuré le **16 décembre 2026**, et comment. Les constats ajoutés ou corrigés le 17, après la contre-lecture d'un autre modèle, portent leur date. Ceux des sections 9 à 11, relevés le 22 décembre 2026 après les réponses du porteur du projet, et ceux de la section 12, relevés le 23 pour la neuvième contre-lecture, disent sur quel état du dépôt public ils portent. Aucun choix n'y est fait. Les fichiers d'analyse y renvoient quand ils citent un chiffre.

Un constat vieillit. Chaque tableau dit sur quoi il porte : pour le dépôt public, c'est le commit `aa8cec8` (« Traductions », 6 décembre 2026), le dernier publié ce jour-là.

## 1. Le site

| Constat | Comment il a été établi |
| --- | --- |
| Le site est servi par GitHub Pages depuis la branche `main` du dépôt `michaellaunay/logikascium`, à la racine, sous le nom `www.logikascium.com` | Réglages du dépôt (`gh api repos/…/pages`), fichier `CNAME` |
| La construction est celle d'origine de GitHub Pages (Jekyll) : il n'y a ni `.nojekyll` ni `_config.yml`. Un fichier `.md` du dépôt devient une page : `principal.md` est servi en `/principal.html`. **C'est la seule page dans ce cas** : `/README.html` répond 404, les fichiers `README.md` n'étant pas transformés. `principal.md` est servi aussi, tel quel | Réglage `build_type: legacy` ; `/principal.html` répond 200 alors que le fichier n'existe pas dans le dépôt ; `curl -sI` sur chaque adresse |
| Le site n'emploie aucune fonction de cet outil : ses pages (`index.html`, `notes.html`) sont écrites à la main, sans en-tête ; le dépôt n'a ni réglage ni dossier réservé à l'outil | Lecture du dépôt : tous les fichiers HTML commencent par leur déclaration de type |
| Le dépôt garde la première visionneuse du site : `view_markdown.html`, `md_to_html.js` et `template.html`, qui lisent `principal.md`. Ces adresses répondent 200. Aucune page du site n'y mène ; `js/notes-viewer.js` se présente comme son successeur | Lecture des fichiers ; `curl -sI` |
| HTTPS fonctionne sur `www` mais n'est pas imposé : `http://www.logikascium.com/` répond 200, sans renvoi vers HTTPS. Le nom sans `www` ne répond pas en HTTPS | Réglage `https_enforced: false` ; essais `curl` |
| Le site n'a ni plan du site, ni consignes aux robots, ni page « introuvable » à lui | `/sitemap.xml` et `/robots.txt` répondent 404 ; pas de `404.html` dans le dépôt |
| Aucune page ne déclare d'adresse de référence | Le mot `canonical` est absent de `index.html` et de `notes.html` |
| Le dépôt du site suit 35 fichiers, pour 37,7 Mo : 31,1 Mo de photographies (neuf fichiers JPEG), 3,3 Mo de documents ODT, 2,3 Mo de PDF. Son historique pèse 48 Mo | `git ls-files`, `du -b` par type de fichier, `du -sh .git` |
| Le fichier d'exclusions du dépôt (`.gitignore`) est un modèle fait pour le langage Python. Il écarte, à n'importe quelle profondeur, les dossiers nommés `build`, `dist`, `lib`, `var`, `env`, `target`, entre autres | Lecture du fichier |
| Le site n'a pas d'outillage : pas de `Makefile`, pas de `package.json`, pas de fichier d'instructions pour agents. `scripts/` ne contient qu'un convertisseur de 2023, inachevé | Lecture du dépôt |
| `CV.pdf` et `CV_en.pdf` ne sont pas des fichiers mais des liens, vers `CV20261117.pdf` et `CV_en_20261117.pdf`. Ils sont servis aujourd'hui, avec la taille des fichiers visés (150 666 et 154 252 octets). La documentation de l'hébergeur dit qu'un dépôt qui contient de tels liens doit être publié par une fabrique, et non depuis une branche | Constat du 17 décembre 2026 : `git ls-files --stage` (mode 120000) ; en-têtes de réponse du site ; documentation GitHub, « Configuring a publishing source for your GitHub Pages site » |

## 2. Le lecteur de notes

| Constat | Comment il a été établi |
| --- | --- |
| Le lecteur est fait de `notes.html`, `js/notes-viewer.js` (945 lignes) et `js/excalidraw-svg.js`. Tout s'exécute dans le navigateur | Lecture des fichiers |
| À chaque page ouverte, il demande à GitHub le numéro de la dernière publication. Si ce numéro a changé, il demande la liste des fichiers ; sinon il reprend celle qu'il a gardée dans le navigateur. Puis il lit le texte de la note | `js/notes-viewer.js` (`shaDistant`, clé `np-index-v3`) |
| GitHub n'accepte que 60 questions par heure d'un même poste sans compte | Documentation de GitHub |
| Il met en forme : Markdown, liens entre notes, notes incluses dans une autre (trois niveaux au plus), encadrés, diagrammes Mermaid, formules, dessins Excalidraw, table des matières de la note (qu'il intitule « Sommaire »), fiche de l'en-tête | Idem |
| La fiche montre le résumé, puis « Type », « Statut », « Niveau », « Langue », « Créée le », « Modifiée le », « Vérifiée le », « Support », les thèmes, et une ligne « Source : » quand la note en cite une. Elle ne montre ni l'auteur ni la licence | Fonction `carteMeta` |
| **Les dates de la fiche sont affichées sous une forme brute**, avec l'heure et le fuseau du poste (« Mon Aug 31 2026 02:00:00 GMT+0200 … ») : la bibliothèque qui lit l'en-tête rend une date, que le lecteur écrit telle quelle. C'est le cas de 296 des 300 dates des deux dossiers | Essai du 16 décembre 2026 ; comptage par type |
| **La coloration du code ne fonctionne pas.** Le lecteur la demande par un réglage (`highlight`) que la bibliothèque de mise en forme, dans la version chargée, n'appelle plus | Essai du 16 décembre 2026 avec marked 12.0.2 hors d'un navigateur |
| Il refuse d'afficher une note dont l'en-tête ne déclare pas les deux propriétés de publication. **Mais il affiche une note qui n'a pas d'en-tête, ou dont l'en-tête ne se lit pas** : le contrôle ne s'applique que si l'en-tête a été lu | `js/notes-viewer.js`, ligne 484 |
| Il trace un dessin dans la page sans le nettoyer, alors qu'il nettoie le texte d'une note | `js/notes-viewer.js`, ligne 679 ; `js/excalidraw-svg.js` |
| Il borne la hauteur d'un dessin à celle de l'écran, et offre un panneau pour agrandir un grand dessin : ce panneau demande JavaScript | Feuille de style de `notes.html` ; `js/notes-viewer.js`, lignes 704 à 712 |
| Un lien vers une note non publiée est affiché en grisé, avec la mention « note non publiée » | Idem |
| Il ne retrouve une note que par son chemin ou par son nom de fichier exact. Obsidian, lui, ne tient pas compte des majuscules et connaît les autres noms d'une note (`aliases`). **Conséquence mesurée** : des 53 liens des deux dossiers que le lecteur affiche en grisé, 38 passent par un autre nom de la note et 5 ne diffèrent que par une majuscule. Ces 43 liens mènent à des notes publiques ; un autre mène à une image qui existe ; seuls 9 visent une note réellement absente. Le nombre impressionne plus que le mal : 30 des 43 sont le même lien, d'un cours vers lui-même | Fonction `resoudre` de `js/notes-viewer.js` ; mesure du 17 décembre 2026, faite en exécutant le programme du lecteur. Le comptage du 16 donnait 56 et 44 : il prenait pour des liens quatre exemples écrits dans du code |
| **Il laisse tels quels les liens vers une partie de la même note** (`[[#Titre]]`), crochets compris : il attend un nom de note devant le signe `#`. Il y en a 268, dans 12 cours, où ils tiennent lieu de table des matières | Fonction `transformerLiensObsidian` ; mesure du 17 décembre 2026 |
| **Deux parties de même titre reçoivent la même adresse dans la page** : chaque ligne de la table des matières mène alors à la première. C'est le cas de 31 cours ; l'un d'eux a 22 parties intitulées « Intention » | Fonction `sommaire` ; mesure du 17 décembre 2026 |
| **Quatre liens vers une partie d'une autre note n'y atteignent aucun titre**, sur les huit que comptent les deux dossiers : `cours/Pandas.md`, lignes 333 et 334 ; `cours/Projet Encadré.md`, ligne 458 ; `cours/Sécurité avec Python.md`, ligne 50. Le lecteur ouvre la note visée et reste en haut de page. Tous niveaux de titre confondus, et non plus les seuls que montre la table des matières, ce sont 36 cours qui ont des titres répétés | Règle d'ancre du lecteur (fonction `slug`), exécutée sur le commit `aa8cec8` avec marked 12.0.2 ; relevé par la contre-lecture de la reprise, refait le 18 décembre 2026 |
| Entre plusieurs notes de même nom de fichier, il prend celle du dossier de la note ouverte, sinon la première de sa liste. Pour un ancien lien dont le chemin est faux, il n'y a pas de note ouverte : c'est la première | Fonctions `resoudre` et `routerInterne` de `js/notes-viewer.js`, lues le 18 décembre 2026 |
| **Il affiche en grisé un lien vers une image**, comme un lien vers une note non publiée. Un cas, dans `cours/Systèmes numériques.md` : l'image existe, dans un autre dossier | Mesure du 17 décembre 2026 |
| **Il trace un dessin demandé par son adresse sans lire son en-tête** : le garde-fou ne s'applique qu'aux notes. Et, pour la propriété `publication`, il se contente d'un texte où figurent les mots attendus, là où il faudrait une liste | Fonction `afficherNote` ; lecture du programme, le 17 décembre 2026 |
| Ses adresses ont la forme `notes.html?note=cours/Docker.md` et `notes.html?dossier=cours`. Il accepte aussi `?file=` à la place de `?note=`, et `#partie` pour viser une partie. Quand le chemin demandé n'existe pas, il cherche une note du même nom de fichier ailleurs dans le dépôt public | `js/notes-viewer.js`, lignes 906 à 917 |
| Il n'existe qu'en français | `notes.html` |
| Sans JavaScript, il affiche une phrase qui renvoie à GitHub | Balise `noscript` de `notes.html` |
| Il ne connaît pas le dossier `locale/` : les traductions y apparaîtraient comme un dossier sans nom | `js/notes-viewer.js` |
| Les bibliothèques de mise en forme viennent d'un serveur tiers, à des versions fixées : marked 12.0.2, DOMPurify 3.1.5, highlight.js 11.9.0, js-yaml 4.1.0, mermaid 10.9.1, KaTeX 0.16.11 | `notes.html` |
| Avant d'exécuter le moindre programme, la page demande déjà ses caractères à un premier service tiers et deux feuilles de style à un second | Balises `link` de `notes.html` |
| Le traceur de dessins du site fonctionne hors d'un navigateur : les 17 dessins des deux dossiers ont été tracés par Node, sans erreur | Essai : `js/excalidraw-svg.js` chargé par Node 22 sur chaque dessin |

## 3. La page d'accueil

| Constat | Comment il a été établi |
| --- | --- |
| Elle existe en français et en anglais. Les textes sont posés par un programme, à partir d'un dictionnaire | `index.html` |
| La langue choisie est gardée par le navigateur (`logikascium-lang`) ; sinon c'est celle du navigateur | Idem |
| Elle contient 17 liens vers le lecteur de notes : 9 vers des notes des deux dossiers (dont un vers un dessin, la carte des cours), 6 vers des dossiers (`cours`, `projets`, `informatique`, `réflexions`, `Livres de cours` et un de ses sous-dossiers) et 2 vers le lecteur lui-même, sans note ni dossier | `grep` sur `index.html` |
| Sans JavaScript, elle affiche un paragraphe de présentation. Ses autres liens n'ont pas de texte : c'est un programme qui le pose | Balise `noscript` ; lecture de `index.html` |

## 4. Le dépôt public

| Constat | Comment il a été établi |
| --- | --- |
| `michaellaunay/NotesPubliques`, branche `master`, 536 fichiers dans 38 dossiers | `git ls-files` sur le commit `aa8cec8` |
| Le dépôt public est lui-même servi comme un site, à l'adresse `michaellaunay.github.io/NotesPubliques/`, sans transformation (`.nojekyll`). Ses fichiers y sont servis à toute page qui les demande, et resservis pendant dix minutes sans être relus | Réglages du dépôt ; en-têtes relevés par `curl -sI` (`access-control-allow-origin: *`, `cache-control: max-age=600`) |
| Ses messages d'enregistrement sont remplacés par un texte neutre (le dernier : « Traductions »). Sa présentation dit pourquoi : ceux du coffre nomment des clients et des notes privées, et les publier tels quels était « une fuite silencieuse » | README du dépôt public |
| Il est entièrement dérivé du coffre privé par `make publier POUSSER=1`. Il est reconstruit et envoyé en force à chaque publication : les numéros de commit ne survivent pas d'une publication à l'autre. L'empreinte d'un fichier, elle, ne dépend que de son contenu | README du dépôt public |
| Chaque note porte un identifiant (`uid`) qui ne change jamais | Idem |
| Les 472 fichiers Markdown qui ont un en-tête portent tous un identifiant, et tous de la même forme : 26 chiffres et lettres majuscules. 96 l'écrivent entre guillemets. Seule la présentation du dépôt n'a pas d'en-tête. L'outillage du coffre exige la propriété, sans en fixer la forme | Comptage du 18 décembre 2026 sur le commit `aa8cec8` ; `scripts/osia/schema.yaml`, lu le même jour |
| Les notes sont sous licence CC BY-SA 4.0, sauf mention contraire dans la note. Dans les deux dossiers, 149 notes n'ont pas de licence à elles ; une en porte une autre, `cours/GNULinux.md` (CC BY 2.0 FR) | README et fichier `LICENSE` du dépôt public ; comptage du 16 décembre 2026 |
| GitHub sert le texte d'un fichier à toute page qui le demande, et le ressert pendant cinq minutes sans le relire | En-têtes de `raw.githubusercontent.com` (`access-control-allow-origin: *`, `cache-control: max-age=300`) |
| GitHub interdit aux robots ses adresses de fichier brut et de liste de dossier. Les pages qui montrent une note mise en forme n'y sont pas interdites : un moteur peut donc proposer la note sur GitHub | `https://github.com/robots.txt`, règles `/*/raw/` et `/*/tree/` |

## 5. Les deux dossiers, en chiffres

| | `cours/` | `projets/` | Ensemble |
| --- | --- | --- | --- |
| Fichiers | 136 | 74 | 210 |
| Notes | 91 | 59 | 150 |
| Dessins portant un en-tête de note | 1 | 15 | 16 |
| Dessins sans en-tête | 1 | 0 | 1 |
| Fichiers d'image | 41 | 0 | 41 (5,7 Mo) |
| Images qu'une note montre, et dont le fichier existe | 0 | 0 | 0 |
| Notes au statut « brouillon » | 1 | 56 | 57 |
| Notes non relues (`metadata_verifiees: false`) | 31 | 57 | 88 |
| Notes en anglais | 0 | 0 | 0 |
| Diagrammes Mermaid | 911, dans 38 notes | 61, dans 56 notes | 972, dans 94 notes |
| Notes avec encadrés | 74 | 5 | 79 |
| Notes avec formules | 7 | 1 | 8 |
| Liens vers une note du même périmètre | 965 | 257 | 1 222 |
| Liens vers une note publique d'un autre dossier | 94 | 9 | 103 |
| Liens affichés en grisé par le lecteur | 53, vers 15 noms | 0 | 53 |
| … dont liens vers une note réellement absente | 9, vers 8 noms | 0 | 9 |
| Liens vers une partie de la même note, laissés tels quels | 268, dans 12 notes | 0 | 268 |
| Notes où deux parties portent le même titre | 31 | 0 | 31 |
| Notes où un titre se répète, tous niveaux confondus | 36 | 0 | 36 |
| Liens vers une partie d'une autre note | 8 | 0 | 8 |
| Parmi eux, ceux qui n'atteignent aucun titre de la note visée | 4 | 0 | 4 |
| Dessins inclus dans une note | 0 | 14 | 14 |

Autres mesures :

- **Poids.** Les 150 notes font 9,5 Mo de Markdown, et environ 11,8 Mo une fois mises en forme sans coloration du code. La moitié des notes fait moins de 57 ko. Deux dépassent 1 Mo ; une seule dépasse 2 Mo (le cours sur OSIA, environ 2,3 Mo).
- **Diagrammes.** Trois cours portent 722 des 911 diagrammes des cours : « Open Spec » (361), « Les transformers » (220), « Les CNN et RNN » (141).
- **Images.** Les notes des deux dossiers citent dix images : neuf sont des exemples de syntaxe, dans deux cours qui expliquent comment en montrer une ; la dixième, dans `cours/GNULinux.md`, vise un fichier absent du dépôt public. Aucune note ne montre donc aujourd'hui une image qui existe. Une seule image est visée par un lien simple, dans `cours/Systèmes numériques.md` : elle existe, et pèse 61 ko. Les balises d'image que l'on trouve dans trois cours sont toutes dans des blocs de code. Le dessin `cours/CoursInformatique.excalidraw`, lui, porte ses quatorze images en lui-même : c'est ce qui fait son poids (6,3 Mo dans le dépôt public).
- **Dessins.** Dix-sept fichiers. Deux portent un en-tête complet et un titre : les cartes des deux dossiers (« Carte cours », « Carte projets »). Quatorze sont les croquis d'écran de Kunereti : leur en-tête, réduit aux propriétés de publication, n'a pas de titre. Le dix-septième, `cours/CoursInformatique.excalidraw`, n'a pas d'en-tête. Tracés, les seize premiers pèsent de 5 à 41 ko ; le dix-septième pèse 4,1 Mo.
- **Noms de fichiers.** On y trouve des espaces, des accents, des apostrophes, un deux-points, des parenthèses, une ligature (« œ »), et `C++.md`. Quatre fichiers ont un nom qui commence par un tiret bas : les deux index de dossier (`_INDEX_cours.md`, `_INDEX_projets.md`) et leurs deux cartes. Il n'y a pas deux notes de même nom dans les deux dossiers.
- **Texte qui ressemble à un gabarit.** Douze cours contiennent des suites de deux accolades ou d'une accolade suivie d'un pour-cent. Ce sont des exemples de code ; un outil qui traite les gabarits les prendrait pour des ordres.

Méthode : un programme de comptage écrit pour l'occasion, vérifié par `grep` sur les diagrammes, les liens et les dessins inclus. **Les diagrammes, les liens grisés et les liens vers une partie ont été mesurés de nouveau le 17 décembre 2026**, en exécutant le programme du lecteur lui-même avec sa bibliothèque de mise en forme (marked 12.0.2) : le contre-lecteur avait obtenu d'autres nombres, et les siens étaient les bons. Compter des lignes donnait 983 diagrammes dans 96 notes : douze de ces lignes étaient des exemples écrits dans du code, et un diagramme avait échappé au comptage. Le poids une fois mis en forme est une estimation (bibliothèque Markdown de Python, sans coloration ni habillage de page).

**Deux notes pour un même nom.** Dans `projets/Kunereti/Analyse/`, les fichiers `KR Analyse.md` (l'analyse) et `KR _Analyse.md` (son index) ne diffèrent que par un tiret bas. Une règle d'adresse qui ne garde que les lettres et les chiffres leur donne la même adresse. C'est le seul cas dans les deux dossiers : recompté avec la règle complète de la décision D02, les 166 fichiers qui reçoivent une copie reçoivent 165 adresses. Aucun fichier ne donne un nom vide, ni le nom `index`. Conséquence dans la [décision D02](decisions/D02-adresses.md). **Le 22 décembre 2026** : ces deux notes portent le statut `brouillon` (section 9), qui ne change rien à leur copie (section 11).

## 6. Les traductions

| Constat | Comment il a été établi |
| --- | --- |
| Une traduction est rangée dans `locale/en/`, sous le même chemin et le même nom de fichier que sa note source | Dépôt public ; outillage du coffre |
| Elle a son propre identifiant, porte `langue: en`, désigne sa note source par `uid_source` et en retient l'empreinte dans `empreinte_source` (les 32 premiers caractères du SHA-256 du fichier source) | Idem |
| Son titre et son résumé sont traduits. Les thèmes, le code, les diagrammes et les cibles des liens ne le sont pas | Idem |
| Elle est produite par un modèle de langage et porte `metadata_verifiees: false`. Le 16 décembre 2026, elle ne se corrigeait pas à la main ; depuis le 19, une correction faite à la main est gardée (section 10) | Idem ; outillage du coffre, relu le 22 décembre 2026 |
| Une traduction dont la note source a disparu est supprimée à la publication suivante | Idem |
| `make traduire=anglais DOSSIER=projets,cours` traduit ces deux dossiers. La commande accepte `POUSSER=1` (publier ensuite), `SIMULER=1`, `LIMITE=20` (nombre de notes) et `BUDGET=500` | `Makefile` du coffre et présentation de ses programmes |
| `make publier` met aussi les traductions à jour, sauf avec `SANS_TRADUCTION=1`. Si le traducteur échoue, la publication se fait quand même | Idem |
| Une traduction est à jour tant que son `uid_source` et son `empreinte_source` correspondent à sa note source | Idem |
| `locale/en/` contient 10 notes, toutes du dossier `Idées et concepts` | Liste des fichiers du commit `aa8cec8` |
| Sur ces dix traductions, `uid_source` est bien l'identifiant de la note française du même chemin, et `empreinte_source` se recalcule à l'identique : SHA-256 du fichier français entier, en-tête compris, lu en UTF-8, fins de ligne ramenées à une seule forme. Ce n'est pas l'empreinte que GitHub donne du même fichier | Calcul refait le 17 décembre 2026 ; `scripts/osia/traduction.py` |
| `DOSSIER=` accepte aussi le chemin d'une seule note. `LIMITE=1` prend la première note à traduire dans l'ordre des chemins, qui n'est pas forcément celle que l'on croit | `scripts/osia/traduction.py`, lu le 17 décembre 2026 |
| En simulation, le traducteur automatique ne traduit rien : il annonce ce qu'il ferait. Après un envoi réussi, `make traduire` peut se terminer en erreur, quand une traduction est incomplète | `scripts/publier.sh`, `scripts/traduire.sh`, lus le 17 décembre 2026 |
| La chaîne de publication envoie dès que `POUSSER` n'est pas vide, `POUSSER=0` compris. Elle envoie le dépôt public en force ; `make traduire`, lui, n'y force pas son envoi | Idem |
| **Rien, dans la chaîne de publication, ne fait passer deux commandes l'une après l'autre** : ni `make publier` ni `make traduire` ne posent de verrou. Son envoi en force ne dit pas quel état du dépôt public il s'attend à remplacer : lancé depuis un coffre en retard, il écrase ce qu'un autre a publié depuis | `Makefile`, `scripts/publier.sh` (ligne 334), `scripts/traduire.sh`, lus le 18 décembre 2026 |
| Quand la branche des notes existe sur GitHub mais ne peut pas être lue, la chaîne de publication continue comme pour une première publication, sans les traductions déjà publiées | `scripts/publier.sh`, lignes 248 à 255 ; relevé par la contre-lecture de la reprise, relu le 18 décembre 2026 |
| Les dix traductions publiques déclarent toutes `langue: en`, la langue de leur dossier | Comptage du 18 décembre 2026 sur le commit `aa8cec8` |
| La date de modification d'une note est tenue par l'outillage du coffre, qui la définit comme celle de la dernière modification significative | `scripts/osia/normaliser.py`, lu le 17 décembre 2026 |

## 7. Ce que les moteurs de recherche documentent

Vérifié le 16 décembre 2026. Ces règles appartiennent à des tiers et changent sans préavis : à revérifier au moment de réaliser.

| Constat | Source |
| --- | --- |
| Le robot de Google ne lit que les 2 premiers Mo d'une page ; le reste est ignoré, la page n'est pas rejetée | Blog Google Search Central, mars 2026, « Inside Googlebot » |
| Un passage marqué `data-nosnippet` n'est pas repris dans l'extrait des résultats. Google le prend en charge depuis 2019, Bing depuis octobre 2025 | Documentation Google Search Central ; blog Bing Webmaster, octobre 2025 |
| GitHub Pages limite un site publié à 1 Go, 100 Go de trafic par mois, 10 constructions par heure et 10 minutes par mise en ligne. Ce sont des limites souples | Documentation GitHub, « GitHub Pages limits » |
| Une page qui renvoie aussitôt à une autre par un rafraîchissement immédiat est traitée par Google comme une redirection permanente. Google préfère une redirection faite par le serveur, quand elle est possible | Documentation Google Search Central, « Redirects and Google Search » |
| Google recommande de séparer les mots d'une adresse par des tirets plutôt que par des tirets bas | Documentation Google Search Central, « URL structure best practices », rappelé en octobre 2026 |
| Chez GitHub Pages, un fichier Markdown est converti en page même s'il n'a pas d'en-tête : le greffon qui le permet est actif d'office et ne se désactive pas | Documentation GitHub, « About GitHub Pages and Jekyll » |
| Quand un fichier `x.html` et un dossier `x/` coexistent, `/x` sert le fichier et `/x/` le dossier. Ce comportement est observé, pas documenté | Essai publié par Simon Willison, « GitHub Pages: The Missing Manual » |
| Dans un plan de site, Google ne tient compte de la date de dernier changement que si elle se vérifie, par exemple dans la page. Elle doit être celle du dernier changement notable de la page | Documentation Google Search Central, « Build and submit a sitemap », relevée le 17 décembre 2026 |
| Un dépôt qui contient des liens symboliques doit être publié par un workflow GitHub Actions | Documentation GitHub, « Configuring a publishing source for your GitHub Pages site », relevée le 17 décembre 2026 |
| Un site publié depuis une branche est toujours mis en ligne par une exécution visible dans l'historique du dépôt. La relancer met en ligne le dernier enregistrement de la branche, et non celui de l'exécution d'origine. Quand la branche porte un fichier `.nojekyll`, l'exécution ne construit rien : elle ne fait que mettre en ligne | Idem |
| Un envoi ne déclenche la mise en ligne que s'il vient d'un compte qui administre le dépôt et dont l'adresse de courriel est vérifiée. Un enregistrement envoyé par un workflow avec le jeton que GitHub lui prête ne la déclenche pas | Idem |
| Relancer l'exécution d'un workflow rejoue l'enregistrement et la branche de l'événement qui l'avait déclenchée, et non le dernier enregistrement. C'est possible pendant trente jours. Cela ne vaut pas pour un site publié depuis une branche, ce qui est le cas ici | Documentation GitHub, « Re-running workflows and jobs », relevée le 18 décembre 2026 |

## 8. Le poste de l'auteur

| Constat | Comment il a été établi |
| --- | --- |
| Node 22.22, npm 9.2, Python 3.14 et `make` sont installés | Commandes `--version` |
| L'outil qui trace les diagrammes Mermaid hors d'un navigateur (`mmdc`) n'est pas installé. Un navigateur qui sait tourner sans écran (Firefox) l'est, mais **tracer les diagrammes à l'avance n'a pas été essayé** | `which mmdc`, `which firefox` |
| Le dossier de travail du site contenait, ce jour-là, des fichiers non enregistrés dans Git (deux images) | `git status` |

## 9. Les notes au statut de brouillon, relevées le 22 décembre 2026

Relevé fait après la réponse du porteur du projet à la première question ouverte du [besoin](elicitation/besoin.md) : un brouillon ne doit jamais être publié. Il porte sur deux états du dépôt public : le commit `aa8cec8` du 6 décembre 2026, celui des sections précédentes, et le commit `95bf0a5` du 19 décembre 2026 (`merge(traductions): intégrer les corrections des notes anglaises`), le dernier publié le 22. Entre les deux, aucun fichier français des deux dossiers n'a changé.

**Ce relevé compte des statuts.** Il a été fait quand l'analyse lisait « brouillon » comme le statut `brouillon`. Depuis le relevé de la section 11, fait le même jour, un brouillon est un fichier rangé sous un dossier `brouillons`, et aucune note publique n'en est un : les lignes ci-dessous disent donc « au statut `brouillon` ».

| Constat | Comment il a été établi |
| --- | --- |
| Dans les deux dossiers, 57 notes portent `statut: brouillon` : un cours, `cours/Projet de modélisation UML.md`, et les 56 notes de `projets/Kunereti/`. Les trois autres notes de `projets/` sont la note d'index (`actif`) et les deux notes de `projets/Lulilo/` (`a-relire`). Dans `cours/`, 89 notes sont `actif` et une `a-relire` | Lecture de l'en-tête de chaque fichier par un lecteur de YAML, aux deux commits : mêmes nombres |
| Les 56 notes de Kunereti portent `metadata_verifiees: false` : leur en-tête n'a pas été relu. Le cours au statut de brouillon porte `metadata_verifiees: true` | Idem |
| Des seize dessins à en-tête, les deux cartes sont `actif`. Les quatorze croquis de Kunereti n'ont pas de propriété `statut` | Idem |
| Dans tout le dépôt public, 67 notes françaises portent le statut `brouillon` : les 57 des deux dossiers, les neuf notes « MU26 00 » à « MU26 08 » de `meetup/2026-11-20/`, et une note de `réflexions/`. Les 462 fichiers français à en-tête se répartissent ainsi : 366 `actif`, 67 `brouillon`, 7 `a-relire`, 3 `capture`, 2 `archive`, et 17 sans statut, tous des dessins | Idem |
| Au commit `95bf0a5`, chaque note des deux dossiers a une traduction : `locale/en/` porte 160 notes, dont 91 sous `cours/` et 59 sous `projets/`. Une traduction porte le statut de sa note source : 57 portent le statut `brouillon`, celles des 57 notes des deux dossiers qui le portent. Au commit `aa8cec8`, aucune note des deux dossiers n'était traduite (section 6) | Idem ; chaque traduction comparée à la note française du même chemin |
| La chaîne de publication ne lit pas le statut. Elle tient une note pour publique sur deux propriétés, `confidentialite: publique` et `publication` qui contient `notes-publiques`. Une note d'un dossier publié qui ne les remplit pas est retirée de tout l'historique du dépôt public. **C'était l'état du début de l'après-midi** : la section 11 dit ce qui a changé à 16 h 12 | `scripts/osia/publication.py` du coffre (fonction `_publiable`) et `scripts/publier.sh` (étapes 3 et 4), lus le 22 décembre 2026 |
| Le schéma du coffre donne huit valeurs au statut : `capture`, `a-classer`, `brouillon`, `a-relire`, `actif`, `a-actualiser`, `obsolete`, `archive` | `scripts/osia/schema.yaml`, lu le même jour |
| La chaîne refuse de publier tant qu'une note d'index n'est pas à jour, et s'arrête quand un lien du dépôt construit cite le nom d'une note qui n'y est pas. La note d'index d'un dossier publié ne liste que les notes que la règle ci-dessus tient pour publiques | `scripts/publier.sh` (étapes 2 et 5), `scripts/osia/verifier_fuites.py` et `scripts/osia/index_map.py`, lus le même jour |
| Aucune note écrite à la main ne cite une note au statut `brouillon`, hors ces notes elles-mêmes. Au commit `95bf0a5`, 165 liens mènent d'une note d'un autre statut à l'une d'elles : tous sont dans dix fichiers que le coffre fabrique, les notes d'index et les cartes de `cours`, `projets`, `meetup` et `réflexions`, et les traductions de deux notes d'index. Au commit `aa8cec8`, ils étaient 108, dans les huit premiers | Programme de comptage écrit pour l'occasion : liens entre doubles crochets, hors blocs de code, rapportés à une note par son nom de fichier ou par un autre nom |
| La page d'accueil porte neuf liens vers des notes des deux dossiers (section 3). Cinq visent trois notes de Kunereti au statut `brouillon` : `présentation_kunereti.md` (trois liens), `kunereti.md` et `Analyse/KR Analyse.md` | `grep` sur `index.html` |
| Avec un garde-fou de publication qui refuserait le statut `brouillon`, 109 fichiers des deux dossiers recevraient une copie, aux deux commits : 93 notes, dont 90 cours et 3 notes de projets, et les 16 dessins à en-tête. **Ce n'est plus la règle** : voir la section 11. Aucun des 166 fichiers ne manque aujourd'hui à une autre condition du garde-fou. Les deux notes de même adresse (section 5) portent toutes deux ce statut | Même lecture des en-têtes ; règle de l'hypothèse H98 |

## 10. Ce que les sept autres réponses ont fait relever, le 22 décembre 2026

Relevé fait après les réponses du porteur du projet aux questions 2 à 8 du [besoin](elicitation/besoin.md), pour savoir ce que l'existant dit déjà de chacune. Il porte sur les deux mêmes commits du dépôt public que la section 9, sur le lecteur de notes tel qu'il est en ligne, et sur trois fichiers d'outillage du coffre. Les blocs sont comptés par un lecteur de Markdown : un bloc écrit en exemple à l'intérieur d'un autre bloc n'en est pas un.

| Constat | Comment il a été établi |
| --- | --- |
| Le lecteur de notes trace un diagramme Mermaid avec une bibliothèque, et un dessin Excalidraw avec le traceur du site. Il montre comme une image un fichier PNG, JPEG, GIF, SVG ou WebP. Un bloc dont il ne connaît pas le langage reste un bloc de code : du texte, que la coloration traite comme elle peut | `js/notes-viewer.js` (`rendreMermaid`, `rendreExcalidraw`, la liste des extensions d'image, la fonction de coloration) et `js/excalidraw-svg.js`, lus le 22 décembre 2026 |
| Les notes des deux dossiers contiennent 27 462 blocs de code. 972 sont des diagrammes Mermaid, dans 94 notes : le nombre de la section 5, retrouvé aux deux commits | Lecteur de Markdown, sur le texte de chaque note sans son en-tête. Une recherche de texte trouve 984 ouvertures de bloc `mermaid` dans 96 notes : douze sont écrites en exemple dans un autre bloc |
| Treize blocs sont écrits dans un langage de diagramme que le lecteur ne trace pas : huit `plantuml`, deux `d2`, deux `dot` et un `nomnoml`. Ils sont dans quatre cours : `cours/Outils de modélisation textuels.md` (huit), `cours/Projet de modélisation UML.md` (trois), `cours/Projet Encadré.md` et `cours/UML Ecore EMF Plantuml QVT Mermaid PyEcore.md` (un chacun). Le lecteur les affiche déjà en texte | Idem |
| 16 581 blocs portent le langage `text`, dans 83 notes, et 342 le langage `txt`, dans 6 : c'est là que se trouvent les schémas faits de caractères. Ils se lisent tels quels, avec ou sans JavaScript | Idem |
| Les deux dossiers portent dix-sept dessins Excalidraw : seize fichiers `.excalidraw.md` et un fichier `.excalidraw`. Quatorze inclusions de dessin sont écrites dans le texte des notes. Les 41 fichiers d'image sont 31 PNG et 10 JPEG : aucune image SVG, et aucune balise SVG écrite dans le texte d'une note | Liste des fichiers ; recherche dans le texte des notes, hors blocs de code |
| Les 150 notes des deux dossiers déclarent `date_creation` et `date_modification`. Leurs 150 traductions aussi, comme les dix autres traductions publiques. Des seize dessins à en-tête, les deux cartes les déclarent ; les quatorze croquis de Kunereti n'en déclarent aucune. `cours/Docker.md`, la note des exemples, déclare le 27 janvier 2023 et le 31 août 2026 | Lecture de l'en-tête de chaque fichier par un lecteur de YAML, au commit `95bf0a5` |
| Les 160 traductions publiques portent `metadata_verifiees: false`. Toutes désignent leur note source (`uid_source`) et en retiennent l'empreinte (`empreinte_source`) | Idem |
| Depuis le 19 décembre 2026, l'outillage du coffre garde une traduction corrigée à la main. `make traduire=anglais MEMORISER=1` range chaque traduction à jour, corrigée ou non, sous l'empreinte de sa note source ; perdue, elle revient telle qu'elle a été relue. Une traduction n'est refaite que si sa note source a changé. Le traducteur automatique écrit `metadata_verifiees: false` dans chaque traduction qu'il produit, avec ce commentaire : « traduction automatique, non relue ». Rien d'autre, dans l'en-tête, ne dit qu'une traduction a été relue | `Makefile`, `scripts/traduire.sh` et `scripts/osia/traduction.py` du coffre (fonctions `memoriser` et `_revue`), lus le 22 décembre 2026 ; la date est celle où ces lignes sont entrées dans le coffre |

## 11. Ce que la réponse sur la note sensible a fait relever, le 22 décembre 2026

Relevé fait après la réponse du porteur du projet à la question 9 du [besoin](elicitation/besoin.md) : effacer le texte d'une note retirée est fait par `make publier`, qui ne copie que les notes publiques. Il porte sur l'outillage du coffre tel qu'il était le 22 décembre 2026 vers 18 h 30, sur le dépôt public interrogé à la même heure, et sur la documentation de GitHub. **L'outillage avait changé depuis le relevé de la section 9, fait le même jour** : dix de ses fichiers portent une date de modification comprise entre 16 h 12 et 16 h 15.

| Constat | Comment il a été établi |
| --- | --- |
| La chaîne de publication reconstruit le dépôt public à chaque publication, à partir d'une copie du coffre. Elle n'en garde que les dossiers publiés, remplace chaque message d'enregistrement par un texte neutre, et retire de tous les enregistrements les notes que leurs propriétés excluent. Puis elle envoie la branche en force. **Cette ligne concluait, le 22 décembre, qu'une note qui cesse d'être publique quitte le dépôt public avec tout son historique : c'était trop dire, et la section 12 le rectifie.** Deux modes existent : par défaut, l'historique filtré est gardé ; l'autre ne laisse qu'un enregistrement par publication | `scripts/publier.sh` (en-tête, étapes 4 et 7) et `scripts/osia/publication.py` du coffre, lus le 22 décembre 2026 |
| Elle n'écrit rien dans le dépôt du site. La mise à jour des copies, qu'elle lancera, ajoute des enregistrements à la branche que l'hébergeur sert et n'en réécrit aucun : le texte d'une copie supprimée reste lisible dans l'historique de ce dépôt, qui est public | Idem ; [décision D04](decisions/D04-mise-a-jour-a-la-publication.md) ; le dépôt du site répond sans identification à une lecture par Git |
| Depuis le 22 décembre 2026, 16 h 12, le schéma du coffre nomme les dossiers qui ne sont jamais publiés : la liste `perimetre_public.jamais_publies`, qui contient un seul nom, `brouillons`. Un fichier dont le chemin passe par un dossier de ce nom n'est pas publiable, à quelque profondeur qu'il soit, quelles que soient ses propriétés et sans tenir compte des majuscules. Un fichier nommé `brouillons.md` n'est pas concerné. Le nom ne peut pas figurer parmi les dossiers publiés : le chargement du schéma échoue | `scripts/osia/schema.yaml`, `scripts/osia/perimetre.py` (fonctions `jamais_publie` et `dossiers_publies`) et `scripts/tests/test_perimetre.py`, lus le même jour |
| La chaîne retire ces chemins du dépôt construit et de tous ses enregistrements, quel que soit le fichier : une image rangée à côté d'un brouillon, un brouillon supprimé depuis. Elle contrôle ensuite le résultat, arbre et historique, et le contrôle de nouveau après avoir repris les traductions publiées : s'il reste un dossier de ce nom, la publication s'arrête. Le validateur signale d'un avertissement la note d'un tel dossier qui déclare une cible de publication | `scripts/publier.sh` (étapes 4, 5 et 6), `scripts/osia/validate.py` et `scripts/README.md`, lus le même jour |
| **La chaîne ne lit toujours pas le statut d'une note.** Une note publique par ses deux propriétés, rangée hors d'un dossier `brouillons`, est publiée quel que soit son statut. La documentation de l'outillage le dit ainsi : « Publier un brouillon, c'est le sortir de `brouillons/`, pas changer ses métadonnées. » Elle dit aussi qu'avant ce jour, le dossier des brouillons n'était protégé que parce qu'il ne figurait pas dans la liste des dossiers publiés | `scripts/osia/publication.py` (fonction `_publiable`) et `scripts/README.md`, lus le même jour |
| Le dépôt public n'a pas été republié depuis : son dernier état est le commit `95bf0a5`, du 19 décembre 2026. Aucun de ses 686 fichiers n'est rangé sous un dossier nommé `brouillons`, en français comme sous `locale/en/`. Les 67 notes au statut `brouillon` de la section 9 sont rangées ailleurs : la chaîne renforcée les publie comme avant | `git ls-remote` sur le dépôt public, le 22 décembre 2026 vers 18 h 30 ; recherche du nom dans les chemins du commit |
| Avec la règle de la chaîne, les 166 fichiers des deux dossiers passent le garde-fou de publication : 150 notes et 16 dessins à en-tête. Ils reçoivent 165 adresses : les deux notes de la section 5 se disputent de nouveau la même | Section 9, dernière ligne, et section 5 |
| Une réécriture envoyée en force ne retire pas tout de GitHub. D'après sa documentation, les anciens enregistrements peuvent rester accessibles dans les exemplaires que d'autres ont pris du dépôt, par leur empreinte dans les vues que GitHub garde, et par les demandes de fusion qui les citent ; les en faire disparaître demande de s'adresser à l'assistance de GitHub. Cela vaut pour le dépôt public, que la chaîne réécrit à chaque publication, comme pour le dépôt du site s'il était réécrit un jour | Documentation de GitHub, "Removing sensitive data from a repository", lue le 22 décembre 2026 |

## 12. Ce que la neuvième contre-lecture a fait relever, le 23 décembre 2026

Relevé fait pour la neuvième reprise. Il porte sur l'outillage du coffre, dont aucun fichier n'a changé depuis le relevé de la section 11 ; sur le dépôt public au commit `95bf0a5`, toujours le dernier ; sur des dépôts provisoires, pour ce qui est rejoué ; et sur la documentation de Git et de GitHub. Du coffre, seuls des fichiers d'outillage ont été lus, et aucune commande n'y a été lancée.

| Constat | Comment il a été établi |
| --- | --- |
| **Ce que la chaîne retire de l'historique du dépôt public.** En mode `miroir`, le mode ordinaire, elle écrit la liste des notes à exclure d'après les fichiers présents ce jour-là dans les dossiers publiés : celles que leurs propriétés ou leur dossier excluent, et celles dont l'en-tête ne se lit pas, chacune à son chemin du jour. Elle retire ces chemins de tous les enregistrements, puis tout chemin qui passe par un dossier `brouillons`. **Elle ne retire pas ce qu'un fichier a été à un autre chemin, ni ce qu'il a été avant au même chemin.** Son propre commentaire le dit de cette liste : elle ne connaît que les notes présentes aujourd'hui | `scripts/osia/publication.py` (fonctions `analyser` et `ecrire_exclusions`) et `scripts/publier.sh` (étape 4, de a à b bis), relus le 23 décembre 2026 |
| **Rejoué sur un dépôt fictif de deux enregistrements**, avec les mêmes filtres. Un fichier resté au même chemin, et exclu : son ancien texte n'est plus dans l'historique reconstruit. Un fichier déjà rangé sous un dossier `brouillons`, image comprise : de même. Un fichier renommé, dont seul le nouveau chemin est exclu : son ancien texte se lit à l'ancien chemin. Un fichier supprimé avant la construction : de même. Un fichier passé d'un dossier publié à un dossier `brouillons` : de même, au chemin qu'il avait. Une version antérieure d'un fichier qui est publiable aujourd'hui au même chemin : elle se lit encore. Les trois anciens chemins ajoutés à la liste, leurs textes disparaissent ; le dernier reste, puisqu'il partage son chemin avec la version à publier. L'essai porte sur le choix des chemins, pas sur les autres étapes de la chaîne, et ne dit pas qu'une de ces situations s'est produite dans les notes de l'auteur | Programme donné en annexe du [neuvième rapport](contre-lecture/rapport-codex-neuvieme.md), rejoué le 23 décembre 2026 avec Git 2.53.0 et `git filter-repo` : mêmes résultats |
| Le contrôle que la chaîne fait avant d'envoyer cherche les notes exclues parmi les fichiers de la dernière version. Il ne les cherche pas dans l'historique, sauf pour les dossiers `brouillons` (section 11). L'autre mode, `instantane`, ne publie qu'un enregistrement : il ne garde aucun historique | `scripts/publier.sh` (étapes 4 f et 5), relu le même jour |
| **Le garde-fou de la chaîne n'est pas celui du générateur.** La fonction qui dit une note publiable demande `confidentialite: publique`, la cible `notes-publiques` dans la propriété `publication`, et un chemin hors d'un dossier `brouillons`. Elle ne lit pas l'identifiant, et se contente que la propriété contienne la cible : écrite comme un texte et non comme une liste, elle passerait dès qu'elle contient ces mots. Le garde-fou du générateur exige un identifiant et une liste dont un élément vaut exactement la cible (H98). D'autres validations existent dans le coffre ; leur équivalence avec ce garde-fou n'a pas été établie | `scripts/osia/publication.py` (fonction `_publiable`), relu le même jour |
| **Les deux lectures d'un brouillon, comptées.** Par le dossier, comme le fait la chaîne : 150 notes, 16 dessins à en-tête et 150 traductions dont la note française est admise, soit 316 fichiers, pour 165 adresses françaises et 149 anglaises. Les deux notes de la section 5 reçoivent la même adresse en français, et leurs deux traductions la même en anglais. Par le statut de la note française : 93 notes, 16 dessins et 93 traductions, soit 202 fichiers et 202 adresses. L'écart, 57 notes et 57 traductions, ne compte aucun fichier rangé sous un dossier `brouillons` | Lecture de chaque en-tête par un lecteur de YAML, sur une copie du commit `95bf0a5`, et règle des adresses de la [décision D02](decisions/D02-adresses.md) appliquée à chaque langue ; les nombres sont ceux du neuvième rapport |
| **Où se corrige une traduction.** La documentation de l'outillage situe les corrections dans le dossier `locale/` du dépôt public, et non dans le coffre, qui ne contient aucune note traduite. La chaîne reprend ce dossier de la dernière version du dépôt public avant de reconstruire, et ne retraduit pas une note dont la source n'a pas changé. Elle le lit au début de sa sixième étape et envoie en force à la fin de la septième : une correction arrivée entre les deux serait remplacée. `make traduire=anglais MEMORISER=1` range les traductions à jour dans le cache du poste ; quand il n'a rien à changer, il se termine sans rien enregistrer ni envoyer. Quand il traduit, il enregistre, et n'envoie, sans forcer, que si `POUSSER` est donné | `scripts/README.md` (section sur la traduction), `scripts/publier.sh` (étapes 6 et 7) et `scripts/traduire.sh`, relus le même jour |
| **Ce que dit `metadata_verifiees`.** Le validateur du coffre parle de métadonnées relues par un humain. Le traducteur automatique recopie les métadonnées de la note française, dates comprises, et écrit `false`. Rien, dans l'en-tête d'une traduction, ne dit que son texte a été relu, ni quel jour elle a été faite : ses dates sont celles de la note française | `scripts/osia/validate.py` et `scripts/osia/traduction.py`, relus le même jour |
| **Git sait calculer une fusion sans toucher à l'exemplaire.** `git merge-tree --write-tree` ne lit ni n'écrit les fichiers ni l'index ; il rend le code 1 et la liste des chemins en conflit, y compris le chemin que Git fabriquerait pour ranger un fichier là où l'autre côté a un dossier. Il existe depuis Git 2.38. `git reset` note dans `ORIG_HEAD` l'état que la branche quitte | Documentation de Git 2.53 et notes de version de Git 2.38.0, lues le 23 décembre 2026 ; rejoué avec Git 2.53.0 ([décisions](decisions/README.md), moyens Git) |
| **La fusion tapée à la main peut perdre un fichier, et réussir sans avoir rien intégré.** Sur un conflit entre un fichier et un dossier, Git range le fichier sous un nom fait du sien et de celui de l'état d'où il vient, à la place d'un fichier que le fichier d'exclusions écarte, et l'abandon de la fusion le supprime. Sous `branch.NOM.mergeOptions` valant `--squash`, `--no-commit` ou `-s ours`, `git merge` rend le code 0 sans avoir enregistré la fusion, ou en gardant l'ancien fichier. **Trouvé en les rejouant** : ce réglage retiré, `pull.twohead` valant `ours` fait de même, `git merge` le lisant aussi | Programme donné en annexe du neuvième rapport, rejoué ; puis essais faits pour cette reprise, sur des dépôts provisoires |
| **L'hébergeur sait mettre un site en ligne sans le lire dans une branche.** Un programme lancé chez lui fabrique les pages, les lui remet en un lot, et il les sert : la source du site est alors ce programme, et non une branche. Le lot est une archive d'un seul fichier, de 10 Go au plus | Documentation de GitHub, "Using custom workflows with GitHub Pages" et "Configuring a publishing source for your GitHub Pages site", lues le 23 décembre 2026 |
