---
titre: "CF Contre-lecture indépendante de la spécification des copies froides"
type: contre-lecture
statut: brouillon
auteurs:
  - "Codex (agent contre-lecteur)"
langue: fr
date_creation: 2026-12-17
date_modification: 2026-12-17
metadata_verifiees: false
---
# Copies froides — contre-lecture du 17 décembre 2026

**Avis proposé — conserver la page HTML autonome par note et par langue. Corriger le retrait, la vérification et la publication avant la mise en service.** Le risque le plus grave est de remettre en ligne un texte retiré. Deux enchaînements distincts le permettent, même si les 47 essais prévus réussissent.

Cette lecture porte sur la spécification `471c83d` de `spec/copies-froides`, le lecteur du site `ef4a031` et les 536 fichiers de [NotesPubliques à la révision aa8cec8](https://github.com/michaellaunay/NotesPubliques/tree/aa8cec8a92e5e5ea1c1c20d397be77e1d5021275). J'ai consulté la méthode MU26 et l'outillage de publication et de traduction du coffre. Ce rapport laisse en l'état les six [réponses de l'auteur](../elicitation/journal.md), les [hypothèses](../elicitation/hypotheses.md) et les documents relus.

## 1. Trois cas à ajouter à la recette en priorité

Les noms et les états ci-dessous viennent du [dépôt d'essai de la recette](../recette.md). Ce sont des contre-exemples aux règles proposées. Le générateur reste à construire.

### 1.1. Delta conserve le texte retiré d'Alpha

**Bloquant pour Q2.** Dans l'état A, Delta inclut la deuxième partie d'Alpha. Rendre Alpha interne, puis faire échouer le rendu de Delta. [D12](../decisions/D12-ce-que-le-generateur-lit-et-ecrit.md) supprime la page d'Alpha, alors que [D04](../decisions/D04-mise-a-jour-a-la-publication.md), H63 et T11 conservent l'ancienne page de Delta. Le texte d'Alpha y reste consultable sans JavaScript. Le test actuel sur Thêta couvre un lien simple.

**Règle proposée.** Le retrait est prioritaire sur la conservation d'un ancien rendu. Avant de réutiliser une page, vérifier que toutes les sources de son contenu restent autorisées, y compris les inclusions indirectes, dessins, pièces jointes et sources françaises des traductions. Régénérer les pages concernées avec une mention générique « Note indisponible ». Si le rendu échoue et que cette garantie manque, retirer aussi la page dépendante et ses liens. Si la génération entière est bloquée, signaler « Retrait non déployé » et donner une procédure de reprise.

**Essai complémentaire à T5, T11 et T22.** Placer une chaîne unique dans la partie incluse, constater sa présence chez Delta en A, puis provoquer le retrait et la panne ensemble. Rechercher la chaîne dans toute la sortie publiée, y compris HTML, SVG, JSON et XML. Vérifier également la disparition des fichiers devenus orphelins. Garder T11 pour une erreur de rendu où toutes les sources restent publiques. L'historique Git accepté en Q2 reste hors de ce contrôle.

### 1.2. Une publication lente rétablit une note supprimée

**Bloquant pour Q2.** La publication A prépare les copies. B publie ensuite un retrait et met le site à jour. L'envoi de A est refusé. D04 prévoit de reprendre à l'étape 3 avec le site récent et **les anciennes notes de A**. A peut ainsi republier le texte retiré par B.

**Règle proposée.** Sérialiser `publier`, `traduire` et `copies` pour un même site. Associer chaque fabrication aux deux révisions de départ. Si l'une a changé avant l'envoi, abandonner le résultat et reprendre depuis les deux dépôts actualisés. Aucune écriture forcée sur le site. Si plusieurs postes publient, un verrou local ne suffit plus. Confirmer une suppression massive avec le nombre **et** une empreinte de la liste des identifiants retirés, du périmètre et des révisions. Le même nombre peut désigner une autre liste.

**Essai complémentaire à R13 et R21.** Suspendre A, terminer B, reprendre A et vérifier que le retrait reste effectif. Refuser également une confirmation portant sur une autre liste de même taille. Distinguer dans le compte rendu « notes envoyées », « copies envoyées » et « version en ligne vérifiée ». Prévoir de relancer un déploiement échoué même si aucun fichier ne change.

### 1.3. Une ancienne liste masque une copie neuve

**Important pour Q3.** Le navigateur a vu l'état A il y a deux minutes. Il ouvre la copie d'Iota, créée en B. À l'étape 2 de [D06](../decisions/D06-verification-et-remplacement.md), Iota manque. La page peut annoncer un retrait avant d'atteindre l'étape 4 bis qui exige une liste fraîche. Le même défaut touche les déplacements.

| Observation | Comportement proposé |
| --- | --- |
| Liste en mémoire identique aux dépendances de la page | Donner l'heure réelle de la dernière vérification, jamais l'heure de réouverture |
| Écart quelconque, chemin absent compris | Relire la révision distante avant tout masquage, déplacement ou remplacement |
| Échec, délai dépassé, 403, 429, réponse incomplète ou [arbre Git tronqué](https://docs.github.com/en/rest/git/trees) | Laisser la copie lisible avec l'état « non vérifiée » |
| Révision fraîche et complète, même identifiant public, nouveau chemin | Charger la note depuis cette révision et mettre à jour le lien GitHub |
| Identifiant absent ou publication révoquée de façon certaine | Appliquer H16 si retenue. Ne jamais substituer une autre note ayant repris le chemin |

**Essai complémentaire à R05–R08.** Jouer A en mémoire puis B sur le site, réseau disponible puis coupé. Rejouer avec un ancien chemin repris par un nouvel identifiant et avec une réponse tronquée. Contrôler texte, heure, titre, description, licence, données structurées et lien source après remplacement. Le masquage dans un navigateur laisse le HTML initial disponible jusqu'au déploiement du retrait.

## 2. Vérifier ce qui est public et ce qui est à jour

### Une même règle pour le générateur, les sommaires et le lecteur

Le [lecteur actuel](../../../js/notes-viewer.js) passe directement aux dessins aux lignes 461–465. Aux lignes 484–485 et 620–622, il ne refuse une note que si l'en-tête a été lu. Le [sommaire dynamique](../analyse/croquis/04-sommaire.md) propose d'ajouter un nouveau fichier d'après son nom. L'anglais d'Êta, écarté par R22, pourrait ainsi revenir dans la navigation.

- Exiger un en-tête lisible, un identifiant valide et unique, `confidentialite: publique` et une **liste** `publication` contenant exactement l'élément `notes-publiques`. Appliquer le contrôle avant d'émettre le moindre lien, titre ou alias, y compris pour un dessin Markdown. Réserver l'exception H64 aux pièces jointes brutes référencées par une source autorisée.
- Pour une note refusée, harmoniser D12 qui réserve son nom au terminal, puis l'affiche dans la mention d'inclusion. Tester aussi le sommaire après activation de JavaScript, l'accès direct et le registre.
- Nettoyer la sortie HTML et SVG finale, y compris le SVG ouvert seul. Échapper séparément les valeurs insérées dans les attributs et le JSON-LD. Contrôler les requêtes réseau sans JavaScript. Les recommandations de [DOMPurify côté serveur](https://github.com/cure53/DOMPurify#running-dompurify-on-the-server) insistent sur une version maintenue de jsdom et sur les modifications après nettoyage.

### Séparer les adresses du site de la version des notes

Le [registre de D05](../decisions/D05-ne-reecrire-que-ce-qui-change.md) sait quelles copies le site a produites. Il ne peut pas prouver qu'un alias, un droit de publication ou une traduction vient de changer sur GitHub si la fabrication a échoué. De plus, un alias hors périmètre suffit à modifier le registre sans changer une seule copie. Corriger le critère de non-enregistrement de D05 en comparant **toute la sortie**.

**Option à mesurer.** Faire produire par les deux commandes de publication des notes un petit catalogue versionné des seules entrées autorisées. Y ranger chemin, identifiant, langue, alias, empreinte Git du fichier et, pour l'anglais, identifiant et empreinte de la source. Une sérialisation d'essai des 472 entrées Markdown donne environ 92 ko, 32 ko compressés, hors textes et pièces jointes. Le registre du site garde les adresses présentes et anciennes. Cette option élargit explicitement le travail dans l'outillage du coffre.

Le navigateur lit la révision, puis le catalogue et les contenus à **cette même révision**. Garder la temporisation de H20 pour ménager le [quota GitHub partagé par adresse IP](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api). Sans catalogue, relire les en-têtes nécessaires et s'abstenir de conclure à l'identité quand la vérification reste incomplète.

### Traductions et fraîcheur du français

[D08](../decisions/D08-anglais.md) reconnaît deux calculs, mais sa règle « tant que la traduction n'a pas changé » laisse un cas indécidable avec les seules empreintes Git. Dans `scripts/osia/traduction.py`, lignes 153–154, 559–560, 607–608 et 659–660, `empreinte_source` contient les **32 premiers caractères hexadécimaux du SHA-256 du texte français complet** lu en UTF-8 avec normalisation des fins de ligne. L'empreinte Git d'un fichier est différente. J'ai retrouvé le bon `uid_source` et la bonne empreinte sur les dix traductions publiques, toutes hors du périmètre.

1. Associer chaque traduction publique de langue `en` à une seule source française publique par `uid_source`. Vérifier les deux identités même si les chemins concordent.
2. À la fabrication, calculer le retard avec la règle du traducteur. Conserver ce résultat et les deux empreintes Git observées.
3. Réutiliser le résultat si les deux fichiers sont inchangés. Si l'un change, refaire la comparaison avec le texte français de la même révision, ou son empreinte calculée dans le catalogue. En cas d'échec, signaler que la vérification n'a pas abouti.
4. Compléter R11 par **F → G → retour au texte F** sans modifier l'anglais. L'avis de retard doit apparaître, puis disparaître. Essayer aussi une source absente, un `uid_source` différent et deux traductions concurrentes.

## 3. Ce que voit le lecteur, ce que peut trouver le moteur

**Garder un bandeau visible dans le HTML initial**, au-dessus du titre, avec de vrais liens soulignés. Les [croquis 02](../analyse/croquis/02-bandeau.md) et [03](../analyse/croquis/03-copie-anglaise.md) peuvent être raccourcis. Les passages entre crochets ci-dessous sont les libellés des liens.

> **Copie du 1er décembre 2026.** Elle peut être périmée. [Consulter l'original sur GitHub]

> **Copy made on 20 December 2026.** It may be out of date. [View the published translation on GitHub]
>
> **Machine translation, not reviewed.** The [French original] is the reference.

Après vérification, préférer « Copie du 1er décembre. Conforme à la version GitHub vérifiée le 8 décembre à 15 h 32. » En anglais, « Matches the English version checked on GitHub on … » reste compatible avec un avertissement de retard sur le français. Après remplacement, désigner clairement la version relue et rappeler la date de la copie initiale. Vérifier le retour à la ligne sur téléphone et l'annonce du changement par un lecteur d'écran sans déplacer le focus.

**Rendre l'anglais accessible dès la première traduction**, avant la mise en service du [lot 8](../lots.md). La publication courante peut déjà en produire. Avancer le contrôle des paires et la navigation statique du lot 9. Tester le chemin sans JavaScript depuis l'accueil vers le sommaire français, puis « English », Zêta et enfin « Êta (in French) ». T24 suppose un lien vers Zêta absent de [l'accueil actuel](../../../index.html). Préparer un accueil d'essai qui le contient. Vérifier le même parcours avec zéro traduction et après retrait de la dernière.

**Affiner [D07](../decisions/D07-moteurs-de-recherche.md) et R20.** [Google peut exécuter JavaScript](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics). La cause de l'absence de référencement n'est pas établie. La livraison vérifiable est une réponse HTTP 200 lisible sans script, accessible par des [liens HTML avec un libellé](https://developers.google.com/search/docs/crawling-indexing/links-crawlable), même si GitHub est indisponible.

- Conserver le [canonique HTTPS propre à la page](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) et le lien GitHub. Pour chaque paire indexable, écrire sur les deux pages le même ensemble [hreflang](https://developers.google.com/search/docs/specialty/international/localized-versions), incluant la page elle-même, l'autre langue et, si H34 est retenue, `x-default` vers le français. Aucune adresse anglaise fictive.
- Garder `isBasedOn`. [`sdDatePublished`](https://schema.org/sdDatePublished) date la déclaration structurée. La date de copie reste explicite en clair. Vérifier [`data-nosnippet`](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag) sur `div`, `span` ou `section`, y compris à l'intérieur du pied de page. Renseigner [`lastmod`](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) pour les changements significatifs. L'omettre si seule la date de fabrication est connue.
- Avant déploiement, relever un état initial dans Search Console si disponible. Ajouter aux dix cours de H92 des projets et, dès que possible, une paire traduite. À un et trois mois, distinguer découverte, exploration, indexation et canonique retenu. Ni l'indexation ni le texte exact de l'extrait ne sont garantis.

## 4. Résultats sur le corpus public

| Vérification | Résultat et amélioration proposée |
| --- | --- |
| [Adresses D02](../decisions/D02-adresses.md) | 91 cours + 59 notes de projets + 16 dessins Markdown = **166 copies pour 165 adresses**. Le dessin brut est à part. Corriger le lot 0, ligne 63, qui attend 167 adresses. |
| Collision Kunereti | `KR Analyse.md` et `KR _Analyse.md` produisent `/note/fr/projets/kunereti/analyse/kr-analyse.html`. Autoriser une exception déclarée par identifiant, par exemple `kr-index-analyse.html` pour la seconde, héritée en anglais. Bloquer les autres collisions, les segments vides et le conflit `index.md` avec le sommaire `index.html`. |
| Statut | 57 brouillons, dont 56 dans Kunereti. Les 88 notes à `metadata_verifiees: false` forment un autre ensemble. Définir séparément le droit de publier, le statut rédactionnel et le choix d'indexation. |
| T1 et T4 | Les 473 Markdown incluent le README. 472 passent les deux conditions de publication. Quatorze dessins du périmètre n'ont ni titre, ni résumé, ni langue, ni date de création. Fixer la langue par le contexte, un libellé descriptif de secours et les champs facultatifs. Ne pas inventer de date. |
| Liens grisés, T18 | Avant nettoyage, **53 occurrences**, dont **43** ont une cible française publique unique par casse ou alias. Le comptage simplifié 56/44 est reproductible, voir ci-dessous. Conserver la liste source, cible, emplacement et résultat attendu. Vérifier le DOM final, y compris les exemples dans du code. |
| Ancres, T3 et T17 | Le [lecteur](../../../js/notes-viewer.js) exige un nom devant `#`. J'ai relevé 268 formes `[[#…]]` encore littérales hors blocs de code dans 12 notes, dont le [sommaire du cours SEO](https://github.com/michaellaunay/NotesPubliques/blob/aa8cec8a92e5e5ea1c1c20d397be77e1d5021275/cours/SEO.md#L68-L87). Traiter les liens internes et les titres répétés, dont 22 « Intention » dans `Design patterns.md`. Contrôler que chaque fragment atteint un seul élément. |
| [Diagrammes D09](../decisions/D09-ce-qui-est-trace-a-l-avance.md) | 983 lignes d'ouverture dans 96 notes selon le comptage textuel. Marked produit **972 blocs Mermaid dans 94 notes** avant nettoyage. Un exemple Markdown peut contenir de telles lignes. Mesurer sur les blocs réellement interprétés, puis comparer temps et poids d'un premier tracé et d'une mise à jour incrémentale. |
| Dates et coloration | 296 des 300 dates sont lues comme objets. La fonction `highlight` passée à Marked n'est jamais appelée dans la mesure. Tester dates seules dans deux fuseaux et coloration du HTML effectif. |
| Poids | Le cours OSIA atteint environ 2,32 Mo avant nettoyage et gabarit. Mesurer le HTML final non compressé, placer résumé et sommaire en tête et signaler les dépassements de la [limite de lecture de Googlebot](https://developers.google.com/search/docs/crawling-indexing/googlebot). |

**D'où peut venir l'écart de T18.** En retirant les blocs délimités par trois accents graves, puis le code en ligne et les cibles PNG, je retrouve exactement **56 et 44**. La fonction `abriterLeCode` du lecteur tient compte de la longueur des délimiteurs. Elle protège quatre exemples de `cours/Obsidian OSIA…md`, lignes 23092, 23119, 23145 et 23146, dont une référence à « Obsidian OSIA ». Le lecteur grise en revanche le lien simple vers un PNG dans `cours/Systèmes numériques.md`, ligne 1782. On obtient donc 56 − 4 + 1 = 53 et 44 − 1 = 43. Cette reconstruction explique les deux écarts possibles sans présumer du script employé le 16 décembre.

Pour les [anciennes adresses D10](../decisions/D10-anciennes-adresses.md), mémoriser aussi les anciens chemins sources. Résoudre `?note=` et `?file=` par le registre local avant tout accès à GitHub, fragment compris. Essayer un renommage de dossier suivi d'un renommage de fichier, réseau GitHub coupé, cache navigateur vide. H66 et T20 peuvent réattribuer un lien diffusé à une autre note. Préférer réserver les anciennes adresses ou demander un arbitrage explicite en cas de réutilisation.

## 5. Mise en service et chaîne de publication

**D11 et T10.** `git ls-files --stage` donne le mode `120000` pour `CV.pdf` et `CV_en.pdf`. Ce sont deux liens symboliques vers les PDF du 17 novembre 2026. Le [déploiement consulté](https://github.com/michaellaunay/logikascium/actions/runs/46742592919) a réussi. Le risque concerne le changement de mode de publication. [GitHub documente un workflow Actions pour les liens symboliques](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) et [exclut les liens du paquet déployé](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages).

Je propose de construire un répertoire publiable explicite, d'y copier les deux PDF sous leurs noms stables et d'en exclure les outils, jeux d'essai et `docs/`. Comparer les octets des deux CV aux originaux datés, puis vérifier les liens historiques, les réponses 404, HTTPS, un retrait et le sort voulu de `/principal.html`. Faire d'abord cet essai sur une préversion. [D11](../decisions/D11-servir-le-site-tel-quel.md) surestime l'effet de [`.nojekyll`](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site). Ce fichier désactive Jekyll. Il reste des [limites de déploiement](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) et les fichiers bruts exposés restent accessibles. [`robots.txt` ne garantit pas la désindexation](https://developers.google.com/search/docs/crawling-indexing/robots/intro).

**Points constatés dans l'outillage du coffre, en lecture seule.**

| Emplacement | Risque | Modification proposée |
| --- | --- | --- |
| `scripts/publier.sh`, lignes 248–255 et 334 | Si la branche existe mais que la récupération échoue, la branche d'erreur dit qu'il n'y avait aucune traduction. L'envoi forcé ultérieur peut perdre des traductions. | Interrompre l'envoi si l'état précédent est inconnu. Tester la panne après découverte de la branche. |
| `scripts/traduire.sh`, lignes 50–88 | Après une traduction partielle, un envoi peut réussir puis la commande se terminer avec 1 ou 3. | Déclencher H24 sur l'envoi réellement réussi, avant de rendre le code d'erreur. Tester aussi la simulation et l'absence de changement. |
| `scripts/publier.sh`, lignes 267–282 | En simulation, le traducteur calcule un plan. Le résultat ne prédit pas exactement les nouvelles traductions. | Dans T19, distinguer les copies calculées des traductions à venir. Exiger explicitement `POUSSER=1` pour envoyer, car un test de chaîne non vide accepte aussi `0`. |
| S18 et S21 | `DOSSIER=cours LIMITE=1` ne sélectionne pas nécessairement Docker. Dans S21, le coffre doit connaître `chantiers` avant de pouvoir le publier. | Fixer la seule source éligible dans le jeu d'essai et reprendre la limite dans le diagramme de S18. Dans S21, préciser le changement de `perimetre_public` dans `scripts/osia/schema.yaml` avant celui du site. |

## 6. Huit arbitrages proposés à l'auteur

| Hypothèse | Avis de contre-lecture |
| --- | --- |
| H01 | Conserver toutes les copies autorisées avec leur statut visible. Par prudence éditoriale, proposer [`noindex`](https://developers.google.com/search/docs/crawling-indexing/block-indexing) sur les brouillons, hors plan du site, avec exceptions explicites. **Cela laisse 93 notes candidates, dont seulement 3 projets.** Si l'objectif premier est de faire découvrir Kunereti, autoriser les pages de présentation choisies. Cette règle ne rend aucun contenu privé. |
| H04 | Décider après le chronométrage du lot 0. Privilégier des SVG locaux nettoyés, réutilisables par empreinte du bloc, du moteur et de ses réglages. Garder le texte dépliable en cas d'échec. Pour les cartes cliquables, séparer « Ouvrir en grand » des liens internes au dessin. |
| H09 | Garder `/note/fr/cours/docker.html` et son équivalent anglais, avec l'exception Kunereti explicite. |
| H15 | Garder le bandeau permanent, avec la date de copie et l'heure effective du contrôle. |
| H16 | Suivre l'identifiant. Masquer uniquement après constat fiable du retrait. Une panne conserve l'état « non vérifiée ». |
| H26 | Conserver la commande unique de Q1. Préférer une sortie contrôlée publiée automatiquement, avec relecture des changements du générateur. Le compte rendu produit après envoi ne peut empêcher une erreur de publication. |
| H28 | Diriger les anciens liens vers les copies par le registre local. Garder le lecteur pour le reste. |
| H35 | Livrer ensemble navigation, avertissements et vérification bilingues sur les copies. L'extension du lecteur aux autres dossiers peut suivre. |

## 7. Portée réelle des contrôles MU26

La régénération par `make -C docs controle` sur une copie de travail a reproduit les fichiers à l'identique. Les comptes annoncés concordent, avec 66 termes, 18 objets, 22 scénarios, 93 hypothèses, 12 décisions, 6 croquis et 47 essais répartis en 10 lots. **Ce sont 47 descriptions d'essais.** L'exécution du cache et du déploiement reste à réaliser.

J'ai soumis trois variantes indépendantes au [vérificateur](../../scripts/verifier.py), lignes 115–151. Chacune retourne un succès. Ces variantes sont à conserver comme tests négatifs.

| Altération | Pourquoi elle passe | Contrôle à ajouter |
| --- | --- | --- |
| Dupliquer la ligne T1 | Les identifiants sont mis dans un ensemble | Compter les occurrences avant dédoublonnage |
| Rattacher R02 au scénario 1 | Seul l'identifiant R02 est recherché | Comparer aussi la colonne du scénario |
| Enlever toutes les lignes R et T | Les contrôles sont conditionnés par une liste non vide | Refuser une recette vide et exiger un R par scénario, même si la lecture du tableau a échoué |

**Vérifications de vocabulaire et de la matrice.** J'ai recompté séparément trois termes du [suivi](../analyse/suivi.md), hors gabarit et code. Les totaux concordent. « Diagramme » apparaît 8 fois en S02 et S07, « Identifiant » 9 fois en S08, S17, S18 et S21, « Empreinte » 5 fois en S05, S06, S11 et S18. Le [glossaire](../analyse/glossaire.md) gagnerait à distinguer l'empreinte Git, celle de la source traduite et celle de la page hors date. Deux opérations à revoir parmi les 27 citations indirectes et les 49 mentions sans lettre ressortent particulièrement.

- [S07, étape 5](../analyse/scenarios/07-lire-sans-github.md) trace les diagrammes. La matrice ne signale aucune lecture de Diagramme.
- [S11, étape 5](../analyse/scenarios/11-lire-une-traduction-en-retard.md) ouvre la copie française. La lecture supplémentaire de Note publique n'est pas décrite à cette étape.

Ce pointage par un agent laisse ouverte la validation humaine demandée par la méthode.

**Autres incohérences à corriger lors de la reprise.** La [fiche 11](../analyse/qqoqcp/11.md) demande de retrouver la même partie du cours, tandis que S11 et H59 arrivent en haut de page. La [fiche 14](../analyse/qqoqcp/14.md) rattache l'en-tête illisible à H64 au lieu de H81. Les [contrôles](../analyse/controles.md) donnent CR–D pour la page relais, la [matrice](../analyse/crud.md) donne CRUD. Le contrôle de l'image renvoie à T11, qui teste l'échec du rendu de Delta. Enfin, T18 dépend des alias du registre avant sa livraison au lot 3. Prévoir un registre d'essai au lot 2.

## Annexe de mesure

Les comptages de liens et de blocs portent sur le HTML produit avant DOMPurify. Ils ne mesurent ni le DOM final, ni le succès du tracé dans un navigateur. Les réglages Pages en production, les résultats Search Console et l'effet d'un déploiement réel n'ont pas été vérifiés. Aucune commande de publication ou de traduction n'a été exécutée.

<details>
<summary>Reproduire les mesures de liens et de diagrammes</summary>

Dans un répertoire isolé, placer `js/notes-viewer.js` de `ef4a031` et extraire l'archive Git de `aa8cec8a92e5e5ea1c1c20d397be77e1d5021275` de NotesPubliques sous `public/`. Enregistrer ce bloc dans `rejouer.cjs`. Versions de la mesure — Node 22.22.1, Marked 12.0.2, js-yaml 4.1.1. Le site charge js-yaml 4.1.0. L'instrumentation expose en mémoire les fonctions du lecteur avant le démarrage du navigateur.

```js
const fs = require("node:fs")
const {marked} = require("marked")
const lire = nom => fs.readFileSync(nom, "utf8")
const original = lire("js/notes-viewer.js")
const moduleLu = original.replace(
    'const chemin = resoudre(cible.trim(), dossier);',
    'const chemin = resoudre(cible.trim(), dossier); if (!chemin) window.manques.push(cible.trim());'
).replace('window.addEventListener("popstate", router);',
    "Object.assign(window, {adopter, separerFrontmatter, transformerLiensObsidian, resoudre}); return;")
const v = {}
require("node:vm").runInNewContext(moduleLu, {window:v, jsyaml:require("js-yaml")})
const noms = fs.readdirSync("public", {recursive:true}).sort()
const notes = noms.filter(p => /\.(md|excalidraw)$/i.test(p)).map(chemin => {
    const {meta, corps} = v.separerFrontmatter(lire("public/"+chemin))
    return {chemin, meta, corps, nom:chemin.split("/").pop().replace(/\.md$/, ""),
            dossier:chemin.split("/").slice(0,-1).join("/")}
})
v.adopter("aa8cec8", notes, {})
const fr = notes.filter(n => n.meta?.confidentialite === "publique" &&
    Array.isArray(n.meta.publication) && n.meta.publication.includes("notes-publiques") &&
    !n.chemin.startsWith("locale/"))
const sources = fr.filter(n => /^(cours|projets)\/.*\.md$/.test(n.chemin) &&
    !n.chemin.endsWith(".excalidraw.md"))
let simples = 0, cibles = 0, lignes = 0, avecLignes = 0
let gris = 0, retrouves = 0, blocs = 0, avecBlocs = 0, appels = 0
for (const n of sources) {
    const brut = (n.corps.match(/^\x60{3}mermaid/gm) || []).length
    lignes += brut
    if (brut) avecLignes++
    const simplifie = n.corps.replace(/\x60{3}.*?\x60{3}/gs, "")
        .replace(/\x60[^\x60\n]*\x60/g, "")
    const unique = cible => fr.filter(m => [m.nom, ...(m.meta.aliases || [])]
        .some(a => a.toLowerCase() === cible.toLowerCase())).length === 1
    for (const m of simplifie.matchAll(/(?<!!)\[\[([^\]|#]+?)(?:#([^\]|]+))?(?:\|([^\]]*))?\]\]/g)) {
        const cible = m[1].trim()
        if (v.resoudre(cible, n.dossier) || /\.png$/i.test(cible)) continue
        simples++
        if (unique(cible)) cibles++
    }
    v.manques = []
    const md = v.transformerLiensObsidian(n.corps, n.dossier)
    const html = marked.parse(md, {gfm:true, highlight(s) { appels++; return s }})
    const nombre = (html.match(/<pre><code class="language-mermaid">/g) || []).length
    blocs += nombre
    if (nombre) avecBlocs++
    gris += (html.match(/<span class="np-lien-mort"/g) || []).length
    retrouves += v.manques.filter(unique).length
}
console.log({simples, cibles, lignes, avecLignes})
console.log({notes:sources.length, gris, retrouves, blocs, avecBlocs, appels})
```

Avec `node rejouer.cjs`, la première ligne donne le comptage simplifié `{ simples: 56, cibles: 44, lignes: 983, avecLignes: 96 }`. Le lecteur produit avant nettoyage `{ notes: 150, gris: 53, retrouves: 43, blocs: 972, avecBlocs: 94, appels: 0 }`. Le dernier compteur porte sur la fonction `highlight`.

</details>
