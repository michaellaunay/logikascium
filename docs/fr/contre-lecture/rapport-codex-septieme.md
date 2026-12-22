---
titre: "CF Septième contre-lecture de Codex"
type: contre-lecture
statut: brouillon
auteurs:
  - "Codex (agent contre-lecteur)"
langue: fr
date_creation: 2026-12-21
date_modification: 2026-12-21
metadata_verifiees: false
---
# Septième contre-lecture des copies froides

**Je garderais la remise à zéro limitée aux copies, l'ordre index puis branche et la règle de non-réutilisation. Je corrigerais la reprise avant de la conseiller à l'auteur.** Avec les gestes actuels, une version préparée peut disparaître et une retouche laissée hors de l'index peut y entrer toute seule. Pour la publication, il reste deux cas à distinguer du retour à un ancien enregistrement traité au tour précédent.

| Priorité | Ce que j'ai obtenu | Ce que je changerais en premier |
| --- | --- | --- |
| Bloquant pour la reprise, 1.1 | L'index perd une version du travail de l'auteur, parfois sans la moindre différence affichée par Git. | Rétablir l'index avec les fichiers et essayer deux versions du même fichier. |
| Bloquant pour la garantie de retrait, 2.1 | Avec trois réponses anciennes simulées, une reprise remet Lambda sur la branche du site après un retrait réussi. | Conserver la dernière publication acquise et refuser de la remplacer par une lecture plus ancienne ou d'ordre inconnu. |
| À fermer avant de promettre « sans suite », 2.2 | Un client Git encore vivant peut faire accepter son envoi après la fermeture, sans retour à un ancien sommet. J'ai dû réunir trois conditions pour le reproduire. | Protéger la négociation du client et rendre la fermeture propre à la tentative. |
| Important, 1.2 à 1.4 et 3 | Le contrôle des fichiers ignorés, la branche active, le redémarrage après interruption et les inclusions restent partiellement couverts. | Étendre T33, T36 et T42 aux cas ci-dessous. |

Relecture de la [onzième demande](../mise-en-place.md) sur la copie du 21 décembre. Pendant les essais, le [sixième rapport](rapport-codex-sixieme.md) a été enregistré sous `e4406e2`, puis la reprise sous `83d6522`. J'ai comparé les dossiers `docs/` et `js/` examinés à ceux de cette reprise. Ils sont identiques. Les numéros de ligne qui suivent sont ceux de `83d6522`.

J'ai exécuté les gestes Git dans des dépôts provisoires, avec Git 2.53.0, les seuls échanges autorisés entre eux étant locaux. Les [essais de la recette](../recette.md) sont encore des prescriptions. Pour les règles qui n'ont pas de programme, je distingue ce que j'ai simulé de ce que Git a effectivement écrit. Aucun essai chez GitHub, aucune ouverture du coffre, aucune commande de publication ou de traduction du projet.

## 1. Le travail de l'auteur

### 1.1. La mise à jour peut changer le contenu du prochain commit

[Gestes de reprise](../mise-en-place.md), lignes 378 à 405, [moyens Git](../decisions/README.md), lignes 80 et 81, H106, H122, T42.

Les trois commandes de `JETER=1` ont fait ce qui était attendu sur les fichiers ordinaires. J'ai essayé le premier jour et une zone déjà suivie, une copie préparée à la main, une suppression, un fichier ignoré dans la zone, puis une seconde exécution. La sauvegarde antérieure garde son identité. Le défaut arrive **ensuite**, pendant `git pull --rebase --autostash`. T42 prépare un fichier et en retouche un autre. Voici ce qui arrive quand c'est le même fichier.

| Fichier | Dernier commit, index, disque avant la reprise | Index et disque après la commande proposée | Avec `-c stash.index=true` |
| --- | --- | --- | --- |
| Déjà suivi, retouché deux fois | A, B, C | A, C | B, C |
| Déjà suivi, remis à A sur disque après avoir préparé B | A, B, A | A, A. L'état du fichier paraît propre. | B, A |
| Nouveau, préparé puis retouché | absent, B, C | C, C. La retouche C est prête à être enregistrée. | B, C |

La commande réussit. Dans le deuxième cas, B n'est plus dans le fichier, ni dans l'index, ni dans la liste des travaux mis de côté. Le même objet peut encore exister dans Git. Je n'affirme pas que ses octets sont irrécupérables. Dans le troisième, le prochain `git commit` sans chemin emporte C alors que l'auteur avait choisi B. J'ai aussi vu la perte de B après **un refus** dû à un fichier non suivi. La phrase « Git refuse, et ne touche à rien » va trop loin.

**Proposition vérifiée sur ce poste** — `git -c stash.index=true pull --rebase --autostash`. Le réglage est local à cette commande. La [documentation de Git sur stash.index](https://git-scm.com/docs/git-config#Documentation/git-config.txt-stashindex) précise qu'il s'applique à la mise de côté automatique. Dans T42, comparer séparément `git show :article`, les octets du disque et la liste des sauvegardes. Vérifier la prise en charge du réglage sur les versions admises, avec ce petit essai. À défaut, suspendre la reprise si l'index contient du travail personnel à préserver.

Un conflit pendant la restitution reste possible avec les deux commandes. J'ai obtenu un code **0**, le fichier en conflit et une sauvegarde « autostash » au-dessus de l'ancienne. Faire refuser les commandes de copies dès que `git ls-files -u` a une sortie, même après la fin du rebasage. Une fois le conflit résolu, contrôler aussi ce qui est préparé avant de retirer la sauvegarde. [Git décrit cette limite de la restauration de l'index](https://git-scm.com/docs/git-stash#Documentation/git-stash.txt---index).

### 1.2. Un renommage échappe à la précaution donnée pour les fichiers ignorés

Le dépôt distant déplace `ancien` vers `build/autre`. L'exemplaire ignore `build/` et contient, en `build/autre`, un brouillon différent. La comparaison annonce `R100`. Le filtre `--diff-filter=A` de la mise en place ne retourne aucun chemin. La mise à jour réussit et remplace le brouillon. Avec [`--no-renames`](https://git-scm.com/docs/git-diff), le geste nomme bien `build/autre`. Le risque du fichier ignoré était annoncé. La nouveauté est que l'auteur peut suivre la précaution et le perdre quand même.

Je comparerais les chemins entrants de la révision déjà récupérée avec **tous** les chemins personnels non suivis, y compris les ignorés, avant d'intégrer cette même révision. Traiter aussi un fichier qui remplace un dossier et l'inverse. Pour corriger le seul renommage, la comparaison utile est `git diff --no-renames --name-only -z --diff-filter=A HEAD...@{upstream}`, avec `git check-ignore -z --stdin` en aval. Deux limites à cette commande seule. Un `pull` refait une récupération. Et si l'auteur a retiré localement la règle d'exclusion, la mise de côté peut la rétablir. J'ai aussi rejoué ce dernier cas et vu le brouillon remplacé.

Dans la zone elle-même, `git clean -q -fdx` laisse un dépôt Git imbriqué, avec un code 0. J'ai retrouvé son fichier après les trois gestes. Vérifier le résultat final de `JETER=1` et nommer le dossier restant. Conserver la [protection des dépôts imbriqués](https://git-scm.com/docs/git-clean).

### 1.3. La branche active peut changer après le contrôle

[Décision D04](../decisions/D04-mise-a-jour-a-la-publication.md), pas 5 de l'envoi de l'auteur, H106, T33. L'envoi B a réussi. `main` et `autre` désignent A dans l'exemplaire. Les deux questions sur `HEAD` donnent les réponses attendues. J'ai placé `git switch autre` juste avant le réglage de l'index, puis, dans un autre essai, juste après. Dans les deux cas, `git update-ref refs/heads/main B A` réussit. `main` avance, `autre` est active et les copies figurent parmi les changements préparés sur `autre`.

Si l'auteur enregistre sur `main` entre les questions et la première écriture, Git protège bien son commit. La seconde écriture échoue, mais la première a déjà changé l'index. Le [contrôle de l'ancienne valeur](https://git-scm.com/docs/git-update-ref) protège la référence indiquée. La promesse « elle n'écrit rien dans l'exemplaire » dépasse ce qu'il garantit. J'ai aussi essayé de vérifier `HEAD` et de déplacer `main` dans une même transaction. Git 2.53.0 refuse cette combinaison quand `HEAD` vise `main`, pour double mise à jour de `HEAD`.

**Choix simple** — réserver les deux écritures à un exemplaire que l'auteur laisse tranquille jusqu'au retour de la commande. Si l'on veut garantir la concurrence avec ses outils, conserver la trace du placement en cours et prévoir la reprise d'un index déjà modifié. En cas de doute, laisser l'exemplaire à reprendre. Ne jamais annuler à l'aveugle un changement intervenu depuis. Le [croquis 05](../analyse/croquis/05-compte-rendu.md), ligne 13, conseille `JETER=1` après un changement de branche. H122 le refuse sur cette autre branche. Dire d'abord quelle branche retrouver, après avoir protégé le travail en cours.

### 1.4. Inverser T33, puis faire intervenir un retrait

L'ordre nouveau corrige le retrait de Thêta joué par T33. J'ai essayé l'autre sens.

1. Le site part de A sans Lambda. L'auteur a préparé un article. B ajoute Lambda au site. La commande place B dans l'index de la zone puis s'interrompt avant de déplacer la branche locale.
2. L'auteur enregistre son article avec `git commit`. Le commit local contient aussi Lambda. Entre-temps C, fils de B, a retiré Lambda. Le premier envoi de l'article est refusé.
3. `JETER=1` reprend le dernier commit local, qui contient déjà Lambda. Le rebasage rejoue sur C la modification mêlant article et copie. J'ai vérifié que Lambda est revenue dans `HEAD`.
4. Un envoi **manuel** ordinaire réussit et remet Lambda sur la branche du site. Aucun retour de branche ni envoi forcé.

La dernière action sort du parcours de H106. La passe de génération à partir de notes fraîches devrait enlever Lambda avant un envoi par la commande prévue. T33 fait pourtant lui-même intervenir les outils de l'auteur. Ajouter ce témoin, puis jouer la fin normale avec le générateur. Avertir si des commits locaux à rejouer touchent la zone et faire séparer l'article des copies avant le rebasage. La remise à zéro des fichiers ne défait pas un commit déjà créé.

## 2. Ce que prouve une avance de la branche

### 2.1. Trois lectures concordantes peuvent redonner une publication déjà dépassée

D04, étapes 2, 3, 7, 7 bis et 8, [H95, H96, H111, H114 et H120](../elicitation/hypotheses.md), T37, T41. Je prends au sérieux la possibilité de lecture en retard que la recette simule déjà. Ici, **il n'y a plus aucun envoi en suspens**.

| Moment | Branche réelle des notes | Ce que lit la reprise | Branche du site |
| --- | --- | --- | --- |
| Première publication | J avec Lambda | J | S1 avec Lambda |
| Retrait constaté sur le poste | J2 sans Lambda | J2 | S2 sans Lambda |
| Reprise depuis le coffre, étape 3 | J2 | J | S2 |
| Étape 7 | J2 | J | Le contrôle de départ voit bien S2. Git accepte S3, fils de S2, avec Lambda. |
| Étape 7 bis | J2 | J | S3. Les trois lectures concordent. |

J'ai simulé **les trois lectures de J**. Les deux dépôts, le retrait, l'ascendance de S3, le contrôle du départ et l'envoi sont réels dans le laboratoire. Je n'ai pas observé ce retard chez GitHub. Le programme réduit le plan aux fichiers nécessaires à la démonstration. Dans la recette, ajouter assez de notes inchangées pour passer le seuil lors du retrait, ou partir d'un retrait déjà confirmé. La reprise ajoute une copie, le seuil de suppression ne l'arrête pas.

La branche des notes n'a jamais quitté J2. La branche du site avance toujours. H119 vérifie correctement le site. H123 rend les publications distinctes, sans les ordonner. H96 conserve justement le couple J2 et S2. Aucune étape ne dit de s'en servir **avant de refaire des copies depuis J**, puis l'étape 8 permet de remplacer ce repère. Même difficulté au cours d'une publication si le dépôt remis à l'étape 2 est plus récent que la lecture qui provoque une reprise.

**À demander à T41** — après une publication acquise sur l'unique poste de H112, servir trois lectures identiques d'une publication précédente, puis recommencer après un arrêt entre publication et copies. Exiger zéro retour de Lambda, une erreur explicite et le maintien du dernier état certain. Si une nouvelle lecture confirme J2, la commande peut repartir. Sur le site, jouer aussi l'inverse. S1 contient encore Lambda, la lecture renvoie un état antérieur à S1 sans Lambda, le plan paraît vide. Il n'y a alors aucun envoi qui puisse déclencher H119.

**Amélioration** — conserver la dernière publication des notes **acquise**, même quand la mise à jour des copies échoue, et la distinguer du couple de H96. En régime à un poste, partir de la publication acquise et demander confirmation si la lecture en diffère. Pour une branche publique reconstruite, l'absence de lien de parenté n'ordonne rien. Si une publication extérieure est admise, définir comment l'authentifier comme nouvelle ou demander une reprise explicite. Pour le site, refuser une lecture antérieure au dernier état certain ou sans rapport avec lui tant qu'une réécriture voulue n'est pas reconnue. Cela vaut aussi avant « rien à faire » et « site pas encore ouvert ». Si le projet suppose au contraire des lectures toujours à jour pour ces étapes, le dire et établir sur quoi cette hypothèse repose.

### 2.2. Une fermeture peut être identique à un parent local encore inédit

D04, pas b à d, H87, H116, H119, H123. **Cas de panne combinée, reproduit avec deux exemplaires Git.** La branche du site passe de A à F puis à X. Aucun de ces trois états ne se répète.

1. L'auteur a un enregistrement local L, sans changement, fils de A, jamais envoyé. X, fils de L, ajoute Lambda. Le poste note un envoi attendu de A vers X.
2. Le client Git est lancé. Je le retiens **avant** l'annonce des références par le serveur. Je simule que le tour est de nouveau disponible alors que ce client vit encore. Comme dans T40, le programme de contrôle a disparu après vérification. Il n'y a aucune preuve.
3. Depuis l'exemplaire réservé, la reprise voit A, fabrique F et l'envoie. J'ai fixé les mêmes arbre, parent, auteur, validateur, message et dates à la seconde que pour L. Git donne **F égal à L**. La branche n'avait jamais porté L. La reprise relit F sans X. Le pas d ferme l'ancien envoi.
4. Je libère le premier client. Il apprend seulement maintenant que la branche vaut F. X descend de F. Git accepte l'avance ordinaire vers X et Lambda est sur la branche.

| Client encore en vie, avant l'annonce | Fermeture | Résultat de X |
| --- | --- | --- |
| Contrôle disparu | F identique à L | Accepté |
| Contrôle disparu | F avec un jeton neuf dans le message | Refusé |
| Contrôle présent, départ attendu A | F identique à L | Refusé |

Le premier client, la disparition du contrôle et l'égalité des deux enregistrements sont nécessaires dans cet essai. **Je n'ai pas démontré que le futur verrou laissera vivre le client.** S'il couvre ce client jusqu'à la fin de la négociation, ce cas est écarté. La règle actuelle indique que le tour tombe à la mort de la commande, sans préciser le sort d'un processus enfant. Le [protocole Git](https://git-scm.com/docs/gitprotocol-pack) compare au moment de l'écriture la référence attendue dans l'échange. Ici l'ancien client apprend F au cours de cet échange, après la fermeture.

**À ajouter à T40** — retenir le client avant l'annonce, interrompre son pilote et vérifier si un autre tour peut démarrer. Empêcher qu'un ancien client puisse encore commencer sa négociation après la clôture. Donner également à chaque fermeture du site un jeton propre, comme à la publication des notes. Pour un départ sans preuve, si l'objet X est disponible, vérifier que la fermeture ne figure pas déjà parmi ses ancêtres avant d'en faire la preuve que X ne peut plus partir. Distinguer « jamais porté par la branche » de « créé pour cette seule tentative ».

### 2.3. Une preuve absente doit avoir priorité sur la comparaison des états

Deuxième expérience, sans égalité de commits. Le poste note A. L'enregistrement de l'auteur B, fils de A, atteint le dépôt avant la négociation. Le contrôle disparaît. Le serveur retient X, fils de B, **après** avoir annoncé B. La branche relue est B. C'est un descendant strict de A sans X. Si je libère l'envoi, X est accepté. Si je fais d'abord avancer B par une fermeture et la relis, X est refusé.

H119, T40 et le pas 6 de l'envoi de l'auteur donnent la bonne réponse. Les lignes 88 et 91 de D04 peuvent pourtant s'appliquer toutes les deux si l'on prend pour départ la valeur notée. L'étape 7, H116 et la ligne 6 du croquis 05 parlent d'une descendance sans toujours exiger la preuve. Je donnerais partout le même ordre de décision.

1. L'historique contient X. La branche a bien reçu X, même si on ignore par quel envoi.
2. Il manque la preuve propre à la tentative ou son départ est incertain. Garder la note jusqu'à une fermeture établie dans les conditions du point 2.2.
3. Le contrôle a permis l'envoi et prouve son départ A. Il faut à la fois un état distinct de A, une descendance établie et l'absence établie de X. Une égalité, une lecture antérieure, une erreur de lecture ou un historique insuffisant ne suffisent pas.
4. Après une fermeture F acceptée, exiger que la relecture contienne F avant de conclure au pas d. Essayer aussi une réponse ancienne et un silence à cet endroit.

Trois précisions de rédaction permettent de rendre ces cas exécutables.

- D04, pas c, ajoute la tentative avant de vérifier le programme de contrôle. H119 et T40 demandent de n'avoir encore rien noté si son installation échoue. Installer et vérifier, puis noter avant d'appeler Git. Garder une preuve distincte pour chaque tentative.
- J'ai rejoué le septième cas de T37. La branche réelle est X, la lecture ancienne A. La fermeture fille de A ne part pas. Le [contrôle de départ](https://git-scm.com/docs/githooks#pre-push) a reçu **zéro ligne**, car cette proposition ne prolongeait pas X. Il peut témoigner de l'absence de proposition. Pour connaître X il faut la relecture. Ne pas exiger que cette preuve contienne X.
- Dans le tableau des commandes de D04, ligne 56, limiter « ferme un envoi en suspens, d'où qu'il soit parti » aux envois **du site**. La reprise des copies peut constater une publication des notes acquise. Elle ne peut pas faire avancer elle-même leur branche. Distinguer aussi l'absence de copies à écrire avant l'ouverture de l'éventuel enregistrement de fermeture de T37.

### 2.4. Ce que je garderais pour la question 26

**Mon avis reste oui**, dans le cadre d'un poste, avec la condition sur l'état attendu déjà écrite dans la [mise en place](../mise-en-place.md), ligne 369. La [question 26](../elicitation/besoin.md) énumère la trace, la relecture et le jeton. Rendre explicite le lien avec cette condition. J'ai retardé un envoi forcé avant sa négociation. Après une autre publication, il écrase celle-ci sans condition et échoue avec [`--force-with-lease=<branche>:<état lu>`](https://git-scm.com/docs/git-push). Cet essai concerne uniquement la branche reconstruite des notes.

J'ai également retenu un envoi **déjà négocié**. Sur chacun des deux dépôts, revenir exactement à son ancien départ le laisse aboutir. Rétablir les mêmes fichiers sous un enregistrement distinct le fait refuser. La correction est fondée. Pour une réécriture manuelle, maintenir l'interdiction de revenir à l'ancien état, même transitoirement. Préparer la nouvelle fin localement et l'envoyer d'un seul geste après vérification des tentatives en cours.

## 3. Ce que la copie conserve, ce que la page peut encore montrer

La [décision D05](../decisions/D05-ne-reecrire-que-ce-qui-change.md), lignes 32 et 42 à 46, et la [décision D06](../decisions/D06-verification-et-remplacement.md), lignes 28 à 37 et 60 à 64, se rapprochent. T26 vérifie la source oubliée par le registre. T36 couvre la disparition de la source française d'une traduction incluse et l'échec de mise en forme de la note qui l'inclut. Les cas qui suivent sont des lectures de la spécification. Le futur navigateur n'a pas été exécuté.

### 3.1. Une lecture qui échoue peut interrompre la vérification d'une autre note

- **Retrait certain, panne de lecture du parent.** Partir de H4. Supprimer le fichier français d'Alpha de la liste fraîche. Faire changer en même temps l'empreinte de Delta, puis échouer la lecture de sa note française. H83 et la ligne 60 de D06 conservent la copie entière, avis compris. H124 et la ligne 62 imposent de retirer le passage d'Alpha. Écrire la priorité dans H83 et H54 aussi. Essayer un échec de lecture avant tout rendu. T36 provoque l'échec de la mise en forme.
- **Retrait à établir, panne plus rapide.** Dans H5, Alpha existe encore et son en-tête dit qu'elle est interne. Une liste d'empreintes seule ne le dit pas. Faire échouer la lecture de Delta avant la réponse concernant Alpha, puis inverser les deux réponses. Exiger que la page traite les vérifications déjà nécessaires pour l'ancien contenu, même si le nouveau texte de Delta ne pourra pas être affiché. Une erreur sur le parent ne doit pas dispenser de lire l'en-tête modifié d'Alpha. Si la seule réponse manquante est celle d'Alpha, il reste une incertitude et le bandeau l'annonce.
- **Une inclusion disparaît de la nouvelle version du parent.** Garder Alpha deux fois dans l'ancienne Delta, dont une fois à travers une autre inclusion. La nouvelle Delta ne l'inclut plus, sa mise en forme échoue et le retrait d'Alpha est établi. Retirer les deux occurrences de l'ancienne page, leurs éventuels libellés dérivés et les enfants du passage supprimé. Vérifier le texte encore lisible, ses liens et ce que lit un lecteur d'écran. Garder les parties indépendantes. Si c'est Delta qui est retirée, masquer toute sa copie.
- **Image retirée.** H94 interdit au générateur de garder la copie après suppression d'une image. D06 ne compare pas dans le navigateur une image simplement liée. Pour une image affichée, son empreinte est comparée mais les marques de H124 visent les notes et dessins à en-tête. Dire ce qu'il reste de l'image ou du lien si le fichier manque dans une liste fraîche et que la mise en forme échoue. Cette suppression est distincte du remplacement au même chemin de la question 25.

Je donnerais à la page un ordre simple. Recenser les dépendances de **la page déjà affichée**. Établir les retraits à partir d'une liste fraîche et des lectures nécessaires, appliquer ceux qui sont certains dès qu'ils le sont, puis remplacer l'ensemble si la nouvelle page est prête. Une réponse tardive ne doit pas rétablir un passage enlevé. Sur liste gardée seulement, le détour par l'étape 4 bis reste obligatoire.

### 3.2. Une traduction arrive sans modifier aucun fichier déjà montré

Dans la [recette, états H et H4](../recette.md), Delta est déjà traduite. En H, elle inclut la deuxième partie d'Alpha en français au titre de H93. En H4, seule la traduction d'Alpha arrive. Le texte de Delta et le français d'Alpha ont les mêmes empreintes. D06 demande de résoudre à nouveau les liens, mais ne dit pas clairement de refaire **le choix de langue des inclusions** dont la traduction manquait. L'étape 4 pourrait donc afficher « identique ».

Ajouter à T36 le passage de H à H4 **avant** de régénérer les copies. Attendre la deuxième partie anglaise, une vérification de H102 et le canari anglais. Refaire le test avec une inclusion indirecte. Enregistrer le chemin anglais candidat ou le déduire du chemin français, y compris quand il était absent. Vérifier aussi l'arrivée d'une note incluse qui manquait. Une nouvelle cible présente dans la liste doit encore passer le garde-fou.

Distinguer ensuite trois cas dans [D08](../decisions/D08-anglais.md), H93 et D06. Traduction absente avec français public, traduction présente mais invalide, français retiré. H7 déclare la mauvaise langue. T36 exige le message de non-publication pour cette inclusion. Inscrire ce cas à côté des autres dans H93. Pour une **page anglaise principale**, demander la même vérification de la langue au navigateur à l'état H3 et au sommaire. H110 et D06, lignes 61 et 64, traitent le français et l'identifiant. Un fichier anglais devenu `langue: fr` peut encore satisfaire le seul garde-fou de publication.

### 3.3. Ce que signifie « terme pour terme »

D06 énumère le chemin **et** l'identifiant des sources à en-tête, le résultat de la résolution de chaque lien et les marques par passage. D05, ligne 45, énumère surtout les identifiants des sources à en-tête et les chemins des fichiers sans en-tête. Le chemin actuel d'une source dans le catalogue général ne dit pas où cette source était lors de la copie. Le passage inclus peut venir d'une note hors périmètre.

Je définirais une liste commune limitée aux sources, avec rôle, chemin du jour de la copie, identifiant éventuel, empreinte et relation entre traduction et source. La séparer des résultats de résolution, des marques par occurrence et de la liste des fichiers effectivement servis. Conserver les liens vers un fichier séparément des liens vers une autre copie dont H115 accepte la disparition. Comparer les sources du registre à celles de la page, puis vérifier que chaque marque se rattache à une source et chaque fichier servi à un usage. Étendre T26 à une page et une ligne de registre qui oublient **ensemble** Alpha, alors que le passage est toujours marqué. L'égalité des deux listes ne suffit pas à voir cet oubli commun. Si une ancienne page ne fournit aucune marque exploitable, exiger sa régénération avant de la déclarer admissible.

### 3.4. Deux langues et un fichier partagé

Pour H121, j'ai ramené chaque langue à cinq situations utiles à la décision. Elle est absente, refaite obligatoirement, candidate sans autre langue déclarée, candidate qui désigne la bonne adresse ou candidate qui en désigne une autre. J'ai testé les quatre plans possibles pour chacun des 25 couples. J'ai aussi repris les 32 cas du sixième rapport selon l'état précédent, soit 4, 6, 6 et 16 cas. Dans les deux ordres, la seule égalité des 25 couples est celle où chaque candidate ignore l'autre. Aucune égalité dans les 32 cas issus des états conformes. La cinquième situation de T36 répond bien au rapport.

Je retrouve le résultat de décision. Je n'ai pas pu reconstituer les décomptes **225 et 49** à partir de la seule indication de ces totaux. Donner les domaines de l'énumération et la condition qui en sélectionne 49, ou joindre son programme. Pour H115, T11 emploie bien les états B14 et B15. La réécriture par Iota du fichier partagé permet de garder trois copies. Sans Iota, cinq suppressions sur quinze excèdent bien le quart. D04, étape 4, devrait reprendre la précision « déjà intact ou réécrit dans cette passe » de D05.

## 4. Suivi des 19 remarques du sixième rapport

Numérotation du [tableau de suivi](README.md). Les six réponses du [journal](../elicitation/journal.md), entrées 3 et 4, sont inchangées. L'entrée 13 distingue les avis des choix à faire. Les cas de retrait concernent surtout Q1 et Q2, ceux du navigateur Q3. Je n'ai trouvé aucune nouvelle décision du porteur du projet sur Q4 à Q6 ou sur les questions 24 à 26.

| N° | Correction retrouvée | Verdict et portée |
| ---: | --- | --- |
| 1 | H122, D04, moyens Git, mise en place, T42 | L'ancienne sauvegarde est préservée. La reprise du travail courant reste à corriger selon 1.1. |
| 2 | H122, limite de la mise en place, T42 | Limite annoncée. Le contrôle préalable manque des fichiers, voir 1.2. |
| 3 | H106, D04 pas 5, T33 et T42 | Ordre inversé et retrait de Thêta couvert. Ajouter la création suivie du retrait de 1.4. |
| 4 | H106, fiches [15](../analyse/qqoqcp/15.md) et [19](../analyse/qqoqcp/19.md), T33, croquis 05 ligne 13 | Couvre le changement avant le contrôle. Les scénarios gardent leur cas nominal. Il reste l'intervalle de 1.3. |
| 5 | H123, H120, question 26, lot 7, T39 et T41 | L'aller-retour est traité pour les deux branches. Garder la condition d'envoi décrite en 2.4. |
| 6 | H120, D04, [scénario 13](../analyse/scenarios/13-reprendre-apres-un-echec.md) et [fiche 13](../analyse/qqoqcp/13.md), T41 | La reprise distingue les notes acquises. La fraîcheur des données de fabrication reste à garantir, voir 2.1. |
| 7 | H87 et H123, T39 | La consigne de réécriture manuelle est présente. Son efficacité dépend de l'identité réellement différente du nouveau sommet. |
| 8 | H116, D04, T37 et T39 | La descendance stricte est écrite. La subordonner à la preuve du départ partout, voir 2.3. |
| 9 | D04 pas a à f, option écartée, T37 | Choix défendable. La proposition issue d'une lecture ancienne a bien été arrêtée. Préciser le cas sans ligne et la relecture après acceptation. |
| 10 | H119, T40, croquis 05, [lot 0](../lots.md) | La preuve par tentative est prévue. Compléter l'ordre d'installation et l'essai avant l'annonce, voir 2.2 et 2.3. |
| 11 | H121 et T36, cinquième situation | Le départage est cohérent. Il manque le détail de l'énumération annoncée, voir 3.4. |
| 12 | H115, D05, D06, T26, [objets](../analyse/objets.md), croquis 05 ligne 5 | L'oubli du seul registre est traité. Définir les champs communs et essayer un oubli des deux côtés, voir 3.3. |
| 13 | H124, D06, D08, T36, objets | La source française de la traduction incluse est présente. Continuer les vérifications malgré une panne et observer l'arrivée d'une traduction, voir 3.1 et 3.2. |
| 14 | H115, D05, T11, B14 et B15 | Correction effective au niveau du plan. Préciser D04 étape 4. |
| 15 | H95, H116, D04, T37 et T39 | Une première passe et deux reprises au total. Ajouter un essai mêlant les causes, avec une fermeture, puis un changement des notes, puis un refus. |
| 16 | H113, H120, D04 étape 3, T41, croquis 05 ligne 7 | L'erreur sur les notes passe bien avant le succès d'un site sans périmètre. Corriger le raccourci de la ligne 56 de D04. |
| 17 | Croquis 05 lignes 3 et 6, exemples B et N, scénario 13 étape 5 | Les trois issues sont distinguées. Après une avance concurrente, « il porte les copies d'avant cette commande » reste incertain. S'en tenir aux envois confirmés de cette commande. |
| 18 | Croquis 05 ligne 5, H7 et T36 | Le motif de suppression est écrit. Préciser la règle de langue de l'inclusion en 3.2. |
| 19 | [Contrôles](../analyse/controles.md), mise en place et quatre programmes de contrôle | Les neuf cas sont repris. Sept variantes supplémentaires passent encore la cible complète, voir 5. |

## 5. Contrôles et rendu du Markdown

Sur copie isolée, `make -C docs controle` et `make -C docs/fr/lecteur controle` passent. Les sorties régénérées sont identiques. Je retrouve 124 hypothèses, 12 décisions, 22 scénarios, 64 essais, 98 altérations refusées comme attendu, 28 nombres sans écart. J'ai aussi rejoué le [modèle indépendant du quatrième rapport](rapport-codex-quatrieme.md) pour les sept lignes de D04. Il confirme les 28 nombres dans son domaine, qui ne comprend ni lecture en retard ni client interrompu.

Les neuf altérations précédentes sont bien détectées par les contrôles concernés. L'espace insécable précédant la première ligne de données est refusée par `verifier`. `ordres` seul accepte cette variante, dont les nombres restent lisibles. J'ai ensuite soumis huit variantes séparées à la cible complète. Voici **les sept qui obtiennent le code 0**. Elles ne représentent pas sept défauts indépendants.

| Fichier | Modification à faire sur une copie d'essai | Résultat observé |
| --- | --- | --- |
| `lots.md` | Dans le lot 7, remplacer `T42` par `![T42](analyse/croquis/01-copie-froide.svg)`. | Le contrôle attribue toujours T42 au lot. Le rendu affiche le dessin 01. Le numéro existe dans le texte alternatif. |
| `recette.md` | Remplacer « Quand » de T42 par `![lot 7](analyse/croquis/01-copie-froide.svg)`. | Le contrôle retrouve le lot dans l'alternative. L'image ne contient pas cette indication. |
| `recette.md` | Ajouter `[Lots](lots.md%23lots-de-r%C3%A9alisation)`. | Le programme valide une ancre du fichier des lots. Le HTML garde `%23`. L'objet `URL` de Node donne un fragment vide et un chemin qui ne correspond à aucun fichier du dépôt. |
| `recette.md` | Ajouter `[Les lots](lots.md/)`. | La résolution locale efface la barre finale et valide un fichier ordinaire comme un répertoire. |
| `recette.md` | Ajouter une ligne vide, puis une citation commençant par `> ` et contenant la ligne brute `T42` de cinq cellules, avec « Double », « Une fois, au lot 7 », « Programme », « H122 ». | Le HTML contient un paragraphe de citation avec ses barres. La seconde ligne écrite pour T42 échappe au repérage des lignes égarées. |
| `recette.md` | Ajouter `- [x] Essai terminé`. | Le lecteur local affiche les crochets et le x. La [spécification GitHub Flavored Markdown](https://github.github.com/gfm/#task-list-items-extension-) prévoit une case cochée. C'est un écart de rendu sans conséquence pour un essai ordinaire. |
| `recette.md` | Remplacer « Quand » de T42 par `$\phantom{\text{lot 7}}$`. | Le lecteur local livre le texte brut et retrouve le lot. GitHub [interprète les dollars simples](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/writing-mathematical-expressions) avec MathJax, qui [connaît la commande de masquage](https://docs.mathjax.org/en/latest/input/tex/macros/index.html). L'effet dans cette cellule précise reste à constater sur GitHub. |

Pour reproduire exactement la citation, le paragraphe ajouté était le suivant.

```markdown
> | T42 | Double | Une fois, au lot 7 | Programme | H122 |
```

La huitième variante remplaçait le début du titre de D06 par `# ![D06](../analyse/croquis/01-copie-froide.svg) : D04 :`. Le vérificateur seul l'accepte. La cible complète échoue ensuite parce que les cas 76 et 89 ne trouvent plus le titre attendu pour fabriquer leur altération. Le diagnostic ne porte pas sur le numéro fourni par l'image.

**Améliorations proposées**

1. Dans [`lecture.py`](../../scripts/lecture.py), lignes 109 à 143, distinguer le texte des cellules, les alternatives des images et les destinations des liens. Garder les alternatives dans le contrôle d'accessibilité. Pour les numéros, les titres et les affectations aux lots, exiger du texte lisible sans l'image. Une grammaire simple pour les quelques colonnes normées évite de devoir reproduire chaque extension de GitHub.
2. Séparer chemin, requête et fragment **avant** de décoder les composants. Conserver la barre finale jusqu'au contrôle du type de cible. Appliquer le même traitement aux images et aux définitions de liens. Voir [`verifier.py`](../../scripts/verifier.py), lignes 332 à 347, et le comportement du [fragment d'une adresse](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Fragment).
3. Rechercher une ligne de tableau égarée aussi dans les paragraphes de citations et de listes. Pour les cas faussés de [`eprouver_verifier.py`](../../scripts/eprouver_verifier.py), distinguer un diagnostic attendu d'un exemple que le programme n'a pas réussi à préparer. Garder la vérification des cellules brutes pour les nombres de [`ordres_de_passage.py`](../../scripts/ordres_de_passage.py).
4. Limiter les règles les plus strictes aux identifiants, aux séparateurs et aux colonnes que les programmes interprètent. Tester aussi des exemples **à accepter**, dont une espace typographique dans la prose française et une lettre grecque dans un bloc de code. Un contrôle plus ciblé permettrait de les employer sans relâcher la vérification de T42.

## Annexe. Rejouer les cas Git

Exécuter le bloc avec Python 3 et Git 2.53.0, sans désactiver les assertions. Il crée ses dépôts dans un répertoire temporaire, limite Git aux échanges locaux et fixe les dates pour rejouer l'égalité d'enregistrements. Les noms et les contenus sont fictifs. L'attente avant l'annonce simule le client survivant, la seconde attente se place côté serveur après négociation. La dernière expérience remplace les réponses de lecture des notes par J. Aucun fichier du projet n'est nécessaire.

```python
from pathlib import Path
from subprocess import run, Popen, PIPE
from tempfile import TemporaryDirectory
from time import sleep
import os

with TemporaryDirectory() as dossier:
    d = Path(dossier).resolve()
    env = dict(PATH=os.environ["PATH"], HOME=str(d), GIT_CONFIG_NOSYSTEM="1",
               GIT_ALLOW_PROTOCOL="file", GIT_AUTHOR_NAME="Essai", GIT_COMMITTER_NAME="Essai",
               GIT_AUTHOR_EMAIL="essai@example.invalid", GIT_COMMITTER_EMAIL="essai@example.invalid",
               GIT_AUTHOR_DATE="2026-12-21T09:00:00Z", GIT_COMMITTER_DATE="2026-12-21T09:00:00Z",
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

    for mode in ("ordinaire", "index", "renommage"):
        init(mode)
        e("article", "sauvegarde")
        git("stash", "push", "-m", "avant")
        avant = git("rev-parse", "refs/stash")
        if mode == "renommage":
            autre = d / "autre"
            git("clone", "-q", site, autre)
            (autre / "build").mkdir()
            git("-C", autre, "mv", "ancien", "build/autre")
            git("-C", autre, "commit", "-qm", "déplacement")
            git("-C", autre, "push", "-q")
            e("build/autre", "brouillon")
            git("fetch", "-q")
            def detecte(*opts):
                liste = git("diff", *opts, "--name-only", "--diff-filter=A", "HEAD...@{upstream}")
                return git("check-ignore", "--stdin", texte=liste, ok=False).stdout.strip()
            assert not detecte() and detecte("--no-renames") == "build/autre"
        else:
            vers(enfant(a, "fermeture"))
        e("modele", "local")
        git("add", "modele")
        git("commit", "-qm", "modèle")
        e("article", "B")
        git("add", "article")
        e("article", "A")
        e("neuf", "préparé")
        git("add", "neuf")
        e("neuf", "hors index")
        e("note/build/copie", "Lambda")
        jeter()
        assert git("show", ":article") == "B" and not (repo / "note/build/copie").exists()
        opts = [] if mode == "ordinaire" else ["-c", "stash.index=true"]
        git(*opts, "pull", "--rebase", "--autostash")
        assert git("stash", "list", "--format=%H") == avant
        assert git("show", ":article") == ("A" if not opts else "B")
        assert (repo / "article").read_text().strip() == "A"
        assert git("show", ":neuf") == ("hors index" if not opts else "préparé")
        if mode == "renommage":
            assert (repo / "build/autre").read_text().strip() == "exemple"
        print(mode, git("show", ":article"), "A", repr(git("status", "--short")))

    for mode in ("branche", "interruption"):
        init(mode)
        git("branch", "autre")
        e("article", "article personnel")
        git("add", "article")
        e("note/lambda", "Lambda")
        env["GIT_INDEX_FILE"] = str(d / ("index-" + mode))
        git("read-tree", a)
        git("add", "note")
        b = enfant(a, "publication", git("write-tree"))
        del env["GIT_INDEX_FILE"]
        vers(b)
        assert git("symbolic-ref", "HEAD") == ref and git("rev-parse", "HEAD") == a
        git("reset", "-q", b, "--", "note", "sitemap.xml")
        if mode == "branche":
            git("switch", "-q", "autre")
            git("update-ref", ref, b, a)
            assert git("rev-parse", "main") == b and git("symbolic-ref", "--short", "HEAD") == "autre"
            assert "note/lambda" in git("diff", "--cached", "--name-only")
            print("main avancée, autre active, Lambda préparée")
        else:
            git("commit", "-qm", "article")
            c = enfant(b, "retrait", git("rev-parse", a + "^{tree}"))
            vers(c)
            assert not git("-C", site, "ls-tree", "main", "note/lambda")
            assert git("push", "-q", "origin", "main", ok=False).returncode
            jeter()
            git("pull", "--rebase", "--autostash")
            assert git("show", "HEAD:note/lambda") == "Lambda"
            git("push", "-q", "origin", "main")
            assert git("-C", site, "show", "main:note/lambda") == "Lambda"
            print("Lambda revenue après reprise et envoi manuel")

    for variante in ("identique", "neuve", "controle"):
        init("tard-" + variante)
        # Un commit local sans changement, jamais envoyé. La date est fixée.
        reserve = d / ("reserve-" + variante)
        git("clone", "-q", site, reserve)
        l = enfant(a, "fermeture")
        git("update-ref", ref, l, a)
        e("note/lambda", "Lambda")
        git("add", "note")
        x = enfant(l, "copies", git("write-tree"))
        dossier = repo / "controles"
        dossier.mkdir()
        depart = dossier / "pre-push"
        depart.write_text(f'#!/bin/sh\nread src obj dest old\necho "$old" > preuve\ntest "$old" = "{a}"\n')
        depart.chmod(0o755)
        assert os.access(depart, os.X_OK)
        attente = repo / "attendre"
        attente.write_text("""#!/bin/sh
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
        attente.chmod(0o755)
        proc = Popen(["git", "-c", "core.hooksPath=" + str(dossier), "push",
                      "--receive-pack=" + str(attente), "-q", "origin", x + ":" + ref],
                     cwd=repo, env=env, stdout=PIPE, stderr=PIPE)
        try:
            for i in range(500):
                if (repo / "en_attente").exists():
                    break
                sleep(0.01)
            else:
                raise TimeoutError("envoi non lancé")
            if variante != "controle":
                depart.rename(dossier / "absent")
            assert git("ls-remote", site, ref).split()[0] == a
            assert not (repo / "preuve").exists()
            msg = "fermeture" + (" " + os.urandom(16).hex() if variante == "neuve" else "")
            f = git("-C", reserve, "commit-tree", a + "^{tree}", "-p", a, "-m", msg)
            assert (f == l) == (variante != "neuve")
            verification = reserve / ".git/hooks/pre-push"
            verification.write_text(f'#!/bin/sh\nread src obj dest old\ntest "$old" = "{a}"\n')
            verification.chmod(0o755)
            git("-C", reserve, "push", "-q", "origin", f + ":" + ref)
            assert git("ls-remote", site, ref).split()[0] == f
            assert not git("-C", site, "ls-tree", "main", "note/lambda")
        finally:
            (repo / "libre").touch()
            sortie, erreurs = proc.communicate(timeout=10)
        accepte = proc.returncode == 0
        assert accepte == (variante == "identique"), erreurs
        assert git("ls-remote", site, ref).split()[0] == (x if accepte else f)
        assert bool(git("-C", site, "ls-tree", "main", "note/lambda")) == accepte
        print("avant annonce", variante, "F identique au parent local", f == l, "X accepté", accepte)

    for fermer in (False, True):
        init("preuve-" + str(fermer))
        # La commande a noté a. Un enregistrement de l'auteur arrive sur la branche.
        b = enfant(a, "article")
        vers(b)
        x = enfant(b, "copies")
        dossier = repo / "controles"
        dossier.mkdir()
        depart = dossier / "pre-push"
        depart.write_text("#!/bin/sh\nexit 1\n")
        depart.chmod(0o755)
        assert os.access(depart, os.X_OK)
        depart.rename(dossier / "absent")
        crochet = site / "hooks/pre-receive"
        crochet.write_text(f"""#!/bin/sh
read old new ref
test "$new" = "{x}" || exit 0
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
        proc = Popen(["git", "-c", "core.hooksPath=" + str(dossier),
                      "push", "-q", "origin", x + ":" + ref],
                     cwd=repo, env=env, stdout=PIPE, stderr=PIPE)
        try:
            for i in range(500):
                if (site / "base").exists() and (site / "base").read_text().strip() == b:
                    break
                sleep(0.01)
            else:
                raise TimeoutError("envoi non reçu")
            assert git("ls-remote", site, ref).split()[0] == b
            git("merge-base", "--is-ancestor", a, b)
            assert git("merge-base", "--is-ancestor", x, b, ok=False).returncode == 1
            if fermer:
                f = enfant(b, "fermeture")
                assert f == enfant(b, "fermeture")
                vers(f)
                assert git("ls-remote", site, ref).split()[0] == f
        finally:
            (site / "libre").touch()
            proc.communicate(timeout=10)
        assert (proc.returncode != 0) == fermer
        assert git("ls-remote", site, ref).split()[0] == (f if fermer else x)
        print("sans preuve, départ réel B, fermeture", fermer, "envoi accepté", not fermer)

    init("lecture")
    notes = d / "public.git"
    git("init", "--bare", "-q", "-b", "main", notes)

    def publication(nom, contenu):
        blob = git("hash-object", "-w", "--stdin", texte=contenu)
        arbre = git("mktree", texte=f"100644 blob {blob}\tcours.md\n")
        return git("commit-tree", arbre, "-m", nom + " " + os.urandom(16).hex())

    j = publication("J", "Lambda")
    j2 = publication("J2", "retirée")
    git("push", "-q", notes, j + ":" + ref)
    e("note/lambda", "Lambda")
    git("add", "note")
    arbre_j = git("write-tree")
    s1 = enfant(a, "avec Lambda", arbre_j)
    vers(s1)
    git("push", "-q", "--force-with-lease=" + ref + ":" + j, notes, j2 + ":" + ref)
    s2 = enfant(s1, "sans Lambda", git("rev-parse", a + "^{tree}"))
    vers(s2)
    assert not git("-C", site, "ls-tree", "main", "note/lambda")
    # Seules les réponses de lecture des notes sont simulées.
    lire3, lire7, lire7bis = j, j, j
    assert git("show", lire3 + ":cours.md") == "Lambda"
    s3 = enfant(s2, "reprise", arbre_j)
    assert lire3 == lire7 and git("ls-remote", site, ref).split()[0] == s2
    depart = repo / ".git/hooks/pre-push"
    depart.write_text(f'#!/bin/sh\nread src obj dest old\ntest "$old" = "{s2}"\n')
    depart.chmod(0o755)
    vers(s3)
    assert lire7bis == lire3 and git("ls-remote", notes, ref).split()[0] == j2
    assert git("-C", site, "show", "main:note/lambda") == "Lambda"
    print("lectures simulées J, J, J, notes à J2, site revenu à Lambda")
```
