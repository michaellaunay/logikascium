---
titre: "CF Sixième contre-lecture de Codex"
type: contre-lecture
statut: brouillon
auteurs:
  - "Codex (agent contre-lecteur)"
langue: fr
date_creation: 2026-12-21
date_modification: 2026-12-21
metadata_verifiees: false
---
# Sixième contre-lecture des copies froides

**Les deux cas bloquants du cinquième rapport sont couverts dans les conditions de T39 et T40.** Je garderais la fermeture par un enregistrement sans changement, le contrôle du départ dans la session Git et le choix des deux langues ensemble. Je corrigerais d'abord la reprise de l'exemplaire de l'auteur et la promesse faite sur la branche des notes. Le premier point touche aux fichiers de travail de l'auteur. Le second permet à un envoi déjà déclaré sans suite de rétablir une note retirée.

Cette liste répond à la [dixième demande](../mise-en-place.md). Les essais ont commencé sur la reprise du 20 décembre, après `ce48116`. Pendant la relecture, le [cinquième rapport](rapport-codex-cinquieme.md) et la reprise ont été enregistrés dans `5d63aca` et `fc290b7`. J'ai vérifié que les fichiers examinés sont identiques à ceux de `fc290b7`. Les numéros du suivi sont ceux des [23 réponses](README.md#cinquième-rapport-de-codex). Les références renvoient aux [hypothèses](../elicitation/hypotheses.md), à la [recette](../recette.md) et aux [réponses du journal](../elicitation/journal.md).

J'ai utilisé Git 2.53.0, des dépôts temporaires et le transport local. L'annexe reproduit trois résultats. Les commandes du futur générateur, la chaîne du coffre, GitHub et la mise en ligne restent à essayer. Aucun fichier du coffre n'a été consulté pour cette relecture.

## 1. Préserver le travail de l'auteur

### 1.1. Une sauvegarde antérieure peut être supprimée ou appliquée sans raison

**À corriger avant d'utiliser la [procédure de reprise, lignes 348 à 366](../mise-en-place.md#quand-lenvoi-de-lauteur-na-pas-abouti).** J'ai rejoué dans l'ordre les gestes de T33. L'exemplaire comportait trois enregistrements de l'auteur, un fichier préparé, un autre retouché, un fichier non suivi, une copie dans un dossier ignoré et une sauvegarde personnelle antérieure. J'ai fabriqué l'enregistrement de copies avec un index provisoire et `git commit-tree`, conformément au [tableau des moyens techniques, ligne 76](../decisions/README.md).

Les trois issues prévues fonctionnent, avant comme après l'ouverture du site. La fermeture depuis le coffre laisse les trois enregistrements personnels au-dessus de la fermeture. Quand l'envoi initial a fini par aboutir, l'exemplaire le rejoint. Après un refus suivi de nouvelles copies sur la branche, les nouvelles copies remplacent les fichiers locaux. Dans les six essais, j'ai retrouvé le contenu de l'index hors zone, les fichiers de travail et la sauvegarde préexistante. Une retouche supplémentaire du fichier déjà préparé a aussi été préservée.

Le danger vient des deux cas où `git stash push` réussit **sans créer d'entrée**. Sans argument, [`git stash drop` et `git stash pop`](https://git-scm.com/docs/git-stash) prennent la dernière entrée existante.

| Variante de T33 | Résultat observé |
| --- | --- |
| Les copies ont déjà été jetées, par exemple lors d'une reprise interrompue. Il reste une sauvegarde personnelle. | Le premier `push --all -- note sitemap.xml` retourne 0 sans rien créer. Le `drop` suivant retire la sauvegarde personnelle de la liste. |
| Il y a des copies à jeter. Tout le travail personnel est déjà enregistré. Une sauvegarde plus ancienne existe. | Le second `push --include-untracked` retourne 0 sans créer d'entrée. Le `pop --index` applique l'ancienne sauvegarde au dossier et l'enlève de la liste. Toutes les commandes réussissent. |
| Même situation, liste initialement vide. | Le `pop` final échoue alors que la mise à jour de la branche a réussi. |
| Un fichier de travail ignoré hors zone, `build/autre`, devient suivi au même chemin par une modification distante du site. | Les cinq commandes réussissent. Le fichier local est remplacé. Cette variante suppose une modification hors de la zone des copies. |
| La branche et l'auteur modifient la même ligne d'un fichier personnel. | Le `pop --index` signale un conflit. La sauvegarde reste disponible. La procédure ne dit pas où s'arrêter. |

**Correction éprouvée sur onze variantes sans conflit.** Relever la liste et les identifiants avant et après chaque mise de côté. Poursuivre seulement si l'on retrouve la liste intacte ou une unique entrée nouvelle avant les anciennes. Garder séparément les deux identifiants créés. Une étape qui n'a rien créé ne donne lieu à aucune reprise ni suppression. Après la mise à jour, appliquer la sauvegarde personnelle par son identifiant avec `git stash apply --index`, vérifier l'index et les fichiers, puis ne retirer que les entrées reconnues, en vérifiant à nouveau leur identité. Si un conflit survient, arrêter la procédure et conserver les sauvegardes. Un simple contrôle du code de sortie du `push` laisse passer le défaut.

Avant de changer de branche ou de rejouer les enregistrements, vérifier aussi les chemins ignorés hors zone que la branche entrante remplacerait. S'il en existe, préserver leur contenu séparément ou arrêter le geste. Les onze essais de la variante ci-dessus portent sur le choix des sauvegardes. Ils ne résolvent pas ce conflit de chemins.

### 1.2. Une interruption après un retrait réussi prépare le retour de la copie

**À traiter avant de valider H106.** Le choix de construire l'enregistrement à part évite de placer une copie refusée dans l'historique local. Il reste deux opérations distinctes quand l'envoi réussit. La [table technique, ligne 76](../decisions/README.md) avance la branche locale par `git update-ref`, puis remet l'index en accord par `git reset -q -- note sitemap.xml`.

1. Lambda est sur la branche. L'auteur a préparé un article hors zone pour son prochain enregistrement.
2. La commande envoie un enregistrement qui retire Lambda. J'ai vérifié que le dépôt distant ne contient plus sa page au sommet de la branche.
3. La commande avance la branche locale et s'interrompt avant la remise en accord de l'index. Le fichier de Lambda est absent du dossier. L'index contient encore sa version précédente.
4. `git diff --cached --name-status` annonce l'ajout de la page de Lambda, l'ancienne version du plan du site et le travail de l'auteur. Un [enregistrement ordinaire](https://git-scm.com/docs/git-commit) de l'article suivi d'un envoi manuel rétablit Lambda sur le dépôt distant. Dans l'essai témoin terminé normalement, seul l'article est préparé.

**Portée.** Le retour de Lambda suppose cet envoi manuel ultérieur. H106 avertit déjà que l'auteur peut envoyer lui-même ses copies. Dans cet essai, l'auteur n'a jamais ajouté la copie à son index. C'est l'interruption qui la lui prépare. Un nouvel envoi par la commande réglementaire repasserait par ses contrôles.

**À ajouter à T33.** Interrompre entre les deux écritures, constater l'index, puis tester une reprise dédiée avant tout enregistrement personnel. Garder sur le poste, tant que l'index n'est pas vérifié, l'exemplaire concerné, l'ancienne tête et la nouvelle. Si la branche et le dossier correspondent encore au cas attendu, rétablir uniquement l'index de la zone depuis la nouvelle tête. En cas d'écart, signaler les chemins et préserver le travail. Distinguer « envoi reçu » de « exemplaire local remis en état ». Une procédure de reprise ne peut empêcher un envoi manuel avant son exécution.

Dans un essai distinct, l'auteur enregistre son article pendant l'envoi. Sans valeur attendue, `update-ref` déplace sa branche et l'article n'est plus dans son historique courant. Avec [l'ancienne valeur passée à `update-ref`](https://git-scm.com/docs/git-update-ref), Git refuse le déplacement et garde l'article. Exiger cette vérification et celle de la branche active avant de toucher à l'index. Intégrer le cas aux [scénarios 15](../analyse/scenarios/15-changer-la-presentation.md) et [19](../analyse/scenarios/19-mettre-en-service.md).

## 2. Une branche peut reprendre une ancienne valeur

### 2.1. La publication suivante peut fermer un envoi qui redevient possible plus tard

**Bloquant pour la garantie envisagée à la [question 26](../elicitation/besoin.md).** Le dernier cas de T41 montre un envoi qui réussit sans déplacer la branche des notes. Le cas suivant la fait réellement avancer deux fois. Il concerne la chaîne du coffre, qui reconstruit sa branche, même si les copies sont toujours envoyées par avance rapide.

| Pas | Branche des notes | Ce qui se passe |
| --- | --- | --- |
| 1 | A, sans Lambda | Le dépôt reçoit une demande de remplacement de A par J, avec Lambda. Il la retient. Le poste a noté la demande. |
| 2 | B, sans Lambda | Une publication différente aboutit. La relecture confirme B. Selon H120, J est sans suite et sort de la liste. |
| 3 | A, sans Lambda | Une publication ultérieure reconstruit exactement A, par exemple après annulation d'une retouche sans rapport. Le passage de B à A est accepté. |
| 4 | J, avec Lambda | Le dépôt libère la première demande. La valeur qu'elle attend est de nouveau présente. Git accepte J. Il ne reste plus de trace pour alerter l'auteur. |

**Résultat observé.** Les trois envois ont utilisé [`--force-with-lease` avec une valeur attendue explicite](https://git-scm.com/docs/git-push). J'ai imposé les dates et les identités pour reproduire des enregistrements racines identiques. Dans le témoin, le dernier état présentait les mêmes fichiers que A sous un nouvel enregistrement. L'ancien envoi a été refusé. Cet essai prouve une propriété de Git. La fréquence d'un retour à A dans le coffre reste à mesurer.

**Mon avis sur la question 26 est oui, avec une précision.** Conserver les trois mesures proposées et ajouter une règle de non-réutilisation. Une fois qu'une ancienne demande a pu partir de A, aucune publication ultérieure ne doit remettre la branche sur A. Une solution, sous H112, est d'inclure un numéro de publication jamais réutilisé dans chaque nouvel enregistrement racine, sans nom de note ni historique des contenus précédents. Décrire le maintien de cette règle après restauration du poste et l'appliquer à toutes les commandes qui écrivent cette branche. Dater seulement la publication qui suit l'incident ne couvre pas le pas 3. Conserver aussi la condition explicite sur la valeur attendue.

D'ici là, nuancer [D04, ligne 108](../decisions/D04-mise-a-jour-a-la-publication.md), H120 et la ligne 57 du [croquis 05](../analyse/croquis/05-compte-rendu.md). Quand la publication reconstruit la branche, l'enregistrement envoyé a aussi pu aboutir puis être remplacé avant la relecture. L'absence de J dans l'état courant ne permet pas de dire qu'il n'a jamais abouti. Reprendre la publication depuis l'état voulu du coffre. Ajouter à T41 le retour à A et le témoin qui garde les mêmes fichiers sans reprendre A.

**Même précaution pour H87.** T39 reproduit déjà le retour forcé de la branche du site à A. La précaution de H87 peut être respectée à la lettre et laisser passer ce cas. Après la fermeture F et sa relecture, la liste est vide. J'ai rétabli A sans lancer d'autre commande de publication pendant la réécriture, puis libéré l'ancien envoi, accepté. En remettant les mêmes fichiers par un nouvel enregistrement distinct, j'ai obtenu un refus. Pour le site, éviter de remettre la référence sur un ancien départ, même après disparition de la trace.

### 2.2. Ce que la relecture peut établir sur le site

Les règles des [étapes 3 et 7 et des pas a à f de D04](../decisions/D04-mise-a-jour-a-la-publication.md#un-envoi-resté-sans-réponse) fonctionnent dans les essais suivants.

- Trois refus de fermeture laissent la branche à A. Une fermeture ensuite acceptée, ayant A pour seul parent et exactement son arbre, fait refuser J.
- Le serveur retient une demande partie de A. La branche avance à F, puis une seconde demande partie de F est retenue. La relecture de F sépare les deux bases. La fermeture suivante sur F a fait refuser les deux demandes.
- J aboutit et la branche reçoit ensuite un autre enregistrement. La recherche dans l'historique retrouve J.

**Une réponse antérieure à la base suffit à tromper le classement.** J'ai simulé une lecture en retard avec une seconde vue locale de la branche. La branche réelle passe de A à X, puis le serveur retient Y fondé sur X. La seconde vue donne encore A. Il est différent de X et ne contient pas Y. La ligne 87 classe Y sans suite. Sur la branche réelle restée en X, Y a ensuite été accepté. Je n'ai pas observé cette lecture en retard chez GitHub.

Pour le site, exiger une **avance prouvée depuis la base de cet envoi**. Hors réécriture, l'état relu doit être un descendant strict de cette base pour écarter une demande encore absente de l'historique. Une valeur antérieure, une branche divergente ou une histoire insuffisante appellent une nouvelle lecture, puis un résultat inconnu si le doute reste. Ne pas fabriquer F depuis une base douteuse. [`git merge-base --is-ancestor`](https://git-scm.com/docs/git-merge-base) distingue un résultat négatif d'une erreur. J'ai obtenu le code 128 pour un objet encore inconnu du dépôt de lecture. En l'absence de réponse au pas a, aller directement au pas f. Le pas b suppose que la branche a été lue.

### 2.3. Vérifier que le contrôle de départ a vraiment fonctionné

Dans T40, le client a noté A et le serveur annonce X. Y descend de X. J'ai rejoué l'envoi ordinaire avec `git -c core.hooksPath=… push`, le moyen retenu par H119.

| État du contrôle | Résultat observé |
| --- | --- |
| Exécutable, départ conforme | La demande part avec la base attendue. |
| Exécutable, X annoncé au lieu de A | Le contrôle refuse l'envoi. Le serveur ne reçoit aucune mise à jour. |
| Répertoire sans `pre-push` | La commande réussit. Le serveur accepte Y depuis X. |
| Fichier `pre-push` présent, sans droit d'exécution | Même résultat. Git peut prévenir sur la sortie d'erreur et réussir. |
| Y déjà en tête | Le contrôle a reçu zéro ligne. Il n'avait aucun départ à valider. |

Les [crochets Git non exécutables sont ignorés](https://git-scm.com/docs/githooks). Pour T40, faire échouer la préparation avant l'envoi si le chemin absolu, la présence du programme ou son droit d'exécution manquent. Contrôler le dépôt, la référence complète, l'enregistrement proposé et la valeur annoncée. Conserver une preuve d'exécution liée à cette tentative. Sans preuve, ne jamais effacer la trace au motif que rien ne serait parti. Reclasser par relecture. Distinguer une branche déjà à destination, une demande bloquée avant transmission et une vraie tentative. Ces essais concernent les conditions d'installation du moyen proposé. Avec le contrôle actif, le second cas du cinquième rapport est réglé.

## 3. Copies gardées et deux langues

### 3.1. La règle H121 tranche les cas cohérents

J'ai énuméré indépendamment les quatre plans possibles pour une paire et écarté ceux qui omettent une copie refaite, gardent une copie inadmissible ou contredisent la déclaration d'une copie gardée. Puis j'ai maximisé le nombre de copies conservées, une fois en commençant par le français, une fois par l'anglais.

| État précédent conforme à D08 | Configurations examinées | Maximum ex æquo |
| --- | ---: | ---: |
| Aucune copie | 4 | 0 |
| Français seul | 6 | 0 |
| Anglais seul | 6 | 0 |
| Les deux copies se désignent | 16 | 0 |

Une langue sans ancienne copie peut être refaite ou absente. Une langue qui ne désignait personne peut aussi être candidate à la conservation. Une ancienne page qui désignait sa partenaire ajoute deux possibilités aux deux premières, selon que l'adresse annoncée convient encore ou non. Ces 32 configurations incluent des combinaisons abstraites d'adresses. L'ordre de lecture donne toujours le même résultat. J'ai obtenu une égalité dans un état initial dégradé où les deux anciennes pages existent et chacune ignore l'autre. Le départage en faveur du français est utile pour cet état. Ajouter cette variante à T36 si l'on veut effectivement éprouver le départage.

### 3.2. Vérifier la liste de ce que la page contient

**Une dépendance peut manquer au registre.** [D05, lignes 44 à 46](../decisions/D05-ne-reecrire-que-ce-qui-change.md) ajoute bien l'empreinte du HTML entier, les sources et les fichiers associés. T11 altère le fichier tout en gardant sa ligne. Inverser le sens de l'essai. Dans l'état B, omettre seulement Alpha de la liste des sources de Delta, en gardant son HTML et son empreinte intacts. Passer à D4 et faire échouer la mise en forme de Delta. Une vérification limitée aux sources énumérées peut garder le texte d'Alpha. Le fichier correspond encore à son empreinte.

H94 exige déjà le retrait. Préciser comment le vérifier sur une ligne incomplète. Faire concorder les dépendances intégrées au HTML par [D06, lignes 26 à 35](../decisions/D06-verification-et-remplacement.md) avec celles du registre, y compris les identifiants nécessaires pour reconnaître une note remplacée. En cas d'incohérence inexpliquée, ne pas garder la copie. Ajouter ce cas à T26. Le cas est à éprouver lors de la réalisation.

**La lecture dans le navigateur doit suivre les traductions incluses.** Pour la fabrication, H93, H94, [D08, ligne 40](../decisions/D08-anglais.md) et T36 couvrent désormais H4 vers H5, H6 et H7. Pour le navigateur, D06 cite la source française de la page anglaise et les fichiers inclus. Ajouter explicitement la source française de **chaque traduction incluse**, même indirectement, comme le fait D05 pour le registre.

Essai proposé avec H4 encore servi et H5 sur GitHub. Seule Alpha en français devient interne. Delta en anglais, Delta en français et Alpha en anglais sont inchangées. Avec une liste fraîche, la page anglaise de Delta ne doit pas confirmer la copie comme identique sur la seule foi de ces trois fichiers. Retirer le passage d'Alpha ou masquer le texte qui le contient si le rendu échoue après constat du retrait. Définir cette priorité dans D06, comme H110 le fait pour la paire principale. Ce cas concerne la lecture avant la mise à jour des copies ou pendant une panne, sous Q3.

### 3.3. Une suppression évitable peut retarder un retrait

Je retiens l'objection de Claude à la restauration depuis l'historique. Il existe un cas plus simple. Sur quinze copies, quatre utilisent une image qui manque sur la branche. La quatrième se refait et produit à partir du dépôt public actuel exactement le fichier à l'adresse attendue. Les trois autres ne se mettent pas en forme. Une quinzième note sans rapport vient d'être retirée.

- H115 exige que le fichier soit déjà intact sur la branche. Les trois anciennes copies sont supprimées en plus de la note retirée. Quatre sur quinze dépassent le quart. H72 arrête la mise à jour, et le retrait attend.
- Si l'on admet un fichier identique déjà produit par une copie refaite dans cette passe, seule la note retirée doit être supprimée. Aucun accès à l'historique n'est nécessaire.

Je proposerais cette exception uniquement pour un fichier de la zone dont les octets sont vérifiés et dont la source reste autorisée par H94. La version corrigée d'une image qui n'a plus les mêmes octets ne suffit pas. Décider d'abord des fichiers que les copies refaites fournissent à coup sûr, puis des candidates H115 et du choix H121. Tester les deux ordres avant de compter les suppressions. Conserver le seuil de H72 et la [question 25](../elicitation/besoin.md) sur le sens d'un remplacement au même chemin.

## 4. Points à préciser dans la recette et le compte rendu

1. **T37, troisième cas, et D04, pas e.** Quand l'envoi initial et la première fermeture restent sans réponse, T37 arrête la commande en gardant les deux demandes. Si la relecture répond encore avec la même base, la première reprise a conduit à la fermeture et la seconde peut encore repartir. Indiquer une relecture impossible pour le cas à deux traces. Ajouter le cas où elle répond jusqu'à épuisement du budget. Vérifier le nombre total de reprises, commun à H95 et H116.
2. **H120 et H113.** Avant ouverture, une reprise peut trouver à la fois un envoi des notes en suspens et une branche sans réglage, registre ni copies. D04, étape 3, et le croquis 05, ligne 7, annoncent alors une réussite avant l'étape 8. Faire primer l'erreur de H120. Si le dépôt public reste inaccessible, la ligne 6 ne peut pas assurer que les copies suivent les notes. Conserver la trace et les repères sans les avancer.
3. **Croquis 05, lignes 2, 3, 6 et 13.** Les exemples I, M et N distinguent correctement la branche, le refus de fermeture et l'arrêt après fermeture seule. Combiner maintenant fermeture, premier envoi de copies accepté, reprise puis arrêt sur le quart. La phrase qui assure qu'aucun fichier n'a changé serait fausse. Après un refus, la ligne 6 affirme encore que le site n'a pas changé. Dire quels envois ont été acceptés, quel envoi est refusé et ce que la branche relue permet d'établir. Seul le constat de H96 dit ce qui est servi.
4. **Croquis 05, ligne 5.** L'exemple F couvre l'avis de traduction ancien. Pour le cas H7 de T36, une traduction qui déclare une autre langue est écartée même si elle et sa note source sont encore publiques. Prévoir ce motif dans le compte rendu de Delta. L'inclusion ne satisfait plus H102.

## 5. Suivi des 23 remarques

« Couvert » signifie que la règle répond au cas cité et que j'ai retrouvé la correction annoncée. Les 63 essais fonctionnels restent à exécuter à la réalisation. Les six réponses du journal sont inchangées.

| N° | Résultat et références |
| ---: | --- |
| 1 | **Cas initial couvert.** H95, H116, D04 et T39 gardent la trace après un refus. Le croquis M sépare refus et fermeture. Préciser le budget de T37. |
| 2 | **Cas initial couvert.** H119, étape 7, T40 et [lot 0](../lots.md) vérifient le départ dans la session. Le contrôle doit aussi être effectivement installé, section 2.3. |
| 3 | **Couvert.** D04, pas b, T39 et la table technique imposent et vérifient le parent unique et l'arbre de la branche relue. |
| 4 | **Couvert après refus.** H106, D04, pas 6, T33 et la fabrication à part empêchent de reprendre un enregistrement refusé. Ajouter l'interruption après succès, section 1.2. |
| 5 | **Couvert sur une branche qui avance.** Historique reconnu dans D04 et T39 même si un autre enregistrement a suivi. Préciser la lecture ancienne ou incomplète. |
| 6 | **Limite décrite, précaution insuffisante.** T39 et H116 démontrent le retour à l'ancien état. La liste vide de H87 peut coexister avec l'ancienne demande côté serveur. |
| 7 | **Partiel.** Les deux issues de T33 et T37, les scénarios 15 et 19 et la procédure existent. Les gestes Git réussissent dans le cas décrit. La section 1.1 en donne les limites. |
| 8 | **Cas initial couvert.** H120, [S13](../analyse/scenarios/13-reprendre-apres-un-echec.md), T41 et le croquis maintiennent l'erreur et la reprise par le coffre. Vérifier la priorité sur H113. |
| 9 | **Couvert.** H114, étape 0 et T37 conservent les deux envois au changement de tour. Les trois écritures locales sont distinguées. |
| 10 | **Partiel.** T41 joue l'absence de déplacement. Étendre H120 et la demande au coffre au retour ultérieur à la valeur de départ, section 2.1. |
| 11 | **Couvert pour les deux ordres cités.** La mise en place distingue les moments de négociation. Garder la condition explicite pour les notes, avec la limite de la section 2.1. |
| 12 | **Couvert.** H95, étape 7 bis, R13 et ligne 6 distinguent les copies, la fermeture seule ou aucun envoi nécessaire. |
| 13 | **Couvert.** H96, H114, étape 8 et R16 réservent chaque repère à sa commande et vérifient deux réussites séparées par un échec. |
| 14 | **Couvert.** H117, T38 et les exemples I et N distinguent les copies reconnaissables des dépendances impossibles à établir sans registre. |
| 15 | **Cas initial couvert.** L'exemple N et T37 disent la fermeture avant arrêt. La ligne 13 et le [glossaire](../analyse/glossaire.md) comptent par passe. Voir le cas combiné de la section 4. |
| 16 | **Couvert.** H121, D05, [D07](../decisions/D07-moteurs-de-recherche.md), D08, D12 et T36 s'accordent. Résultat indépendant de l'ordre dans les 32 configurations de la section 3.1. |
| 17 | **Cas demandés couverts.** H115, H118, D05, [D12](../decisions/D12-ce-que-le-generateur-lit-et-ecrit.md), [objets](../analyse/objets.md) et T11 incluent le lien seul, les pièces, la date et le partage. Étudier l'exception sans historique de la section 3.3. |
| 18 | **Couvert à la fabrication.** H93, H94, H102 et T36 traitent H5 à H7. Compléter D06 pour le navigateur, section 3.2. |
| 19 | **Couvert.** L'étape 0 et « Le tour » ne font plus disparaître la liste à la fin de la commande. |
| 20 | **Couvert.** T37 et R16 incluent une simulation de publication et la préservation des repères. |
| 21 | **Couvert pour les passages demandés.** D04, D12 et T26 désignent bien la branche. Reste la formulation de la ligne 6 du croquis. |
| 22 | **Couvert.** T31 et G4 à G6 passent de dix à onze paires à relire avec la limite de vingt fichiers. |
| 23 | **Les onze altérations précédentes sont refusées.** Les cas 55 à 65 de [`eprouver_verifier.py`](../../scripts/eprouver_verifier.py) les reprennent. J'ai aussi rejoué les onze modifications indépendamment. Le tableau de D04 en bloc de code est rejeté par `ordres`. Les dix autres le sont par `verifier`. |

## 6. Sept autres altérations passent les six contrôles

Sur une copie de travail intacte, `make -C docs controle` passe avec 121 hypothèses, 12 décisions, 22 scénarios et 63 essais. Les 72 altérations attendues et les 28 nombres de D04 concordent. `make -C docs/fr/lecteur controle` passe aussi. Les fichiers régénérés sont identiques aux originaux.

J'ai lancé la cible entière sur neuf copies indépendantes. Les sept modifications suivantes obtiennent le code 0. Le rendu indiqué est celui de `markdown-it-py` 3.0.0 avec les tableaux activés.

| Fichier | Modification | Ce que le lecteur obtient |
| --- | --- | --- |
| `recette.md` | Remplacer le texte de la deuxième cellule de T41 par `[](lots.md "Notes (exemple) ci-jointes")`. | Une cellule vide. Le contrôle trouve des lettres après la première parenthèse fermante du titre du lien. |
| `lots.md` | Dans le lot 7, remplacer `T40, T41` par `[T40](recette.md#T41)`. | T40 seul. Le programme trouve encore T41 dans la destination du lien. |
| `recette.md` | Dans « Quand » de T41, mettre `[Une fois](lots.md "lot 7")`. | « Une fois ». Le lot n'apparaît plus dans le texte de la cellule. |
| D06 | Entourer un faux titre `# D06 : exemple` d'un bloc de code délimité par `~~~` juste avant le titre, puis donner au vrai titre le numéro D04. | La décision D06 s'affiche avec un titre D04. Le premier titre brut est dans le code. |
| `recette.md` | Ajouter `[États du test](absent(essai).md)`. | Un lien vers un fichier absent. |
| `recette.md` | Ajouter `[États du test][jeu]`, une ligne vide, puis `[jeu]:` et sur la ligne suivante `absent.md` précédé de deux espaces. | Un second lien valide qui aboutit à un fichier absent. |
| `recette.md` | Ajouter `Voir T9&#57;9.` | Le lecteur voit un renvoi vers l'essai inexistant T999. |

Les deux autres modifications ajoutaient une espace insécable avant la ligne de tirets du tableau des ordres et, séparément, avant sa première ligne de données. Le premier changement casse le tableau au rendu. Le second laisse le nombre de lignes inchangé. Tous deux arrêtent `eprouver` parce que les préparations des cas 35 et 25 ne retrouvent plus leur repère.

**Amélioration proposée.** [`lecture.py`](../../scripts/lecture.py) est désormais partagé, mais [`verifier.py`](../../scripts/verifier.py) cherche encore le premier titre dans le texte brut et extrait les numéros de lots et d'essais de cellules non rendues. Employer un même lecteur Markdown pour obtenir séparément les titres, le texte visible des cellules et les destinations des liens. Comparer les identifiants au texte visible, puis contrôler les chemins sur les destinations. Ajouter les sept cas à la suite et faire nommer à chaque diagnostic le fichier, le tableau et l'identifiant concernés.

## Annexe. Trois essais Git à rejouer

Ce programme Python utilise uniquement des dépôts factices dans un répertoire temporaire, avec Git et un interpréteur de commandes POSIX. Le transport est limité aux fichiers locaux. Les dates fixes simulent la reconstruction d'un même enregistrement racine des notes. Le premier essai retient la demande après réception. Les deux autres reproduisent la suppression d'une ancienne sauvegarde et l'interruption avant la remise en accord de l'index. Le dépôt du projet n'intervient dans aucun des trois.

```python
from pathlib import Path
from subprocess import Popen, run, PIPE
from tempfile import TemporaryDirectory
from time import sleep
import os

with TemporaryDirectory() as dossier:
    d = Path(dossier).resolve()
    env = dict(PATH=os.environ["PATH"], HOME=str(d), GIT_CONFIG_NOSYSTEM="1",
               GIT_ALLOW_PROTOCOL="file", GIT_AUTHOR_NAME="Essai", GIT_COMMITTER_NAME="Essai",
               GIT_AUTHOR_EMAIL="test@example.invalid", GIT_COMMITTER_EMAIL="test@example.invalid",
               GIT_AUTHOR_DATE="2026-12-20T09:00:00Z", GIT_COMMITTER_DATE="2026-12-20T09:00:00Z")
    ref = "refs/heads/main"

    def git(*args, texte=None):
        return run(["git", *args], input=texte, text=True, capture_output=True,
                   cwd=d, env=env, check=True).stdout.strip()

    def racine(nom, texte):
        blob = git("hash-object", "-w", "--stdin", texte=texte)
        arbre = git("mktree", texte=f"100644 blob {blob}\tcontenu\n")
        return git("commit-tree", arbre, "-m", nom)

    def envoi(base, objet):
        return ["git", "push", "-q", "--force-with-lease=" + ref + ":" + base,
                str(notes), objet + ":" + ref]

    git("init", "-q", "-b", "main")
    notes = d / "notes.git"
    git("init", "-q", "--bare", "-b", "main", notes)
    a = racine("A", "sans Lambda")
    b = racine("B", "autres notes")
    j = racine("J", "Lambda")
    git("push", "-q", notes, a + ":" + ref)
    crochet = notes / "hooks/pre-receive"
    crochet.write_text(f"""#!/bin/sh
read old new ref
test "$new" = "{j}" || exit 0
echo "$old" > base
i=0
while test ! -f libre
do
    i=$((i+1))
    test "$i" -lt 1000 || exit 2
    sleep 0.02
done
""")
    crochet.chmod(0o755)
    ancien = Popen(envoi(a, j), cwd=d, env=env, stderr=PIPE)
    for _ in range(500):
        if (notes / "base").exists() and (notes / "base").read_text().strip() == a:
            break
        sleep(0.01)
    else:
        raise TimeoutError("Le premier envoi est absent")
    git(*envoi(a, b)[1:])
    assert git("ls-remote", notes, ref).split()[0] == b
    assert racine("A", "sans Lambda") == a
    git(*envoi(b, a)[1:])
    assert git("ls-remote", notes, ref).split()[0] == a
    (notes / "libre").touch()
    ancien.communicate(timeout=10)
    assert ancien.returncode == 0 and git("ls-remote", notes, ref).split()[0] == j
    print("Notes, A puis B puis A, ancien envoi J accepté")

    site = d / "site.git"
    git("init", "-q", "--bare", "-b", "main", site)
    (d / "note").mkdir()
    page = d / "note/lambda.html"
    page.write_text("Lambda")
    article = d / "article.txt"
    article.write_text("original")
    (d / "sitemap.xml").write_text("Lambda")
    git("add", "note", "sitemap.xml", "article.txt")
    git("commit", "-qm", "base")
    git("push", "-q", site, "main")
    article.write_text("brouillon privé fictif")
    git("stash", "push", "-m", "avant")
    sauvegarde = git("rev-parse", "refs/stash")
    git("stash", "push", "--all", "--", "note", "sitemap.xml")
    assert git("rev-parse", "refs/stash") == sauvegarde
    git("stash", "drop")
    assert not git("stash", "list")
    print("Zone inchangée, sauvegarde antérieure retirée de la liste")

    parent = git("rev-parse", "HEAD")
    article.write_text("article préparé")
    git("add", "article.txt")
    page.rename(d / "hors-zone")
    (d / "sitemap.xml").write_text("vide")
    env["GIT_INDEX_FILE"] = str(d / "index-provisoire")
    git("read-tree", parent)
    git("add", "-f", "--", "note", "sitemap.xml")
    retrait = git("commit-tree", git("write-tree"), "-p", parent, "-m", "retrait")
    del env["GIT_INDEX_FILE"]
    git("push", "-q", site, retrait + ":" + ref)
    assert not git("-C", site, "ls-tree", "-r", "main", "note/lambda.html")
    git("update-ref", ref, retrait, parent)
    # La commande de mise à jour s'arrête ici, avant de remettre l'index en accord.
    assert "note/lambda.html" in git("diff", "--cached", "--name-only")
    git("commit", "-qm", "article")
    git("push", "-q", site, "main")
    assert git("-C", site, "show", "main:note/lambda.html") == "Lambda"
    print("Site, l'article a emporté la copie de Lambda")
```
