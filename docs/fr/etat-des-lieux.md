---
titre: "Copies froides des notes : état des lieux"
type: constat
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-16
metadata_verifiees: false
---
# État des lieux

Ce fichier ne contient que des constats : ce qui a été lu ou mesuré le **16 décembre 2026**, et comment. Aucun choix n'y est fait. Les fichiers d'analyse y renvoient quand ils citent un chiffre.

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
| Il ne retrouve une note que par son chemin ou par son nom de fichier exact. Obsidian, lui, ne tient pas compte des majuscules et connaît les autres noms d'une note (`aliases`). **Conséquence mesurée** : sur les 56 liens des deux dossiers que le lecteur affiche en grisé, 39 passent par un autre nom de la note et 5 ne diffèrent que par une majuscule. Ces 44 liens mènent à des notes publiques ; seuls 12 visent une note réellement absente. Le nombre impressionne plus que le mal : 31 des 44 sont le même lien, d'un cours vers lui-même | Fonction `resoudre` de `js/notes-viewer.js` ; comptage du 16 décembre 2026 |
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
| Diagrammes Mermaid | 922, dans 40 notes | 61, dans 56 notes | 983, dans 96 notes |
| Notes avec encadrés | 74 | 5 | 79 |
| Notes avec formules | 7 | 1 | 8 |
| Liens vers une note du même périmètre | 965 | 257 | 1 222 |
| Liens vers une note publique d'un autre dossier | 94 | 9 | 103 |
| Liens affichés en grisé par le lecteur | 56, vers 16 noms | 0 | 56 |
| … dont liens vers une note réellement absente | 12, vers 10 noms | 0 | 12 |
| Dessins inclus dans une note | 0 | 14 | 14 |

Autres mesures :

- **Poids.** Les 150 notes font 9,5 Mo de Markdown, et environ 11,8 Mo une fois mises en forme sans coloration du code. La moitié des notes fait moins de 57 ko. Deux dépassent 1 Mo ; une seule dépasse 2 Mo (le cours sur OSIA, environ 2,3 Mo).
- **Diagrammes.** Trois cours portent 722 des 922 diagrammes des cours : « Open Spec » (361), « Les transformers » (220), « Les CNN et RNN » (141).
- **Images.** Les notes des deux dossiers citent dix images : neuf sont des exemples de syntaxe, dans deux cours qui expliquent comment en montrer une ; la dixième, dans `cours/GNULinux.md`, vise un fichier absent du dépôt public. Aucune note ne montre donc aujourd'hui une image qui existe. Les balises d'image que l'on trouve dans trois cours sont toutes dans des blocs de code. Le dessin `cours/CoursInformatique.excalidraw`, lui, porte ses quatorze images en lui-même : c'est ce qui fait son poids (6,3 Mo dans le dépôt public).
- **Dessins.** Dix-sept fichiers. Deux portent un en-tête complet et un titre : les cartes des deux dossiers (« Carte cours », « Carte projets »). Quatorze sont les croquis d'écran de Kunereti : leur en-tête, réduit aux propriétés de publication, n'a pas de titre. Le dix-septième, `cours/CoursInformatique.excalidraw`, n'a pas d'en-tête. Tracés, les seize premiers pèsent de 5 à 41 ko ; le dix-septième pèse 4,1 Mo.
- **Noms de fichiers.** On y trouve des espaces, des accents, des apostrophes, un deux-points, des parenthèses, une ligature (« œ »), et `C++.md`. Quatre fichiers ont un nom qui commence par un tiret bas : les deux index de dossier (`_INDEX_cours.md`, `_INDEX_projets.md`) et leurs deux cartes. Il n'y a pas deux notes de même nom dans les deux dossiers.
- **Texte qui ressemble à un gabarit.** Douze cours contiennent des suites de deux accolades ou d'une accolade suivie d'un pour-cent. Ce sont des exemples de code ; un outil qui traite les gabarits les prendrait pour des ordres.

Méthode : un programme de comptage écrit pour l'occasion, vérifié par `grep` sur les diagrammes, les liens et les dessins inclus. Le poids une fois mis en forme est une estimation (bibliothèque Markdown de Python, sans coloration ni habillage de page).

**Deux notes pour un même nom.** Dans `projets/Kunereti/Analyse/`, les fichiers `KR Analyse.md` (l'analyse) et `KR _Analyse.md` (son index) ne diffèrent que par un tiret bas. Une règle d'adresse qui ne garde que les lettres et les chiffres leur donne la même adresse. C'est le seul cas dans les deux dossiers : recompté avec la règle complète de la décision D02, 167 fichiers reçoivent 166 adresses. Conséquence dans la [décision D02](decisions/D02-adresses.md).

## 6. Les traductions

| Constat | Comment il a été établi |
| --- | --- |
| Une traduction est rangée dans `locale/en/`, sous le même chemin et le même nom de fichier que sa note source | Dépôt public ; outillage du coffre |
| Elle a son propre identifiant, porte `langue: en`, désigne sa note source par `uid_source` et en retient l'empreinte dans `empreinte_source` (les 32 premiers caractères du SHA-256 du fichier source) | Idem |
| Son titre et son résumé sont traduits. Les thèmes, le code, les diagrammes et les cibles des liens ne le sont pas | Idem |
| Elle est produite par un modèle de langage, porte `metadata_verifiees: false` et ne se corrige pas à la main | Idem |
| Une traduction dont la note source a disparu est supprimée à la publication suivante | Idem |
| `make traduire=anglais DOSSIER=projets,cours` traduit ces deux dossiers. La commande accepte `POUSSER=1` (publier ensuite), `SIMULER=1`, `LIMITE=20` (nombre de notes) et `BUDGET=500` | `Makefile` du coffre et présentation de ses programmes |
| `make publier` met aussi les traductions à jour, sauf avec `SANS_TRADUCTION=1`. Si le traducteur échoue, la publication se fait quand même | Idem |
| Une traduction est à jour tant que son `uid_source` et son `empreinte_source` correspondent à sa note source | Idem |
| `locale/en/` contient 10 notes, toutes du dossier `Idées et concepts` | Liste des fichiers du commit `aa8cec8` |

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

## 8. Le poste de l'auteur

| Constat | Comment il a été établi |
| --- | --- |
| Node 22.22, npm 9.2, Python 3.14 et `make` sont installés | Commandes `--version` |
| L'outil qui trace les diagrammes Mermaid hors d'un navigateur (`mmdc`) n'est pas installé. Un navigateur qui sait tourner sans écran (Firefox) l'est, mais **tracer les diagrammes à l'avance n'a pas été essayé** | `which mmdc`, `which firefox` |
| Le dossier de travail du site contenait, ce jour-là, des fichiers non enregistrés dans Git (deux images) | `git status` |
