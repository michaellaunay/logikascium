---
titre: "CF Contre-lecture de la reprise du 17 décembre 2026"
type: contre-lecture
statut: brouillon
auteurs:
  - "Codex (agent contre-lecteur)"
langue: fr
date_creation: 2026-12-17
date_modification: 2026-12-17
metadata_verifiees: false
---
# Contre-lecture de la reprise des copies froides

**Avis sur `f66c569` — les trois exemples initiaux ont désormais une réponse. Il reste deux passages où le texte d'une note retirée peut être envoyé.** Le premier est l'envoi manuel du premier jour. Le second se situe entre le dernier contrôle automatique et la libération du verrou. Je recommande de les traiter avant de valider la règle de retrait.

La [sixième demande](../mise-en-place.md) porte sur les corrections du [premier rapport](rapport-codex.md). Les numéros 1 à 41 viennent du [tableau de suivi de Claude](README.md#rapport-de-codex). J'ai comparé `e06f869` à `f66c569828c65db2c849f5240af87a7bc2ca223c`, relu les textes et éprouvé les contrôles sur des copies isolées. Les [réponses Q1 à Q6](../elicitation/journal.md) sont inchangées. Les avis ci-dessous restent des propositions.

## 1. Deux envois à protéger

### Une note retirée pendant la relecture du premier site

Ce troisième enchaînement est indépendant de l'échec de rendu et de la reprise d'un envoi refusé. Un seul poste suffit.

1. [S19, étapes 2 à 4](../analyse/scenarios/19-mettre-en-service.md) prépare les pages. Le HTML de Thêta contient le mot témoin appelé « canari » dans la recette.
2. Pendant la relecture, l'auteur retire Thêta et publie ses notes. La chaîne n'est reliée au site qu'à **l'étape 12**. La branche du site n'a donc pas bougé.
3. À l'étape 8, l'auteur envoie les fichiers déjà relus. C'est l'auteur qui envoie, hors de l'étape 7 du générateur de [D04](../decisions/D04-mise-a-jour-a-la-publication.md). La page de Thêta devient accessible sans JavaScript alors que sa source a été retirée.
4. Le registre envoyé et le registre servi sont identiques. H96 peut répondre « En ligne » en toute conformité avec sa définition.

**Essai à ajouter à R19.** Intercaler le retrait entre préparation et envoi. Aucun fichier contenant le mot témoin ne doit partir. Vérifier les révisions des notes et du site ainsi que le contenu relu juste avant tout envoi de pages fabriquées. Si les entrées ont changé, refaire les pages puis présenter les différences. Étendre cette garantie à [S15, étapes 3 à 7](../analyse/scenarios/15-changer-la-presentation.md). Une commande d'envoi des fichiers relus peut partager ce contrôle avec l'envoi automatique. Le numéro de révision utilisé pour cette vérification peut rester local, sans redater les copies.

### Le retrait arrive juste après le dernier contrôle de T27

[D04, lignes 30–38 et 57–59](../decisions/D04-mise-a-jour-a-la-publication.md) et [T27](../recette.md) prévoient que la seconde commande publie les notes, trouve le générateur occupé et s'arrête. Le test suppose que la première verra le changement. Inverser les deux opérations suivantes suffit à perdre la demande de mise à jour.

| Ordre | Première commande | Seconde commande |
| --- | --- | --- |
| 1 | Termine la vérification des deux dépôts à l'étape 7. Thêta est encore publique en B. | |
| 2 | | Publie D, qui retire le droit de publier Thêta. |
| 3 | | Trouve le verrou des copies occupé et s'arrête. |
| 4 | Envoie les pages de B. La branche du site n'a pas bougé. Libère le verrou. | |

**Résultat possible.** Aucun travail ne reste prévu pour D. Le site conserve Thêta jusqu'à une autre intervention. En prenant une note nouvelle en B, absente du site initial, le même ordre de passage la remet en circulation après son retrait des notes publiques.

J'ai énuméré les dix ordres possibles de cinq opérations dans un modèle réduit. Trois finissent avec les notes en D et le site en B, même en supposant la reprise parfaite si D précède le contrôle. Le calcul est reproductible en annexe. Il ne prédit aucune fréquence en production.

**Essai à ajouter à T27.** Suspendre la première commande après la dernière réponse de GitHub, puis juste après l'envoi et avant la libération du verrou. Dans les deux cas, attendre que les commandes se terminent et contrôler le contenu du site sans troisième intervention. Sur un même poste, une seule file pour tout le cycle, ou une demande conservée jusqu'à son traitement, convient. Le [verrou du coffre](../mise-en-place.md) doit préciser quand il est libéré et inclure la reprise `make copies`. Si le verrou englobe déjà tout le cycle, adapter T27 à cette règle.

**Cas distinct, sur deux postes.** La [recette, ligne 165](../recette.md) en signale la limite. Un ancien exemplaire du coffre peut écraser par envoi forcé le dépôt public après un retrait déjà déployé. Le générateur verrait ensuite une source apparemment légitime. Si ce fonctionnement doit être admis, conditionner le remplacement du dépôt public à la révision distante observée avant la fabrication et interrompre la publication si elle a changé. [Git décrit cette protection avec une valeur attendue explicite](https://git-scm.com/docs/git-push). Garder l'envoi ordinaire du site.

## 2. Cinq cas de recette à préciser

1. **Dépendances d'une ancienne copie.** H94 et T26 règlent le retrait direct d'Alpha. Conserver l'identité des sources de l'ancien rendu, y compris les inclusions indirectes et leurs pièces jointes. [D06, lignes 30–32](../decisions/D06-verification-et-remplacement.md) ne prévoit explicitement l'identifiant que pour la note principale. Tester Alpha retirée, remplacée au même chemin par une autre note publique, avec échec du rendu de Delta. Le nouvel identifiant ne doit pas autoriser les anciens octets. Vérifier aussi un lien entrant vers Delta et sa disparition des sommaires.
2. **Volume des retraits.** Avec 15 copies en B, retirer une note incluse dans trois autres qui échouent au rendu. Le contrôle 3 bis voit un original absent. H94 donne finalement quatre suppressions, soit plus du quart. [D05, ligne 53](../decisions/D05-ne-reecrire-que-ce-qui-change.md) et [D12, ligne 47](../decisions/D12-ce-que-le-generateur-lit-et-ecrit.md) comptent alors des choses différentes. Calculer le plan final dans un répertoire provisoire. Appliquer le seuil aux suppressions finales, signaler tout retrait en attente et lier la confirmation à cette liste exacte.
3. **Preuve du retrait.** Faire servir au serveur de R12 le nouveau registre et l'ancien HTML d'une adresse retirée. H96 ne voit pas l'écart. Après un retrait, garder localement les anciennes adresses et contrôler aussi leurs réponses HTTP, les relais, la version anglaise et les pages dépendantes. Une adresse réattribuée par H66 doit servir la nouvelle identité. Distinguer « registre conforme » et « retrait constaté ». Pour un site publié depuis une branche, [GitHub confirme que la relance déploie la tête actuelle](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site). En cas de passage à un [workflow personnalisé](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs), revoir la consigne de relance, car l'événement initial conserve sa révision.
4. **Traduction seule modifiée.** Fabriquer la copie anglaise en G, avec son avertissement de retard. Garder le français inchangé et remplacer seulement la traduction sur GitHub. Ouvrir la copie avec JavaScript avant de la régénérer. [D08, lignes 31 et 61](../decisions/D08-anglais.md) fait disparaître l'avertissement. H83, D06 ligne 55 et le [croquis 03](../analyse/croquis/03-copie-anglaise.md) autorisent à le garder. Retenir la règle de D08. Préciser aussi la consultation directe de l'anglais quand seule la source française cesse d'être publique. Dans R11, faire expirer la liste gardée entre G et G2 ou jouer explicitement les deux âges de liste.
5. **Anglais le premier jour.** H104 et les [lots](../lots.md) vérifient la présence d'une traduction à la fin du lot 7. Le [README](../README.md) et la question 16 du [besoin](../elicitation/besoin.md) parlent de la mise en service. Tester une traduction arrivée entre ces deux dates. Refaire le constat à partir de la révision effectivement livrée et préciser si Q3 s'applique aux copies anglaises dès ce jour. H104 autorise le report de la vérification, alors que R09 et R11 l'exigent.

## 3. Revue des 41 remarques

« Couvert » signifie que la règle répond à la remarque dans son périmètre et que je n'ai pas trouvé de contradiction sur ce point. « Partiel » indique une règle ou une preuve à compléter. « Choix » signale un arbitrage que la technique ne tranche pas. Sur les 41 points, je classe 17 réponses comme couvertes, 17 comme partielles, 6 comme choix et une comme relevant du coffre. Ce classement inclut les limites des essais, même quand la règle a été corrigée. Les renvois indiquent où j'ai cherché la réponse dans les [hypothèses](../elicitation/hypotheses.md), les [décisions](../decisions/README.md), les [scénarios](../analyse/analyse.md) et la [recette](../recette.md).

| N° | Avis | Vérification et suite proposée |
| ---: | --- | --- |
| 1 | Partiel | H94, D12 et T26 retirent Delta dans le cas initial. Ajouter le remplacement à chemin constant, une inclusion indirecte et la prise en compte des retraits en cascade. |
| 2 | Choix | D12 et T26 conservent le libellé déjà écrit dans la note publique. Préciser cette exception dans H98 et essayer un libellé distinct du titre de la note refusée. |
| 3 | Partiel | H94, T13 et le croquis 05 I couvrent l'arrêt avant écriture. Si l'envoi échoue après suppression locale, les lignes 2 et 6 peuvent annoncer simultanément « supprimée » et « site inchangé ». Tester R14 avec le refus d'envoi de R13 et annoncer le retrait en attente. |
| 4 | Partiel | H95, D04 et T27 corrigent la reprise depuis une source périmée. L'envoi manuel et le changement après le contrôle restent ouverts, voir section 1. |
| 5 | Partiel | H72, D05 et R21 rejettent une liste différente de même taille. Le nombre suffit si la liste mémorisée est celle du compte rendu effectivement confirmé. Invalider une confirmation remplacée dans un autre terminal et recalculer la liste finale. |
| 6 | Partiel | H96, D04, D11, R12 et R19 distinguent envoi et déploiement. Le contrôle par registre ne constate pas le retrait d'une URL. Voir section 2. |
| 7 | Couvert | H20, D06 et T28 imposent une liste fraîche pour toute différence, absence comprise. Expliciter que cette relecture déroge au délai de cinq minutes. |
| 8 | Couvert | H53, R05 et le croquis 02 prennent l'heure de la réponse conservée. Faire franchir une minute à l'horloge de l'essai. |
| 9 | Couvert | H97, D06 et T28 refusent le nouvel identifiant à la place de l'ancienne note. La réattribution après génération est le choix distinct du n° 32. |
| 10 | Partiel | D06, R06 et R08 traitent titre, description, dates et lien. En B, seul le corps d'Alpha change explicitement. Faire varier aussi titre, résumé et licence. Contrôler le pied de page et les données structurées, dont `isBasedOn` après déplacement. |
| 11 | Partiel | H98, T18 et T32 protègent l'affichage direct et les ajouts au sommaire. Essayer aussi une ligne déjà affichée qui perd son droit sans changer de chemin. Définir un identifiant valide et refuser le dessin Markdown sans en-tête, même inclus. |
| 12 | Partiel | D03, D12 et T15 couvrent le SVG seul. T29 semble exiger les noms et résumés dans le plan du site, qui n'en prévoit aucun. Contrôler chaque champ là où il est prévu. Distinguer le test sans JS des requêtes GitHub autorisées par D06 avec JS. |
| 13 | Couvert | D04, D05 et T30 admettent un changement du seul registre et exigent une seconde exécution sans différence. |
| 14 | Choix | D06 et question 18 consignent le catalogue. Sans lui, H80 ne couvre qu'une partie du retard des alias. Un alias existant peut changer de cible. Conserver « non vérifiée » si le site ne peut établir la résolution actuelle. |
| 15 | Partiel | D08 et R11 traitent le retour du français au texte d'origine. H83 et D06 divergent encore quand seule la traduction change. |
| 16 | Partiel | H102, D08 et T31 vérifient chemin et `uid_source`. Ajouter une mauvaise langue, puis une traduction dont la source perd son autorisation avant régénération, avec accès direct. |
| 17 | Choix | Le croquis 02 expose les deux rédactions. R05 teste téléphone et annonce vocale. Conserver le lien source explicite en anglais et éprouver aussi le changement après remplacement. |
| 18 | Partiel | L'accueil d'essai et le parcours de R10 sont présents. H104 laisse un intervalle entre fin du lot 7 et ouverture effective. |
| 19 | Couvert | D07 distingue la lecture autonome de l'indexation. Pour vérifier le critère des 150 notes, compléter R01 et R19 par un contrôle du corps HTML reçu pour chaque adresse, GitHub coupé. |
| 20 | Partiel | D07 et D08 précisent les langues et le bloc de pied de page. Faire vérifier les trois adresses des deux côtés par R09. H105 ignore le changement du contenu de Delta quand Alpha change. [Google rattache la date à la modification significative de la page](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap). Omettre `lastmod` si cette date n'est pas fiable. |
| 21 | Couvert | H92, S20 et R20 ont le relevé initial, les trois projets et les quatre observations. La synthèse de la recette, ligne 157, parle encore des seuls cours. |
| 22 | Couvert | Le lot 0 attend 166 copies et 166 adresses après résolution de la collision. Le corpus de référence en donne bien 165 avant correction. |
| 23 | Choix | H11, D02 et question 15 présentent les deux voies. S19 suppose le renommage. Ajouter à T14 les cas `!.md`, `index.md` et l'exception héritée en anglais si elle est retenue. |
| 24 | Choix | Les comptes de H01 et D07 concordent. La question 1 du besoin lie encore copie et indexation. Séparer les décisions permet de lire les brouillons hors des résultats. |
| 25 | Couvert | H101, D07 et T4 prévoient les métadonnées manquantes. La date de copie reste obligatoire. Donner explicitement un `uid` au petit dessin de la recette, en plus de ses propriétés de publication. |
| 26 | Partiel | H47, H100 et T18 distinguent 43 notes, une image et neuf occurrences restantes. D12 ligne 37 et D11 ligne 74 oublient l'image seulement liée. R01 devrait aussi utiliser une image liée qui n'est montrée par aucune note. |
| 27 | Partiel | H99 et T3 distinguent les titres répétés. D06 étape 6 et S06 étape 5 repèrent encore la position par le seul titre. Tester le deuxième « À retenir » et les quatre renvois sans cible de la section 4. |
| 28 | Couvert | H04, D09 et le lot 0 utilisent les blocs reconnus et deux chronométrages. Les trois cours constituent un échantillon de 722 blocs sur 972. |
| 29 | Couvert | T18 conserve les deux fuseaux et la coloration. Les 296 dates lues comme objets et l'absence d'appel à `highlight` fondent les deux essais. |
| 30 | Couvert | D09 et le croquis 01 placent le résumé et la table en tête. La mesure demandée porte bien sur le fichier final avant compression. |
| 31 | Couvert | H103, D05, D10, S03 et T17 prévoient anciens chemins et registre local avant GitHub. Refuser un repli ambigu si plusieurs fichiers portent le même nom. |
| 32 | Choix | H66, D10 et T20 transfèrent l'adresse et le signalent. Un ancien favori peut désormais ouvrir une autre note. Le risque reste à accepter expressément. |
| 33 | Partiel | D11, T10 et le lot 0 prévoient les deux CV et un essai préalable. [GitHub indique le recours à un workflow pour les liens symboliques](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site). Préférer de vrais PDF sous les noms stables ou [un paquet sans liens](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages). H91 ne contient pas ce détail. |
| 34 | Coffre | Le défaut de lecture est signalé dans la mise en place, ligne 254. Le code lu le conserve. Voir section 5. |
| 35 | Couvert | D04, H24 et R18 lancent la mise à jour après un envoi réellement réussi, même si une erreur est renvoyée ensuite. R18 reste une simulation. |
| 36 | Partiel | T19 distingue les traductions simulées. R13 teste `copies`. D04 ligne 79 délègue à la chaîne l'intention d'envoyer. Les commandes du coffre acceptent encore `0`. |
| 37 | Couvert | S18 vise `cours/Docker.md`, dans le texte et le diagramme. S21 actualise le périmètre du coffre avant celui du site. |
| 38 | Couvert | L'entrée 8 du journal consigne les huit avis séparément. La question 6 du besoin attribue encore à Q1 l'écriture directe sur la branche servie. Q1 impose l'enchaînement. H26 reste à décider. |
| 39 | Partiel | Les trois défauts initiaux sont corrigés. Dix variantes sont rejetées. Quatre nouveaux cas passent encore, voir section 4. |
| 40 | Couvert | Le glossaire distingue les trois empreintes. S07 lit Diagramme à l'étape 5 et S11 lit Note publique à l'étape 7. La matrice régénérée le confirme. |
| 41 | Couvert | Les fiches 11 et 14 sont rectifiées. Les contrôles expliquent le passage à CRUD et renvoient à R01 pour l'image. Le registre d'essai de T18 est prévu au lot 2. |

## 4. Ce que j'ai reproduit

### Contrôles de la spécification

Le `make -C docs controle` de `f66c569` passe sur une extraction isolée. Aucun fichier régénéré ne diffère. Les 10 variantes de `make eprouver` sont rejetées pour les motifs attendus. La dixième concerne l'index des fiches QQOQCP. J'ai recompté 14 hypothèses modifiées et 12 ajoutées, 27 essais modifiés et 7 ajoutés, 11 décisions et 16 scénarios repris. Le [croquis 05](../analyse/croquis/05-compte-rendu.md) présente bien les exemples A à I. Les 54 essais décrivent les vérifications du futur système.

J'ai ensuite relancé le contrôle complet après une seule altération à la fois, chaque fois sur une nouvelle copie de `docs/` avec `js/`. Les quatre cas suivants rendent le code de sortie 0, y compris les dix épreuves internes du vérificateur.

| Altération reproductible | Lacune du [vérificateur](../../scripts/verifier.py) | Contrôle proposé |
| --- | --- | --- |
| Ajouter R23, scénario 23, dans la recette et R23 au lot 9, sans créer S23 | La présence de chaque R attendu est vérifiée dans un seul sens | Comparer les deux ensembles de numéros |
| Garder la ligne de T26 en vidant ses quatre cellules de contenu | L'identifiant suffit | Refuser une action ou un résultat attendu vide |
| Dans l'index QQOQCP, faire pointer le libellé 11 sur `14.md` sans changer les nombres | Le fichier existe, seuls les nombres du libellé sont comparés | Comparer libellé, cible et numéro de la fiche |
| Dupliquer T26 en plaçant deux espaces autour du second identifiant dans sa cellule | La détection des lignes exige exactement un espace | Découper les cellules et retirer les espaces avant de compter |

### Corpus et liens

J'ai repris l'archive [NotesPubliques aa8cec8](https://github.com/michaellaunay/NotesPubliques/tree/aa8cec8a92e5e5ea1c1c20d397be77e1d5021275) pour comparer les deux lectures à données constantes. Le [programme de mesure](rapport-codex.md) retrouve **53 liens grisés**, dont 43 vers des notes publiques, un vers une image existante et neuf autres. Il retrouve aussi **972 blocs Mermaid dans 94 notes**.

Après transformation par le lecteur et Marked, avant nettoyage, j'ai comparé les fragments décodés aux identifiants obtenus par la fonction `slug` du [lecteur](../../../js/notes-viewer.js) sur le texte des titres. Les 268 liens internes écrits sans nom de fichier ont chacun une cible. Les doublons d'identifiant touchent 31 notes pour les titres de niveaux 2 et 3 de la table des matières, 36 pour les niveaux 1 à 6.

**Quatre des huit liens entre notes qui visent une partie précise n'atteignent aucun titre avec cette règle.** Voici les endroits où les reproduire sur cette révision.

| Fichier et ligne de départ | Destination demandée |
| --- | --- |
| `cours/Pandas.md`, 333 | Jupyter Notebook et Google Colab — Durée de l'import des fichiers |
| `cours/Pandas.md`, 334 | Même cours — Commandes shell. Le titre présent est « 9. Commandes shell depuis un notebook ». |
| `cours/Projet Encadré.md`, 458 | Obsidian — Utiliser notre feuille de style CSS |
| `cours/Sécurité avec Python.md`, 50 | Architecture des logiciels — 3. Documenter l'architecture logicielle |

T3 demande un élément unique pour tout lien avec fragment. Avant de le rendre bloquant, corriger les quatre renvois dans les sources, ou définir le repli quand la note est connue et la section absente. Une solution consiste à garder le lien vers la note, à signaler le fragment perdu dans le compte rendu et à tester ce cas. D06 doit conserver aussi le rang du titre quand l'internaute lit une partie de titre répété.

## 5. Deux risques dans les commandes actuelles du coffre

J'ai relu uniquement l'outillage pertinent du coffre. Ces deux cas restent indépendants de la fabrication des copies.

- `scripts/publier.sh`, lignes 248–255 et 334. Une branche existante dont la récupération échoue peut être traitée comme une première publication sans traduction. Avant tout envoi, distinguer absence confirmée et échec de lecture. Dans un dépôt d'essai, simuler une découverte réussie suivie d'un échec de récupération, puis vérifier qu'aucun envoi n'a eu lieu.
- Le `Makefile`, lignes 121–126, transmet `POUSSER` aux deux scripts. `scripts/publier.sh`, lignes 270 et 323, et `scripts/traduire.sh`, ligne 75, testent si la valeur est vide. **`POUSSER=0` peut donc envoyer des notes ou des traductions.** Réserver l'envoi à `1` et tester les deux commandes avec des dépôts factices, en couvrant option absente, `0`, `1` et valeur invalide. R13 teste uniquement la future commande `copies`.

Aucune publication, traduction, modification du coffre ni mise en ligne n'a été exécutée. Les constats ci-dessus reposent sur le code et sur les règles écrites. Aucun incident réel de republication n'a été observé.

## Annexe — reproduire la vérification des ordres de passage

La première commande possède déjà le verrou des copies. Elle vérifie les révisions (`v`), envoie (`e`) et libère le verrou (`f`). La seconde publie le retrait (`p`), puis demande la mise à jour des copies (`m`). La branche du site ne reçoit aucune autre écriture concurrente. Le modèle suppose que le recalcul réussit quand le changement est détecté. Il isole la conséquence de l'abandon de la seconde demande, sans simuler Git, les pannes ou les délais de l'hébergeur.

```python
from itertools import combinations
# Modèle réduit de T27 selon D04, étapes 3, 7 et 8. B = Thêta publique, D = retirée.
def essai(ordre,attendre=False):
    source,site='B','A'
    en_cours,attente=True,False
    valide=False
    for etape in ordre:
        if etape=='v': # fin du contrôle de l'ancienne fabrication, avec reprise si nécessaire
            copie=source
            valide=True
        if etape=='e': # envoi ordinaire du site, le second a laissé la branche intacte
            assert valide and site=='A'
            site=copie
        if etape=='f': # libération du verrou
            en_cours=False
            if attente:site=source
        if etape=='p':source='D' # nouvelle publication des notes
        if etape=='m': # sa demande de mise à jour des copies
            if not en_cours:site=source
            elif attendre:attente=True
    return source,site
for attendre in (False,True):
    erreurs=[]
    for i,j in combinations(range(5),2):
        ordre=list("vef")
        ordre.insert(i,'p')
        ordre.insert(j,'m')
        resultat=essai(ordre,attendre)
        if resultat[0]!=resultat[1]:erreurs.append((''.join(ordre),resultat))
    print("relance" if attendre else "abandon",erreurs)
```

Les ordres `vpmef`, `vpemf` et `vepmf` laissent le site en B pour un dépôt public en D. En mémorisant la demande et en la traitant à la libération du verrou, le même modèle ne produit plus de retard final. Une période transitoire entre les deux envois reste possible. Si aucun ancien contenu ne doit être envoyé après un retrait, sérialiser la publication des notes et celle du site dès le début du cycle.
