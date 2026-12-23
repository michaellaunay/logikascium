---
titre: "CF Dixième contre-lecture de Codex"
type: contre-lecture
statut: brouillon
auteurs:
  - "Codex (agent contre-lecteur)"
langue: fr
date_creation: 2026-12-23
date_modification: 2026-12-23
metadata_verifiees: false
---
# Dixième contre-lecture des copies froides

**La reprise conserve les neuf réponses. Elle suspend bien la première mise en ligne des copies à la réponse sur les brouillons. Je garderais cette précaution et je corrigerais d'abord la question sur les passages sensibles.** Dans l'état proposé, le site peut encore servir le passage en anglais après une mise à jour réussie. C'est une différence importante pour décider du délai de retrait.

J'ai comparé `370917d`, le [neuvième rapport](rapport-codex-neuvieme.md) enregistré dans `0dd984e` et les corrections de `c98c817`. Les deux derniers enregistrements sont apparus en cours de lecture. Le contenu de `docs/` est identique à la copie sur laquelle j'ai commencé les essais. Les lignes citées se rapportent à `c98c817`. J'ai pris pour guide la quatorzième demande de la [mise en place](../mise-en-place.md), lignes 436 à 484. Les mots de l'auteur sont ceux du [journal](../elicitation/journal.md). Je n'ai pas la conversation d'origine avec Claude.

| Quand agir | Constat | Ce que je propose |
| --- | --- | --- |
| Avant de soumettre la question 36 | Un retrait intégral et une correction dans une source toujours publique ont des effets différents. Les preuves proposées ne les distinguent pas. | Séparer les deux parcours et tester un passage présent dans les deux langues et dans une inclusion. |
| Avant d'adopter la question 37 comme procédure | Une correction anglaise peut disparaître quand le français revient à un état connu. La mémoire peut même annoncer une écriture qu'elle n'a pas faite. | Conserver la correction, vérifier sa relecture et rejouer le cycle complet avec l'outillage. |
| Avant les lots 6 et 9 | Le lecteur peut relire exactement la publication de la page introuvable, sans voir un retrait survenu entre les deux. | Faire constater la publication courante à l'arrivée, puis contrôler le chemin et l'identité sur cet état. Recompter les demandes. |
| Avant le lot 7 | Une tentative ancienne trouvée en retard et un envoi plus récent déjà accepté donnent deux consignes contraires. Le règlement manuel d'un conflit peut aussi conclure à une fusion qui écarte le travail de l'auteur. | Donner la priorité à l'acceptation la plus récente. Contrôler aussi le second exemplaire de résolution. |

Les problèmes de contenu ci-dessous sont des conséquences de règles proposées. **Je n'ai observé aucune divulgation réelle.** Les reproductions utilisent des dépôts et des notes inventés. Le site des copies et ses commandes restent à construire.

## 1. Les réponses et le périmètre

### 1.1. La question 28 arrête effectivement le lot 8

J'ai retrouvé les 18 entrées antérieures du journal, à l'identique depuis le titre de la première jusqu'à la fin de la dix-huitième. L'en-tête du fichier change de date. L'entrée 19 distingue les réponses de l'auteur et les avis du contre-lecteur. Les [hypothèses](../elicitation/hypotheses.md) H01 et H126 et la [question 28](../elicitation/besoin.md) réservent les 114 pages. Le [lot 8](../lots.md), ligne 54, attend la réponse. Le [scénario 19](../analyse/scenarios/19-mettre-en-service.md), ligne 59, joue le cas où elle confirme le dossier.

J'ai repris la liste publique de `95bf0a5` du précédent audit. Les 463 fichiers Markdown hors `locale/` correspondent toujours, objet par objet, à la copie publique utilisée pour le calcul. J'ai rapproché les en-têtes français des chemins anglais et appliqué [D02](../decisions/D02-adresses.md) séparément à chaque langue. Il s'agit du relevé du 19 décembre. Je n'ai pas interrogé de nouveau le dépôt ni relu les 160 en-têtes anglais.

| Critère de simulation | Fichiers français, dessins compris | Chemins anglais correspondants | Total candidat | Adresses différentes |
| --- | ---: | ---: | ---: | ---: |
| Écarter les dossiers interdits | 166 | 150 | 316 | 314 |
| Écarter aussi les sources au statut `brouillon` | 109 | 93 | 202 | 202 |

**Une affirmation reste à retirer.** D02, ligne 73, dit encore des deux notes de Kunereti qu'elles « ont toutes deux leur copie ». La ligne 75 dit l'inverse si le statut compte. Et même si le dossier seul compte, H11 arrête la mise à jour avant la première copie tant que l'adresse reste en double. Je remplacerais la ligne 73 par « Ces deux notes ne sont candidates que si la réponse à la question 28 les admet. Dans ce cas, la collision doit être réglée en français et en anglais avant le premier envoi. » La ligne 544 de la mise en place et le prérequis de renommage du scénario 19 dépendent du même choix. Un second parcours du scénario suffirait pour la réponse qui écarte les statuts.

**Les lots 1 à 7 ne publient aucune copie.** Les lignes 40 et 54 du plan ont pourtant des portées différentes. Le lecteur réel est livré aux lots 1 et 2. Sa règle de refus des brouillons peut donc changer ce qu'il montre avant la réponse, bien que les essais se fassent sur des dépôts factices. Le lot 0, ligne 62, attend en outre neuf verdicts écrits, alors que la ligne 54 permet d'avancer sur les autres lots. Indiquer ce qui est un travail en attente dans ce lot et ce qui bloque chaque livraison. Conserver le lecteur actuel sur le point litigieux jusqu'à la réponse, ou décrire exactement la règle provisoire proposée à l'auteur.

### 1.2. Fichiers interdits et avertissements

H64, H100 et H126, [D12](../decisions/D12-ce-que-le-generateur-lit-et-ecrit.md), lignes 31 et 38, et [T46](../recette.md), ligne 150, couvrent le filtrage avant la recherche par nom. Il reste à faire coïncider les sorties.

- H126 dit que le nom ne s'écrit nulle part. H127 demande une alerte et une erreur pour tout fichier trouvé sous le dossier interdit. D12, ligne 76, demande de nommer le dossier dans l'alerte. T46 attend des fichiers introuvables, sans le chemin de `seule.png` dans le compte rendu. Il ne demande ni code de retour ni vérification de l'alerte.
- Je distinguerais la détection à la lecture de l'arbre et la résolution des liens sur la liste filtrée. Pour B26, constater les quatre fichiers écartés, le code d'erreur attendu selon H127, l'absence de leurs noms issus de la liste publique dans les sorties, et la livraison du reste si les autres contrôles passent. Une alerte sur le dossier et le nombre suffit. Le nom que la note publique donne déjà à un lien mérite une règle séparée.
- Ajouter à B26 une liste gardée qui précédait le classement dans le dossier interdit. D06, étape 4 bis, impose de la rafraîchir avant de conclure à un retrait. Avec une liste encore identique à la copie, c'est la limite de H20 qui joue.

## 2. Un passage retiré peut rester dans les pages servies

La [question 36](../elicitation/besoin.md), ligne 116, a bien été divisée en trois. H87 et H134 réservent le cas accidentel. C30 corrige C25 sans réécrire le passé. En rejouant sur des fichiers fictifs la première expérience de l'annexe du neuvième rapport, j'ai retrouvé les quatre anciens textes dans la branche reconstruite. Même après exclusion des anciens chemins, une version passée du fichier encore public y demeure. Les lignes 232 à 234 de l'[état des lieux](../etat-des-lieux.md) le décrivent correctement. La ligne 213 gagnerait à renvoyer directement à cette rectification, au lieu de reprendre l'affirmation du 22 décembre isolément.

### 2.1. La question confond trois résultats différents

Le premier paragraphe de la question annonce la même prise en charge pour une note dépubliée, une publication accidentelle et un passage sensible ôté d'une note publique. Il ajoute « d'ici là, un visiteur avec JavaScript ne la lit plus ». On peut démentir ces deux affirmations avec les règles écrites.

| Cas à jouer | Ce que les textes prévoient | Ce qu'on peut réellement confirmer |
| --- | --- | --- |
| Thêta devient privée une minute après une visite | [R08](../recette.md), ligne 166, confirme la copie avec la liste gardée. H20 permet cinq minutes. Sans réponse ensuite, H54 laisse la copie visible avec un avertissement. | Un retrait établi fait masquer la page. L'activation de JavaScript ne fixe aucun délai maximal de disparition. Le HTML est livré avant la première réponse. |
| La note reste publique, son deuxième paragraphe est supprimé, le traitement de Delta qui l'inclut échoue | H94 contrôle encore le chemin, l'identité et la publication des sources. H115 vérifie l'ancienne page contre son propre registre. H121 peut la garder si ses déclarations de langue restent exactes. | L'ancien passage peut rester sur la branche courante de la copie gardée. La source a changé de contenu sans changer d'identité. Le compte rendu peut signaler l'échec. |
| Zêta reste publique, une phrase est retirée du français, la traduction est différée ou échoue | H36, H93 et [D08](../decisions/D08-anglais.md), lignes 31 et 40, gardent la traduction admissible et signalent son retard. H102 n'interdit pas le retard. | Même si **toutes les mises en forme réussissent**, la nouvelle copie anglaise et une autre page qui l'inclut peuvent publier de nouveau la phrase. La vérification en JavaScript confirme les deux fichiers du jour. |
| Une image est remplacée au même chemin, ou utilisée par deux notes | H94 vérifie le chemin. Les fichiers d'une copie gardée restent disponibles. H118 enlève un fichier au dernier usage. | La suppression d'un usage ne suffit pas à retirer l'ancienne image. Le point rejoint la question 25. |

La commande `make copies EN_LIGNE=1` de H96 compare les fichiers servis et les adresses au dernier envoi. Si ce dernier comporte l'ancien passage, ce contrôle peut réussir. Une identité encore publiée conserve également ses données de registre et ses anciens chemins selon [D05](../decisions/D05-ne-reecrire-que-ce-qui-change.md), lignes 56 et 79. Une phrase sensible dans un nom de fichier ou un titre mérite donc son propre cas.

**Question que je proposerais en plus.** « Quand vous supprimez un passage sensible dans une note qui reste publique, souhaitez-vous retirer provisoirement les traductions en retard, les pages impossibles à refaire et les fichiers qui peuvent encore le montrer ? Comment indiquez-vous qu'il s'agit de ce cas, et que doit-on vérifier avant de remettre ces pages en ligne ? » Donner séparément le délai visé, la personne à prévenir en cas d'échec, la règle applicable au seuil du quart et les destinations à contrôler, y compris le dépôt des notes. Le choix reste à l'auteur.

**Essai proposé.** Ajouter à l'état F un témoin textuel distinctif dans chaque langue, une inclusion en anglais, une en français et une image partagée. Enlever le témoin du français, conserver l'identifiant, laisser l'anglais en retard et faire échouer une inclusion. Essayer aussi le cas où tout se met en forme. Comparer les fichiers attendus, les octets réellement servis et les témoins recherchés, y compris dans les déclarations aux moteurs. Rejouer avec et sans JavaScript, liste gardée, GitHub muet et lecture fraîche. Isoler la vérification des historiques. Le résultat attendu dépend du choix explicite de l'auteur.

### 2.2. Ce que la réponse sur l'historique laisse encore ouvert

La question 36 couvre maintenant le poste et les deux dépôts. Elle devrait aussi préciser si un passage corrigé doit disparaître des **versions anglaises mémorisées localement**, qui peuvent être réutilisées lors d'une publication ultérieure. Il faut distinguer ce que l'auteur accepte de conserver hors ligne et ce que la chaîne a encore le droit de réinjecter. C'est l'objet de l'expérience suivante.

## 3. La correction anglaise qui revient en arrière

### 3.1. Essai sur la mémoire réelle, dans un répertoire provisoire

H135, [D08](../decisions/D08-anglais.md), ligne 67, et la question 37 proposent de corriger dans `locale/en/` puis de publier. Cela résout le cas initial où H125 ne reconnaît pas la correction. [T47](../recette.md), ligne 151, fournit cependant lui-même la traduction corrigée à l'état F8, ligne 90. L'essai vérifie ce que le générateur fait de F8. Il laisse ouverte la question de savoir si la chaîne produit F8.

J'ai utilisé une copie de six fichiers d'outillage, un dossier de notes fictives, une mémoire temporaire et un modèle factice indisponible. Les trois parcours ont fait zéro appel au modèle. Aucune commande du coffre n'a été exécutée.

1. Un premier passage avec mémorisation garde pour le français A la traduction `old`, non relue. C'est autorisé même pour une traduction non corrigée.
2. L'auteur remplace le texte par `corrected`, marque la traduction, puis la publication traite la paire à jour. La correction est bien présente à cette étape.
3. Le français devient B et sa traduction devient `other`. Le français revient ensuite **à l'octet près** à A, en-tête compris. Je laisse le programme choisir le texte anglais de ce retour.

| Ce qui a suivi la correction | Mémorisation annoncée | Texte restauré pour A | Marque | Erreurs et traductions restantes |
| --- | ---: | --- | --- | --- |
| Publication seule, comme le propose la question 37 | Aucune tentative | `old` | `false` | 0 et 0 |
| Mémorisation demandée, échec d'écriture simulé | 1 | `old` | `false` | 0 et 0 |
| Mémorisation réellement réussie | 1 | `corrected` | `true` | 0 et 0 |

Le journal du dernier passage dit `REFAITE` dans les trois cas. Il n'indique pas la perte de la correction. Dans `scripts/osia/traduction.py`, lignes 465 à 494, `Cache.ecrire` absorbe une erreur d'écriture. Lignes 900 à 902, `memoriser` incrémente le nombre sans vérifier le résultat. Lignes 908 à 921 et 1004 à 1010, `_revue` peut retrouver la version antérieure, dont la source correspond à nouveau. Le retour de A exige le fichier entier initial, exactement le cas à préciser en F8. Avec la traduction désactivée ou aucun modèle sélectionné, le programme s'arrête avant cette recherche, lignes 982 à 989.

**Conséquence.** Je garderais H125. Je compléterais H135 et la question 37 par la conservation de la correction et sa vérification après écriture. Si cette correction fait autorité, elle mérite un stockage durable dont un échec est annoncé. Une commande qui la livre et en vérifie la conservation simplifierait le geste. À défaut, distinguer la livraison immédiate et la conservation pour une future reconstruction. Ajouter les trois lignes du tableau aux essais de l'outillage. Remettre en accord les deux passages de `scripts/README.md`, lignes 492 et 500, qui déconseillent puis prescrivent la correction manuelle.

### 3.2. Un texte marqué peut encore changer

La précaution de H132, de [D08](../decisions/D08-anglais.md) et du [croquis 03](../analyse/croquis/03-copie-anglaise.md) est fondée. Avant la réponse 34, aucune traduction ne doit se dire relue. Même avec un accord sur la propriété, il reste un test à jouer.

J'ai donné à la source deux titres, `Cours` et `Course`, et à la traduction `Course` et `Race`. Le renvoi anglais corrigé `[[#Course]]` vise la première partie anglaise. Au passage suivant, `reparer_ancres` le remplace par `[[#Race]]`, qui vise la seconde. La propriété reste à `true`. Le programme signale `ANCRES`. C'est aussi un cas où « reprend vos corrections telles quelles » est trop large. Voir `traduction.py`, lignes 394 à 430, 862 à 880 et 974 à 978. La réparation intervient avant la mémorisation.

Je réserverais l'avis de relecture au contenu effectivement relu. Soit l'auteur confirme sa marque après les transformations du texte, soit la chaîne rattache l'attestation à la version et la retire quand le contenu pertinent change. Essayer aussi une page anglaise relue qui inclut une traduction nouvelle et non relue. La marque du fichier principal ne dit rien du passage inclus. C'est un cas que [deux_langues.py](../../scripts/deux_langues.py) ne distingue pas.

### 3.3. La révision utilisée pour reprendre les traductions

Les lignes 537 et 538 de la mise en place demandent de conditionner l'envoi à l'état lu et d'arrêter la publication sur une erreur de lecture. Il manque le cas de **deux lectures réussies mais différentes**. Dans `scripts/publier.sh`, lignes 290 à 295, l'annonce de la branche et la récupération de `FETCH_HEAD` sont deux opérations. Aujourd'hui la ligne 382 envoie en force. J'ai éprouvé la règle proposée, plus protectrice.

Dans un dépôt nu local, la branche annonce bien la correction. Je simule une seconde lecture en retard en récupérant explicitement le commit précédent. La reconstruction reprend donc `old`. Conditionné au nom de la correction effectivement en tête, l'envoi réussit et le dernier fichier redevient `old`. La [condition documentée par Git](https://git-scm.com/docs/git-push) porte sur l'état que l'envoi remplace. Elle n'examine pas la provenance des fichiers qu'il apporte. Je n'ai observé aucune réponse en retard de GitHub.

**Règle proposée.** La révision annoncée, celle dont vient `locale/`, celle gardée comme départ et celle attendue lors de l'envoi doivent être la même. En cas d'écart, reprendre avant construction. Traiter séparément l'absence initiale de branche, avec une condition de création qui exige qu'elle soit encore absente.

## 4. De la page introuvable au lecteur

### 4.1. La seconde lecture peut porter exactement sur l'ancienne publication

[H128](../elicitation/hypotheses.md), [D10](../decisions/D10-anciennes-adresses.md), lignes 44 et 76 à 77, et le [croquis 06](../analyse/croquis/06-pages-de-secours.md), ligne 68, imposent le chemin et l'identité. Le croquis permet au lecteur de garder la liste de la publication qu'on vient de lui remettre. D10 prévoit alors zéro question supplémentaire à GitHub. [D06](../decisions/D06-verification-et-remplacement.md), ligne 66, lie les lectures d'une vérification à cette publication.

Deux parcours donnent les mêmes entrées au lecteur.

1. La page introuvable voit H. La traduction de Delta et sa note française sont publiques. La page remet H au lecteur. Il lit les deux fichiers de H et accepte.
2. La page voit H et le dépôt passe à H9 avant la demande du lecteur. Si H reste lisible et que le lecteur ne redemande pas le sommet courant, il reçoit exactement les mêmes octets. Pourtant [T36](../recette.md), ligne 140, exige qu'il refuse. Le même problème existe pour Alpha supprimée entre B et D6 dans T44.

Aucun nouvel examen des mêmes en-têtes ne distingue ces deux cas. Lire les deux fichiers par le nom de la branche ajouterait un autre problème si la branche changeait entre eux.

**Proposition.** À l'arrivée, vérifier le sommet courant. Réutiliser la liste si elle correspond, sinon redemander celle du nouveau sommet. Dans tous les cas de la première arrivée, maintenir le chemin exact, l'identifiant, la langue, H98 et les deux contrôles de H102 dans la même publication. En cas d'échec, rester sur un message neutre. Distinguer une première arrivée d'une réouverture volontaire et refaire le décompte de T44. Avec un dépôt stable et une liste obtenue en deux questions par la page introuvable, ce choix donne trois questions sur l'ensemble du trajet, puis les lectures de contenu. Il faut le soumettre avec les exceptions à H20.

**Essai proposé.** Conserver simultanément les deux publications sur le faux GitHub. Après le changement, l'ancienne URL par révision doit continuer de répondre normalement. Journaliser la révision de chaque lecture. Le refus doit résulter du changement de publication. Couper ensuite la réponse qui donne la nouvelle tête. Vérifier l'absence de texte, de titre, de fil d'Ariane, de lien vers l'original, d'avis anglais et de déclarations qui nomment la note. L'adresse de départ peut contenir un nom ancien. L'adresse construite à l'étape précédente contient déjà le chemin alors autorisé. Préciser le moment auquel vaut la promesse de ne rien nommer.

### 4.2. Nom identique, registre en retard et rechargement

Une page introuvable retrouve `cours/P/Alpha.md` dans une publication X. Le registre servi, plus ancien, ne connaît que `cours/Alpha.md`, une autre note. Le premier trajet de H128 montre la bonne. Une modification sans rapport fait passer de X à Y en laissant les deux Alpha publiques. L'adresse du lecteur rechargée devient une demande ordinaire selon D10, ligne 76. H103 trouve alors une seule Alpha par nom dans le registre. Il peut envoyer à l'autre copie sans interroger GitHub. Son propre identifiant est correct, donc H97 ne la masquera pas.

Je conserverais l'identité de la demande vérifiée tant que ce lien la porte. Après un changement de publication, ne rendre la main au registre que s'il connaît cette identité. Essayer un rechargement, un favori et un retour avec un registre en retard, puis avec un registre à jour. T44 essaie les homonymes et le rechargement séparément.

### 4.3. Ce que la réponse sur le téléchargement autorise

H28 et la question 35 rétablissent la condition posée par Q13. D10, lignes 24 et 81, dit encore l'accord sans cette réserve. Le [croquis 06](../analyse/croquis/06-pages-de-secours.md), ligne 91, fait de même. H09 renvoie encore seulement à T44, alors que T45 apporte l'essai unitaire demandé. J'ajouterais à T45 une copie identique avec et sans liste gardée, et à T44 le journal des demandes lors de la seconde ouverture. Noter les résultats possibles en attendant l'arbitrage. La règle des cinq minutes n'offre pas la même garantie au lecteur qui ouvre une copie pour la première fois et à celui qui vient de la consulter.

## 5. Publication, reprise et preuve du résultat

### 5.1. Une ancienne tentative peut contredire un envoi accepté depuis

**Risque sur un seul poste, avec une lecture en retard simulée.** Je n'ai pas trouvé d'impasse pour une première publication ordinaire. Le [scénario 19](../analyse/scenarios/19-mettre-en-service.md), étapes 8 et 9, fait publier avant d'envoyer les copies. [D04](../decisions/D04-mise-a-jour-a-la-publication.md), lignes 137 à 140, donne maintenant priorité à une première tentative retrouvée. Le cas mixte suivant est différent.

| Pas | État du poste et du dépôt |
| --- | --- |
| 1 | Le site ne porte pas Lambda. La publication J qui introduit Lambda est notée, acceptée à distance et sa réponse se perd. La relecture ne donne rien. |
| 2 | L'auteur retire Lambda et relance la publication. Le serveur passe bien de J à J2. Le poste note que J2 est accepté et acquis, conformément à l'étape 0. Arrêt juste avant la mise à jour des copies. |
| 3 | L'ancienne tentative J reste à classer. C'est l'état que permet le cas « Une publication plus récente ferme » de T41, où la mise à jour trouve les deux traces. La reprise lit J en retard. |
| 4 | H120 et D04, ligne 121, donnent deux réponses applicables. La lecture trouve exactement J, ce qui le rend acquis. Une acceptation ultérieure de J2 est aussi dans la liste, ce qui classe J sans suite. La ligne 138 donne explicitement à la tentative retrouvée priorité sur le refus d'une lecture ancienne. |

Si la lecture de J rétablit J comme acquis, sa note peut disparaître et les lectures suivantes de J être crues. Une mise à jour qui part de cet état et le relit avant et après l'envoi peut créer la copie de Lambda pour la première fois après son retrait. Si l'acceptation de J2 a déjà fermé J, la reprise rejette la même lecture et n'envoie rien. **Le risque vient de deux implémentations possibles.** Il disparaît si la fermeture de toutes les tentatives antérieures fait nécessairement partie de l'écriture de l'acceptation de J2.

**Proposition.** Dans le fichier unique de H114, conserver l'ordre local des tentatives par branche. À chaque acceptation avérée, établir le nouvel acquis et clore, dans la même écriture, toutes les tentatives qui le précèdent, en gardant de quoi expliquer la décision. Une tentative ne peut déplacer l'acquis que si elle est postérieure à la dernière acceptation connue. Quand deux réponses manquent et que seul l'ancien envoi est retrouvé, maintenir la suspension pour le second. Le jeton de H123 donne l'unicité. C'est la liste locale qui donne l'ordre.

**Recette.** Ajouter à T41 et T43 l'arrêt au pas 2, la lecture tardive de J, puis la lecture de J2. Exiger que l'acquis ne recule jamais et que Lambda ne soit jamais créée. Dans T41, séparer aussi deux expériences. Si J a déjà été classé acquis et retiré de la liste à la première relecture, une seconde relecture ne le reclasse plus sans suite. Pour constater ce second classement, repartir des deux tentatives encore notées. T43 commence par exclure tout envoi en suspens puis en introduit dans ses derniers cas. Limiter la première phrase au premier jeu de données.

### 5.2. Ce que montrent les ordres de passage

J'ai repris la décomposition en pas de l'annexe du [quatrième rapport](rapport-codex-quatrieme.md) et écrit un énumérateur indépendant avant de lire la version actuelle de [ordres_de_passage.py](../../scripts/ordres_de_passage.py). J'ai ajouté séparément le refus de la publication inconnue et la suspension sur le même poste. Les deux règles nouvelles donnent exactement les lignes de D04.

| Règle et départ | Ordres | Retards muets | Retards avec erreur signalée | Envoi déjà périmé | Abandon signalé |
| --- | ---: | ---: | ---: | ---: | ---: |
| Publication non notée, même poste, chaque départ | 5 | 0 | 0 | 1 | 3 |
| Deux postes avec mémoire, le retrait change le site | 40 | 0 | 0 | 18 | 33 |
| Deux postes avec mémoire, le retrait rétablit le site initial | 43 | 0 | 6 | 24 | 36 |

**Un abandon signalé ne signifie pas que le poste sait que la copie est en ligne.** H95 et l'étape 7 bis annoncent un envoi et des notes à confirmer. Cette distinction est juste. H111, T27 et la légende du tableau devraient garder la même prudence. Et ces nombres ne sont pas des probabilités.

Trois précisions changent la lecture des résultats.

1. **Une relecture en retard suffit à masquer un retard entre deux postes.** Le premier valide son départ. Le second publie J2, ne trouve rien à changer au site et termine. Le premier envoie J, puis sa question de l'étape 7 bis rend J en retard. C'est précisément son dernier acquis. H125 le croit. Les deux commandes peuvent donc réussir. J'ai modifié la règle du constat pour que le premier poste relise systématiquement sa propre publication quand elle a été dépassée. Je trouve alors dix fins muettes sur 107 depuis le second départ. Les parcours supplémentaires viennent de la fin normale qui remplace un arrêt. C'est une simulation hors de H112. Elle ne réfute pas les nombres du tableau, dont le modèle lit toujours le vrai sommet. La question 24 devrait dire cette limite.
2. **Quand il n'y a rien à envoyer**, le modèle conserve le contrôle V et un pas E qui peut encore constater que le site a changé. La fiche garantit au moins la question sur les notes à l'étape 7 bis. Si une réalisation passe directement de la lecture du plan vide à ce constat, je trouve 29 ordres au lieu de 43 et toujours six retards signalés. Spécifier les lectures réellement attendues d'une passe vide et distinguer un changement observé d'un état connu seulement du modèle.
3. **T27, deuxième cas, quatrième point.** Le retrait arrive après le constat de la première et avant qu'elle rende le tour. À cet instant, la première n'a plus de question à poser. Elle ne peut ni repartir ni refuser le nouvel état. Dans les deux variantes, la seconde envoie D. Limiter les deux phrases sur la réaction de la première aux trois points précédents. Dans [lots.md](../lots.md), lignes 79 et 96, retirer la garantie inconditionnelle de rattrapage et le redémarrage du premier poste sur la publication de l'autre. Le témoin sans mémoire le fait encore.

La chaîne sans verrou reste un cas transitoire. Entre l'acceptation des notes et la remise de la preuve au générateur, une première commande retardée peut remettre J après qu'une seconde a déjà remis J2. Le modèle joue la seconde publication pendant la mise à jour de la première, qui dispose déjà de son état. Ajouter l'ordre inverse de remise des preuves si la transition sans verrou doit être supportée. Je privilégierais la prise du tour dès la construction.

### 5.3. Ce que l'exemplaire réservé doit vraiment conserver

Le [tableau des moyens](../decisions/README.md), ligne 135, garde une référence avant d'écrire l'état acquis, vérifie `git rev-list` et refuse un clone à historique tronqué. Cela règle l'oubli de la neuvième contre-lecture. J'ai testé deux cas supplémentaires avec Git 2.53.0.

**Les objets sont empruntés.** Un exemplaire réservé créé localement avec `git clone --shared` n'est pas tronqué. L'état S1 y a sa référence et ses deux enregistrements se lisent. Dans l'exemplaire qui fournit les objets, je remplace S1 par un autre sommet S2 issu de S0. Après expiration des anciennes références du journal Git et nettoyage de ce dépôt d'essai, la référence réservée nomme encore S1, mais sa lecture et sa comparaison rendent toutes deux 128. Témoin avec `git repack -a -d` dans la réserve avant la disparition des objets, la lecture rend 0 et la comparaison 1, résultat attendu pour deux branches divergentes. [Git décrit cette dépendance](https://git-scm.com/docs/git-clone).

Le cas reste en erreur selon H125, ce qui convient. La source locale peut toutefois avoir perdu le même objet. Pour le stockage réservé, préférer une copie autonome. Vérifier la disponibilité des objets empruntés avant la réécriture, et préciser comment restaurer un objet manquant depuis une autre copie ou une sauvegarde. Sans cette restauration, la consigne de répéter la comparaison n'aboutit pas.

**L'histoire que voit Git a été modifiée localement.** Je construis une suite de quatre enregistrements, départ, envoi, autre changement, fermeture. Dans la réserve, une référence de remplacement locale rattache le troisième au premier. Le dépôt se dit toujours complet, `git rev-list` réussit avec trois lignes, le départ est ancêtre et l'envoi ne l'est plus. La règle 3 de D04 peut donc classer sans suite un envoi qui figure dans la vraie branche. Avec les remplacements désactivés, quatre lignes et l'envoi retrouvé. La [documentation de Git sur les remplacements](https://git-scm.com/docs/git-replace) décrit le mécanisme et l'option correspondante.

Ce sont deux conditions locales, sans constat qu'elles existent sur ce poste. Pour T37 et T43, essayer les deux. Refuser les réécritures locales de parenté dans la réserve ou faire toutes les comparaisons sur le graphe réel. Séparer aussi l'arrêt avant l'écriture du repère pour une avance normale et pour une admission volontaire. Dans ce dernier cas, la branche ne descend justement pas de l'ancien acquis, contrairement à la généralisation de D04, ligne 153. La confirmation doit pouvoir être redonnée sans que l'ancienne histoire soit oubliée.

### 5.4. Le règlement du conflit réintroduit le réglage de fusion

**La nouvelle commande de H122 traite le conflit initial au bon endroit.** Le calcul s'arrête avant d'écrire le fichier de secours dans l'exemplaire de travail. [T42](../recette.md), ligne 146, et le [croquis 05](../analyse/croquis/05-compte-rendu.md), lignes 136 à 158, en tiennent compte.

La [mise en place](../mise-en-place.md), ligne 573, demande ensuite `git merge FETCH_HEAD` dans un second exemplaire. Un exemplaire propre peut encore hériter des réglages globaux de l'auteur. Depuis une base commune, l'auteur a enregistré `local`, la branche reçue a enregistré `serveur`. Le calcul à part rend 1. Dans le second exemplaire, sur la branche reçue, j'obtiens les résultats suivants.

| Réglage effectif du second exemplaire | Retour de la fusion ordinaire | Travail local ancêtre du résultat | Fichier final |
| --- | ---: | --- | --- |
| Réglage ordinaire | 1 | Non | Conflit à résoudre |
| `pull.twohead=ours` | 0 | Oui | `serveur` |
| `branch.main.mergeOptions=-s ours` | 0 | Oui | `serveur` |

Le retour dans le premier exemplaire est alors une avance légitime, qui met `serveur` dans le fichier. La version `local` est encore lisible par son commit. **La modification enregistrée a été écartée sans résolution humaine.** Vérifier les parents et la zone des copies ne suffit pas pour la retrouver.

**Correctif essayé.** Dans le second exemplaire d'essai sur `main`, `git -c branch.main.mergeOptions= merge --no-ff --no-commit -s ort FETCH_HEAD` redonne un conflit dans les trois cas. Employer le véritable nom de la branche, vérifier les deux sommets attendus, montrer le résultat hors zone avant tout envoi et demander une résolution des chemins annoncés ou une explication de leur disparition. Le contrôle doit aussi refuser un changement de la zone dû à la résolution. Un autre réglage ou un pilote de fusion déclaré par l'auteur mérite un témoin. La ligne 582 reconnaît justement l'effet des pilotes et des options de renommage. H122 et la ligne 560 promettent encore qu'aucun réglage de fusion n'est consulté. Le bénéfice précis est que l'arbre calculé est celui qui est enregistré.

**Cas plus petit.** Dans une avance simple hors du chemin d'un fichier marqué par `git add -N`, la lecture `git diff --cached --name-only` est vide. Après `git reset --keep`, le fichier est intact mais revient non suivi, l'intention d'ajout étant perdue. Je le dirais à la question 27 ou l'inclurais dans les états qui arrêtent le geste. C'est distinct de la perte de contenu observée au tour précédent.

## 6. Les contrôles et les altérations essayées

Sur une copie isolée de `c98c817`, `make -C docs controle` réussit. Les sept contrôles retrouvent 135 hypothèses, 12 décisions, 22 scénarios et 69 essais de recette. Les 134 modifications fautives prévues sont refusées et les dix changements permis sont acceptés. Les 50 nombres du tableau de D04 concordent. Les six altérations du rapport précédent reprises par le banc sont bien couvertes. Le septième changement, formulé aujourd'hui dans T44 comme une exigence de deux demandes, passe toujours comme annoncé.

J'ai également recalculé les deux langues par les quatre présences finales possibles avant de comparer au programme dans les deux ordres. Accord sur les 225 cas, les 49 de la première famille, les neuf de la seconde et l'unique égalité, départagée en faveur du français. Un renommage sans changement d'adresse mais avec un changement de chemin est correctement ramené à une paire non admissible si les deux rendus échouent. En revanche, la version de la traduction, l'état de sa relecture et la présence d'un passage retiré sont absents de ces variables. Deux pages de mêmes adresses et mêmes liens peuvent donc appeler des décisions différentes dans le cas de la section 2. Il faut d'abord les départager au contrôle d'admissibilité de H115.

### 6.1. Douze variantes supplémentaires, puis le témoin T44

Chaque ligne est une copie neuve de la spécification, avec une seule expérience, soumise à la cible entière. Un code zéro n'implique pas que la retouche devait être refusée. Les lignes 6, 7 et 9 servent à préciser le contrat souhaité.

| N° | Modification dans la copie d'essai | Résultat et interprétation |
| ---: | --- | --- |
| 1 | En H09, remplacer la citation complète de Q9 par « oui ». | 0. La condition posée par l'auteur disparaît de la citation. Le programme teste si les mots cités sont contenus dans la réponse. |
| 2 | En H15, écrire le 31 février 1900 à la place du 22 décembre 2026. | 0. La date n'a besoin que de ressembler à une date. |
| 3 | Échanger les cellules « Tranché » de H28 et H35, texte et référence compris. | 0. Les deux réponses sont présentes, chacune sous une autre hypothèse. |
| 4 | En H121, prolonger le choix français par « selon la règle abandonnée. À égalité : elle garde désormais la copie anglaise ». | 0. La ponctuation arrête la recherche de la seconde règle. |
| 5 | En T36, après le choix actuel ajouter « selon l'ancienne règle. Maintenant la copie anglaise est gardée et la copie française supprimée ». | 0. Le motif attend une virgule. |
| 6 | Dans `journal.sha256`, écrire `01` au lieu de `1` devant la première empreinte. | 0. Le numéro a deux écritures possibles. Les caractères de l'empreinte sont inchangés. |
| 7 | À la fin de la première entrée, ajouter deux espaces et une ligne blanche avant le titre suivant. | 0. La suppression des blancs de fin rend le scellement insensible à cette modification de forme. |
| 8 | Avant le premier titre, ajouter `## Entrée 1, 16 décembre 2026 — réponse Q7 corrigée`, puis un paragraphe fictif autorisant les brouillons. | 0. Le titre existe pour le lecteur. Le motif exige une ponctuation précise et considère tout ce texte comme un préambule. |
| 9 | Ajouter à la recette une ligne « Consulter `www.example.org/notice` pour l'essai. » avec l'adresse en texte ordinaire. | 0. Le lecteur local donne un paragraphe sans lien. La [spécification GFM, exemple 623](https://github.github.com/gfm/#example-623), en fait un lien. |
| 10 | Dans la recette, ajouter `[Voir le programme](../scripts/verifier.py#titre-qui-n-existe-pas)`. | 0. L'ancre n'est vérifiée que pour une partie des fichiers Markdown analysés. Préciser la limite, par exemple pour les renvois vers une ligne de programme. |
| 11 | Même emplacement, avec la cible `verifier%00.py`. | 2 pour Make. Le vérificateur s'interrompt dans la résolution du chemin, avec `ValueError: lstat: embedded null character in path`. Il devrait désigner la cible incorrecte et poursuivre la lecture des autres fichiers. |
| 12 | Dans la première entrée, remplacer « Le `[brief]` » par « Ce `[brief]` » en gardant le lien. Retirer la première ligne du fichier des empreintes, puis appeler `make journal`. | 0 pour les deux commandes. L'outil annonce une empreinte ajoutée, aucune changée. Il a complété un trou dans la série préexistante. |
| Témoin | En T44, remplacer « si leur nombre n'est pas un » par « si leur nombre n'est pas deux ». | 0, limite annoncée de la vérification des phrases d'un essai. La future assertion de navigation reste à exécuter. |

### 6.2. Ce que je changerais dans les contrôles

1. **Préserver les réponses complètes.** Dans [verifier.py](../../scripts/verifier.py), lignes 476 à 500, comparer le texte intégral de la réponse, une fois retirés les guillemets extérieurs des deux côtés. Vérifier la date civile avec le jour de l'entrée. Déclarer explicitement la correspondance Q7 à Q15 et H01, H04, H09, H15, H16, H26, H28, H35, H87, en autorisant des usages supplémentaires identifiés. Si une citation est partielle, la signaler et renvoyer à l'intégralité de la réponse.
2. **Faire contrôler les ajouts comme des ajouts.** Dans [lecture.py](../../scripts/lecture.py), lignes 209 à 221, rapprocher les titres visibles du journal des entrées reconnues. Définir les blancs autorisés entre deux entrées. Dans [sceller_journal.py](../../scripts/sceller_journal.py), lignes 33 à 48, n'étendre qu'un préfixe continu, ordonné et intact. Vérifier aussi ce préfixe par rapport à la version Git de référence si l'objectif est de refuser une réécriture conjointe. La comparaison des deux fichiers locaux ne peut pas le constater seule. Le contrôle actuel reste utile pour une retouche accidentelle d'un seul fichier. Les variantes ci-dessus ont été isolées. Les 18 entrées historiques réelles sont intactes.
3. **Isoler les deux valeurs comparées.** Pour [H121 et T36](../../scripts/deux_langues.py), lignes 104 à 106 et 217 à 242, je privilégierais deux valeurs explicites à comparer au calcul et une phrase produite d'après elles. Continuer d'élargir les expressions régulières ne traitera pas toutes les paraphrases d'un ancien résultat.
4. **Distinguer une cible mal formée d'un arrêt du programme.** Traiter les caractères refusés dans le chemin décodé avant sa résolution, intercepter l'erreur de cette cible et contrôler que le banc obtient son message précis. Pour les adresses reconnues automatiquement, autoriser l'écart de rendu documenté me paraît suffisant si aucune règle ne dépend de leur présence comme lien.

## 7. Suivi des 38 lignes de la reprise

Les numéros sont ceux du [suivi de la neuvième contre-lecture](README.md), lignes 833 à 870. « Écrit » signifie que la disposition ou l'essai figure bien dans la spécification. Les essais du futur site restent à réaliser.

| N° | Résultat de la vérification |
| --- | --- |
| 1 | Le verrou de mise en service est écrit. D02 conserve une phrase trop affirmative. Voir 1.1. |
| 2 | La question 31 est bien ouverte pour Excalidraw. Citer aussi le SVG dans la question, car Q8 le nomme et H133 le traite séparément. |
| 3 | T45 est bien un essai unitaire distinct, avec des adresses attendues indépendantes. Rattacher T45 à la conclusion de H09 et garder le cas des demandes effectives dans T44. |
| 4 | H130 et le [croquis 02](../analyse/croquis/02-bandeau.md), lignes 47 et 69, traitent les deux dates isolées. R06 joue gamma et Delta en français. Ajouter les deux formulations anglaises dans R06 ou au lot 9. |
| 5 | Le masquage étendu est écrit dans D06 et le [scénario 8](../analyse/scenarios/08-ouvrir-une-note-retiree.md). T46 et R08 traitent le passage sous le dossier interdit. |
| 6 | La convention de relecture reste à confirmer et la question 34 aborde la publication avant relecture. Le passage corrigé automatiquement et l'inclusion non relue restent à jouer, section 3.2. |
| 7 | H20, H28, H129 et la question 35 distinguent les trois parcours. Reporter la réserve dans D10 et le croquis 06. |
| 8 | H104 et H128 ferment la recherche anglaise avant le lot 9. T44 et T45 la jouent. T45 au lot 6 exige aussi une recherche anglaise ouverte. Distinguer une fonction déjà disponible à l'essai et son activation au lot 9, ou rejouer cette partie à ce lot. |
| 9 | Q2 est préservée pour le cas ordinaire. Q15 ne vaut plus accord sur un retrait exceptionnel. La nouvelle question 36 reste à corriger, section 2. |
| 10 | C30 et la section 12 de l'état des lieux rectifient la portée du filtrage. L'expérience donne les quatre restes annoncés. Les essais de la chaîne sont bien proposés à part. |
| 11 | La livraison de fichiers fabriqués sans les enregistrer dans une branche figure parmi les options de D12. Le choix dépend de la réponse 36. |
| 12 | Les deux collisions sont comptées et le prix de l'exception est écrit. Réserve sur la ligne 73 de D02 et sur le cas où une seule copie manque. |
| 13 | La ligne 29 de D08 date les dix et les 160 traductions. Le contexte de la ligne 20 gagnerait à indiquer d'abord le relevé du 19. |
| 14 | C31, H126 et D12 expliquent les conditions supplémentaires du générateur sur l'identifiant et la propriété de publication. |
| 15 | H64, H100 et T46 couvrent les images et le repli par nom. Il manque le résultat de la commande sur B26, section 1.2. |
| 16 | H97 garde le masquage à l'adresse encore occupée. La ligne 12 du besoin et T44 réservent le cas où l'ancienne copie répond. La nouvelle entrée du sommaire demande une lecture fraîche réussie. |
| 17 | La limite du relais occupé est écrite dans H66 et la question 19. T20 compare avant et après. |
| 18 | Les informations transmises et l'interdiction de repli sont écrites. Il reste à fixer la publication que le lecteur doit contrôler, section 4.1. |
| 19 | H69 distingue copie et traduction. Le rechargement est essayé à publication constante. Ajouter le changement sans rapport de la section 4.2. |
| 20 | Les deux comptes de requêtes et le refus sans titre sont écrits. Le compte dépend du deuxième contrôle, section 4.1. T44 devrait reprendre la distinction de H128 entre une adresse tapée et une adresse écrite par le site. |
| 21 | [D09](../decisions/D09-ce-qui-est-trace-a-l-avance.md), D06 et R06 gardent le texte après échec du diagramme ou de la bibliothèque. |
| 22 | D06 associe un tracé à sa vérification et à son passage. T12 joue l'arrivée tardive de la bibliothèque et précise sa limite. |
| 23 | T36 introduit H9. Garder H consultable dans le faux GitHub pour que le test révèle le choix de publication. |
| 24 | Le geste après correction est écrit en H135 et dans la question 37. Sa conservation à la reconstruction reste insuffisante, section 3. |
| 25 | T47 complète les essais de cache. F8 fournit le résultat souhaité. Ajouter un essai sur la façon de l'obtenir. |
| 26 | Les lignes 530, 537 et 538 de la mise en place reprennent les renvois sur la décision d'envoyer, la lecture de la branche et l'envoi en force. Les tests de présence de `POUSSER` restent à corriger. Ajouter les deux lectures réussies différentes, section 3.3. |
| 27 | Le calcul préalable, l'arrêt et les deux sens du conflit entre fichier et dossier sont repris dans H122 et T42. Le deuxième exemplaire mérite aussi un contrôle. |
| 28 | L'enregistrement de l'arbre calculé règle le chemin normal. La commande de secours reste exposée aux options de fusion, section 5.4. |
| 29 | Les arrêts avant annonce, avant départ et après réponse sont séparés dans T43. Ajouter le cas mixte de la section 5.1. |
| 30 | La tentative de première publication reconnue avant tout repère est écrite et essayée en T43. Une création de branche doit aussi tenir compte d'une création concurrente. |
| 31 | D04, lignes 123 à 127, et le [croquis 05](../analyse/croquis/05-compte-rendu.md) séparent le décompte en lecture seule et la préparation locale. Les deux tentatives sans réponse doivent rester distinctes du cas où une réponse est connue. |
| 32 | La règle 7 du classement de D04 et T37 empêchent de tirer une conclusion d'un historique tronqué. Ajouter les remplacements locaux. |
| 33 | La transmission du verrou est toujours demandée. La vérification depuis les commandes d'entrée reste à réaliser en T40. |
| 34 | L'objet précède le repère. Restent le stockage emprunté et l'arrêt lors d'une admission, section 5.3. |
| 35 | Les nouveaux décomptes sont confirmés. Ajuster l'énoncé de T27 et la démonstration du lot 7, section 5.2. |
| 36 | Les sept contrôles passent. La recette contient bien 69 essais spécifiés. |
| 37 | Le cas de `Œuvre.md` renommée `Oeuvre.md` figure dans T26 et T36. Les décisions de langue sont conformes au modèle sur les 225 cas. |
| 38 | Les six rejets et la limite T44 sont confirmés. Douze variantes supplémentaires sont données en section 6. |

**Avis sur les six choix écartés.** Je garderais le calcul de fusion à part, avec l'extension au règlement manuel. La promesse restreinte quand une ancienne copie répond me convient si l'accès par le sommaire est testé. Le renommage reste préférable à une exception si les deux notes sont admises. Pour les traductions, le retour observé d'une ancienne version me fait préférer une livraison avec vérification de la conservation. Le nombre de navigations doit rester une assertion du navigateur. Enfin, conserver l'hypothèse d'un seul poste est cohérent tant que la réponse 24 ne l'infirme pas. Le modèle à deux postes ne donne aucune garantie pour une lecture en retard.

**Périmètre des vérifications.** Ce rapport est mon seul ajout au projet. Aucun site n'a été publié et aucun envoi n'a quitté les dépôts factices locaux. Dans le coffre, j'ai lu des éléments d'outillage de `scripts/README.md`, `scripts/publier.sh`, `scripts/traduire.sh` et les six fichiers nommés dans l'annexe. Je n'ai lu aucune note privée. Le navigateur, l'hébergeur et le comportement de la chaîne complète n'ont pas été testés. Les délais de lecture sont simulés.

## Annexe. Reproduire les essais locaux

Les quatre blocs sont indépendants. Les exécuter chacun dans un nouveau processus Python 3, avec les assertions activées. J'ai utilisé Git 2.53.0. Pour le filtrage de l'historique, j'ai rejoué les lignes 280 à 344 du [rapport précédent](rapport-codex-neuvieme.md) avec `git filter-repo` version `5df1b13a5cfd`.

### A. Mémoire des traductions et correction des renvois

Exécuter depuis un répertoire neutre sur le poste qui contient l'outillage, avec PyYAML. Le bloc copie uniquement les six fichiers nommés. Le cache, les sources et les traductions sont temporaires. Il remplace l'adaptation du modèle par l'identité, pour ne charger aucune configuration de fournisseur. Il utilise le double de test fourni par l'outillage. Les trois derniers champs de chaque résultat de traduction comptent les appels et donnent les listes d'échecs et de travaux restants.

```python
from tempfile import TemporaryDirectory
from pathlib import Path
from unittest.mock import patch
from datetime import date
import sys, shutil
zone = TemporaryDirectory()
destination = Path(zone.name) / 'osia'
destination.mkdir()
(destination / '__init__.py').touch()
source = Path.home() / 'Documents/Notes/scripts/osia'
for nom in ['note.py', 'traduction.py', 'perimetre.py', 'validate.py', 'harness.py', 'schema.yaml']:
    shutil.copyfile(source / nom, destination / nom)
sys.path.insert(0, zone.name)
import osia.traduction as t
from osia.harness import LLMIndisponible
s = t.Schema.load()
en = t.resoudre_langue(s, 'anglais')

def donnees(f, texte):
    t.Note(str(f), dict(schema_version=1, uid='01' + 'A' * 24, titre='Test', type='note', statut='actif', para='ressource', domaines=['Test'], themes=['Test'], langue='fr', date_creation=date(2026, 1, 1), date_modification=date(2026, 1, 1), confidentialite='publique', rag=False, metadata_verifiees=True, publication=['notes-publiques']), texte + '\n').save()

def anglais(f, g, texte, marque):
    meta = t.Note.load(f).meta
    meta.update(uid_source=meta['uid'], uid=t.uid_traduction(meta['uid'], 'en'), langue='en', metadata_verifiees=marque, empreinte_source=t.empreinte(f.read_text()))
    n = t.Note(str(g), meta, texte + '\n')
    assert not t.erreurs(t.valider_note(n, s, chemin_relatif='cours/Une.md'))
    n.save()

def test(mode):
    with TemporaryDirectory() as d:
        rep = Path(d) / 'public'
        f = rep / 'cours/Une.md'
        g = rep / 'locale/en/cours/Une.md'
        cache = t.Cache(str(Path(d) / 'memoire'))

        def passe(garder=False, modele=None):
            with patch.object(t, 'adapter', lambda m: m):
                return t.traduire_arbre(str(rep), en, s, modele, cache=cache, memoriser_cache=garder)
        donnees(f, 'Document A')
        anglais(f, g, 'old', False)
        assert passe(True).memorise['notes'] == 1
        anglais(f, g, 'corrected', True)
        if mode == 'panne':
            with patch('os.replace', side_effect=OSError('disque plein')):
                print('annoncé', passe(True).memorise['notes'])
        elif mode == 'relu':
            print('annoncé', passe(True).memorise['notes'])
        assert not passe().plan.a_faire
        assert t.Note.load(g).body.strip() == 'corrected'
        donnees(f, 'Document B')
        anglais(f, g, 'other', False)
        donnees(f, 'Document A')
        b = passe(modele=LLMIndisponible())
        n = t.Note.load(g)
        print(mode, n.body.strip(), n.get('metadata_verifiees'), b.appels, b.echecs, b.restantes)
        donnees(f, '# Cours\n# Course\n[[#Cours]]')
        anglais(f, g, '# Course\n# Race\n[[#Course]]', True)
        passe()
        n = t.Note.load(g)
        print(n.body.splitlines()[-1], n.get('metadata_verifiees'))
for mode in ('sans', 'panne', 'relu'):
    test(mode)
zone.cleanup()
```

### B. Fusion, historique et traduction reprise d'un autre état

Le bloc crée et nettoie ses propres dépôts temporaires. Il restreint Git au transport local. Les six fusions numérotées appliquent d'abord la commande du mode d'emploi, puis la commande de contrôle, avec les trois mêmes réglages. Pour l'historique, 0 signifie ancêtre reconnu, 1 signifie que la relation est absente, 128 indique que Git n'a pas pu trancher. La dernière expérience simule une lecture en retard par le choix explicite de la révision à récupérer.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess as sp
import os
for nom in list(os.environ):
    if nom.startswith('GIT_'):
        del os.environ[nom]
os.environ.update(GIT_ALLOW_PROTOCOL='file', GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM='1', LC_ALL='C', GIT_AUTHOR_NAME='Essai', GIT_COMMITTER_NAME='Essai', GIT_AUTHOR_EMAIL='a@example.org', GIT_COMMITTER_EMAIL='a@example.org')

def git(p, *args, ok=True):
    r = sp.run(['git', *args], cwd=p, text=True, capture_output=True)
    if ok and r.returncode:
        raise ValueError(args, r.stderr)
    return r.stdout.strip() if ok else r.returncode

def depot(d, nom):
    p = Path(d) / nom
    p.mkdir()
    git(p, 'init', '-q', '-b', 'main')
    return p

def ecrire(p, f, v):
    (p / f).parent.mkdir(exist_ok=True, parents=True)
    (p / f).write_text(v)

def enregistrer(p, f, v):
    ecrire(p, f, v)
    git(p, 'add', f)
    git(p, 'commit', '-qm', v)
    return git(p, 'rev-parse', 'HEAD')

def fusion(p, a, b):
    return git(p, '-c', 'merge.directoryRenames=false', 'merge-tree', '--write-tree', '--name-only', '-z', a, b, ok=False)

def ancetre(p, a, b):
    return git(p, 'merge-base', '--is-ancestor', a, b, ok=False)
with TemporaryDirectory() as d:
    p = depot(d, 'poste')
    base = enregistrer(p, 'essai', 'base')
    git(p, 'branch', 'recu')
    local = enregistrer(p, 'essai', 'local')
    git(p, 'switch', '-q', 'recu')
    recu = enregistrer(p, 'essai', 'serveur')
    git(p, 'switch', '-q', 'main')
    print('fusion calculée', fusion(p, local, recu))
    adverse = [[], ['-c', 'pull.twohead=ours'], ['-c', 'branch.main.mergeOptions=-s ours']]
    for k, options in enumerate(adverse + adverse):
        geste = ['merge', '--no-edit'] if k < 3 else ['-c', 'branch.main.mergeOptions=', 'merge', '--no-ff', '--no-commit', '-s', 'ort']
        q = depot(d, 'reglement' + str(k))
        git(q, 'fetch', '-q', str(p), 'recu')
        git(q, 'switch', '-q', '-C', 'main', 'FETCH_HEAD')
        git(q, 'fetch', '-q', str(p), 'main')
        retour = git(q, *options, *geste, 'FETCH_HEAD', ok=False)
        print('conflit', k, retour, ancetre(q, local, 'HEAD'), (q / 'essai').read_text() if not retour else 'à régler')
    git(p, 'fetch', '-q', str(Path(d) / 'reglement2'), 'main')
    print('avance', ancetre(p, 'HEAD', 'FETCH_HEAD'), git(p, 'reset', '--keep', 'FETCH_HEAD', ok=False), (p / 'essai').read_text(), git(p, 'show', local + ':essai'))
    q = depot(d, 'historique')
    a = enregistrer(q, 'note/a', 'avant')
    b = enregistrer(q, 'note/a', 'envoi')
    c = enregistrer(q, 'note/a', 'autre')
    git(q, 'commit', '-qm', 'fermeture', '--allow-empty')
    for mode in ('normal', 'remplacement', 'sans'):
        if mode == 'remplacement':
            git(q, 'replace', '--graft', c, a)
        if mode == 'sans':
            os.environ['GIT_NO_REPLACE_OBJECTS'] = '1'
        print(mode, git(q, 'rev-parse', '--is-shallow-repository'), git(q, 'rev-list', '--count', 'HEAD'), ancetre(q, a, 'HEAD'), ancetre(q, b, 'HEAD'))
    del os.environ['GIT_NO_REPLACE_OBJECTS']
    z = depot(d, 'index')
    x = enregistrer(z, 't', 'origine')
    y = enregistrer(z, 't', 'serveur')
    git(z, 'switch', '-q', '-c', 'autre', x)
    f = 'brouillon'
    ecrire(z, f, 'personnel')
    git(z, 'add', '-N', f)
    print('avant', repr(git(z, 'diff', '--cached', '--name-only')), repr(git(z, 'diff', '--name-only')), repr(git(z, 'ls-files', '--others')), 'après', git(z, 'reset', '--keep', y, ok=False), repr(git(z, 'status', '--porcelain')), (z / f).read_text())
for copie in (False, True):
    with TemporaryDirectory() as d:
        a = depot(d, 'auteur')
        init = enregistrer(a, 'note/a', 'initial')
        s1 = enregistrer(a, 'note/a', 'acquis')
        r = Path(d) / 'reserve'
        git(a, 'clone', '-q', '--shared', str(a), str(r))
        git(r, 'update-ref', 'refs/copies/acquis', s1)
        print('réserve avant', git(r, 'rev-parse', '--is-shallow-repository'), git(r, 'rev-list', '--count', s1))
        if copie:
            git(r, 'repack', '-a', '-d')
        git(a, 'switch', '-q', '-C', 'main', init)
        s2 = enregistrer(a, 'note/a', 'suivant')
        git(r, 'fetch', '-q', str(a), 'main')
        git(a, 'reflog', 'expire', '--expire=now', '--all')
        git(a, 'gc', '--prune=now', '--quiet')
        print('réserve après', git(r, 'rev-parse', '--verify', 'refs/copies/acquis') == s1, git(r, 'rev-list', s1, ok=False), ancetre(r, s1, s2))
# Deuxième lecture en retard simulée dans une paire de dépôts locaux.
with TemporaryDirectory() as d:
    p = Path(d) / 'travail'
    q = Path(d) / 'public.git'
    git(d, 'init', '-q', '-b', 'master', str(p))
    git(d, 'init', '--bare', '-q', '-b', 'master', str(q))
    x = p / 'locale/en/cours/a.md'
    x.parent.mkdir(parents=True)

    def commit(texte):
        x.write_text(texte)
        git(p, 'add', 'locale')
        git(p, 'commit', '-qm', texte)
        return git(p, 'rev-parse', 'HEAD')
    avant = commit('old')
    correction = commit('corrected')
    git(q, 'fetch', '-q', str(p), 'master:master')
    lu = git(p, 'ls-remote', '--heads', str(q), 'master').split()[0]
    assert lu == correction
    git(p, 'switch', '-q', '-c', 'reconstruit', avant)
    git(p, 'fetch', '-q', str(q), avant)
    print('même état', git(p, 'rev-parse', 'FETCH_HEAD') == lu)
    git(p, 'checkout', '-q', 'FETCH_HEAD', '--', 'locale')
    git(p, 'commit', '-qm', 'publication suivante', '--allow-empty')
    git(p, 'push', '--force-with-lease=refs/heads/master:' + lu, str(q), 'HEAD:refs/heads/master')
    print('lecture après acceptation', git(q, 'show', 'master:locale/en/cours/a.md'))
```

### C. Deux commandes et un retrait

Les minuscules désignent le premier poste et les majuscules le second. P publie le retrait, L commence la mise à jour, V vérifie, E joue l'envoi éventuel, C constate, F termine. Les quatre premiers champs désignent le saut sur plan vide, la lecture tardive au constat, le tour commun et le départ, 0 quand le retrait change le site et 2 quand il le rétablit. Suivent les cinq colonnes numériques de la section 5.2 et, si elle existe, une suite qui finit en retard. Le tour commun représente la publication non notée qui a lieu avant la prise de ce tour. Les trois comparaisons jouent au plus un retrait et une écriture concurrente de la première commande. Une seule reprise de la seconde suffit dans ces cas.

```python
def sequences(depart, commun, saut, retard):

    def jouer(site, public, a, b, erreur=False, obsolete=False, route=''):
        if not a and (not b):
            yield (site[0] != public, erreur, obsolete, route)
        for i, t in enumerate((a, b), 1):
            if not t or (i == 2 and commun and a and (t != 'P')):
                continue
            phase = t[0]

            def suite(nxt, etat=site, notes=public, e=erreur, o=obsolete):
                return jouer(etat, notes, *((nxt, b) if i == 1 else (a, nxt)), e, o, route + (phase.lower() if i == 1 else phase))

            def lire():
                return 'C' if saut and site[0] == i else 'V' + str(site[1])
            if phase == 'P':
                yield from suite('L', notes=2)
            elif phase == 'L':
                yield from suite(lire())
            elif phase == 'F':
                yield from suite('')
            elif phase in 'VC' and i != public and (not (retard and phase == 'C')):
                yield from suite('', e=True)
            elif phase == 'C':
                yield from suite('F')
            elif int(t[1:]) != site[1]:
                if i != public:
                    yield from suite('', e=True)
                else:
                    yield from suite(lire())
            elif phase == 'V':
                yield from suite('E' + t[1:])
            elif site[0] == i:
                yield from suite('C')
            else:
                yield from suite('C', (i, site[1] + 1), o=obsolete or i != public)
    return list(jouer((depart, 0), 1, 'V0', 'P'))
# saut ignore V et E sur un plan vide. retard simule une réponse ancienne au constat.
for saut, retard in ((False, False), (True, False), (False, True)):
    for commun in (True, False):
        for depart in (0, 2):
            r = sequences(depart, commun, saut, retard)
            print(saut, retard, commun, depart, len(r), sum((x and (not y) for x, y, z, t in r)), sum((x and y for x, y, z, t in r)), sum((z for x, y, z, t in r)), sum((y for x, y, z, t in r)), next((t for x, y, z, t in r if x), ''))
```

### D. Les deux langues

Exécuter à la racine du projet. Les valeurs des domaines viennent du programme. La construction des résultats possibles, le classement et le départage sont recalculés séparément. Les deux assertions comparent ensuite le choix du programme dans les deux sens.

```python
from pathlib import Path
from itertools import product
import sys
sys.path.insert(0, 'docs/scripts')
import deux_langues as m
champs = []
for a in m.ANCIEN:
    for p in m.PASSE:
        for t in (True, False) if p == 'echec' and a != 'aucune' else (True,):
            champs.append((a, p, t))
nb = produit = renomme = egal = 0
for cas in product(champs, repeat=2):
    ancien, passe, autorise = zip(*cas)
    presences = []
    for present in product((False, True), repeat=2):
        test = []
        for i, (a, p, t) in enumerate(cas):
            besoin = p == 'refaite'
            if present[i] == besoin:
                test.append(True)
            else:
                test.append(not besoin and p == 'echec' and t and (a == ('liee' if present[1 - i] else 'seule')))
        if all(test):
            presences.append(present)
    nb += 1
    produit += ancien in [('aucune', 'aucune'), ('seule', 'aucune'), ('aucune', 'seule'), ('liee', 'liee')]
    renomme += ancien == ('mal liee', 'mal liee') and all((p != 'echec' or not t for a, p, t in cas))
    val = max(presences, key=lambda k: (sum(k), k[0]))
    egal += sum((sum(v) == sum(val) for v in presences)) > 1
    retenues = {m.LANGUES[i] for i in range(2) if val[i] and passe[i] != 'refaite'}
    assert retenues == m.choix_final(ancien, passe, autorise)
    assert retenues == m.choix_final(ancien[::-1], passe[::-1], autorise[::-1], m.LANGUES[::-1])
print('langues', nb, produit, renomme, egal)
```
