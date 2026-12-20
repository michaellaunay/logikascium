---
titre: "CF Cinquième contre-lecture de Codex"
type: contre-lecture
statut: brouillon
auteurs:
  - "Codex (agent contre-lecteur)"
langue: fr
date_creation: 2026-12-19
date_modification: 2026-12-19
metadata_verifiees: false
---
# Cinquième contre-lecture des copies froides

**Je garderais la fermeture par un enregistrement sans changement. Je ne validerais pas encore le retrait.** J'ai reproduit deux cas où la branche peut recevoir la copie de Lambda une fois que la reprise croit l'envoi fermé. L'un tient à la conclusion tirée d'un refus. L'autre tient à l'instant où la commande relève la branche. Un seul poste suffit.

Le cas normal de T37 est solide. Dès qu'un envoi concurrent a effectivement fait avancer la branche à partir de la même base, Git refuse l'ancienne demande. La reprise traite aussi le périmètre disparu du quatrième rapport. Les deux exemples M et N du [croquis 05](../analyse/croquis/05-compte-rendu.md) correspondent à ces deux cas.

Cette liste répond à la [neuvième demande](../mise-en-place.md) sur la reprise du 19 décembre 2026, après `fabf66b`. J'ai confronté le [quatrième rapport](rapport-codex-quatrieme.md) aux [21 réponses](README.md#quatrième-rapport-de-codex), aux [hypothèses](../elicitation/hypotheses.md), aux [scénarios](../analyse/analyse.md), aux décisions et à la [recette](../recette.md). Les [six réponses du journal](../elicitation/journal.md) sont inchangées. Les [questions 24 et 25](../elicitation/besoin.md) restent ouvertes.

## 1. Deux cas à traiter avant de valider le retrait

### 1.1. Le serveur refuse la fermeture sans avoir déplacé la branche

**Bloquant pour la reprise automatique.** [D04, étape 3, ligne 39](../decisions/D04-mise-a-jour-a-la-publication.md) déduit du refus de l'enregistrement sans changement que la branche vient d'avancer. H116 dit que l'ancien envoi reste en suspens tant que la branche conserve sa valeur de départ. Le [scénario 13](../analyse/scenarios/13-reprendre-apres-un-echec.md) et R13 connaissent déjà un autre motif de refus, la perte du droit d'écrire.

| Pas | Ce que fait la commande | Ce que porte la branche |
| --- | --- | --- |
| 1 | Comme dans T37, l'envoi J ajoute Lambda. Le serveur le retient après avoir reçu la demande. La commande perd la réponse et laisse la trace. | A |
| 2 | La publication J2 retire Lambda. La reprise envoie F, de même contenu que A, pour fermer J. Le serveur refuse F. | A |
| 3 | Selon la phrase de l'étape 3, J est fermé. Le contenu attendu pour J2 est déjà celui de A. La reprise n'a plus rien à envoyer. | A |
| 4 | Le serveur termine J. Il peut l'accepter, puisque sa base est toujours A. | J avec Lambda |

**Résultat observé sous Git 2.53.0.** Un crochet de réception a refusé F seul. J'ai relu A, puis libéré J. Git a accepté J. Le [manuel de Git sur les refus distants](https://git-scm.com/docs/git-push) et celui des [crochets de réception](https://git-scm.com/docs/githooks) décrivent ce type de refus. Le pas 3 est une lecture de la spécification. Le générateur reste à réaliser.

**Correction proposée.** Après tout refus de F, relire la référence. Si elle vaut encore A ou si la lecture échoue, garder la trace de J, sortir en erreur et donner la reprise. Si elle porte J, repartir de J pour appliquer le retrait. Si elle porte une autre valeur, reprendre depuis celle-ci après avoir vérifié la base de chaque envoi en attente. L'erreur générale prévue plus bas dans D04 ne suffit pas si le refus a fait effacer la trace.

**Compléter T37.** Refuser F en gardant A. Vérifier la trace et le code de sortie. Puis jouer les deux suites, J accepté avant la reprise suivante et J encore retenu au moment où cette reprise réussit à fermer. Ne jamais annoncer une fermeture sur le seul refus de F.

### 1.2. La branche notée avant la commande Git diffère de celle que Git engage réellement

**Bloquant si H114 retient la dernière lecture de l'étape 7.** H116 autorise l'auteur à envoyer un nouvel enregistrement par-dessus le précédent, resté en suspens. C'est précisément le cas où Git peut accepter plusieurs bases successives. La [règle d'avance rapide](https://git-scm.com/docs/git-push) permet d'envoyer Y par-dessus tout ancêtre de Y. Lors de l'écriture, le serveur vérifie la valeur échangée **pendant cet envoi**, comme le décrit le [protocole Git](https://git-scm.com/docs/gitprotocol-pack). La lecture faite auparavant par le générateur est une opération distincte.

Dans cet exemple, A, X et Y sont trois enregistrements successifs du site. J et J2 désignent les états des notes de la recette.

1. Le site porte A. Depuis son exemplaire, l'auteur envoie X, par exemple pour un nouveau modèle de page, sans Lambda. Le serveur retient X. L'auteur garde cet enregistrement localement selon H116.
2. La publication des notes J ajoute Lambda, puis s'interrompt avant que le coffre ferme X à l'étape 3. C'est une des interruptions prévues par H114. La trace de X est intacte.
3. Dans son exemplaire, l'auteur prépare et relit les copies de J. La passe de contrôle ne change rien. Le nouvel enregistrement Y a X pour parent et contient Lambda. La dernière lecture avant envoi donne A. La trace porte donc `A → Y` si elle se fonde sur cette lecture.
4. Le serveur termine X. Ensuite seulement, le second `git push` négocie avec le serveur. Il peut avancer de X à Y. Le serveur reçoit **`X → Y`** et retient cet envoi. La commande s'interrompt.
5. La publication J2 retire Lambda. La reprise lit X. Elle trouve le premier envoi abouti et, selon les valeurs notées, classe Y sans suite puisque X diffère de A. Les notes de J2 et le modèle de X redonnent exactement X. Elle n'a rien à envoyer.
6. Le serveur termine Y. La valeur qu'il attend est X. Il accepte Y, avec Lambda.

**Vérifié localement.** Le serveur a bien reçu X comme ancienne valeur de la seconde demande, alors que la dernière lecture du client donnait A. L'annexe reproduit cette séquence Git. La combinaison des commandes de publication est un essai à ajouter à T33 et T37.

**Correction proposée.** Faire coïncider la base inscrite dans la trace avec celle annoncée pour la référence exacte dans la session d'envoi. J'ai testé un [contrôle local `pre-push`](https://git-scm.com/docs/githooks) qui compare cette valeur à celle déjà inscrite et interrompt l'envoi au moindre écart. Dans le même essai, Y n'est alors jamais arrivé au serveur. Garder l'envoi ordinaire du site, sans forçage. Une lecture réseau de plus juste avant `git push` laisserait le même intervalle.

**Pour simplifier le parcours de l’auteur.** Confier au coffre la fermeture de tout envoi en suspens, même celui de l'auteur, avant un nouvel envoi de copies. L'auteur conserve ses propres changements et refait les copies à partir de la branche réconciliée. Cette solution réduit le nombre de cas à traiter dans le chemin de l'auteur. Elle impose de décrire la reprise de son exemplaire dans les scénarios 15 et 19.

**Préciser l'essai chez GitHub du [lot 0](../lots.md).** Ralentir un envoi ne suffit pas à savoir quelle valeur il a reçue. Relever la référence annoncée dans chaque session, puis laisser le second envoi aboutir après que le premier a reçu A. Pour séparer le refus local d'une avance incompatible du refus par le serveur d'une demande déjà reçue, conserver le motif du refus. Si l'on ne peut pas établir à quel moment le serveur a reçu la demande, noter cette limite dans le résultat.

## 2. Ce que la fermeture et la trace permettent d'affirmer

### 2.1. Résultats des autres essais Git

J'ai utilisé des dépôts locaux jetables avec un crochet `pre-receive` qui permet de choisir dans quel ordre les demandes aboutissent. Les lettres F et G désignent deux enregistrements sans changement, chacun construit sur A. Les délais simulent un serveur qui a reçu la demande et n'a encore rien écrit. Je n'ai sollicité ni GitHub ni l'hébergeur.

| Situation essayée | Résultat observé | Conséquence pour D04 |
| --- | --- | --- |
| J retenu, F accepté, puis J libéré | J refusé | Le premier cas de T37 tient. |
| J et F retenus, G accepté sur A, puis F et J libérés | Deux refus | Le cas de la fermeture elle-même sans réponse tient. Conserver les deux traces jusqu'au constat. |
| Aucune fermeture après perte de la trace | J accepté | Limite déjà écrite et jouée par T37. |
| F accepté, branche ramenée de F à A, puis J libéré | J accepté | Limite déjà écrite dans H116. Avant de réécrire l'historique pour H87, suspendre les envois et tenir compte des demandes encore en cours. |
| J parti du dépôt de l'auteur, F construit dans un autre dépôt sur A et envoyé, puis J libéré | J refusé | Le coffre peut fermer l'envoi de l'auteur, même avant l'ouverture. |
| La tête locale vaut J, la branche distante A. Un `git commit --allow-empty` est fait sur J puis envoyé. | L'ancien J est refusé, la branche contient quand même Lambda. | À l'étape 3, spécifier le parent et le contenu de F. La remise en état de l'exemplaire réservé vient plus tard dans le texte. |
| L'auteur pousse directement un descendant Z de J qui enlève Lambda, alors que le premier envoi de J est retenu | La page est absente de Z et lisible dans son parent J. | Q2 tolère l'historique des anciennes copies. Ici une copie peut entrer dans l'historique public pour la première fois après son retrait. Préciser la portée de H106. |
| X puis son descendant Y sont acceptés, puis la branche est relue | La tête vaut Y et X appartient à son historique. | Une tête différente de X ne prouve pas que X a été refusé. Séparer « ne peut plus avancer la branche » de « n'a jamais abouti ». |

**Règle testable pour F.** F a pour seul parent l'enregistrement distant A qui vient d'être relu. Son arbre est exactement celui de A. Contrôler les deux avant l'envoi. Le test réalisé depuis l'autre dépôt utilise [`git commit-tree`](https://git-scm.com/docs/git-commit-tree) avec cet arbre et ce parent. Rejouer T37 avec l'exemplaire réservé encore sur J, puis un arrêt sur le doublon de K. L'absence de Lambda se vérifie **dès F**, avant toute réfection.

**Après fermeture depuis le coffre**, le sixième cas de T37 s'arrête au moment où le premier envoi de l'auteur est refusé. Ajouter la relance de l'auteur. Son exemplaire et la branche distante ont divergé. Conserver ses changements des étapes 1, 5 et 6 de [S19](../analyse/scenarios/19-mettre-en-service.md), son index hors zone et ses fichiers de travail. Refaire les copies et vérifier que l'ancien enregistrement fabriqué n'est pas réintroduit par la reprise. D04 dit seulement de mettre l'exemplaire à jour.

### 2.2. Une reprise des copies ne ferme aucun envoi des notes

La [mise en place, lignes 311 à 313](../mise-en-place.md) et le suivi le reconnaissent pour le coffre. Il reste à en tirer les conséquences pour H96, H114 et le croquis 05. J'ai retenu dans un second dépôt Git un envoi qui retirait Lambda des notes. Pendant ce temps, une lecture des deux dépôts voyait encore Lambda des deux côtés. L'envoi des notes a ensuite abouti. La branche du site contenait toujours Lambda.

- Tant que cet envoi reste possible, conserver sa trace à travers une reprise limitée au site. Laisser la ligne « Notes » à confirmer et `EN_LIGNE=1` en erreur. Indiquer comment reprendre la publication des notes. La commande de reprise des seules copies du scénario 13 convient quand la publication des notes est acquise.
- Rendre la trace cumulative par dépôt et référence, même pendant le passage d'un tour au suivant. Une interruption après inscription du nouveau nom de commande doit laisser lisibles les envois antérieurs. Ajouter à T37 une coupure à cet instant avec J et F déjà en attente, puis une nouvelle tentative.
- La condition utile est **une avance effective de la référence des notes**. Dans deux dépôts neufs, avec le même arbre, le même message, les mêmes identités, les mêmes dates à la seconde et aucun parent, j'ai obtenu le même enregistrement. L'envoi a réussi sans déplacement, puis le retrait retenu a abouti. Cet essai impose les dates. Il ne mesure pas la fréquence de ce cas dans le coffre.
- Un envoi en force déjà négocié a été refusé après une avance concurrente. Quand l'avance se produit **avant** la négociation, l'envoi en force simple a écrasé l'autre publication dans l'essai. La [condition explicite sur la valeur attendue](https://git-scm.com/docs/git-push) l'a empêché. Conserver la correction proposée pour le coffre. La phrase « que l'envoi soit conditionné ou non » de la mise en place ne vaut que pour la première chronologie.

### 2.3. Ce que le compte rendu peut promettre

1. **D04, étape 7 bis, H95 et croquis 05, ligne 6.** Le constat a lieu même si rien n'a changé. Si GitHub se tait alors, « envoi accepté » invente un envoi. Distinguer « aucun envoi nécessaire », « seule la fermeture a été envoyée » et « les copies ont été envoyées ». Dans les trois cas, les notes restent à confirmer et la commande sort en erreur. Ajouter les trois variantes à R13.
2. **H114, H96 et D04, étape 8.** H114 interdit à tout constat de déplacer un repère. H96 suppose un repère du dernier constat réussi. Séparer les écritures. Seule une mise à jour menée à son terme avec autorisation d'envoyer valide le couple notes et branche. Seul un constat entièrement réussi avance son propre repère. Une simulation et une préparation ne déplacent ni l'un ni l'autre. Tester deux constats réussis séparés par un échec.
3. **H117, T38 et exemple N.** Le cas initial est corrigé. T38 essaie le registre seul. Ajouter le cas inverse, copies présentes mais registre et périmètre absents. H117 impose de nommer chaque retrait et D04 demande de lire le registre manquant. Utiliser les identifiants vérifiables des pages restantes et signaler explicitement les retraits impossibles à déterminer. Distinguer ce que la branche porte de ce que l'hébergeur sert, y compris dans l'alerte de la ligne 2.
4. **Croquis 05, lignes 3 et 13, et [glossaire](../analyse/glossaire.md).** Combiner M avec N et avec un arrêt sur K. La fermeture a déjà créé un enregistrement avant l'arrêt. Dire qu'aucun fichier de copie n'a changé et rendre compte de F même si la ligne 13 est omise. Le glossaire promet encore un seul enregistrement par exécution. Le troisième cas de T37 en prévoit déjà deux acceptés, F et la réfection. Compter les enregistrements par passe et distinguer la fermeture.

## 3. Ce que les quatre conditions de H115 laissent encore passer

### 3.1. Décider ensemble du sort des deux langues

Les [décisions D07](../decisions/D07-moteurs-de-recherche.md) et [D08](../decisions/D08-anglais.md) corrigent les annonces de traduction devenue absente. T36 couvre les deux directions. H115 compare désormais chaque page au plan final, alors que le plan dépend lui-même des pages gardées. Les trois premières conditions de H115 sont supposées remplies pour chaque ancienne page disponible dans les cas suivants.

| Situation à ajouter à T36 | Ce que devrait contenir le plan |
| --- | --- |
| Les deux copies de F se désignent et les deux mises en forme échouent. | Garder les deux si leurs déclarations restent vraies ensemble. |
| De B vers F, l'anglais arrive et les deux mises en forme échouent. L'ancien français n'annonçait rien. | Garder le français seul. D07, ligne 36, parle de l'arrivée d'une traduction. Ce qui compte est l'existence effective d'une **copie** anglaise. |
| Les deux se désignaient. L'une ne correspond plus au registre, l'autre ne peut pas être refaite non plus. | Écarter les deux, expliquer la condition différente qui a échoué de chaque côté. |

J'ai énuméré les quatre combinaisons de présence possibles. Dans le premier cas, si l'on garde chaque page exactement quand sa partenaire est prévue, « toutes les deux » et « aucune » sont cohérents. H63 donne la préférence à la conservation. Déterminer pour chaque paire les versions refaites obligatoires et les anciennes versions admissibles, puis retenir la combinaison cohérente qui garde le plus de copies. Vérifier les deux ordres de traitement avant de compter les suppressions pour H72. Les liens ordinaires entre notes restent soumis à la règle distincte de T26.

### 3.2. Vérifier les fichiers servis avec la copie

[Objets, ligne 129](../analyse/objets.md) annonce une empreinte par source. [D05, lignes 42 à 46](../decisions/D05-ne-reecrire-que-ce-qui-change.md) énumère la date et l'empreinte hors date du HTML, des identifiants et les chemins des fichiers sans en-tête montrés. Il manque dans ce tableau les empreintes des sources, les images seulement liées selon H100 et la correspondance avec les fichiers effectivement servis. [D12](../decisions/D12-ce-que-le-generateur-lit-et-ecrit.md) distingue bien une image liée d'une image affichée. La ligne 5 du croquis ne décrit que la seconde.

- **Lien seul.** Alpha ne fait que renvoyer à une image. Retirer cette image du dépôt public pendant qu'Alpha échoue. Si le registre ne connaît que les images affichées, la copie peut conserver un fichier que H118 demande de retirer. Tester aussi le remplacement au même chemin et l'alerte sur l'ancienne version.
- **Fichier manquant ou altéré.** Laisser intacts le HTML et sa ligne, abîmer seulement l'image ou le dessin tracé à part sur la branche du site, puis jouer B8. La source publique peut déjà être passée à la version suivante. Vérifier les octets de chaque fichier servi. Restaurer les anciens seulement s'ils sont disponibles et vérifiables, sinon renoncer à garder la copie et compter la suppression.
- **Date seule.** Retoucher seulement la date imprimée dans le HTML de Delta, puis faire échouer son rendu. L'empreinte hors date sert à éviter une réécriture. Pour H115, contrôler aussi toutes les occurrences de la date, ou conserver une empreinte du fichier complet. T11 ne précise pas l'octet modifié.
- **Image partagée.** Dans B8, faire réussir le rendu d'une seconde note qui utilise la même image. Les deux versions peuvent être nécessaires simultanément. [D02](../decisions/D02-adresses.md) permet deux adresses par le contenu. Supprimer l'ancienne quand son dernier usage disparaît. Si un autre chemin public donne encore les mêmes octets, supprimer un seul chemin ne garantit pas la disparition de l'image du site. Le préciser dans la question 25.

### 3.3. Rejouer le retrait au travers d'une traduction incluse

**À éprouver avant le lot anglais.** Selon H93, une traduction anglaise peut inclure le texte d'une autre traduction anglaise. Combiner T26 et F2. La copie anglaise de Delta inclut Alpha en anglais. La source française d'Alpha devient interne, sa traduction reste dans le dépôt et la mise en forme de Delta échoue.

D08 écarte Alpha en anglais. Pour que son texte ne reste pas dans Delta, la liste des sources de Delta doit inclure aussi **la source française de chaque traduction incluse**, même indirectement. D05 parle de « la note française d'une traduction ». Expliciter la portée de cette formule dans D05 et D12. Appliquer H102 à chaque paire avant de décider de garder le fichier. Vérifier l'absence du texte témoin dans tout le site courant. Rejouer avec H2 et H3, qui changent l'identifiant de la source déclarée ou la langue.

Le [scénario 11](../analyse/scenarios/11-lire-une-traduction-en-retard.md) accepte déjà qu'un avis de retard reste celui de l'ancienne copie si la mise à jour échoue. Le signaler dans le compte rendu quand la seule page anglaise est gardée et que le français a été refait. Je conserverais le choix proposé en H118 pour une correction d'image au même chemin, sous réserve de la réponse à la question 25.

## 4. Vérification des 21 réponses

Les numéros reprennent le [tableau de suivi](README.md#quatrième-rapport-de-codex). « Couvert » signifie que la règle et le cas demandé sont écrits. Les essais du générateur restent à exécuter à la réalisation.

| N° | Résultat de la relecture | Où et jusqu'où |
| ---: | --- | --- |
| 1 | Partiel | H95, H116, D04, D05, T37, R13, croquis M et lot 0 décrivent la fermeture. Les deux cas de la section 1 restent ouverts. |
| 2 | Cas initial couvert | H113, H117, T35, T38, S19 et N distinguent le premier lancement de la perte du réglage. Compléter le cas des copies sans registre, section 2.3. |
| 3 | Partiel | H114 et l'étape 0 imposent l'écriture avant chaque départ. Conserver les traces antérieures et inscrire la base réellement négociée. L'étape 0 et le paragraphe « Le tour » parlent encore d'effacement sans l'exception de H114. |
| 4 | Cas demandé couvert | H95, étape 7 bis et ligne 6 disent l'acceptation et l'incertitude sur les notes. Le constat sans envoi demande un libellé propre. |
| 5 | Partiel | H114, étapes 3 et 8 et T37 préservent la trace pour la préparation et le constat. Distinguer les deux repères. Ajouter la simulation de publication au quatrième cas de T37. |
| 6 | Couvert pour les copies | H96, D04, croquis H, R16, R19 et S19 étape 12 exigent les deux réponses affirmatives et la même branche. Voir section 2.2 si l'envoi des notes reste incertain. |
| 7 | Choix explicite | H118, H63, T11 et B8 couvrent la correction d'une image affichée. La question 25 reste légitime. Compléter D05 et les liens seuls. |
| 8 | Couvert | H115, D05, D10 et T11 couvrent le changement d'adresse de Delta, avec ou sans réattribution, en B9 et B5. |
| 9 | Cas initiaux couverts | D07, D08, H109 et T36 couvrent F3, l'arrivée d'une traduction et `translationOfWork`. Ajouter le double échec de la section 3.1. |
| 10 | Rédaction à finir | H63, H106, H115 et D12 ligne 36 désignent bien la branche. D04 ligne 69, D12 ligne 49 et T26 emploient encore « que le site sert ». Une livraison peut attendre chez l'hébergeur. |
| 11 | Couvert | H95, D04 et ligne 3 du croquis demandent la reprise après épuisement des deux tentatives supplémentaires. Le retard reste incertain. |
| 12 | Limite correctement annoncée | D04 explicite les hypothèses du modèle. T37 traite plusieurs pannes. Ajouter les deux entrelacements de la section 1 à la recette. |
| 13 | Couvert | H72, H111 et T27, J3 et J4, prévoient le premier envoi puis l'arrêt. Cinq suppressions sur dix-neuf dépassent le quart. Garder la limite annoncée à la question 24. |
| 14 | Couvert | H106, parcours de l'auteur dans D04 et T33 préservent l'index et le travail non enregistré après refus et succès. Essayer aussi la reprise après fermeture depuis le coffre. |
| 15 | Partiel | H115 et T11 écartent le HTML retouché. La vérification complète du registre et des fichiers associés demande les précisions de la section 3.2. |
| 16 | Couvert | T26, E vers E3, croquis ligne 5 et objets comptent deux liens et une copie. Conserver la règle choisie pour les liens morts. |
| 17 | Couvert | T34 change seulement la branche. R21 refuse le nombre seul. H72, D05, S21 et croquis D prévoient le relevé lisible et la confirmation de la liste. |
| 18 | Couvert | H110, [D06, ligne 59](../decisions/D06-verification-et-remplacement.md), R11 et croquis 03 donnent priorité au retrait établi quand l'autre lecture échoue. |
| 19 | Couverture réduite, déclarée | T28 rouvre la page. T31 joue les limites de un et deux fichiers. À la réalisation, produire onze paires en répétant la structure de Zêta avec des identifiants distincts pour contrôler le réglage réel à vingt fichiers. |
| 20 | Couvert | T33 fait accepter l'envoi de l'auteur, change les notes avant le constat et vérifie l'arrêt prévu par H111. |
| 21 | Les sept cas initiaux sont repris | Les cas 35 à 41 de [`eprouver_verifier.py`](../../scripts/eprouver_verifier.py) reproduisent les sept altérations. Les limites nouvelles sont en section 5. |

J'ai relancé l'annexe du quatrième rapport. Les **28 nombres** de D04 concordent. Les ordres à trois postes donnent de nouveau 2 034 902 284 et 2 015 811 340 parcours, avec respectivement 56 783 883 et 56 925 831 parcours comportant un abandon signalé et aucun retard final. Ces résultats portent sur le modèle qui traite un envoi en un pas. Les deux cas de la section 1 interviennent à l'intérieur de ce pas.

## 5. Huit altérations acceptées par les six contrôles

Sur une copie intacte, `make -C docs controle` a réussi avec 118 hypothèses, 12 décisions, 22 scénarios, 60 essais, 54 altérations attendues et les 28 nombres de D04. Les fichiers régénérés sont identiques aux originaux. J'ai ensuite lancé la cible entière sur **onze copies distinctes**, une modification à la fois. Les huit lignes ci-dessous ont obtenu le code 0. J'ai vérifié le rendu avec `markdown-it-py` 3.0.0, tableaux activés.

| N° | Modification reproductible | Effet et contrôle proposé |
| ---: | --- | --- |
| 1 | Dans D04, entourer le tableau des ordres, lignes 91 à 99, par une ligne `~~~md` et une ligne `~~~`. | Les sept lignes de résultats et leur en-tête deviennent du code. Le document passe de 64 à 56 lignes de tableaux au rendu. Le contrôle annonce encore les 28 nombres. Lire les tableaux dans les blocs Markdown effectivement reconnus. |
| 2 | Dans la recette, remplacer le texte de la deuxième cellule de T37 par `[ ][renvoi]`. Ajouter en fin de fichier, après une ligne vide, `[renvoi]: lots.md`. | La cellule contient un lien dont le seul texte est une espace. Le vérificateur compte les lettres du nom de la référence. Vérifier le texte rendu de la cellule. |
| 3 | Ajouter à la recette `[États du test](absent.md "Jeu d’essai")`. | Le lien s'affiche et pointe vers un fichier absent. Contrôler la destination des liens même quand ils ont un titre ou utilisent une référence. |
| 4 | Dans la recette, ajouter `Voir T999.` avant « Un essai transverse constate ». | Le contrôle des renvois dans le texte s'arrête à deux chiffres pour les essais. Comparer le nom complet à l'ensemble des essais connus. |
| 5 | Remplacer le premier `H116` de D04 par `H0116`. | Le renvoi à quatre chiffres échappe au contrôle. Repérer toute la suite de chiffres avant de vérifier sa forme. |
| 6 | Dans la première cellule de la ligne H11, écrire `H011`. | La conversion en entier rattache la ligne aux renvois H11. Comparer aussi l'écriture à celle attendue. |
| 7 | Dans l'en-tête de D06, juste avant `numero: 6`, insérer une ligne `numero: 42`. | Deux valeurs pour une même clé. Refuser les clés répétées dès la lecture du YAML. |
| 8 | Dans D01, remplacer `numero: 1` par `numero: true`. | Le booléen est accepté comme égal à 1. Exiger un entier de type exact pour les numéros. |

Les trois autres modifications ont échoué pendant `make eprouver`. Le double numéro de D04 perturbe le cas 44. Entourer le tableau des essais T d'un bloc de code perturbe les cas 41 et 48. Indenter ce tableau de quatre espaces provoque une exception `StopIteration` dans la préparation du premier cas. Le vérificateur seul avait laissé passer les trois. Je donnerais la priorité à une lecture commune des tableaux et du texte visible par [`verifier.py`](../../scripts/verifier.py) et [`ordres_de_passage.py`](../../scripts/ordres_de_passage.py), puis à des diagnostics ciblés pour ces onze variantes.

## Annexe. Rejouer les deux cas prioritaires

Ce programme Python autonome utilise Git et un interpréteur de commandes POSIX. Il crée ses dépôts dans un répertoire temporaire, limite Git au transport local et n'utilise aucun dépôt existant. Il reproduit la partie Git des deux chronologies. Les lectures des notes, la trace et le compte rendu du futur générateur sont les étapes décrites dans la section 1. Les processus d'envoi restent en attente pour permettre de relever le résultat réel du serveur.

```python
from pathlib import Path
from subprocess import Popen, run, PIPE
from tempfile import TemporaryDirectory
from time import sleep
import os

with TemporaryDirectory() as dossier:
    racine = Path(dossier).resolve()
    env = dict(PATH=os.environ["PATH"], HOME=str(racine), GIT_CONFIG_NOSYSTEM="1",
               GIT_ALLOW_PROTOCOL="file", GIT_AUTHOR_NAME="Essai", GIT_COMMITTER_NAME="Essai",
               GIT_AUTHOR_EMAIL="test@example.invalid", GIT_COMMITTER_EMAIL="test@example.invalid")
    ref = "refs/heads/main"

    def git(*args, texte=None):
        return run(["git", *args], input=texte, text=True, capture_output=True,
                   cwd=racine, env=env, check=True).stdout.strip()

    def version(nom, parent, page):
        objet = git("hash-object", "-w", "--stdin", texte=page)
        arbre = git("mktree", texte=f"100644 blob {objet}\tpage\n")
        return git("commit-tree", arbre, *(["-p", parent] if parent else []), "-m", nom)

    def envoi(objet):
        return Popen(["git", "push", "-q", depot, objet + ":" + ref],
                     cwd=racine, env=env, stderr=PIPE, text=True)

    def attendre(proc, succes):
        erreur = proc.communicate(timeout=10)[1]
        assert (proc.returncode == 0) == succes, erreur
        return erreur

    def tete():
        return git("ls-remote", depot, ref).split()[0]

    def retenir(objet, base):
        (depot / ("attendre-" + objet)).touch()
        proc = envoi(objet)
        recu = depot / ("base-" + objet)
        for _ in range(500):
            if recu.exists() and recu.read_text().strip() == base:
                return proc
            sleep(0.01)
        raise TimeoutError("Le serveur n'a pas reçu la base attendue")

    git("init", "-q", "-b", "main")
    a = version("A", None, "sans Lambda")
    f = version("F", a, "sans Lambda")
    j = version("J", a, "Lambda")
    x = version("X", a, "nouveau modèle sans Lambda")
    y = version("Y", x, "nouveau modèle avec Lambda")
    for cas in ("refus", "negociation"):
        depot = racine / (cas + ".git")
        git("init", "-q", "--bare", "-b", "main", depot)
        crochet = depot / "hooks/pre-receive"
        crochet.write_text("""#!/bin/sh
read old new ref
echo "$old" > "base-$new"
test ! -f "refuser-$new" || exit 1
i=0
while test -f "attendre-$new" && test ! -f "libre-$new"
do
    i=$((i+1))
    test "$i" -lt 1000 || exit 2
    sleep 0.02
done
""")
        crochet.chmod(0o755)
        attendre(envoi(a), True)
        if cas == "refus":
            ancien = retenir(j, a)
            (depot / ("refuser-" + f)).touch()
            assert "pre-receive hook declined" in attendre(envoi(f), False)
            assert tete() == a
            (depot / ("libre-" + j)).touch()
            attendre(ancien, True)
            assert tete() == j
            print("F refusé, A inchangé, puis J accepté")
        else:
            premier = retenir(x, a)
            trace = tete()
            (depot / ("libre-" + x)).touch()
            attendre(premier, True)
            second = retenir(y, x)
            assert trace == a and tete() == x
            (depot / ("libre-" + y)).touch()
            attendre(second, True)
            assert tete() == y
            print("A noté, X négocié, puis Y accepté")
```
