---
schema_version: 1
uid: "01MA6YQJ3HFP5KT6E5J3SFHP4B"
titre: "Du clic à l’affichage d’une note Markdown"
type: document
statut: brouillon
para: projet
domaines:
  - communication
themes:
  - informatique
  - markdown
  - obsidian
  - javascript
  - github
resume: "De notes.html au texte demandé à GitHub. Adresses, index, durée de vie des caches, mise en forme et diagnostic des erreurs."
auteurs:
  - "Codex (agent)"
langue: fr
date_creation: 2026-12-19
date_modification: 2026-12-19
confidentialite: publique
publication: []
rag: false
metadata_verifiees: false
---
# Du clic à l'affichage d'une note Markdown

## Quels fichiers interviennent ?

La page d'accueil mène au même programme pour un dossier, une note et un dessin. Le site fournit le lecteur. Le dépôt `michaellaunay/NotesPubliques`, branche `master`, fournit les documents. Le visiteur n'a besoin ni du coffre de l'auteur ni d'Obsidian.

| Fichier du site, version du 1er décembre 2026 | Rôle |
| --- | --- |
| [index.html](https://github.com/michaellaunay/logikascium/blob/ef4a0315452bd31b0a174b5f5558bc629ba5ffaa/index.html) | Donne accès au lecteur depuis le menu, les rubriques et les liens vers des notes précises. Le choix de langue de l'accueil ne commande pas le lecteur |
| [notes.html](https://github.com/michaellaunay/logikascium/blob/ef4a0315452bd31b0a174b5f5558bc629ba5ffaa/notes.html) | Fournit la navigation, la présentation, les bibliothèques et la zone `#np-contenu`. Au départ, elle contient « Chargement… » |
| [js/notes-viewer.js](https://github.com/michaellaunay/logikascium/blob/ef4a0315452bd31b0a174b5f5558bc629ba5ffaa/js/notes-viewer.js) | Interprète l'adresse, trouve les fichiers, charge le texte et compose la page dans le navigateur |
| [js/excalidraw-svg.js](https://github.com/michaellaunay/logikascium/blob/ef4a0315452bd31b0a174b5f5558bc629ba5ffaa/js/excalidraw-svg.js) | Lit le dessin, produit le SVG et demande au lecteur les adresses des notes et des images |

L'ancienne visionneuse `view_markdown.html` et `template.html` appellent `md_to_html.js`. Celui-ci lit `file` et `dir`, prend `principal.md` par défaut et passe par Showdown. Le lecteur actuel conserve `file` mais ignore `dir`. Le script `scripts/md2html.py` n'intervient dans aucune de ces consultations.

## Comment lire une adresse ?

À l'ouverture de `notes.html`, `routerInterne` demande d'abord l'index. Même une adresse complète de note en dépend. Le premier paramètre non vide dans l'ordre `note`, `file`, `dossier` décide de la suite.

| Après `notes.html` | Résultat |
| --- | --- |
| Rien ou `?` | Liste des notes classées par rubrique. Si `_INDEX PRINCIPAL.md` existe, un lien distinct permet de le lire |
| `?dossier=Livres%20de%20cours%2FGNU%20Linux` | Un dossier et ses descendants. `%20` désigne une espace et `%2F` un séparateur de chemin |
| `?note=cours%2FApprendre` | Le lecteur complète le nom en `Apprendre.md`. Il respecte les extensions `.md` et `.excalidraw` fournies |
| `?file=kunereti%2Fpr%C3%A9sentation_kunereti.md` | Ancienne adresse. Le lecteur retrouve `projets/Kunereti/présentation_kunereti.md` par son nom. L'adresse saisie reste dans la barre du navigateur |
| `?note=cours%2FC%2B%2B.md` | C++. Un signe `+` littéral dans un paramètre se lirait comme une espace |
| `?note=cours%2FGNULinux.md#histoire` | Après la mise en forme, le lecteur cherche l'élément dont l'identifiant vaut `histoire` et le fait défiler à l'écran s'il existe |

**Un déplacement.** Pour une note, le lecteur essaie le chemin demandé, puis le dernier nom seul, puis demande le chemin initial à GitHub si rien ne correspond. Un homonyme peut prendre la place de l'ancienne cible. Pour un dossier, `retrouverDossier` garde le chemin s'il existe ou contient des sous-dossiers indexés. Sinon il cherche le même dernier composant, sans distinction de casse, parmi les dossiers de notes. Le chemin le plus court l'emporte. À défaut, le filtre peut donner une liste vide.

**Une navigation interne.** Un clic ordinaire sur un lien dont l'adresse commence par `?` ajoute une entrée à l'historique avec `pushState` et relance le lecteur. `popstate` traite notamment les retours du navigateur. Les clics avec Ctrl ou Cmd gardent le comportement du navigateur. La page conserve son index en mémoire jusqu'au rechargement. Ainsi, revenir à la liste par le fil d'Ariane et recharger la page ont des effets différents.

## À quelle publication appartient la note ?

Prenons une première visite. Les requêtes suivantes concernent les notes seules. Les fichiers du site et les bibliothèques ont déjà été reçus.

```mermaid
sequenceDiagram
    participant L as Lecteur dans le navigateur
    participant C as Stockage local
    participant G as API de GitHub
    participant F as Fichiers bruts
    L->>C: Lire np-index-v3
    C-->>L: Aucune entrée
    L->>G: Demander le dernier enregistrement de master
    G-->>L: Identifiant de publication
    L->>G: Demander son arborescence complète
    G-->>L: Chemins et types de fichiers
    L->>C: Garder l'identifiant et les deux listes
    L->>F: Lire cours/Apprendre.md à cet identifiant
    F-->>L: En-tête et corps
    Note over L: Le visiteur suit le lien Obsidian
    L->>F: Lire cours/Obsidian.md au même identifiant
    F-->>L: En-tête et corps
```

1. `shaDistant` demande `/repos/michaellaunay/NotesPubliques/commits/master` à `api.github.com`, avec `Accept: application/vnd.github.sha` et `cache: "no-store"`. Il attend les 40 chiffres hexadécimaux du dernier commit.
2. `chargerIndex` compare ce numéro au champ `sha` du cache. Si nécessaire, il demande `/repos/michaellaunay/NotesPubliques/git/trees/<référence>?recursive=1`, également avec `no-store`.
3. Il retient les entrées de type `blob`. Les fichiers `.md` et `.excalidraw` donnent `index`, une liste de triplets `chemin`, `nom`, `dossier`. Les autres donnent `fichiers`, une table des chemins par nom de pièce jointe.
4. `adopter` fixe la base des lectures à `https://raw.githubusercontent.com/michaellaunay/NotesPubliques/<référence>/`. `lire` ajoute le chemin, chaque composant étant encodé séparément. Tant que la référence est un numéro de commit, l'index et les textes demandés désignent la même publication.

### Ce que garde le navigateur

| Emplacement | Contenu et durée |
| --- | --- |
| `INDEX`, `FICHIERS` et `BRUT` | Listes et adresse de base de la page en cours. Si `INDEX` existe, `chargerIndex` revient tout de suite |
| `localStorage`, clé `np-index-v3` | Objet `{sha, index, fichiers}` réutilisable entre deux visites. L'écriture peut échouer sans empêcher la lecture. Les anciennes clés `np-index` et `np-index-v2` sont purgées |
| `CACHE_NOTES` | En mémoire, une promesse de lecture par chemin de note **incluse**. Deux inclusions réutilisent la même demande, y compris si elle a échoué. Ouvrir la note seule passe de nouveau par `lire` |

> [!IMPORTANT]
> **Une liste disponible ne garantit pas une lecture hors ligne.** Le stockage local du lecteur ne contient aucun corps de note. Le cache HTTP du navigateur est distinct. Recharger la page relance la vérification auprès de GitHub. Un simple clic dans l'index déjà affiché ne la relance pas.

### Si GitHub répond mal

| Situation au chargement du document | Suite du traitement |
| --- | --- |
| Numéro identique à celui du cache | Reprise des deux listes sans redemander les chemins |
| Numéro nouveau ou cache absent | Reconstruction à partir de l'arbre. Si le numéro est connu, écriture du cache |
| Numéro impossible à obtenir, cache utilisable | Reprise immédiate de l'ancien numéro et de ses listes, avec avertissement |
| Numéro impossible à obtenir, aucun cache | Essai sur `master`. En cas de succès, la branche sert aussi pour les fichiers bruts. La liste n'est pas enregistrée et la branche peut évoluer entre deux lectures |
| Réponse HTTP en erreur pour l'arbre, cache utilisable | Ancien index et ancien numéro avec avertissement, même si le lecteur vient d'apprendre qu'une publication plus récente existe |
| Réponse HTTP en erreur pour l'arbre, aucun cache | « Index indisponible ». Les réponses 403 et 429 entraînent un message sur le quota horaire |
| Échec réseau pendant la demande d'arbre ou réponse JSON illisible | « Index indisponible », même avec un ancien cache. Le repli précédent traite une réponse HTTP reçue en erreur |

## De l'index à la liste

`afficherIndex` met de côté les noms commençant par `_` et ceux qui correspondent à `README`, `LICENSE`, `CNAME` ou `Versions`, sans distinction de casse. Les autres dessins comptent parmi les notes et portent l'étiquette « dessin ». Les fichiers écartés de la liste restent dans l'index.

`listerRubrique` regroupe par dossier. Un nom se terminant par « — Sommaire » passe en tête de son groupe, puis le tri français tient compte des nombres. Les traductions rangées sous `locale/en` restent dans la rubrique `locale`. L'interface de `notes.html` reste en français.

Le champ « Filtrer les notes… » compare la saisie au texte de chaque ligne, étiquette comprise, en minuscules sans retirer les accents. Il masque les lignes et les rubriques sans résultat. Les compteurs gardent leur valeur de départ.

**Pourquoi deux liens ouvrent-ils parfois le même dessin ?** Pour « index thématique », le programme prend la première entrée de la rubrique dont le nom commence par `_INDEX`. Pour « vue graphique », il cherche exactement `<dossier>/_INDEX_<dossier>.excalidraw.md`. Si le dessin vient en premier, les deux choix coïncident. On peut ouvrir directement [l'index écrit des cours](https://www.logikascium.com/notes.html?note=cours%2F_INDEX_cours.md).

## Ce que contrôle le lecteur

Pour une note ordinaire, `separerFrontmatter` reconnaît une ligne `---` dès le début du fichier et une autre entourée de sauts de ligne LF. `js-yaml` lit le contenu entre ces lignes. Le même contrôle intervient dans `afficherNote` et `rendreTransclusions`.

| Fichier reçu | Comportement actuel |
| --- | --- |
| En-tête lu et non vide au sens du test JavaScript, avec `confidentialite: publique` et `publication: [notes-publiques]` | Mise en forme du corps |
| En-tête lu, mais confidentialité différente ou destination manquante | « Note non publiée ». Dans une inclusion, seul le passage est remplacé par le message |
| Délimiteurs absents ou non reconnus | Tout le fichier passe au traitement Markdown, sans fiche |
| Délimiteurs reconnus mais YAML illisible | L'en-tête délimité est retiré. Le corps passe au traitement Markdown sans fiche |
| Dessin autonome ou inclus | Le traceur lit le dessin directement, sans ce contrôle de l'en-tête |

Le test `includes` attend une liste. Sur une chaîne de caractères il accepte aussi une sous-chaîne. Le lecteur ne valide donc pas le schéma OSIA. Le filtrage des fichiers en amont relève de la publication, décrite dans l'[état des lieux](../etat-des-lieux.md).

## Dans quel ordre la page se construit-elle ?

| Ordre | Fonction et résultat observable |
| --- | --- |
| 1 | `transformerLiensObsidian` met le code de côté avec `abriterLeCode`, remplace les inclusions par des emplacements, convertit les liens doubles et restitue le code |
| 2 | `marked.parse` produit le HTML en mode GFM, tableaux compris. `assainir` le passe à DOMPurify avant son insertion dans l'article |
| 3 | `reecrireImagesRelatives` rattache les images au dépôt. `identifierTitres` attribue un identifiant aux titres de niveaux 1 à 6 qui en sont dépourvus. `rendreCallouts` reconnaît les citations à transformer en encadrés |
| 4 | `fildAriane`, `carteMeta`, `sommaire` et l'article remplissent `#np-contenu`. Les titres de niveaux 2 et 3 fournissent le sommaire dès qu'ils sont trois |
| 5 | `rendreTransclusions` lit les notes incluses, appelle `extraireSection` si nécessaire et répète la mise en forme dans chaque emplacement |
| 6 | `rendreMermaid` lance le tracé des diagrammes. Le lecteur attend `rendreExcalidraw`, appelle `rendreFormules` puis cherche l'ancre de l'adresse. Il n'attend pas la fin de `mermaid.run` |

Les [exemples d'écriture](ecrire-une-note.md) détaillent chaque notation. Les versions chargées depuis cdnjs sont marked 12.0.2, DOMPurify 3.1.5, js-yaml 4.1.0, Mermaid 10.9.1, KaTeX 0.16.11 et highlight.js 11.9.0. Le réglage `highlight` passé à marked ne colore pas le code dans cette version. Les polices viennent de Google Fonts.

### Le cas d'un dessin

`excalidrawVersSVG` lit le JSON brut d'un fichier `.excalidraw` ou le bloc `json` d'un fichier `.excalidraw.md`. Il ignore les éléments supprimés et les formes qu'il ne connaît pas. Les images peuvent se trouver dans `files` ou être désignées sous `# Embedded files`. Pour ces dernières, `resoudreFichier` cherche un chemin explicite puis un nom de pièce jointe, en privilégiant la proximité du dossier. Une image sans adresse laisse un cadre avec son nom.

Sur une forme liée, le lecteur cherche une note puis une pièce jointe. Sans cible, la forme reste visible. Une référence à un bloc `^id` ouvre la note en tête. Le SVG produit est inséré directement, sans passage par `assainir`. Un dessin ouvert seul reçoit un fil d'Ariane et un titre d'onglet tirés du chemin.

Si le dessin devrait être réduit à moins de 55 % pour tenir en largeur et dans 78 % de la hauteur de la fenêtre, `adapterGrandDessin` installe un panneau défilant. Il vise le cadre le plus haut, puis le plus à gauche à hauteur égale. Sans cadre, il part de l'ensemble du dessin. Les commandes « − », « + », « Largeur » et « 100 % » conservent le centre de la vue autant que possible.

## Quand la lecture échoue

| Ce que je vois | Ce que je vérifie |
| --- | --- |
| « Chargement… » et la phrase « Ce lecteur a besoin de JavaScript… » | JavaScript est désactivé. Suivre le lien vers [GitHub](https://github.com/michaellaunay/NotesPubliques) |
| « Chargement… » seul persiste | Dans l'onglet Réseau du navigateur, contrôler le chargement de `js/notes-viewer.js` et de marked. Une erreur avant le lancement de `router` peut laisser le texte initial à l'écran |
| « Index affiché depuis le cache local… » | Recharger une fois la connexion rétablie. Le numéro employé pour les fichiers est celui du cache |
| « Index indisponible » | Regarder la réponse à `commits/master` puis à `git/trees/…`. En cas de quota, attendre avant de réessayer |
| « Note indisponible » | Relever le chemin et l'erreur. L'index a été obtenu, mais la lecture du fichier a échoué. Vérifier ce chemin dans le dépôt |
| « Note non publiée » sur une page | Contrôler les deux propriétés de publication dans l'en-tête du fichier lu |
| Texte grisé avec l'infobulle « note non publiée » | Comparer le nom, les majuscules et le chemin avec l'index. Le lecteur n'a pas lu la cible |
| « Note transcluse indisponible », « Section … introuvable » ou « Transclusion circulaire ou trop profonde » | Contrôler respectivement l'accès au fichier, le titre dans la source ou la suite des inclusions |
| « Dessin illisible » | Lire la raison. Pour `compressed-json`, enregistrer le dessin sans compression dans Obsidian avant de le republier |
| « Une erreur est survenue » | Relever le détail affiché et la console. C'est l'erreur que `router` récupère lorsqu'aucun traitement plus précis ne l'a prise en charge |

Pour repartir d'un index vide, la console de la page accepte `window.npViderCache()`. La commande retire les clés d'index du lecteur puis recharge le document. Si GitHub est indisponible, le navigateur perd alors son moyen de repli.

[Rejouer les essais](analyse/controles.md) · [Retour au lecteur de notes](README.md)
