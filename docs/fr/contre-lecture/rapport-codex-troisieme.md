---
titre: "CF Troisième contre-lecture de Codex"
type: contre-lecture
statut: brouillon
auteurs:
  - "Codex (agent contre-lecteur)"
langue: fr
date_creation: 2026-12-18
date_modification: 2026-12-18
metadata_verifiees: false
---
# Troisième contre-lecture des copies froides

**Avis sur `2986744`. Je garderais H106 et le tour complet de H107. Je suspendrais la validation de la garantie de retrait dans deux situations.** Sur deux postes, le retrait peut ne provoquer aucune écriture du site. Sur un seul poste, la mise en service laisse passer des publications entre le premier envoi et le branchement de la chaîne. Dans les deux cas, on peut lire sans JavaScript une page dont le dépôt public ne donne plus le texte.

J'ai suivi la [septième demande](../mise-en-place.md) et confronté le [deuxième rapport](rapport-codex-reprise.md) aux [deux tableaux de suivi](README.md#second-rapport-de-codex). Cette liste distingue les enchaînements permis par les règles, les points à préciser avant de programmer et les choix du porteur du projet. Les [six réponses du journal](../elicitation/journal.md) sont inchangées. Aucun incident réel de publication n'a été constaté.

## 1. Deux cas à traiter avant de valider le retrait

### 1.1. Deux postes et un retrait qui ne change aucun fichier du site

[H95 et H107](../elicitation/hypotheses.md), [D04, lignes 82 à 91, 122 et 127](../decisions/D04-mise-a-jour-a-la-publication.md), [D05](../decisions/D05-ne-reecrire-que-ce-qui-change.md), [T27 et limite de la recette, ligne 170](../recette.md).

**Le second poste peut avoir terminé avec succès sans que la branche du site ait avancé.** Cela suffit à invalider la garantie d'état final de D04. Aucun poste n'a besoin de forcer l'envoi du site ni de republier d'anciennes notes.

| Ordre | Dépôt public des notes | Branche du site |
| --- | --- | --- |
| 1 | Au départ, une note distincte appelée Lambda est absente. | Le site est à jour, sans Lambda. |
| 2 | Le premier poste publie Lambda, seule nouveauté. | Il fabrique sa copie, obtient les deux dernières réponses de l'étape 7, puis attend avant l'envoi. |
| 3 | Le second poste part bien de cette publication et retire Lambda en supprimant le fichier. Les autres fichiers reprennent exactement leur état de départ. | Il refait tout. Les copies, le registre, les sommaires et le plan correspondent déjà à ce qui est sur la branche. D05 prescrit zéro enregistrement. Le second poste termine. |
| 4 | Lambda est toujours absente. | Le premier poste reprend. Sa base est encore la tête de la branche. Son envoi ordinaire réussit. L'hébergeur peut servir Lambda pour la première fois. |

Le site peut rester ainsi jusqu'à une autre intervention. [Le contrôle de Git sur la branche visée](https://git-scm.com/docs/git-push) ne voit pas un changement dans l'autre dépôt. Même une condition explicite sur l'envoi des notes passerait à l'étape 3. H96 peut ensuite confirmer avec exactitude que le site sert le dernier envoi.

**Essai proposé pour T27.** Ajouter cette variante au troisième cas, avec un mot témoin dans Lambda. La retirer entièrement évite l'alerte de l'état D de la recette, où le fichier de Thêta existe encore avec un en-tête interne. Exiger que la seconde commande ne crée aucun enregistrement du site. Reprendre la première, attendre la fin des deux commandes et lire la branche puis le site d'essai sans JavaScript. Chercher le témoin et vérifier l'adresse, le registre et le plan. Vérifier aussi ce que chaque commande a annoncé.

**Amélioration proposée.** Pour le premier déploiement, réserver à un seul poste les envois des notes, des traductions et des copies, avec le tour pris avant construction. Si plusieurs postes doivent publier, faire passer tous les envois par une même file ou un verrou commun aux postes, y compris les mises à jour qui n'écrivent rien. À défaut, redemander la révision des notes après chaque envoi du site, relancer depuis la nouvelle source ou signaler explicitement le retard. Ce dernier contrôle, écarté à la ligne 122 de D04, détecte le cas ci-dessus. Il laisse possible une exposition transitoire et dépend de la survie du processus.

### 1.2. Un seul poste entre les étapes 8 et 12 de la mise en service

[S19, lignes 69 à 74](../analyse/scenarios/19-mettre-en-service.md), [R19 et T33](../recette.md), [lot 8](../lots.md), H96, H104 et H106.

1. L'envoi de l'étape 8 refait les copies. Lambda est encore publique. L'envoi est correct et le tour est rendu.
2. Avant que l'hébergeur ait mis les pages en ligne, l'auteur publie un retrait. Même avec le verrou du coffre, le tour est libre. L'exemplaire réservé ne sera indiqué à la chaîne qu'à l'étape 12.
3. À l'étape 9, l'hébergeur sert le premier envoi, Lambda comprise. `make copies EN_LIGNE=1` trouve les bons octets. L'étape 11 soumet aux moteurs un plan qui contient encore Lambda.
4. L'étape 12 configure les publications futures. Elle ne demande aucun rattrapage. Une traduction arrivée au même moment peut aussi rester sans traitement.

T33 couvre le retrait **avant** l'étape 8. Ici, l'envoi précède le retrait et la toute première mise en ligne peut le suivre. Le problème est la perte de la demande de mise à jour, au-delà du délai normal de déploiement. Q1 et la promesse du [lot 8](../lots.md) demandent que les copies suivent dès l'ouverture.

J'ai simulé quatre moments possibles pour le retrait après l'envoi initial. Avant la mise en ligne, entre la mise en ligne et le constat, ou entre le constat et le branchement, le constat est positif et le site finit en retard. Après le branchement, la chaîne le rattrape. Ce calcul suppose que l'hébergeur finit par servir le dernier envoi et que les mises à jour effectivement lancées réussissent.

**Essai et amélioration proposés.** Sur le site d'essai, suspendre l'hébergeur après l'envoi, publier le retrait, puis libérer l'hébergeur. Rejouer après la vérification et avant le branchement. Préparer l'exemplaire réservé à l'avance, activer l'enchaînement dans le même tour que l'envoi initial, avant de rendre le tour. En cas d'interruption, garder le démarrage signalé comme incomplet. Vérifier la concordance avec les notes puis le service effectif avant la soumission aux moteurs. Une dernière vérification suivie d'un branchement séparé laisserait un nouvel intervalle.

## 2. Ce que montrent les ordres de passage

J'ai d'abord énuméré les placements des opérations de la seconde commande parmi celles de la première. Pour les deux postes, j'ai ensuite énuméré les entrelacements de séquences complètes et rejeté ceux où les contrôles ne permettent pas la suite prévue. Je retrouve les douze nombres publiés. Le [programme de Claude](../../scripts/ordres_de_passage.py) traite bien le cas où rien ne change, ligne 62. C'est l'initialisation, ligne 113, qui interdit au retrait de retrouver le site de départ.

| Règle et état initial du site | Ordres | Retards finaux silencieux | Ordres avec envoi périmé | Ordres avec abandon signalé par le modèle |
| --- | ---: | ---: | ---: | ---: |
| Renoncement immédiat, A | 10 | 3 | 3 | 0 |
| Attente après publication, A | 4 | 0 | 1 | 0 |
| Tour complet sur le poste, A | 1 | 0 | 0 | 0 |
| Deux postes, A | 63 | 0 | 14 | 6 |
| Deux postes, site initial déjà identique au résultat du retrait | 58 | **3** | 17 | 0 |

Le dernier cas se représente en initialisant le **site** à `D`, les **notes** restant à `B`. Ces lettres représentent ici les contenus du modèle. La recette concrète emploierait Lambda, car Thêta a déjà une copie en A et B change aussi Alpha, Delta et Iota. Les trois ordres sont `VpmveEFf`, `VpmveEfF` et `VpmvefEF`. Les majuscules désignent le premier poste. Le second publie (`p`), prépare (`m`), vérifie (`v`), constate qu'il n'a rien à envoyer (`e`) et termine (`f`). Le premier avait vérifié (`V`) avant le retrait et envoie (`E`) après `e`. Seule la position des fins change. **Trois ordres décrivent ici le même défaut. Ces décomptes ne mesurent aucune probabilité.**

### Reproduction sans toucher aux fichiers du projet

Depuis la racine, ce programme Python rejoue la variante sur le modèle livré, dans un répertoire temporaire. Il n'appelle ni Git ni le réseau. Les deux dernières lignes de sortie montrent aussi l'effet d'un contrôle supplémentaire lors d'une reprise.

```python
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory

texte = Path("docs/scripts/ordres_de_passage.py").read_text(encoding="utf-8")
depart = 'depart = ("B", "A",'
assert texte.count(depart) == texte.count('return repartir("e")') == 1
with TemporaryDirectory() as dossier:
    fichier = Path(dossier) / "modele.py"
    for reprise in ("e", "v"):
        for initial in ("A", "D"):
            code = texte.replace(depart, f'depart = ("B", "{initial}",')
            code = code.replace('return repartir("e")', f'return repartir("{reprise}")')
            fichier.write_text(code, encoding="utf-8")
            fins = run_path(str(fichier))["ordres"]("deux postes")
            print(reprise, initial, len(fins),
                  sum(m[0] != m[1] and not m[5] for m in fins),
                  sum(m[4] > 0 for m in fins), sum(m[5] for m in fins))
```

```text
e A 63 0 14 6
e D 58 3 17 0
v A 99 0 15 18
v D 94 3 18 0
```

### Pas, pannes et acteurs à ajouter

1. **Reprise.** Ligne 57, une divergence au contrôle conduit directement à l'envoi. Après un refus d'envoi, ligne 61, la reprise repasse par le contrôle. D04 annonce un retour à l'étape 3 dans les deux cas. Décomposer aussi la première reprise change les nombres et conserve les trois retards. La phrase « une reprise y réussit toujours » des [contrôles](../analyse/controles.md) mérite une précision. Dans six ordres sur 63, une commande signale déjà un abandon après une deuxième divergence. L'état final est alors correct grâce à l'autre poste.
2. **Expiration du tour.** D04, étape 0, ne publie rien si l'attente expire avant la construction. Le [croquis 05, ligne 3 du tableau](../analyse/croquis/05-compte-rendu.md) indique pourtant `make copies POUSSER=1`. Cette reprise ne publiera jamais le retrait resté dans le coffre. Rappeler la commande de publication ou de traduction initiale avec ses options dans ce cas. Réserver la reprise des seules copies au cas où les notes sont déjà envoyées. T27 ne fait expirer que ce second cas. Même là, l'erreur est annoncée, sans garantie de rattrapage automatique.
3. **Interruption et réponse perdue.** Arrêter la chaîne juste après l'acceptation des notes, avant le lancement des copies. Le verrou se libère, rien ne garde le travail à finir. Simuler aussi un site qui accepte l'envoi, puis coupe la réponse. Distinguer « refusé » et « résultat inconnu ». Conserver avant l'envoi une trace locale du travail en cours, vérifier les deux révisions au prochain démarrage et signaler toute reprise nécessaire. Le modèle s'arrête à la branche envoyée. Tester l'hébergeur comme troisième acteur, indépendamment de la réussite de Git.
4. **Une préparation locale concurrente.** À la ligne 80 de D04, `make copies` écrit sans prendre le tour dans le dossier qui sert aussi à l'envoi de l'auteur. Suspendre cette préparation avec une ancienne Delta contenant le témoin d'Alpha. Après le retrait, laisser l'envoi de l'auteur vérifier la copie corrigée de Delta à l'étape 5, puis faire écrire l'ancienne préparation avant l'étape 6. Les dépôts distants n'ont pas besoin de bouger pendant cet envoi. Un contrôle des seuls chemins ajoutés serait insuffisant. Dans un dépôt temporaire, j'ai vérifié que l'index contient alors le témoin si l'on ajoute le fichier du dossier de travail. [Git prend son contenu au moment de l'ajout](https://git-scm.com/docs/git-add). C'est un risque de réalisation. Verrouiller les écritures dans un même exemplaire ou construire l'enregistrement à partir du plan isolé. Comparer les octets et les suppressions de l'arbre Git candidat au plan avant l'envoi, en vérifiant aussi l'absence de fichiers étrangers.

## 3. Règles à préciser et essais proposés

### 3.1. Une copie impossible à refaire et les pages qui la citent

- [D12](../decisions/D12-ce-que-le-generateur-lit-et-ecrit.md) et H106 exigent de refaire toute page envoyée. H63, H94, D04 et T11 conservent une ancienne copie quand son rendu échoue et que ses sources restent publiques. Distinguer une fabrication nouvelle d'une conservation autorisée. Pour cette dernière, exiger des octets déjà publiés et vérifiables, ainsi que les dépendances de **cet ancien rendu**. Une copie locale retouchée ou seulement préparée ne suffit pas. Rejouer T11 avec une retouche locale et le premier envoi de S19.
- T26 retire correctement Delta quand Alpha disparaît. Il suppose que la copie d'Iota, qui cite Delta, peut être refaite. Faire échouer aussi Iota. Elle ne contient pas Alpha, donc H94 permet de la garder, mais son ancien lien vers Delta est mort, en contradiction avec H109, T3 et l'étape 5 de D04. Un arrêt général peut alors laisser l'ancien site avec Alpha. Déterminer les pages réellement conservables, renoncer aux copies impossibles à corriger qui pointent dans le vide, puis recalculer les liens et le seuil H72 jusqu'à stabilisation. Essayer aussi une référence circulaire.
- Si une traduction valide se met en forme alors que sa note française publique n'a plus de copie, H109 conduit à GitHub, H38 et [D08](../decisions/D08-anglais.md) promettent une copie française. Q6 demande un lien vers la note française. Proposer le fichier français public en secours et supprimer les déclarations de langue visant une copie absente. Après réparation, contrôler le lien dans chaque sens, les trois déclarations de langue sur chaque copie et le retour des relais.

### 3.2. Une ancienne confirmation redevient valable

[D05, paragraphe sur le volume](../decisions/D05-ne-reecrire-que-ce-qui-change.md), H72, T34 et R21. Le compte sur le plan final et le rang d'une annonce remplacée règlent les deux exemples du rapport précédent. D05 oublie cependant l'annonce après une mise à jour terminée.

1. À partir de B, I annonce treize suppressions. Le premier terminal conserve la commande `SUPPRIMER=13`.
2. Revenir à B et terminer une mise à jour normale. L'annonce est oubliée.
3. I2 annonce une autre liste de treize suppressions. Comme elle ne remplace aucune annonce en attente, elle accepte de nouveau `SUPPRIMER=13`.
4. La commande restée visible dans le premier terminal confirme la liste du second sans que l'auteur l'ait lue.

**Proposition.** Conserver le nombre lisible et donner à chaque nouvelle annonce, première comprise, une référence qui ne sera jamais réattribuée. La lier à la liste précise, au site et à sa base. Refuser une référence absente, périmée ou déjà consommée. Rejouer aussi après perte du fichier local des annonces. Le cas ne requiert aucune publication simultanée.

### 3.3. Deux règles de lecture du français se contredisent

- [D06, lignes 58 et 59](../decisions/D06-verification-et-remplacement.md) juxtapose les deux règles. Dans G → G3, H83, D08 ligne 62, le [croquis 03](../analyse/croquis/03-copie-anglaise.md) et R11 demandent le calcul du retard à partir du français courant. H110 ne permet de relire le français que si son empreinte a changé. Or l'empreinte GitHub conservée ne suffit pas au calcul du traducteur. **Garder la règle H83** et lire le français une fois quand l'un ou l'autre fichier change. Autre possibilité, garder aussi l'empreinte calculée selon la règle du traducteur et la réutiliser seulement si le fichier français est identique. Faire vérifier par R11 les lectures effectuées et la réponse quand le français ne se lit pas.
- T22 exerce bien l'accès direct après F → F2. Ouvrir aussi le [sommaire anglais déjà servi](../analyse/croquis/04-sommaire.md), avec une liste fraîche. Sa traduction est inchangée, seule la source française perd son droit. D06 ligne 61 et le croquis décrivent la relecture de chaque note listée modifiée, sans préciser comment invalider cette ligne anglaise. Vérifier aussi les deux fichiers depuis le sommaire. Essayer séparément la limite de vingt lectures et une liste de moins de cinq minutes qui confirme encore l'ancienne page. H20 permet ce dernier délai, y compris pour S08.

### 3.4. Reprise et constat de mise en ligne

- **Relecture de l'auteur.** T33 traite un dépôt en retard avant le départ. Faire bouger la branche entre les pas 4 et 5 de l'envoi manuel. D04 renvoie généralement à l'étape 3, qui remet l'exemplaire réservé à l'état distant. Le dossier de l'auteur peut contenir ses propres enregistrements locaux. Refuser d'y appliquer cette remise en état. Préserver son travail et redemander une relecture si le résultat change. Dans [S12, étape 9](../analyse/scenarios/12-publier-et-mettre-a-jour-les-copies.md), le contrôle précède encore l'enregistrement, contrairement aux étapes 6 et 7 de D04.
- **Preuve du retrait.** H96 et R16 couvrent maintenant le registre neuf avec un ancien HTML. Pour plusieurs envois sans constat intermédiaire, réunir tous les chemins touchés et comparer chacun à **son état dans la dernière révision visée**. Une page réécrite deux fois ne peut servir les deux versions. Inclure une adresse créée puis retirée entre deux constats, même si les deux états extrêmes sont identiques. Tester la perte du repère local, un ancien relais, une page anglaise, une image et une inclusion. Garder le repère précédent en cas d'échec. Le croquis 05 doit distinguer une adresse retirée encore lisible, une adresse légitimement reprise et un fichier présent dont les octets diffèrent.
- **Portée du constat.** H96 compare le site à l'envoi. La concordance de cet envoi avec les notes relève d'une vérification distincte. Afficher séparément le résultat de chacune, avec la révision examinée. Si les notes changent pendant le constat, laisser leur concordance à confirmer.

## 4. Vérification des deux tableaux de suivi

Les numéros ci-dessous reprennent [le suivi de Claude](README.md#second-rapport-de-codex). « Couvert » indique qu'une règle écrite répond au cas examiné et que je n'ai pas trouvé de contradiction sur ce point. Les essais désignent les exigences de la [recette](../recette.md). Leur exécution fonctionnelle viendra avec le logiciel.

### Les treize remarques du deuxième rapport

| N° | Résultat et emplacement vérifié |
| ---: | --- |
| 1 | **Cas initial couvert.** H106, D04, D05, D12, S15 et S19, fiches 15 et 19, croquis 05 J, T33 et R19 imposent la nouvelle passe. Refaire convient. Restent le démarrage après envoi, la reprise et la conservation d'un ancien rendu, sections 1 à 3. H60 fixe un objectif de durée encore à mesurer. |
| 2 | **Partiel.** H107, H95, D04, S13, fiches 12 et 13, glossaire, croquis 05 K et T27 couvrent l'attente locale. La garantie entre postes est fausse. Limiter aussi la promesse de la question 21 aux commandes qui aboutissent sur un même poste. Un scénario supplémentaire est facultatif. |
| 3 | **Coffre.** Mise en place, état des lieux, D04 et fin de recette distinguent une publication concurrente d'un coffre déjà ancien. La condition proposée au dépôt des notes ne règle pas le cas 1.1. |
| 4 | **Couvert pour les inclusions.** H94, D05, D06, D12, objets et T26 suivent les identifiants indirects et refusent la substitution au même chemin. H109, D10 et S14 traitent les liens entrants quand les pages se refont. Ajouter le double échec de la section 3.1. |
| 5 | **Partiel.** H72, D04, D05, D12, T34, R21 et croquis 05 comptent les suppressions finales. Un nouveau cycle d'annonces peut réutiliser une confirmation, section 3.2. |
| 6 | **Cas initial couvert.** H96, D04, D11, R16 et croquis 05 H séparent le registre conforme du retrait constaté. Compléter le contrôle de plusieurs envois, section 3.4. |
| 7 | **Partiel.** Les croquis 02 et 03, S08, T22 et R11 ont bien changé. D06, H83 et H110 restent incompatibles pour G3, section 3.3. |
| 8 | **Règle présente.** H104, D08, lots, README et question 16 réservent les copies anglaises au lot 9 complet. S19 commence sans traduction. Ajouter à R19 une première traduction pendant la relecture, avec et sans lot 9 disponible. |
| 9 | **Couvert pour les quatre cas.** Les programmes rejettent aussi les quatre variantes supplémentaires annoncées. Limites en section 5. |
| 10 | **Couvert.** H108, T3, T18, fiche 01, état des lieux et croquis 05 décrivent le repli et le signalement. D03 et D09, cités par H108, ne reprennent pas explicitement ce repli. |
| 11 | **Couvert.** H99, D06, S06, R06 et croquis 02 emploient le rang du titre. Le second « À retenir » est essayé. |
| 12 | **Coffre.** La lecture en échec est signalée, avec un essai factice dans la mise en place. Elle reste possible dans le programme. |
| 13 | **Coffre.** D04, lot 7 et mise en place réservent les envois à `1`. R13 teste les copies. Les deux commandes actuelles du coffre restent à corriger et à éprouver séparément. |

### Les 41 remarques du premier rapport reprises dans le second

| N° | Résultat et limite éventuelle |
| ---: | --- |
| 1, 3, 4, 5, 6 | T26, R14, T27, T33, T34, R21 et R16 couvrent les exemples. R14 rejoue bien le refus d'envoi et signale le retrait en attente. Voir les réserves des sections 1 à 3. |
| 2 | H98 et T26 distinguent le nom « Alpha » du titre « La première lettre ». Choix maintenu à la question 20. |
| 7, 8, 9 | H20, D06, T28 et R05 distinguent l'absence, le changement d'identité et la réponse conservée. R05 fait passer plus d'une minute. |
| 10 | B3, D06, R06 et R08 font varier et contrôlent les champs demandés, y compris l'adresse de l'original déplacé. |
| 11 | H98, H64, D12, T15 et T32 précisent l'identifiant, le dessin inclus et la ligne déjà affichée. Une source française modifiée seule dans l'index anglais reste à éprouver. |
| 12, 13 | T29 contrôle chaque champ au bon endroit et distingue les requêtes avec ou sans JavaScript. T30 conserve le cas du seul registre modifié. |
| 14, 32 | Les limites des autres noms et des adresses reprises sont écrites dans H80, D06, H66 et D10. Les questions 18 et 19 restent à trancher. |
| 15, 16, 17, 18 | R11 garde le lien français et distingue les deux âges de liste. T31 couvre la mauvaise langue et la mauvaise source. T22 couvre F2. Voir les remarques 7 et 8 ci-dessus. Le texte du bandeau reste à trancher à la question 17. |
| 19 | R01 contrôle la totalité du petit corpus. **R19 exige un bandeau et le texte d'une note à chaque adresse du plan**, alors que D07 et R04 y mettent aussi l'accueil et les sommaires et en excluent les copies de dessins. Vérifier les réponses de toutes les adresses, le texte et le bandeau des copies de notes, les index selon leur fonction et les dessins depuis le registre. |
| 20 | R09 vérifie les trois déclarations des deux côtés. H105, D07 et R04 traitent l'inclusion sans date. Ajouter une inclusion datée plus récente que sa note parente, puis son retrait, pour vérifier la date annoncée quand le contenu change. |
| 21, 22 | La synthèse de la recette compte les sept cours et les trois projets. Le lot 0 conserve le contrôle des adresses après résolution de la collision. |
| 23, 24, 25 | S19 admet les deux voies. T14 teste `!.md` et `index.md`. La question 1 sépare copie et indexation. Le petit dessin a son identifiant. Le cas traduit de T14 nécessite le lot 9, alors que T14 est au lot 3. |
| 26, 27 | H64, D11, D12 et R01 couvrent l'image seulement liée. H99, H108, T3, T18 et R06 couvrent les titres et les parties absentes. |
| 28 à 31 | Les mesures de diagrammes, les dates, le code et la présentation ne changent pas. D10 et T17 ajoutent le nom de fichier ambigu, avec choix par le lecteur. |
| 33 | H91, D11 et question 23 recommandent de vrais fichiers. Les deux CV sont toujours des liens symboliques. |
| 34 à 36 | Les points du coffre sont signalés. R18 reste une simulation de la traduction incomplète après envoi. T19 et R13 ne remplacent pas les essais des valeurs de `POUSSER` dans le coffre. |
| 37, 38 | L'ordre de changement du périmètre et le cas Docker subsistent. La question 6 et l'entrée 9 distinguent Q1 et H26. |
| 39 | Les quatre anciennes fausses spécifications sont rejetées. Voir section 5. |
| 40, 41 | Le glossaire, les fiches et la matrice régénérée restent cohérents sur les points signalés. Les listes de citations et de données à relire manuellement subsistent. |

## 5. Contrôles reproduits et limites

J'ai comparé `f66c569` à `29867448f69d8afcca38cc9b1b94be7c5bc2fea1`. Le contenu de `docs/` et de `js/` du dernier enregistrement concorde avec la copie isolée prise au début de la relecture. Le passage de 105 à 110 hypothèses comprend 16 reprises de fond et une retouche de décompte dans H46, explicitée avant H106. Sur 56 essais, 24 lignes existantes sont modifiées et deux ajoutées. Les six réponses Q1 à Q6 sont identiques, mot pour mot.

`make -C docs controle` réussit sur la copie isolée. Les six contrôles laissent les fichiers régénérés identiques. Les 18 variantes de [`eprouver_verifier.py`](../../scripts/eprouver_verifier.py) sont rejetées pour le motif attendu. J'ai ensuite rejoué la commande complète sur sept autres copies indépendantes. Le contrôle détecte deux modifications de D04, le passage de zéro à un retard silencieux sur la ligne des deux postes et la suppression de cette ligne. Les cinq variantes ci-dessous rendent le code 0.

| Altération isolée | Explication et proposition |
| --- | --- |
| Dans D04, échanger seulement les libellés « La seconde attend le tour avant de publier » et « Deux postes, sans tour commun » | `nombres_cites` lit les nombres par position. Vérifier la règle associée à chaque triplet. |
| Dans le même tableau, échanger seulement les titres des deux dernières colonnes | Le sens des mesures est inversé. Vérifier aussi les en-têtes du tableau concerné. |
| Dans la recette, isoler T34 du tableau par une ligne vide, puis réduire T34 à deux cellules, `T34` et `Le quart` | [`verifier.py`](../../scripts/verifier.py) accepte une largeur inconnue hors tableau. Imposer le tableau prévu et sa largeur aux lignes R, T et H. |
| Ajouter la ligne R01 une seconde fois sous le nom R1 et affecter R1 au lot 3 | Les identifiants sont différents, le numéro de scénario identique. Exiger la forme canonique ou compter les lignes par numéro de scénario. |
| Déplacer T34 du lot 3 vers un nouveau lot 10, sans autre changement | Le vérificateur contrôle l'affectation unique, ce qu'il fait correctement. Si l'on veut aussi garantir la cohérence du plan, comparer les lots à leurs démonstrations. L'épreuve actuelle du lot supplémentaire échoue parce qu'elle duplique un essai. |

**Périmètre.** Les vérifications portent sur la proposition et des simulations locales. Les 56 essais fonctionnels restent à exécuter lors de la réalisation. Je n'ai pas refait les mesures du corpus public ni vérifié le service réel. Dans le coffre, j'ai lu uniquement le `Makefile` et les scripts `publier.sh` et `traduire.sh`. Le premier script regroupe encore des échecs de lecture et l'absence de traduction aux lignes 248 à 257 et force l'envoi ligne 334. Les tests de chaîne vide sont encore présents aux lignes 270 et 323 du premier script et à la ligne 75 du second. Aucune note privée lue, aucune commande de publication ou de traduction lancée. Ce rapport est le seul fichier ajouté au projet.
