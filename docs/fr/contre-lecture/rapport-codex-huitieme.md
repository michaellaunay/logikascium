---
titre: "CF Huitième contre-lecture de Codex"
type: contre-lecture
statut: brouillon
auteurs:
  - "Codex (agent contre-lecteur)"
langue: fr
date_creation: 2026-12-22
date_modification: 2026-12-22
metadata_verifiees: false
---
# Huitième contre-lecture des copies froides

**Je garderais l'interdiction de rebaser avec du travail préparé et la mémoire des deux branches. Deux garanties demandent encore une correction avant réalisation.** Un brouillon ignoré peut disparaître après tous les contrôles de H122. Une ancienne publication encore inconnue du poste peut ramener une copie retirée et faire refuser ensuite les réponses exactes.

| Priorité | Résultat | Essai à compléter |
| --- | --- | --- |
| Bloquant pour l'auteur | Git termine avec le code 0 après avoir effacé un fichier personnel. Rien n'était préparé. Deux cas reproduits. | T42, section 1.1 |
| Bloquant pour le retrait si les lectures peuvent être en retard | Sur un seul poste, une réponse antérieure à la première tenue du registre suffit à inverser le classement des publications. Les lectures anciennes sont simulées. | T43, section 2.1 |
| Important | Un commit de fusion peut cacher une modification des copies. Le rebasage rejoue cette modification et perd la résolution de la fusion dans la branche courante. | T33 et T42, section 1.2 |
| Important | Le client Git lancé par Node peut survivre sans garder le verrou. La transmission explicite du descripteur a corrigé mon essai. | T40, section 2.4 |
| Important | Un déplacement de la note principale peut court-circuiter les retraits. Une traduction invalide qui vient d'arriver pose un cas différent de celui de T36. | T12 et T36, section 3 |

J'ai suivi la [douzième demande](../mise-en-place.md) et repris les 22 lignes du [suivi du septième rapport](README.md). Pendant la lecture, le [rapport précédent](rapport-codex-septieme.md) a été enregistré sous `343ac9f` et la reprise sous `e62918a`. Les dossiers `docs/` et `js/` de ma copie initiale sont identiques à cette révision. Les lignes citées ci-dessous sont celles de `e62918a`.

Dépôts Git provisoires, échanges locaux seulement, Git 2.53.0, Node 22.22.1, `flock` 2.41.3 sous Linux. Aucun accès au coffre, aucune commande du projet qui publie ou traduit, aucun essai chez GitHub. Les commandes de copies et le futur navigateur restent à réaliser. J'ai exécuté les commandes Git spécifiées, simulé des réponses de lecture et examiné les règles du navigateur sur les états de la [recette](../recette.md). L'annexe reproduit les principaux résultats.

## 1. La reprise de l'exemplaire

### 1.1. Le fichier personnel que Git écrit puis enlève

[Moyens Git](../decisions/README.md), lignes 83 à 85, [mise en place](../mise-en-place.md), lignes 419 à 447, [H122](../elicitation/hypotheses.md), T42.

Le dépôt écarte `build/`. Sur la branche servie, un enregistrement sans changement vient d'être fait. Il faut donc replacer les commits locaux. Il n'y a ni conflit, ni opération en cours, ni commit local qui touche aux copies. L'index est vide de modifications. Les fichiers de la zone sont remis en état et contrôlés. Le brouillon existe déjà avant `git fetch` et personne ne touche à l'exemplaire pendant les gestes.

| Cas | Comment obtenir le brouillon en `build/essai` | Refus prévu par les trois lectures | Après `git rebase --autostash REÇU` |
| --- | --- | --- | --- |
| Témoin | Ce chemin n'a jamais été suivi. | Aucun | Le brouillon reste. |
| Suppression locale | Le chemin était suivi au départ. L'auteur enregistre sa suppression dans un commit local puis écrit un brouillon ignoré au même chemin. | Aucun | Code 0, brouillon absent. |
| Deux commits locaux | Le chemin n'existe dans aucun des deux états finaux. Un premier commit local ajoute le fichier, le suivant l'enlève. L'auteur écrit ensuite le brouillon ignoré. | Aucun | Code 0, brouillon absent. |

Dans le premier défaut, le fichier était déjà dans la base commune. Il n'est donc pas ajouté par `git diff --no-renames --name-only --diff-filter=A HEAD...REÇU`. Dans le second, il ne figure même pas dans REÇU. Le passage par un état intermédiaire suffit à remplacer son contenu, puis à l'enlever. `git ls-files --others` trouve bien le brouillon. C'est l'ensemble auquel on le compare qui est incomplet. Le brouillon n'a jamais été enregistré ni mis de côté.

**Correction éprouvée pour ces deux cas** — comparer les chemins personnels, y compris les ignorés, aux fichiers de REÇU **et des arbres des commits locaux à rejouer**. J'ai utilisé [`git ls-tree -r --name-only -z`](https://git-scm.com/docs/git-ls-tree) sur REÇU et chaque révision de `git rev-list REÇU..HEAD`. Comparer les noms tels quels, avec séparateurs nuls, en tenant compte des conflits de fichier et de dossier dans les deux sens. Les deux brouillons sont repérés et le témoin passe. Cela couvre les chemins de ces arbres. Une résolution ou un renommage de répertoire peut encore créer un autre chemin. Pour une garantie plus forte, préparer le rebasage à part et vérifier le résultat avant de l'introduire chez l'auteur.

### 1.2. Une fusion cache une copie que le rebasage réintroduit

Une branche locale ajoute un article et `note/lambda` dans le même commit. Sur `main`, l'auteur modifie un autre article. Il fusionne les deux branches, retire Lambda de la fusion et ajoute un fichier de synthèse lors de cette résolution. La branche reçue a avancé par un commit sans changement.

- Avant la reprise, la synthèse est présente et Lambda absente. `git log --format=%h REÇU..HEAD -- note sitemap.xml` n'affiche rien. Les trois contrôles passent.
- `git rebase --autostash REÇU` réussit. Lambda est présente, la synthèse absente. La synthèse reste récupérable dans l'ancien commit de fusion. La copie a retrouvé une place dans la branche locale.
- Dans une variante sans rebasage, j'ai envoyé sur un dépôt d'essai une pointe propre descendant de la fusion. Le commit intermédiaire contenant Lambda est lisible dans l'historique reçu. Le fichier est absent de la pointe. J'ai donc constaté deux effets distincts. Je n'ai pas montré que le générateur enverrait la copie dans la page servie après un nouveau contrôle.

[Git simplifie l'historique par chemin](https://git-scm.com/docs/git-log). Si la fusion reprend la zone à l'identique du premier parent, l'autre côté peut disparaître de la recherche. [Le rebasage ordinaire omet les fusions](https://git-scm.com/docs/git-rebase#Documentation/git-rebase.txt---rebase-mergesrebase-cousinsno-rebase-cousins). J'ai retrouvé le commit avec `git log --full-history`. Je ferais contrôler chaque commit local avant l'envoi et suspendrais le geste automatique en présence d'une fusion locale, repérée ici par `git rev-list --merges REÇU..HEAD`. Même en conservant la structure des branches, Git peut demander de refaire les résolutions manuelles.

### 1.3. Ce que je rectifie sur `stash.index`

Mon conseil du septième rapport était trop général. Je retiens le refus de H122 si l'index contient du travail hors de la zone. J'ai exécuté la reprise après une fermeture sans changement, après un envoi qui avait abouti, le premier jour et après une nouvelle avance postérieure au `fetch`. Les retouches ordinaires et la sauvegarde préexistante sont restées en place. En violant le refus, j'ai de nouveau perdu la version B de l'index, avec C sur le disque.

| Expérience avec Git 2.53.0 | Résultat |
| --- | --- |
| `git -c stash.index=true pull --rebase --autostash`, aucun commit local à replacer | Code 0, message sur `MERGE_AUTOSTASH` et une sauvegarde supplémentaire. Claude a raison pour mon ancien geste. |
| `git -c stash.index=true rebase --autostash REÇU`, même situation | Index et disque restaurés, aucune sauvegarde supplémentaire dans mes essais, y compris avec un fichier neuf. Préciser le nom de la commande concernée dans la mise en place. |
| Conflit de rebasage puis `git rebase --continue` ou `git rebase --abort` sans le réglage | Le contenu B préparé n'est plus dans l'index. J'ai récupéré B en répétant le réglage lors de la continuation. |
| Conflit à la restitution d'une retouche sans travail préparé | Code 0 et entrées non fusionnées dans l'index. La vérification de `git ls-files --unmerged` est justifiée. |

La dépendance de version est réelle. Voir les [notes de Git 2.52](https://github.com/git/git/blob/v2.52.0/Documentation/RelNotes/2.52.0.adoc) et [l'effet du réglage sur la mise de côté automatique](https://git-scm.com/docs/git-config). Je n'ai pas exécuté de version antérieure.

**Deux précautions pour la sortie de T33.** Les quatre gestes prévus pour séparer le dernier commit mêlant article et copies fonctionnent avec un index initialement vide. J'ai ensuite préparé un autre fichier avant `git reset --soft HEAD~1`. Le `git commit` conseillé a emporté aussi cet autre fichier. Vérifier l'index **avant** de défaire le dernier commit, puis vérifier le contenu exact à enregistrer. D'autre part, le constat après placement de H106 protège le cas observé en fin de commande. Un aller-retour entre deux branches peut ne laisser aucune différence à constater. Présenter cette vérification comme un contrôle d'état final. Je garderais la consigne de laisser l'exemplaire tranquille et de ne défaire automatiquement aucun travail concurrent.

## 2. La mémoire des publications et la fermeture d'un envoi

### 2.1. Une publication inconnue fait rejeter la bonne

[D04](../decisions/D04-mise-a-jour-a-la-publication.md), lignes 119 à 140, H112, H125, T43. Le refus des publications **déjà connues comme dépassées** corrige bien le cas de J après J2. L'explication « depuis un seul poste, il n'y en a pas » pour les publications inconnues oublie la période qui précède l'installation de la mémoire. Le dépôt public existe avant la mise en service des copies.

| Moment | Branche réelle des notes | Mémoire du poste après le geste | Effet |
| --- | --- | --- | --- |
| Avant la tenue de la mémoire | J0 avec Lambda | Aucune entrée pour J0 | Publication faite depuis le même poste. |
| Mise en service, puis retrait | J avec Lambda, puis J2 sans Lambda | J est dépassée, J2 acquise | Le site est à S2, sans Lambda. |
| Reprise, étape 3 | J2, réponse simulée J0 | J0 devient acquise par la ligne 130 | Lambda redevient candidate à la copie. |
| Étapes 7 et 7 bis | J2, réponses simulées J0 | J0 reste acquise | Le contrôle voit S2 sur le site et Git accepte S3 avec Lambda. |
| Reprises suivantes | J2, réponse exacte J2 | Dans la mémoire, l'envoi de J2 précède la première lecture de J0 | La ligne 128 refuse J2. Relancer sur la même réponse ne répare rien. |

Je n'ai effacé aucune mémoire. Aucun envoi en suspens, aucun second poste, aucune branche ramenée à un ancien sommet. **Une seule lecture de J0** suffit à modifier le repère et à faire refuser la vraie J2 dès l'étape 7. Si J0 revient à l'étape 7, la reprise peut déjà renvoyer Lambda. Une troisième réponse J0 à l'étape 7 bis permet à la commande de conclure au succès de la mise à jour. Les lectures anciennes sont injectées, les enregistrements et les envois locaux sont réels. Je n'ai aucune mesure montrant que GitHub ressert un ancien sommet dans ces conditions. Le cas suppose aussi que son contenu reste lisible. Dans l'essai, le poste le possède déjà.

La limite écrite pour plusieurs postes est plus grave qu'un retard passager. Même si la lecture suivante est exacte, H111 ne peut plus rattraper le retard tant que H125 refuse cette lecture. `ADMETTRE` vise seulement le site. Une nouvelle publication complète pourrait donner un état neuf, mais on ne devrait pas devoir republier les notes pour réparer la mémoire d'une reprise.

**Avis sur le choix écarté** — sous H112, une fois la mémoire initialisée, refuser de promouvoir automatiquement une publication inconnue. Une lecture peut confirmer l'état acquis ou établir qu'une tentative identifiée a abouti. Pour le reste, conserver le dernier état certain et signaler la divergence. Prévoir un moyen d'initialiser ou de rétablir ce repère depuis une publication authentifiée par la chaîne. Si plusieurs postes doivent publier, il faut une preuve d'ordre commune ou une confirmation explicite. La simple chronologie des lectures ne fournit pas cet ordre.

### 2.2. L'arrêt entre deux fichiers

H114, H120, H125, D04 étapes 0, 2, 3 et 8. Quatre remplacements de fichiers indépendants sont décrits. L'envoi de J2 peut avoir été accepté et marqué comme tel dans la liste alors que l'état acquis indique encore J. T43 demande bien que J soit refusée après cet arrêt. Il manque la règle qui permet d'obtenir ce résultat.

- **Liste mise à jour en premier.** La tentative n'est plus sans réponse. Une reprise qui ne traite que ces dernières à l'étape 3 puis consulte le repère J accepte une lecture de J. Dans l'annexe, la même lecture est refusée après réconciliation avec la trace acceptée de J2.
- **État acquis mis à jour en premier.** Il faut encore raccorder la tentative notée sans réponse à l'acceptation durable. Une panne de lecture ne doit ni effacer la preuve ni déclencher une nouvelle écriture d'après un état antérieur.
- **Serveur à J2, aucune réponse encore notée.** La tentative de J2 existe. Une lecture en retard peut répondre J, égal à l'état acquis. H120 autorise encore la mise à jour d'après J, avec une erreur en fin de commande. Si la mise à jour précédente de J avait échoué avant de créer Lambda, cette reprise pourrait la créer pour la première fois après son retrait. Prévoir ce cas dans T41, où le site contient déjà Lambda. Tant que les notes ne sont pas établies, je suspendrais au moins les ajouts et remplacements susceptibles de réintroduire du texte.

**Amélioration** — écrire ensemble l'acceptation et l'état acquis de la branche, ou faire de la liste ordonnée la référence durable dont le repère est déduit. Avant toute comparaison, rejouer les acceptations non reportées. Retirer une tentative seulement après cette opération. Distinguer une tentative acceptée d'un simple numéro de commit vu dans une lecture. Couper la commande de part et d'autre de chaque écriture et rejouer le démarrage deux fois. Faire aussi l'essai pour le site, avec l'ancienne réponse, en complément de T43 qui reçoit la bonne.

### 2.3. Ce que peut admettre `ADMETTRE`

Après une réécriture voulue, je garderais le geste distinct de H87. Il faut préciser sa preuve. T43 demande que la commande refuse un sommet que le site a déjà porté. H125 conserve le dernier sommet du site et la liste des anciens sommets **des notes**. Après deux histoires sans ancêtre commun, un ancien sommet de la première ressemble à une nouvelle réécriture de la seconde. J'ai vérifié dans Git qu'aucun des deux sommets ne descend de l'autre. Le seul test de descendance ne dit pas lequel a servi autrefois.

Associer l'admission au couple formé par le dernier sommet acquis et le nouveau sommet que l'auteur vient d'envoyer. Comparer les identités complètes, conserver les anciens sommets connus du site et refuser de réemployer une confirmation après une autre avance. Un début de nom peut aider à reconnaître une proposition à l'écran. Pour garantir « cet état-là » il faut encore retrouver sans ambiguïté le nom complet attendu. Une mémoire locale ne peut garantir le rejet d'un sommet historique qu'elle n'a jamais observé. Distinguer cette limite du refus vérifiable des anciens sommets connus.

### 2.4. Un verrou tenu par Node ne passe pas tout seul à Git

[D04, le tour](../decisions/D04-mise-a-jour-a-la-publication.md), H107, T40, tableau des moyens. `flock` lance Node. Node lance un vrai `git push` local. Je retiens ce client avant que le dépôt annonce la branche et fais terminer son pilote. Le client vit encore et le dépôt est toujours dans l'état initial. Aucun essai n'emploie `flock -o`.

| Transmission de Node à Git | Un autre `flock -n` peut prendre le tour pendant l'attente |
| --- | --- |
| `spawn` avec `stdio: 'ignore'` | Oui, code 0 |
| Même appel avec le descripteur du verrou transmis en quatrième position | Non, code 1. Le tour redevient disponible après Git. |

Le [verrou est attaché au fichier ouvert](https://man7.org/linux/man-pages/man2/flock.2.html). [Node permet de transmettre un descripteur supplémentaire](https://nodejs.org/api/child_process.html#optionsstdio). L'essai établit que l'absence de `-o` ne suffit pas. Le choix du futur lanceur reste ouvert. Jouer T40 depuis le vrai point d'entrée de chaque chaîne, avec les intermédiaires qu'elle emploie, et vérifier que le second tour attend le dernier client. Garder le jeton propre à la fermeture de H116. Ces deux protections traitent deux problèmes différents.

### 2.5. Une fermeture reconnue au redémarrage

L'ordre de D04, lignes 91 à 96, est déterministe pour **une tentative isolée**. Je n'ai pas trouvé d'envoi Git déjà négocié qui aboutisse encore après une fermeture neuve, acceptée, relue et sans retour à l'ancien sommet. Dans mon témoin local, le serveur a refusé la demande retenue après cette avance, conformément au [protocole Git](https://git-scm.com/docs/gitprotocol-pack).

Il reste deux lectures possibles quand il faut combiner les tentatives.

1. X est noté sans preuve. La reprise envoie F, fermeture neuve. Le serveur l'accepte. La relecture immédiate se tait ou rend l'état antérieur. D04, pas d, garde X.
2. La commande suivante relit F, qui ne contient pas X. Au pas a, pour X, la première ligne applicable est la ligne 3, « en suspens ». Pour F, la ligne 2 dit « fait ». Le pas a retire les envois faits. Le pas b peut donc fabriquer une autre fermeture.
3. D'après H116 et la fin du pas d, F est maintenant acceptée et relue. X devrait être sans suite. Si tout nouvel envoi est refusé, les deux interprétations aboutissent à des comptes rendus durablement différents.

T37 essaie une relecture tardive. T40 essaie une preuve manquante. Les combiner. Identifier dans la trace le rôle de F et les tentatives antérieures concernées. Après une relecture crue, appliquer d'abord les présences constatées, puis l'effet des fermetures retrouvées, **avant** de retirer leurs lignes. Exiger zéro nouvelle fermeture dans ce cas. Rejouer aussi avec réponse de F perdue puis F retrouvée sur la branche.

Enfin, à l'étape 7 et au pas 6 de l'auteur, écrire la condition « relecture crue » avant même de conclure que l'historique contient l'enregistrement. Le tableau ordonné le fait. Les deux raccourcis le rappellent seulement au moment de juger la descendance.

## 3. Ce qui reste visible dans une copie

Les règles des [sources dans D05](../decisions/D05-ne-reecrire-que-ce-qui-change.md), de [vérification dans D06](../decisions/D06-verification-et-remplacement.md) et de [langue dans D08](../decisions/D08-anglais.md) couvrent les occurrences répétées de T12, la source française de la traduction incluse et la langue erronée d'une traduction déjà connue. Je compléterais la recette par les raccords suivants. Il s'agit de contradictions ou de résultats à préciser avant réalisation.

| Essai | Préparer et provoquer | Résultat à exiger |
| --- | --- | --- |
| T12, déplacement du parent | Delta a changé de dossier, même nom et même identifiant. Alpha, qu'elle incluait, est absente de la liste fraîche. Faire échouer le rendu de la nouvelle Delta. | D06, étape 2, saute directement à 5. L'étape 5 conserve ce que l'étape 3 a laissé, mais 3 n'a pas eu lieu. Rejoindre la vérification des anciennes sources avant le rendu et retirer Alpha même si Delta a bougé. |
| T12, passage de B à D5 | Une autre note publique reprend le chemin d'Alpha et porte un autre identifiant. Delta ne se met plus en forme. | Le fichier existe et passe le garde-fou. L'étape 3 doit aussi comparer l'identifiant de **chaque** ancienne source à en-tête, comme H94 pour le générateur. L'ancien passage disparaît. H97 vise explicitement l'original à l'étape 5. |
| T36, passage direct de H à H7 | Delta anglaise inclut Alpha en français. Une première traduction arrive en déclarant `langue: fr`. Son en-tête est lu, puis le rendu de Delta échoue. | H93 et D08 excluent désormais le texte dans les deux langues. À l'étape 3, cette traduction ne figure pas encore parmi les sources. Dès que 3 bis établit son invalidité, enlever le passage français déjà affiché avant de tenter le remplacement. T36 joue H vers H4 et H4 vers H7 séparément. |
| T26 et T36, même arrivée pendant une panne du générateur | Reprendre la copie de H et le dépôt de H7. La copie de Delta ne peut être refaite. | Les fichiers de la liste de H sont tous encore publics. H115 pourrait les accepter alors que D08, ligne 40, interdit de garder la copie. Refaire le choix de langue des anciennes inclusions avant de garder une copie. |
| T12, réponse tardive | Démarrer le rendu complet depuis une publication ancienne, puis établir le retrait d'Alpha depuis la nouvelle. Laisser finir le premier rendu après le retrait. | T12 rend une ancienne liste. Essayer aussi une page entière déjà calculée et encore admise par son ancien garde-fou. Seule la vérification active, liée à sa publication, peut remplacer le contenu, le sommaire, les métadonnées et le bandeau. Si deux vérifications ne peuvent pas coexister, le faire constater. |

**Deux précisions sur les marques.** T26 a raison d'essayer les deux sens de l'oubli. Quand Alpha est montrée deux fois et qu'une seule marque manque, la liste et les marques restantes peuvent toujours se correspondre par source. Pour chercher ce défaut, comparer chaque occurrence attendue à sa marque. Jouer B16 avec un seul passage démarqué et une empreinte de page recalculée. La limite déclarée de l'oubli de toutes les preuves à la fois demeure.

D05, ligne 45, donne un rôle par fichier. Une même image peut être affichée et faire l'objet d'un lien. D06, ligne 30, traite différemment une simple cible et une image affichée. Conserver les deux usages. Supprimer l'image sur une liste fraîche, faire échouer le rendu du parent puis contrôler à la fois le remplacement de l'image et le lien mort. Pour un remplacement au même chemin, la question 25 reste ouverte.

## 4. Les deux langues et les contrôles du Markdown

### 4.1. Les 225 configurations concordent, le sens de 49 est plus étroit

J'ai relu [`deux_langues.py`](../../scripts/deux_langues.py) et refait le calcul dans l'autre sens. Pour chaque langue, quatre états anciens et trois résultats de la passe donnent douze situations. Parmi elles, les trois échecs avec une ancienne copie se dédoublent selon l'admissibilité. Pour chacun des 225 couples, j'ai énuméré les quatre présences finales possibles, imposé les réussites, écarté les déclarations fausses, puis extrait les anciennes copies gardées. Les ensembles maximaux concordent avec `meilleurs` dans les 225 cas. Inverser les deux langues donne les mêmes possibilités. Une seule égalité, les deux candidates se déclarant chacune seule.

La condition `PRODUITS` retient bien 9 + 12 + 12 + 16 = 49 configurations. Mais « liée » est définie par **l'adresse du nouveau plan**. Un couple correctement généré hier se désigne sous les anciennes adresses. Aujourd'hui les deux fichiers sont renommés ensemble, avec leurs identifiants, et ont de nouvelles adresses selon H10, H12 et H67. Les anciennes déclarations valent alors toutes deux « mal liée » pour le programme. Avec deux réussites, ce cas figure dans les 225 et **manque aux 49**. L'état précédent pouvait pourtant être produit par le générateur.

Je distinguerais la validité du couple au jour de sa génération de la validité de ses adresses aujourd'hui. Sinon, nommer les 49 d'après le filtre réellement employé. Une même ancienne page qui possède un lien correct dans le texte et une déclaration de langue incorrecte dans ses métadonnées n'a pas non plus de représentation distincte. Prévoir son rejet avant l'énumération.

Le programme renvoie les **deux** ensembles en cas d'égalité. Il ne vérifie pas le choix du français. Lui faire aussi produire le choix final, puis essayer le couple dégradé dans les deux ordres. Cela donnerait un contrôle de la décision en plus du décompte.

### 4.2. Huit vérifications complémentaires

Sur une copie intacte, `make -C docs controle` et `make -C docs/fr/lecteur controle` passent. Les sorties régénérées sont identiques aux originales. Je retrouve 125 hypothèses, 12 décisions, 22 scénarios et 65 essais. Les 112 altérations et les 6 retouches légitimes donnent les réponses attendues, sans cas non préparé. Les 28 nombres de D04 concordent. Les huit cas du rapport précédent figurent bien dans [`eprouver_verifier.py`](../../scripts/eprouver_verifier.py), numéros 99 à 106.

J'ai ensuite lancé **la cible complète sur huit copies distinctes**, chacune avec une des modifications suivantes. Toutes obtiennent le code 0. Elles n'ont ni la même gravité ni la même cause. Les deux dernières vérifient les limites du calcul de H121.

| Fichier | Modification | Ce qui échappe au contrôle |
| --- | --- | --- |
| `recette.md` | Ajouter `[Lots](lots.md/.)`. | Le navigateur résout le chemin en `lots.md/`, ce que le cas 102 veut refuser. La résolution locale le réduit à `lots.md`. |
| `recette.md` | Ajouter `[Lots](lots.md%2F)`. | Le chemin de l'objet `URL` de Node garde `%2F`. Le lecteur local décode la barre mais décide qu'il n'y a pas de barre finale. Ne pas supposer que le serveur traduira cette cible en fichier. |
| `lots.md` | Remplacer `T42, T43` par `T42, T43, T43` dans le lot 7. | La ligne contient deux fois le même essai. La conversion en ensemble supprime le doublon avant comptage. Il n'y a toujours qu'un seul lot concerné. |
| `recette.md` | Ajouter le paragraphe reproduit ci-dessous, dont la première barre est écrite par son code. | Le lecteur affiche une seconde ligne ressemblant à T43, hors tableau. La recherche d'une barre en tête ne voit que la source brute. |
| `recette.md` | Ajouter `> [!NOTE]` puis à la ligne `> Lire le rapport.` | Le lecteur local en fait une citation avec le marqueur littéral. GitHub [affiche une alerte](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#alerts). C'est un écart de rendu sans conséquence sur le plan des lots. |
| `recette.md` | Ajouter `![exemple](lots.md)`. | Le fichier existe. L'image attendue ne peut pas être obtenue de ce fichier Markdown. Le contrôle vérifie le chemin, sans examiner la nature de la ressource. |
| `elicitation/hypotheses.md` | Dans H121, remplacer « À égalité, elle garde la copie française » par « À égalité, elle garde la copie anglaise ». | L'inversion de la décision reste compatible avec tous les nombres contrôlés. T36 attend encore le français. |
| Même fichier | Passer de 225 à 226 dans la justification, puis insérer dans la deuxième cellule de H121 la phrase ci-dessous. | Le nombre courant est faux. Une ancienne citation correcte dans une autre cellule suffit à satisfaire `make langues`. |

Paragraphe reproduisant la ligne égarée

```markdown
&#124; T43 | Double | Une fois, au lot 7 | Programme | H125 |
```

Phrase insérée dans H121

```text
Autrefois sur 225 configurations, dont 49 partent d'un état que le générateur produit : aucune égalité parmi celles-ci, une seule parmi les autres.
```

Je traiterais d'abord les deux cas de H121 et le chemin terminé par `/.`. Dans [`lecture.py`](../../scripts/lecture.py), lignes 149 à 160, distinguer la structure de l'adresse de celle d'un chemin local. La [norme des URL](https://url.spec.whatwg.org/#single-dot-url-path-segment) explique le point terminal. Dans [`verifier.py`](../../scripts/verifier.py), comparer les numéros avant de les dédupliquer et rechercher une ligne égarée dans les paragraphes rendus. Dans `deux_langues.py`, contrôler une seule valeur courante par champ prévu et garder les rappels historiques à part. La priorité de langue pourrait être un champ explicite dont l'essai vérifie l'effet. Je n'étendrais pas les interdictions de ponctuation pour les seules différences décoratives.

## 5. Suivi des 22 remarques

Les numéros sont ceux du [tableau de Claude](README.md). Je n'ai trouvé aucun changement des six réponses dans le [journal](../elicitation/journal.md). Les réserves sur le retrait et la lecture concernent surtout Q1 à Q3 et les [scénarios de reprise](../analyse/scenarios/13-reprendre-apres-un-echec.md) et de [retrait](../analyse/scenarios/16-retirer-une-note.md). Le journal, entrée 14, garde la distinction entre hypothèses et décisions de l'auteur.

| N° | Correction retrouvée | Avis |
| ---: | --- | --- |
| 1 | H122, mise en place, T42 | Refus de l'index préparé justifié. Distinguer `pull` de `rebase` dans le motif, voir 1.3. |
| 2 | H106, H122, T33, T42 | Contrôle indépendant des conflits correct, même après un code 0 de Git. |
| 3 | H122, moyens Git, T42 | Le même état est comparé puis intégré. Les fichiers des étapes intermédiaires manquent, voir 1.1. |
| 4 | H122, moyens Git et T42 | Le résultat dans la zone est vérifié. Le dépôt imbriqué conserve sa protection. |
| 5 | H106, D04 pas 5, [fiches 15](../analyse/qqoqcp/15.md) et [19](../analyse/qqoqcp/19.md), T33, [croquis 05](../analyse/croquis/05-compte-rendu.md) ligne 13 | Le constat après écriture est adapté à un exemplaire laissé tranquille. Il décrit l'état final. |
| 6 | H106, H122, T33, sortie par le dernier commit | Fonctionne sur un historique linéaire et avec un index initialement vide. Fusion et autre fichier préparé, voir 1.2 et 1.3. |
| 7 | H125, H114, D04, T41, T43 | Le cas connu est corrigé. La publication inconnue et la coupure entre deux écritures restent à traiter, voir 2.1 et 2.2. |
| 8 | H87, H113, H125, D04, T43, croquis 05 ligne 3 | Le site antérieur est refusé avant le plan vide. L'admission après réécriture demande de conserver davantage d'information, voir 2.3. |
| 9 | H107, H116, H119, T40, tableau du coffre | Le jeton et le maintien du tour répondent au cas. L'héritage effectif est à tester à chaque lancement, voir 2.4. |
| 10 | H116, D04, T37, T40 et croquis 05 ligne 6 | L'ordre est explicite. Combiner l'absence de preuve avec la redécouverte d'une fermeture, voir 2.5. |
| 11 | H119, D04 pas c et T40 | Installation et contrôle, puis trace, puis appel de Git. L'ordre est cohérent. |
| 12 | H119, moyens Git, T37 et T40 | La preuve distingue l'absence de proposition du départ effectivement annoncé. T40 couvre les deux situations. |
| 13 | D04, tableau des commandes | La reprise ferme les envois du site. L'exception de fermeture avant ouverture est visible. |
| 14 | H87, H123, [question 26](../elicitation/besoin.md), [lots](../lots.md), journal | Les quatre mesures sont présentes. Je maintiens mon avis favorable. Réunir la quatrième avec les trois autres avant « Les voulez-vous ? ». |
| 15 | H124, H54, H83, H110, D06, T12 | Les occurrences répétées et les lectures indépendantes sont couvertes. Ajouter le déplacement, D5 et le rendu tardif de la section 3. |
| 16 | H93, H110, D06, D08, T36 | La traduction reçue est réévaluée. Il reste l'arrivée d'une traduction déjà invalide pendant une panne. |
| 17 | H115, D05, D06, T26 et [objets](../analyse/objets.md) | Les cinq champs sont communs. Distinguer les occurrences et les usages multiples. |
| 18 | H121 et `make langues` | Décomptes reproduits. Qualification des 49 et choix final à préciser, voir 4.1. |
| 19 | D04, étape 4 | La même passe peut rétablir un fichier commun. Accord avec D05 et T11. |
| 20 | T37, huitième cas | Trois passes toutes causes confondues. Le cas mixte est écrit. |
| 21 | Croquis 05, ligne 6 et exemple B, scénario 13 étape 5 | Après un refus, le compte rendu s'en tient aux envois de la commande. |
| 22 | [Contrôles](../analyse/controles.md), mise en place et programmes | Les anciens cas sont repris. Nouvelles variantes et limites en 4.2. |

La demande annonce deux avis non suivis. La section « Ce qui n'est pas suivi, et pourquoi » en énumère cinq. J'accepte le refus de `stash.index` comme solution générale. Je maintiens la réserve sur la promotion d'un état inconnu. Avec une fermeture propre à la tentative et le client effectivement sous verrou, le contrôle d'ascendance supplémentaire ne me paraît plus prioritaire. Le constat après placement est raisonnable sous la consigne de ne pas intervenir. Les restrictions de caractères sont un choix d'écriture que je laisserais à l'auteur.

## Annexe. Reproduire les cas principaux

Exécuter le bloc avec Python 3, assertions actives, Git, Node et `flock` sous Linux avec `/proc`. Tout se passe dans un répertoire temporaire. Le cas « prepare » ignore volontairement le refus sur des fichiers fictifs. Le contrôle complémentaire des chemins est un témoin pour les cas joués, sans prétention de couvrir toutes les résolutions de rebasage. La partie sur H125 modélise le repère du poste et fournit les réponses anciennes. La dernière partie lance un vrai client Git local, attend qu'il soit bloqué avant l'annonce, puis le libère.

```python
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from time import sleep
import os

with TemporaryDirectory() as dossier:
    d = Path(dossier).resolve()
    env = dict(PATH=os.environ["PATH"], HOME=str(d), GIT_CONFIG_NOSYSTEM="1",
               GIT_ALLOW_PROTOCOL="file", GIT_AUTHOR_NAME="Essai", GIT_COMMITTER_NAME="Essai",
               GIT_AUTHOR_EMAIL="essai@example.invalid", GIT_COMMITTER_EMAIL="essai@example.invalid",
               GIT_AUTHOR_DATE="2026-12-22T09:00:00Z", GIT_COMMITTER_DATE="2026-12-22T09:00:00Z",
               LC_ALL="C")
    ref = "refs/heads/main"

    def git(*args, texte=None, ok=True):
        p = run(["git", *args], input=texte, text=True, capture_output=True,
                cwd=repo, env=env, check=ok)
        return p.stdout.strip() if ok else p

    def e(nom, texte):
        p = repo / nom
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(texte + "\n")

    def init(n):
        global repo, site, a
        repo, site = d / n, d / (n + ".git")
        repo.mkdir()
        git("init", "-q", "-b", "main")
        git("init", "-q", "--bare", "-b", "main", site)
        git("remote", "add", "origin", site)
        e("article", "A")
        e("ancien", "exemple")
        e(".gitignore", "build/")
        e("note/alpha", "Alpha")
        e("sitemap.xml", "Alpha")
        git("add", ".")
        git("commit", "-qm", "base")
        git("push", "-qu", "origin", "main")
        a = git("rev-parse", "HEAD")

    def enfant(parent, message, arbre=None):
        arbre = arbre or git("rev-parse", parent + "^{tree}")
        return git("commit-tree", arbre, "-p", parent, "-m", message)

    def vers(objet):
        git("push", "-q", "origin", objet + ":" + ref)

    def jeter():
        zone = ("--", "note", "sitemap.xml")
        git("reset", "-q", "HEAD", *zone)
        git("clean", "-q", "-fdx", *zone)
        chemins = git("ls-files", "-z", *zone)
        git("checkout-index", "-q", "-f", "-z", "--stdin", texte=chemins)

    def commit(nom):
        git("commit", "-qm", nom)
        return git("rev-parse","HEAD")

    def distant():
        git("fetch","-q")
        return git("rev-parse","origin/main")

    def verifier(recu):
        assert git("symbolic-ref","HEAD")==ref and not git("ls-files","--unmerged")
        jeter()
        assert not git("ls-files","--others","--directory","--","note","sitemap.xml")
        git("diff","HEAD","--quiet","--","note","sitemap.xml")
        prets = git("diff","--cached","--name-only")
        recus = git("diff","--no-renames","--name-only","--diff-filter=A","HEAD..."+recu).splitlines()
        libres = git("ls-files","--others").splitlines()
        locaux = git("log","--format=%h",recu+"..HEAD","--","note","sitemap.xml")
        conflits = [(x,y) for x in recus for y in libres if x==y or x.startswith(y+"/") or y.startswith(x+"/")]
        return prets, conflits, locaux
    def controles_en_plus(recu):
        plage = recu + "..HEAD"
        etats = [recu] + git("rev-list", plage).splitlines()
        risques = set()
        libres = [s.rstrip("/") for s in git("ls-files", "--others", "-z").split("\0") if s]
        for x in etats:
            for chemin in git("ls-tree", "-r", "--name-only", "-z", x).split("\0"):
                for f in libres:
                    if chemin and (chemin == f or chemin.startswith(f+"/") or f.startswith(chemin+"/")):
                        risques.add(f)
        return sorted(risques), git("rev-list", "--merges", plage).splitlines()

    for mode in ("temoin", "suppression", "intermediaire", "prepare"):
        init(mode)
        nom = "build/essai"
        if mode == "suppression":
            e(nom,"ancien")
            git("add","-f",nom)
            a = commit("début")
            vers(a)
        vers(enfant(a,"fermeture"))
        if mode == "intermediaire":
            e(nom,"temporaire")
            git("add","-f",nom)
            commit("temporaire")
        perte = mode in ("suppression", "intermediaire")
        if perte:
            git("rm","-q",nom)
            commit("sortie")
        e(nom,"brouillon")
        if mode == "prepare":
            e("article","B")
            git("add","article")
        e("article","C")
        recu = distant()
        refus = verifier(recu)
        assert any(refus) == (mode == "prepare")
        assert controles_en_plus(recu)[0] == ([nom] if perte else [])
        assert (repo/nom).read_text().strip() == "brouillon"
        # Le témoin « prepare » enfreint ici volontairement le refus.
        git("rebase","--autostash",recu)
        assert (repo/nom).exists() != perte
        assert git("show",":article") == "A" and (repo/"article").read_text().strip() == "C"
        print(mode,"arrêt prévu",bool(any(refus)),"brouillon conservé",(repo/nom).exists())

    init("fusion")
    vers(enfant(a,"fermeture"))
    git("switch","-qc","branche")
    e("note/lambda","Lambda")
    e("projet","projet")
    git("add","note","projet")
    x = commit("projet")
    git("switch","-q","main")
    e("article","retouche")
    git("add","article")
    commit("article")
    git("merge","-q","--no-ff","--no-commit","branche")
    git("restore","--source=HEAD","--worktree","--staged","--","note")
    e("synthese","travail de rapprochement à garder")
    git("add","synthese")
    m = commit("réunion")
    recu = distant()
    assert not any(verifier(recu))
    assert controles_en_plus(recu)[1] == [m]
    assert x in git("log","--full-history","--format=%H",recu+"..HEAD","--","note","sitemap.xml")
    assert not (repo/"note/lambda").exists() and (repo/"synthese").exists()
    git("rebase","--autostash",recu)
    assert (repo/"note/lambda").exists() and not (repo/"synthese").exists()
    assert git("show",m+":synthese") == "travail de rapprochement à garder"
    print("fusion, Lambda revenue, synthèse hors de la branche")

    init("retard")
    notes = d / "public.git"
    git("init", "--bare", "-q", "-b", "main", notes)

    def publication(nom, contenu, depart):
        blob = git("hash-object", "-w", "--stdin", texte=contenu)
        arbre = git("mktree", texte=f"100644 blob {blob}\tcours.md\n")
        x = git("commit-tree", arbre, "-m", nom + " " + os.urandom(16).hex())
        git("push", "-q", "--force-with-lease=" + ref + ":" + depart, notes, x + ":" + ref)
        return x

    # L'ancienne publication j0 précède la mise en service de la mémoire.
    j0 = publication("J0", "Lambda", "")
    j = publication("J", "Lambda", j0)
    e("note/lambda", "Lambda")
    git("add", "note")
    arbre_j = git("write-tree")
    s1 = enfant(a, "avec Lambda", arbre_j)
    vers(s1)
    j2 = publication("J2", "retirée", j)
    s2 = enfant(s1, "sans Lambda", git("rev-parse", a + "^{tree}"))
    vers(s2)
    assert not git("-C", site, "ls-tree", "main", "note/lambda")

    def croire(memoire, lecture):
        # H125, pas d'envoi en suspens, commande avec envoi.
        if lecture == memoire[-1]:
            return True
        if lecture in memoire:
            return False
        memoire.append(lecture)
        return True

    memoire = [j, j2]
    assert not croire(memoire, j)
    assert git("ls-remote", notes, ref).split()[0] == j2
    assert git("show", j0 + ":cours.md") == "Lambda"
    # Anciennes réponses simulées aux étapes 3 et 7.
    assert croire(memoire, j0) and croire(memoire, j0)
    s3 = enfant(s2, "reprise", arbre_j)
    depart = repo / ".git/hooks/pre-push"
    depart.write_text(f'#!/bin/sh\nread src obj dest old\ntest "$old" = "{s2}"\n')
    depart.chmod(0o755)
    vers(s3)
    # Troisième réponse simulée à 7 bis, puis retour des réponses exactes.
    assert croire(memoire, j0)
    vrai = git("ls-remote", notes, ref).split()[0]
    assert vrai == j2 and not croire(memoire, vrai) and not croire(memoire, vrai)
    assert git("-C", site, "show", "main:note/lambda") == "Lambda"
    print("J refusée, J0 crue trois fois, Lambda revenue, J2 exacte refusée")

    # L'ordre de deux écritures change la réponse après l'arrêt.
    for sauvegarde in (False, True):
        trace = (j2, "accepté")
        memoire = [j, j2] if sauvegarde else [j]
        print("trace acceptée, mémoire à jour", sauvegarde, "ancienne lecture J crue",
              croire(memoire, j))
        if trace[1] == "accepté" and memoire[-1] == j:
            memoire.append(trace[0])
        assert not croire(memoire, j)

    for mode in ("ordinaire","transmis"):
        init("verrou-" + mode)
        e("attendre", """#!/bin/sh
touch en_attente
i=0
while test ! -f libre
do
    i=$((i+1))
    test "$i" -lt 1000 || exit 2
    sleep 0.02
done
exec git receive-pack "$@"
""")
        (repo / "attendre").chmod(0o755)
        e("client.cjs", """const fs = require('node:fs');
const {spawn} = require('node:child_process');
const [mode, objet] = process.argv.slice(2);
const cible = fs.realpathSync('verrou');
const fd = Number(fs.readdirSync('/proc/self/fd').find(n => {
    try {return fs.readlinkSync('/proc/self/fd/' + n) === cible} catch {return false}
}));
if (!Number.isInteger(fd)) throw Error('verrou absent du pilote');
const opts = {stdio: mode==='transmis' ? ['ignore','ignore','ignore',fd] : 'ignore'};
const git = spawn('git',['push','--receive-pack=./attendre','-q','origin',objet+':refs/heads/main'],opts);
fs.writeFileSync('pid',String(git.pid));
const fin = setInterval(() => {
    if (fs.existsSync('en_attente')) process.exit(0);
},10);
""")
        b = enfant(a, "client lent")
        run(["flock","verrou","node","client.cjs",mode,b], env=env,cwd=repo,timeout=10,check=True)
        try:
            assert (repo/"en_attente").exists()
            pid=(repo/"pid").read_text()
            assert Path("/proc",pid,"exe").resolve().name=="git"
            assert git("ls-remote",site,ref).split()[0]==a
            t=run(["flock","-n","verrou","true"],env=env,cwd=repo)
            print("Node terminé, Git vivant",mode,"autre tour admis",t.returncode==0)
            assert t.returncode==int(mode=="transmis")
        finally:
            (repo/"libre").touch()
        for i in range(500):
            if git("ls-remote",site,ref).split()[0]==b:break
            sleep(0.01)
        else: raise TimeoutError("envoi non reçu")
        run(["flock","-w","2","verrou","true"],env=env,cwd=repo,check=True)

```
