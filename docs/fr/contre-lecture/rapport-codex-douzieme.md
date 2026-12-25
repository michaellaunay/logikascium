---
titre: "CF Douzième contre-lecture de Codex"
type: contre-lecture
statut: brouillon
auteurs:
  - "Codex (agent contre-lecteur)"
langue: fr
date_creation: 2026-12-25
date_modification: 2026-12-25
metadata_verifiees: false
---
# Douzième contre-lecture des copies froides

Le 25 décembre 2026. Relecture de `e89e0c6` puis de `d763f8e`, sur `spec/copies-froides`, depuis le onzième rapport `46bc176`. Je réponds aux deux [demandes de contre-lecture](../mise-en-place.md#L588) qui portent sur les entrées 22 et 23. Les numéros de ligne désignent la seconde révision. Q31 à Q35 désignent les réponses du journal. Les questions du besoin ont une autre numérotation.

## Avis

**Je poursuivrais les essais sur dépôts jetables. Je ne donnerais pas encore le feu vert aux commandes sur les dépôts de travail.** Les cinq réponses sont transcrites fidèlement. Deux assurances importantes dépassent ce que permettent de conclure les essais.

| Priorité | Constat | Décision proposée |
| --- | --- | --- |
| Bloquant avant de confier la reprise à l'auteur | La séquence de `JETER=1` peut effacer un dépôt Git local entier, historique compris, puis réussir ses deux vérifications | Examiner les chemins avant la première écriture et étendre T42 |
| Bloquant pour la promesse de retrait | Après le retour d'une publication ancienne, la traduction d'une autre note peut faire refaire une copie retirée. Deux postes peuvent aussi annuler un retrait sans aucune lecture en retard | Corriger T41 et préciser avec l'auteur ce qu'il accepte au-delà de Q33 |
| À trancher avant de proposer un premier brouillon aux moteurs | Un simple changement de statut peut laisser la publication automatique active | Poser la question 29 sur ce cas précis. Distinguer une autorisation antérieure d'un forçage volontaire |
| À corriger avant les lots concernés | T1 exige 473 fichiers sur un dépôt qui en a 715. D04 donne deux résultats incompatibles pour la collision qui existe déjà dans les deux langues. T27 confond deux codes de sortie | Fixer les résultats attendus avant de les programmer |

Les expériences portent sur Git 2.53.0, GNU Make 4.4.1, le vérificateur de la spécification et des copies isolées de deux parties de l'outillage. Le générateur des copies reste à réaliser. Quand j'indique ce que le générateur produirait, c'est une déduction des règles écrites. Aucun essai de publication chez GitHub, de traduction ou de déploiement du site. Aucun appel de la chaîne du coffre. Je n'ai ouvert aucune note du coffre.

## 1. Les cinq réponses

J'ai comparé les mots entre guillemets, le lien, le jour écrit avant la citation et les rattachements des [lignes 747 à 751 et 799 à 803 du journal](../elicitation/journal.md#L747) aux [hypothèses](../elicitation/hypotheses.md). **Huit citations sur huit sont exactes et datées du 24 décembre.** Pour H01 et H107, il faut prendre le dernier jour qui précède la citation. Le programme de l'annexe fait cette comparaison sans appeler le vérificateur.

| Réponse et question du besoin | Citations vérifiées | Ce que je retiens |
| --- | --- | --- |
| Q31, question 21 | H107, ligne 207 | La modification annoncée existe bien. La prise du même verrou par les futures commandes des copies reste à construire et à éprouver. |
| Q32, question 24 | H112, ligne 219 | Vous décrivez votre usage de Git. Vous ne donnez ni un nombre de postes ni une garantie d'exclusion mutuelle. La [mise en place, ligne 743](../mise-en-place.md#L743) affirme que vous publiez de plusieurs postes, l'un après l'autre. Le présenter comme une hypothèse. La question 46 porte sur la fraîcheur au départ et laisse de côté deux publications qui se chevauchent. |
| Q33, question 26 | H114, H120, H123, lignes 221, 227 et 230 | Laisser au coffre le sort d'un envoi des notes sans réponse est une lecture défendable. Vous acceptez un décalage temporaire. Une copie refaite après retrait et confirmée comme à jour jusqu'à une nouvelle publication mérite une mention explicite. La durée dépend du prochain geste de l'auteur. |
| Q34, question 27 | H122, ligne 229 | Le choix « a » justifie le replacement. « Je gérerai les conflits/merge » ne précise ni qui tape la commande ni si un second exemplaire est exclu. La question 47 expose correctement les deux déductions. Une fusion occasionnelle y reste permise. |
| Q35, question 28 | H01 et H126, lignes 31 et 238 | Vous définissez le brouillon par son statut et demandez un geste volontaire hors du dossier. Les questions 29 et 48 séparent utilement le geste et la visibilité. Le fait de proposer ces pages aux moteurs comme les autres et de limiter le signalement à la fiche reste à confirmer. |

**Une citation ne vaut pas accord sur toute une hypothèse.** Le [tableau de l'entrée 22](../elicitation/journal.md#L710) recense des citations. Q24 concerne la fourniture par le coffre d'une liste publique. Elle ne tranche ni la recherche par nom de H16 ni le contenu du registre local de H80. Q21 écarte le blocage en cas de collision selon l'analyse, sans choisir le tri de H137 ni répondre aux autres cas de H11. De même, Q32 ne tranche pas le nombre de postes. Conserver ces liens et indiquer sous chaque réponse la clause réellement décidée et la question qui reste. Les questions 39, 45 et 46 en couvrent une partie.

### Ce que fait le coffre

- **C54 confirmé.** Le `Makefile`, lignes 125 à 130, lance deux programmes qui prennent le tour avant le travail, dans `scripts/publier.sh`, lignes 94 à 101, et `scripts/traduire.sh`, lignes 54 à 60. Le verrou existe sur le poste. Les copies ne sont pas encore raccordées.
- **C55 confirmé.** Dans `scripts/publier.sh`, lignes 151 à 190, les contrôles du travail local et des index puis le clonage local ne comparent pas la tête du coffre à celle de son dépôt distant. La lecture vers la ligne 311 concerne le dépôt public et ses traductions. L'envoi public de la ligne 403 est forcé. Un enregistrement local propre et non envoyé n'est donc pas exclu par cette règle. La [question 46](../elicitation/besoin.md#L131) devrait aussi préciser que Git contrôle la mise à jour demandée sur une branche précise. Il n'exige pas qu'une commande `pull` ait précédé chaque envoi.
- **C56 confirmé par appel isolé.** Dans `scripts/osia/publication.py`, lignes 39 à 51, deux en-têtes fictifs portant les mêmes marques de publication passent tous deux dans `cours/`, l'un actif, l'autre brouillon. Tous deux sont refusés sous `cours/brouillons/` et `cours/BROUILLONS/`. L'essai porte sur la fonction de sélection. Je n'ai pas invoqué `make publier`.

### Une note active qui repasse en brouillon

Une note de cours déjà publique conserve `confidentialite: publique` et `publication: [notes-publiques]`. L'auteur change uniquement `statut: actif` en `statut: brouillon`, puis publie pour un autre cours. Le filtre la sélectionne encore. D12, ligne 31, et la [question 28](../elicitation/besoin.md#L113) en déduisent que l'auteur l'a voulu. Le programme ne peut pas le savoir. La [ligne 62 des lots](../lots.md#L62) laisse la question 29 ouverte même à la mise en service.

**Question utile à poser** — Après ce seul changement de statut, les deux marques anciennes valent-elles encore autorisation explicite de publier et de faire indexer le brouillon ? Si oui, en faire un exemple de la règle. Sinon, demander au coffre une autorisation distincte pour ce statut, ou un arrêt qui nomme les brouillons à confirmer. D'ici à cet arbitrage, je recommande de contrôler le premier retour d'un tel fichier avant de lui ouvrir l'indexation. Aujourd'hui aucun fichier du relevé ne déclenche ce cas.

La définition du [glossaire, lignes 67 et 91](../analyse/glossaire.md#L67), D07 et D12 concordent sur le statut. Je n'ai pas trouvé dans la règle active de filtre supplémentaire qui refuserait la copie à cause du seul statut. La première formulation de H126 et le début de la question 1 sont périmés et suivis de la correction. Afficher la règle en vigueur en premier éviterait de programmer l'ancienne. La phrase de H140 qui s'appuie sur le mot « caché » de Q7 est fragile dans une discussion de mise en cache. Q35 suffit pour demander que le statut se voie.

**T5 doit aussi faire changer le statut.** Passer la française d'actif à brouillon en conservant sa traduction active et en retard, puis faire échouer la mise en forme de la française. H140 affiche le statut de la traduction, H115 peut conserver une copie antérieure marquée active si les autres conditions tiennent, et un extrait inclus n'emporte pas nécessairement la fiche. L'avis de retard ne donne pas le nouveau statut. Ajouter ces trois observations à la question 48. Si le statut de la source doit toujours être visible, l'écrire séparément sur la traduction et en tenir compte avant de garder une copie.

## 2. Reprise dans l'exemplaire de l'auteur

### Un dépôt entier disparaît malgré les deux vérifications

J'ai exécuté les commandes de [la décision technique, ligne 186](../decisions/README.md#L186) dans trois dépôts temporaires. À chaque fois le dépôt intérieur contenait un fichier unique déjà enregistré dans son propre historique. Le dépôt extérieur suivait les fichiers ordinaires `note/page` et `sitemap.xml`. J'ai remplacé l'un d'eux par le dépôt intérieur pour les deux derniers cas.

| Emplacement du dépôt intérieur | Après le nettoyage | Après `checkout-index -f` | Ce que voit le contrôle final |
| --- | --- | --- | --- |
| `note/autre`, chemin neuf | Présent | Présent | Le chemin est signalé, comme le prévoit T42 |
| `note/page`, fichier suivi devenu dossier | Présent | Fichier personnel et dossier `.git` supprimés | Aucun écart |
| `sitemap.xml`, même changement de nature | Présent | Fichier personnel et dossier `.git` supprimés | Aucun écart |

La perte a lieu pendant la remise en place forcée du fichier suivi. La dernière vérification constate exactement l'état attendu du dépôt extérieur. L'assertion de [T42, ligne 154](../recette.md#L154) sur le dépôt Git dans la zone ne tient donc que pour certains emplacements. L'expérience ne démontre aucune écriture hors de la zone.

**Correction proposée.** Avant même de déplacer ce qui est préparé dans l'index, parcourir la zone et les chemins que les fichiers suivis vont remplacer, y compris les éléments ignorés. Refuser un dépôt imbriqué, y compris un fichier `.git` de dossier de travail lié, un changement fichier vers dossier non identifié comme produit par le générateur ou une inspection impossible. Nommer le chemin. Pour les trois variantes de T42, vérifier le refus avant toute modification, les données du dépôt intérieur, son dernier enregistrement et l'index extérieur. Garder les contrôles après écriture.

### Une fusion peut être en cours sans conflit visible

La disparition de `make copies FUSIONNER=` comme commande à lancer est cohérente. Ses occurrences dans les versions précédentes, les questions rappelées et les options écartées ont un sens historique. Un replacement en conflit détache normalement la tête et remplit les entrées non fusionnées. Ce cas de T42 est couvert.

En revanche, après `git merge --no-ff --no-commit branche`, le dépôt d'essai est sur `main`, à jour de la branche servie, `git ls-files -u` est vide et `MERGE_HEAD` existe. Seul un fichier d'aide hors de la zone est préparé. Le pas 2 de [D04, ligne 200](../decisions/D04-mise-a-jour-a-la-publication.md#L200) ne refuse pas cet état. La commande pourrait déplacer la branche sous une fusion en cours. Même intervalle après résolution et préparation du dernier conflit, avant de terminer la fusion.

Refuser l'envoi et le nettoyage pendant une opération Git inachevée, même si les conflits sont réglés. Tester la fusion ouverte et le conflit tout juste résolu. Une fusion déjà achevée qui reprend la zone d'un de ses parents passe correctement la comparaison prévue ligne 185. Dans mon exemple `git pull --rebase` ultérieur a réécrit cette fusion. Ne pas promettre la conservation de sa forme.

## 3. Ce que prouve l'envoi d'une publication

### T41 donne le même résultat à deux opérations différentes

Dans [T41, ligne 153](../recette.md#L153), un envoi forcé de J a déjà été reçu et retenu par le dépôt distant alors que la branche était à A. Entre-temps le retrait J2 réussit. J'ai retenu l'envoi au moyen de `pre-receive` sur un dépôt Git local et relevé la valeur de départ effectivement négociée. Les deux retraits ont les mêmes fichiers. Leurs noms d'enregistrement diffèrent.

| Quand on libère le premier envoi | Résultat observé | Résultat demandé par T41 |
| --- | --- | --- |
| J2 est distinct de A | Git refuse la mise à jour, code 1, ancienne valeur incorrecte. J2 reste en tête. | J revient |
| J2 est exactement A | Le premier envoi réussit, code 0. J revient avec Lambda. | J revient |

La [mise en place, ligne 744](../mise-en-place.md#L744) fait déjà la distinction. Corriger le premier résultat de T41. Pour rejouer une réussite après J2 distinct, retenir le client **avant** la négociation, sur un autre poste par exemple. C'est un troisième cas. Le verrou local vise précisément à empêcher ce dernier sur un poste. Dans mon essai le client reste vivant pour recueillir le résultat. Je ne simule ni sa mort ni le comportement du serveur de GitHub après une coupure.

### Un poste, puis une traduction ordinaire

1. Reprendre le second cas de T41, avec un poste qui a reçu A comme dernier état accepté après le retrait. Le dépôt public revient à J. Une commande des copies lancée seule refuse J, conformément à H125. Jusqu'ici la protection tient.
2. Avant de republier le coffre, lancer la traduction d'un **autre** cours qui a réellement besoin d'une traduction. Le programme `scripts/traduire.sh`, lignes 62 à 64 et 90 à 111, clone le dépôt public, ajoute ce qui a changé sous `locale` et envoie un nouvel enregistrement. L'annexe reproduit cet enchaînement Git avec un fichier témoin. L'envoi ordinaire réussit et la branche contient toujours le texte de Lambda.
3. D'après [D04, étapes 2 et 3 et ligne 55](../decisions/D04-mise-a-jour-a-la-publication.md#L38), H125 et la mise en place, la chaîne transmet maintenant le nom de cet enregistrement accepté. La mise à jour le prend pour acquis. Les relectures les plus fraîches donnent ce même nom. Si le reste réussit, la copie de Lambda est fabriquée et le constat peut réussir.

La [ligne 120 de D04](../decisions/D04-mise-a-jour-a-la-publication.md#L120) assure qu'aucune copie n'en est refaite. Cela tient si la seule suite est une reprise des copies puis une reconstruction depuis le coffre. T41 ne passe pas par la traduction. Il documente bien le cas **inverse** du retrait accepté sans réponse, avec une ancienne copie restée en ligne ou la création d'une copie manquante sur lecture en retard.

**Proposition.** Réserver à la reconstruction depuis le coffre le droit de rétablir une base française inconnue. Avant de prendre pour acquis l'envoi d'une traduction, vérifier que les chemins hors `locale/` du point de départ sont ceux de la dernière publication française reconnue. À défaut, demander une publication depuis un coffre à jour. Si l'auteur préfère accepter cette conséquence, la nommer et la jouer jusqu'au retour effectif du retrait. Cette décision n'oblige pas à rétablir les quatre demandes écartées par Q33.

### Deux postes, tous deux à jour au départ

Le cas d'un poste **déjà** en retard est bien exposé à la question 46. La [ligne 185 de D04](../decisions/D04-mise-a-jour-a-la-publication.md#L185) étudie aussi la lecture en retard de la branche. Voici une autre exécution, sans aucune réponse périmée.

1. A est strictement à jour du coffre distant. Il construit une publication qui contient Lambda et n'a pas encore ouvert la négociation de son envoi.
2. B retire Lambda, envoie son coffre, publie le retrait, puis termine la mise à jour du site.
3. A négocie ensuite l'envoi forcé du résultat déjà construit. Git l'accepte. L'annexe vérifie que le coffre distant ne contient plus Lambda et que le dépôt public la contient de nouveau. La commande de A reçoit ce dernier nom comme état acquis. Elle peut refaire la copie puis constater un accord complet.

La [mise en place](../mise-en-place.md#L744) cite l'ordre des envois forcés. La garantie prêtée à l'usage de Git ne suffit pas à l'empêcher. Les deux postes auraient passé le contrôle proposé à la question 46 au départ. C'est en amont du modèle des 50 nombres, et T41 ne le joue pas. Le cas est exclu **si l'auteur garantit lui-même la fin de chaque publication avant d'en commencer une autre**, en incluant traductions et copies. Le formuler ainsi. Sinon, proposer séparément une vérification du coffre au moment de publier et une condition sur la référence publique observée avant construction, ou une sérialisation des publications. Un contrôle au départ seul ne ferme pas l'intervalle.

### Mémoire du poste et reprise

- [D04, lignes 128 à 149](../decisions/D04-mise-a-jour-a-la-publication.md#L128), T41 et T43 couvrent le premier envoi, le refus explicite, l'arrêt entre l'envoi et la transmission du nom et la mémoire perdue. Je n'ai trouvé dans le parcours ordinaire aucune lecture seule qui doive écrire l'état acquis du dépôt public. L'envoi d'une traduction est précisément une autre façon **autorisée** de le faire. Une traduction sans changement sort avant l'envoi et ne peut pas servir de reprise.
- H125 ne fournit pas d'ordre chronologique des contenus français. Le retour à un nom ancien est possible depuis Q33. Tester aussi A reçu une seconde fois après une publication intermédiaire, avec et sans changement d'un fichier de traduction. La phrase qui dit que la publication d'un autre poste est toujours détectée devrait être conditionnée à un nom différent. La branche peut être identique.
- Le passage d'une branche du site à un état sans lien de descendance est traité par `ADMETTRE=ACQUIS..LU`. Un retour exact à un ancêtre du site ne s'admet pas. C'est cohérent avec l'interdiction de H123 maintenue pour le site. Si l'auteur fait tout de même un tel retour, préciser la récupération depuis le dernier état admis avec un nouvel enregistrement qui restaure le contenu voulu. Ne pas conseiller d'effacer la mémoire pour forcer le passage.
- Les mentions de jeton, de liste et de contrôle de départ restent nécessaires **pour le site**. Je n'ai pas trouvé d'étape active qui exige encore du coffre le jeton ou le suivi retirés par Q33. Les formulations initiales de H114, H120, H123 et les anciennes options ne doivent pas être reprises sans la colonne de décision.

## 4. Le tour et son héritage

Le fichier `scripts/tour.sh`, lignes 57 à 62 et 76 à 123, emploie `flock`, le descripteur 9, la variable `OSIA_TOUR_TENU` et une trace `.en-cours`. L'attente par défaut est de 600 secondes. Le nom et l'heure aident à diagnostiquer une interruption. La trace est effacée à la sortie normale, y compris sur une erreur annoncée, et conservée pour les signaux traités. Elle ne prouve aucun envoi.

| Essai sur une copie de `tour.sh`, attente réglée à zéro | Résultat |
| --- | --- |
| Appel direct d'un fils Bash | Le fils entre dans le tour du parent |
| Relais par Python, sous-processus par défaut | Le fils perd le descripteur et attend son propre parent. Le script sort avec 75. |
| Même relais vers une recette GNU Make | L'appelant de `make` reçoit 2. Le script de la recette a rendu 75. |
| Relais par Python avec `pass_fds=(9,)` | Le fils reconnaît le tour et réussit |
| Fils qui a réouvert 9 sur un autre fichier | Le fils croit tout de même tenir le verrou. Le test vérifie seulement que 9 est ouvert. |
| Chemin de verrou relatif, puis changement de dossier | Une trace du tour reste après la réussite. Le nettoyage cherche au mauvais endroit. |

[D04, ligne 153](../decisions/D04-mise-a-jour-a-la-publication.md#L153) et la [mise en place, ligne 739](../mise-en-place.md#L739) ont déjà identifié l'héritage vers Git. Le tester aussi **à l'entrée** du générateur depuis les deux programmes, avec le même chemin absolu, la variable transmise et le vrai descripteur du verrou. Comparer le fichier ouvert au chemin attendu et refuser un héritage incohérent. Vérifier qu'un fils encore vivant empêche un troisième processus d'entrer après la fin du parent. Réserver 75 au programme et demander à [T27](../recette.md#L139) une erreur de Make et le diagnostic précis. Je n'ai pas observé ces erreurs dans un raccordement réel, encore à écrire.

## 5. Relevé public et recette à actualiser

J'ai relu l'arbre et les en-têtes de la [publication du 24 décembre](https://github.com/michaellaunay/NotesPubliques/tree/4cc51466792ec65c285870beafa4bb0a1208bad3) dans un clone temporaire sans extraire les fichiers. J'ai refait les calculs depuis cet arbre. Il contient 778 fichiers, dont **715 Markdown**, 464 hors de `locale/`, présentation comprise, et 251 sous `locale/en/`. Aucun chemin sous un dossier `brouillons` et aucun en-tête au statut `brouillon`. Le constat C57 est confirmé pour cette révision.

| Périmètre | Fichiers | Statuts dans les en-têtes | Adresses distinctes |
| --- | ---: | --- | ---: |
| Français | 167 | 96 actifs, 57 à relire, 14 sans statut | 166 |
| Anglais | 151 | 94 actifs, 57 à relire | 150 |
| Ensemble | 318 | 318 identifiants distincts et non vides | 316 |

Les 151 notes françaises se répartissent en 92 cours et 59 projets, auxquels s'ajoutent 16 dessins à en-tête. Les 318 en-têtes ont les deux marques de publication. Les 151 traductions déclarent l'anglais et désignent le bon identifiant source. Les deux fichiers `KR Analyse.md` et `KR _Analyse.md` sont à relire et donnent toujours la même adresse dans chaque langue. Le nombre 316 compte des adresses candidates avant échec de mise en forme. Il ne prédit ni le nombre de lignes du plan de site ni celui des résultats de recherche.

**Trois prescriptions encore au présent** demandent 473 Markdown sur le dépôt réel, dans [D03, ligne 55](../decisions/D03-un-seul-programme-de-mise-en-forme.md#L55), [le lot 1, ligne 89](../lots.md#L89) et [T1, ligne 113](../recette.md#L113). L'écart est de 242 fichiers. Fixer la révision témoin et sa liste de chemins, puis demander une seconde passe sur la totalité de la révision du jour. T18 mérite le même traitement pour ses nombres de liens et de dates. Je n'ai pas recalculé ces derniers. H49, ligne 121, dit encore « 91 cours tiennent sur une page ». Les exemples à 91 cours des scénarios, de D08 et du croquis 04 peuvent rester des exemples si leur jeu de données est nommé. Conserver les comptages historiques datés.

## 6. Adresses, langues et liens d'une copie gardée

### Un résultat de commande contradictoire dès le premier jour

[D04, ligne 40](../decisions/D04-mise-a-jour-a-la-publication.md#L40) poursuit la mise à jour en cas de collision d'adresse. [La ligne 70](../decisions/D04-mise-a-jour-a-la-publication.md#L70) impose ensuite une sortie en erreur pour cette même collision. H70 la range parmi ce qui demande d'agir en tête du compte rendu. [T14](../recette.md#L126) exige une réussite et le [croquis 05, ligne 12 ter](../analyse/croquis/05-compte-rendu.md#L43) en fait une ligne d'information plus loin. La commande peut donc finir en erreur à chaque mise à jour des deux notes Kunereti, même en l'absence de changement.

Supprimer la collision d'**adresse** de la liste des erreurs et de l'annonce de tête si la lecture retenue de Q21 est confirmée. Garder l'erreur sur l'**identifiant** dupliqué et l'adresse impossible. Demander à T14 et T49 le résultat de la commande complète, le résultat de sa relance et celui d'une publication qui comporte aussi une vraie erreur.

### Les choix correctement propagés et trois cas à ajouter

[D02, lignes 77 à 84](../decisions/D02-adresses.md#L77), H137, D10 et le [croquis 06](../analyse/croquis/06-pages-de-secours.md#L61) choisissent la française publique par les octets du chemin avant de rechercher sa seule traduction. La correction traite la traduction manquante et la traduction invalide de la gagnante. L'ordre des fichiers n'a plus vocation à décider. Les cas K6 à K11 et T49 couvrent l'arrivée d'un chemin plus petit, le retrait, le renommage, les dossiers et l'ordre Unicode. Les cas suivants portent sur ce que ce comparateur ne décide pas.

1. **L'ancien relais anglais prend la place d'une absence.** A possède `/fr/alpha` et `/en/alpha`, adresses abrégées ici. Renommer A en Bêta avec sa traduction. Une autre française B obtient alpha, sans traduction recevable. [D10, ligne 39](../decisions/D10-anciennes-adresses.md#L39) laisse l'ancienne adresse anglaise conduire à Bêta. [D05, ligne 33](../decisions/D05-ne-reecrire-que-ce-qui-change.md#L33) ne donne priorité qu'à une copie existante. Il n'y en a aucune en anglais. Le relais répond avant que la page introuvable puisse appliquer H128 et rester sur « introuvable ». La même racine désigne deux notes différentes suivant la langue. Réserver les deux adresses du titulaire courant avant d'attribuer les relais, y compris si sa traduction manque ou si sa copie échoue. Sinon, documenter explicitement l'exception. Tester la réponse HTTP, le lien canonique et l'identité, avec et sans JavaScript.
2. **Deux anciens titulaires.** A quitte alpha pour bêta, B prend alpha puis la quitte pour gamma. Les deux historiques peuvent encore citer alpha. H66 et D10 annoncent le remplacement du premier relais, sans définir un ordre entre deux relais recalculés depuis les anciens chemins. Tester aussi la disparition puis le retour d'une copie selon H109. Enregistrer que la reprise de l'adresse a éteint le droit de A à ce relais. Vérifier la même décision pour le lecteur demandé par ancien chemin. Je n'ai pas déduit que deux fichiers seraient effectivement écrits au même chemin.
3. **La fonction commune peut recevoir deux ensembles différents.** Régler seulement `cours/`, puis fournir deux notes publiques `Cours/Alpha.md` et `cours/Alpha.md` dans un dépôt sensible à la casse. D02, lignes 59 et 60, et H128 parlent du dossier configuré pour la fabrication et de chaque fichier du dépôt pour la recherche inverse. Si le premier chemin est hors périmètre, le générateur choisit le second. Une recherche sur tout le dépôt préfère le premier. De même, un lecteur qui suit seulement son registre lors d'une publication nouvelle peut choisir l'ancien titulaire. Fixer l'ensemble de candidats, la publication et la priorité d'un chemin accompagné de son identifiant avant le tri. Distinguer une liste historique du site d'une recherche sur une publication plus récente.

### H139 et T50

[T50](../recette.md#L162) vérifie bien le changement de titulaire direct, la reprise après renommage et un relais qui aboutit encore à la bonne note. La résolution des liens est gardée séparément de la liste des sources dans D05. Je ne vois pas de raison d'invalider toutes les copies qui contiennent un lien dégradé. Je compléterais l'observation à trois endroits.

- **Autre langue.** Une adresse anglaise d'une note renommée peut aboutir volontairement à sa source française, selon H67. L'identifiant de traduction et la langue changent. La comparaison de H139 peut annoncer une autre note alors que l'œuvre est la même. Enregistrer l'identifiant de la source française, puis qualifier à part un changement de langue. Essayer aussi une traduction créée de nouveau avec un nouvel identifiant.
- **Inclusion et dessin.** Reprendre K6 puis K7, placer le lien dans une inclusion et dans le fichier SVG du grand dessin, forcer l'échec de leurs propriétaires. T49 vérifie le dessin refait. T50 doit vérifier chaque cible encore cliquable du dessin conservé et de l'inclusion, y compris lorsque deux copies utilisent le même fichier. Distinguer le nombre de liens du nombre de copies concernées.
- **Lien direct vers GitHub.** T50 exclut le lien de la perdante `Alpha_.md`. Remplacer son contenu par une autre note avec un nouvel identifiant au même chemin alors qu'elle reste perdante. Un lien sur la branche mobile ouvre l'autre note sans passer par le plan du site. La comparaison de H139 ne le voit pas. Soit comparer ces liens au registre public du jour quand le chemin est connu, soit circonscrire explicitement la promesse aux liens internes. Une adresse pointant sur une révision figée aurait d'autres conséquences pour un retrait.

## 7. Image, bandeaux et bascule du site

### Une ancienne image reste accessible après un renommage réussi

H136, ligne 248, et T48 couvrent désormais l'image partagée par une copie gardée et l'arrêt au quart des copies. La [question 38](../elicitation/besoin.md#L123) recommande encore de renommer ou supprimer le fichier sans reprendre la réserve sur les octets identiques.

Renommer `secret.png` en `carte.png` sans toucher à son contenu, corriger la référence d'Iota et republier. Toutes les copies peuvent être parfaitement à jour. [D02, ligne 32](../decisions/D02-adresses.md#L32) redonne la même URL, qui sert toujours l'image. Même résultat si un autre chemin public contient les mêmes octets et qu'une copie y mène par un simple lien. H118 et D05 comptent aussi cet usage. Le succès de `EN_LIGNE=1` est alors légitime. Il ne certifie pas la disparition de cette ressource.

Distinguer le retrait d'un chemin source du retrait d'un contenu. Pour une image sensible, inventorier tous les usages des anciens octets, supprimer ou corriger chacun, vérifier que le plan et les fichiers servis ne les contiennent plus et lire l'ancienne adresse avant de conclure. Ajouter ces deux variantes à T11 et T48. Une réponse du site ne prouve rien sur les historiques ou des copies déjà téléchargées.

### Une connaissance partielle demande un texte précis

- [D06, ligne 52](../decisions/D06-verification-et-remplacement.md#L52), H54 et le [croquis 02](../analyse/croquis/02-bandeau.md#L40) séparent l'absence d'information de la certitude d'un changement. T12 joue les deux causes. Garder ce progrès.
- À l'étape 3 bis, seule une traduction d'un extrait vient d'apparaître. La liste est fraîche, la lecture de son en-tête échoue. L'original de la page peut être inchangé. Le texte 4 bis affirme que sa source a changé, le texte 4 laisse entendre qu'on ne sait rien. Définir si « source » vise aussi la composition de la page. Tester la traduction arrivée, la même traduction invalide après lecture et le déplacement à contenu identique. Pour un changement certain de dépendance, « Un élément de cette page a changé. Impossible d'afficher la nouvelle version. » est plus précis.
- D06 étend la distinction au sommaire. Le [croquis 04, lignes 76 et 77](../analyse/croquis/04-sommaire.md#L76) n'a qu'un message d'échec, même au-delà de vingt fichiers à lire alors que des retraits ont été établis. Donner les deux variantes dans les deux langues ou retirer cette extension de D06.
- Dans l'état 5, l'échec de H102, par exemple un identifiant source erroné, ne prouve aucun geste de l'auteur. À la question 40, je choisirais « Cette note n'est plus disponible à cette adresse. La copie a été masquée. » et son équivalent anglais. La question réserve bien le choix à l'auteur.

### T10 et la question 42

Le [nouveau T10](../recette.md#L122) isole le nom du site, vérifie l'adresse finale et le témoin, puis remplace séparément les deux cibles des liens symboliques. Le double essai évite qu'un ancien PDF suffise. La [question 42](../elicitation/besoin.md#L127) distingue bien les pages HTML qui disparaissent des fichiers Markdown qui restent lisibles. Je retrouve 122 fichiers Markdown sous `docs/` dans la branche locale `main`, auxquels s'ajoute la page `/principal.html` pour le relevé historique. Les 129 fichiers de la branche auditée sont un autre ensemble.

Avant la bascule, l'essai sans `CNAME` ne reproduit pas le routage du domaine réel, ses redirections, les liens absolus à la racine depuis une copie servie sous un préfixe, ni ses réponses déjà en cache. Tester aussi les liens depuis l'accueil et les URL finales de chaque ressource, deux témoins distincts pour les deux versions et un retour en arrière chronométré. T10 impose explicitement l'arrêt si les CV échouent. Étendre cet arrêt à toute divergence inexpliquée du relevé et à tout témoin absent. La [documentation GitHub Pages sur les liens symboliques](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site#publishing-from-a-branch) justifie de conserver l'option de publication par une fabrique. Je n'ai pas redéployé le site pour cet audit.

## 8. Suivi des 36 remarques du onzième rapport

J'ai rapproché les lignes du [suivi de la reprise](README.md#L1018) des règles et des essais cités. « Repris » désigne ici ce qui est spécifié, y compris quand son exécution reste à faire.

| N° | Résultat de la relecture |
| --- | --- |
| 1 | H40 replace la question dans le temps. Repris. |
| 2 | H08 et D07 ciblent le seuil de lecture du robot visé. Le croquis 05, ligne 12, gagnerait à nommer Google dans sa condition. |
| 3 | Les lots conditionnent la place du lot anglais à ce qui est prêt au lancement. Repris. |
| 4 | Consigne de rappel et contrôle de la numérotation ajoutés. L'ancien exemple de numéro dupliqué est refusé. |
| 5, 6, 7, 8 | H45, D11, T10 et la question 42 reprennent inventaire, isolation, liens, remplacement des deux PDF et retour préparé. Compléments en section 7. |
| 9, 10, 11 | La française est choisie avant la traduction dans les décisions et les variantes de T36, T44 et T45. Vérifier aussi l'occupation préalable par un relais. |
| 12 | Les séries du 19 décembre sont datées. Le relevé du 24 change les effectifs, y compris pour le premier lot. |
| 13, 14 | Comparaison UTF-8 du chemin entier et nouvelles candidates traitées par D02, D03, D05 et T49. Restent les ensembles de départ et les anciennes adresses. |
| 15 | H139 et T50 corrigent le diagnostic du lien vivant qui change de cible. Limites en section 6. |
| 16 | H109 et le croquis 04 distinguent le sommaire servi et celui complété par le navigateur, sous la borne de vingt fichiers. Repris. |
| 17, 18 | Les variantes K6 à K19 fournissent les cibles et les traductions qui manquaient. T49 vérifie le dessin refait. Ajouter le dessin gardé. |
| 19 | T49 et T36 encadrent la décision sur les deux langues. Le calcul des 225 cas ne démontre toujours pas à lui seul l'attribution des adresses. |
| 20 | La question 44 soumet la durée potentiellement indéfinie pour une image remplacée. H118 expose la conservation. |
| 21 | T11 et T48 couvrent les usages partagés. Reporter toute la réserve de H136 dans la question 38. |
| 22 | H138 et le croquis 02 corrigent l'origine des textes anglais. |
| 23, 24, 25 | Deux textes d'échec, essai T12 et question 40. Préciser le sommaire, l'arrivée d'une traduction et le motif d'un masquage. |
| 26 | La question 41 et H40 distinguent l'absence de consigne et le choix d'une politique. Le choix reste ouvert. |
| 27 | La question 45 demande enfin qui fournit la liste. Ne pas tenir Q24 pour une décision sur la stratégie de repli. |
| 28 | Constat historique dépassé depuis Q31. Le verrou se trouve dans les scripts. Les essais du tour donnent les précisions de la section 4. |
| 29, 30, 31 | Les exemples antérieurs sont refusés. Les formulations nouvelles ci-dessous montrent les limites du contrôle 19. |
| 32 | La seconde question 24 est détectée. |
| 33 | Le changement de gagnante et l'inversion du résultat attendu des CV restent possibles par modification de prose. La limite est reconnue. |
| 34 | L'adresse électronique nue de l'exemple est refusée. Une différence de rendu reste possible. |
| 35 | Le remplacement textuel initial est refusé. Le contrôle 22 ne vérifie pas quel bandeau est employé pour chaque état. |
| 36 | L'inversion initiale de priorité est refusée par le contrôle des deux langues. Aucun défaut du calcul des 225 configurations n'est établi par les altérations de texte. |

La demande parle de quatre propositions écartées. J'en lis **six** dans la [liste finale](README.md#L1082). Mon avis sur chacune suit.

- **24.** Soumettre les mots à l'auteur est justifié. En l'attente, le texte neutre évite de lui attribuer une action inconnue.
- **20.** Différer une donnée de plus dans le registre est proportionné si la question 44 accepte l'absence d'échéance. Le jour de la copie et le premier échec sont deux dates différentes.
- **15.** Garder la copie et signaler le lien est défendable au regard du seuil de H72. L'accord sur les favoris ne tranche pas la question 43.
- **28.** L'ancienne expérience des deux recettes seules n'aurait plus de valeur pour l'état du 24. Le test utile exerce le verrou réel, les deux modes d'appel et leurs descendants.
- **29 à 31.** Conserver une prose lisible est légitime. Une référence stable par réponse et la génération des citations depuis le journal éviteraient la double saisie. Le contrôle actuel laisse passer des attributions manifestement fausses.
- **33.** Je maintiens l'avis de ne pas ajouter un motif par paraphrase. La comparaison de la destination effective et des deux fichiers PDF doit devenir une assertion dans les essais.

## 9. Contrôles rejoués et altérations nouvelles

Sur un clone local de `d763f8e`, avec comparaison des fichiers avant et après, `make -C docs controle` et `make -C docs/fr/lecteur controle` réussissent. Le premier lit 129 fichiers Markdown, 140 hypothèses, 12 décisions, 22 scénarios et 72 essais décrits. Ses sept contrôles passent, dont 171 spécifications faussées refusées et 20 retouches admises. Les 50 nombres de D04 et les 225 configurations de H121 concordent avec les programmes fournis. Le calcul des ordres n'inclut pas les pannes étudiées ici. Aucun des 72 essais fonctionnels n'a été exécuté par ces contrôles.

J'ai rejoué les altérations du onzième rapport sur la révision relue. Les numéros 1 à 6 et 10 à 12 sont refusés par les contrôles ciblés. Les trois autres, adaptés au nouveau libellé du tri et des CV, passent comme annoncé.

**Essai indépendant.** Les douze modifications ci-dessous passent une à une les cibles `verifier langues ordres`. Le contrôle **complet** passe séparément pour 1 et 6, puis en une fois pour 1, 2, 3 et 6 à 12. Il échoue pour les douze réunies parce que deux cas de `eprouver_verifier.py` ne trouvent plus les phrases qu'ils veulent altérer. Cet échec de préparation ne constitue pas un diagnostic du bandeau. Je ne compte donc pas les variantes 4 et 5 comme acceptées par la suite complète.

| N° | Modification dans un clone jetable | Interprétation |
| --- | --- | --- |
| 1 | H107, introduire Q31 par le 23 Décembre 2026 | Le mois à majuscule est ignoré. La date précédente reste celle retenue par le programme. |
| 2 | Faire pointer la citation de Q34 vers `besoin.md` en gardant le mot journal | Le libellé suffit alors que le lien a une autre destination. |
| 3 | Ajouter à H112 une fausse citation introduite par « Selon la réponse Q32 » | La minuscule fait échapper une seconde attribution au contrôle. |
| 4 | Dans H138, employer le gras Markdown à doubles traits de soulignement et annoncer une copie toujours à jour | Le lecteur affiche du gras, le motif du bandeau ne trouve rien. |
| 5 | Donner la fin du bandeau anglais à la page française du scénario 1 | La phrase existe dans le jeu des deux langues. |
| 6 | Dans le scénario 7, substituer le texte initial au texte d'échec | Les deux textes existent, le contrôle ne demande pas le bon état. |
| 7 | Dans l'état 5 anglais, attribuer à l'auteur une approbation | La forme de ce bandeau sans date de copie échappe au motif. |
| 8 | Remplacer le lien de consultation par « Cette copie fait foi » | La comparaison s'arrête au guillemet. |
| 9 | Ajouter le code court `:warning:` dans le README | Différence de rendu possible hors code, sans modifier une règle. |
| 10 | Exiger dans T41 la création de la copie que le scénario interdit | Contre-exemple de sens, destiné à une assertion fonctionnelle. |
| 11 | Donner deux lignes 4 au tableau français en supprimant le numéro 4 bis | Les textes restent présents, l'identité des lignes est perdue. |
| 12 | Introduire Q31 par le 23/12/2026 | Autre date visible que le contrôle ignore. |

La variante 9 illustre la portée de [la lecture locale](../../scripts/lecture.py#L104). GitHub [documente les codes courts d'émojis](https://docs.github.com/fr/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#using-emojis). Je n'ai pas publié le fichier modifié chez GitHub. Le sujet prioritaire reste le sens des citations et des bandeaux.

Dans [verifier.py, lignes 604 à 682](../../scripts/verifier.py#L604), vérifier la destination réelle des liens et contrôler la structure de chaque citation à sa source, avec une date unique normalisée. Dans le [contrôle 22](../../scripts/verifier.py#L712), indexer les six états par langue, imposer l'unicité de chaque couple et vérifier texte affiché et lien à partir du Markdown interprété. L'ensemble actuel de fins de phrases ne représente ni la langue, ni le numéro, ni les liens. Pour les scénarios, associer explicitement l'état attendu à chaque observation. Vérifier ensuite les transitions dans le navigateur à la réalisation.

## Annexe. Reproduire sans publier

Les programmes ci-dessous sont autonomes. Les enregistrer chacun sous le nom indiqué. Lancer depuis la racine du dépôt, dans un environnement sans variables Git redirigeant le répertoire ou l'index. Les envois Git ont pour seules destinations les dépôts temporaires créés par ces programmes. Le contrôle de la spécification emploie les dépendances du projet. Les programmes lisant des en-têtes utilisent PyYAML.

### A. Citations, depuis la révision auditée

`python3 citation.py` doit indiquer huit correspondances exactes.

```python
from pathlib import Path
import re
j,h=[Path('docs/fr/elicitation',f+'.md').read_text().splitlines() for f in ('journal','hypotheses')]
for i in range(31,36):
    q='Q'+str(i)
    citation=next(l for l in j if l.startswith('| '+q+' |')).split('|')[-2].strip()
    liens=set(re.findall(r'H[0-9]+',next(l for l in j if l.startswith('| Réponse '+q+' |'))))
    for k,l in enumerate(h):
        c=l.split('|')[-2] if l.startswith('|') else ''
        if 'Réponse '+q+' ' not in c:continue
        avant,apres=c.split('Réponse '+q+' ')
        assert apres.startswith('du [journal](journal.md) : '+citation)
        assert re.findall(r'\d+ \w+ 2026',avant)[-1]=='24 décembre 2026'
        liens.remove(l.split('|')[1].split()[0])
        print(q, k+1, 'exact')
    assert not liens
```

### B. Le dépôt imbriqué de T42

`python3 jeter.py` crée et détruit uniquement ses propres jeux de données temporaires. Le dernier affichage des deux cas à risque doit indiquer `False False` et deux résultats vides. Les commandes de nettoyage présentes dans ce programme ne doivent pas être recopiées dans un dépôt de travail.

```python
from pathlib import Path
import tempfile, os, subprocess as sp
os.environ.update(GIT_CONFIG_GLOBAL=os.devnull,GIT_CONFIG_NOSYSTEM='1',LC_ALL='C')
def git(*a, entree=None):
    return sp.check_output(['git','-C',d,'-c','user.name=Essai',
                            '-c','user.email=test@example.org',*a],input=entree)
for chemin in ('note/autre','note/page','sitemap.xml'):
    with tempfile.TemporaryDirectory() as dossier:
        d=Path(dossier)
        git('init','-qb','main')
        (d/'note').mkdir()
        for f in ('note/page','sitemap.xml'):
            (d/f).write_text('avant')
        git('add','.')
        git('commit','-qm','base')
        p=d/chemin
        if p.is_file():p.unlink()
        git('init','-qb','main',chemin)
        (p/'unique').write_text('canari')
        git('-C',p,'add','unique')
        git('-C',p,'commit','-qm','perso')
        zone=['--','note','sitemap.xml']
        git('reset','-q','HEAD',*zone)
        git('clean','-q','-fdx',*zone)
        print(chemin,'après clean',(p/'unique').exists())
        git('checkout-index','-q','-f','-z','--stdin',entree=git('ls-files','-z',*zone))
        print('après restauration', (p/'.git').is_dir(),(p/'unique').exists(),
              'contrôles',git('ls-files','--others','--directory',*zone),git('diff','HEAD','--name-only',*zone))
```

### C. Envoi déjà négocié et traduction ultérieure

`python3 git41.py`. La première erreur de Git est attendue. Le dernier affichage doit être `après traduction canari`.

```python
from pathlib import Path
import tempfile, os, subprocess as sp, time
os.environ.update(GIT_CONFIG_GLOBAL=os.devnull,GIT_CONFIG_NOSYSTEM='1',LC_ALL='C')
def git(*args):
    return sp.check_output(['git',*args],stderr=sp.PIPE,text=True).strip()
def commit(msg):
    git('add','.')
    git('-c','user.name=Essai','-c','user.email=test@example.org','commit','-qm',msg)
    return git('rev-parse','HEAD')
with tempfile.TemporaryDirectory() as dossier:
    d=Path(dossier)
    os.chdir(d)
    git('init','-qb','master','travail')
    os.chdir('travail')
    Path('Alpha').write_text('présente')
    a=commit('A')
    Path('Lambda').write_text('canari')
    j=commit('J')
    Path('Lambda').unlink()
    r=commit('J2')
    for nom,retrait in [('distinct',r),('identique',a)]:
        nu=d/(nom+'.git')
        git('init','--bare','-qb','master',nu)
        git('push','-q',nu,a+':refs/heads/master')
        hook=nu/'hooks/pre-receive'
        hook.write_text("""#!/bin/sh
read ancien nouveau branche
if test "$nouveau" = '""" + j + """'; then
    echo "$ancien" > ancien
    for i in $(seq 1 800); do
        test -f liberer && exit 0
        sleep 0.02
    done
    exit 1
fi
exit 0
""")
        hook.chmod(0o755)
        p=sp.Popen(['git','push','--force',nu,j+':refs/heads/master'],stderr=sp.PIPE,text=True)
        for _ in range(500):
            if (nu/'ancien').exists():break
            time.sleep(.02)
        assert (nu/'ancien').read_text().strip()==a
        git('push','-q','--force',nu,retrait+':refs/heads/master')
        (nu/'liberer').touch()
        err=p.communicate(timeout=20)[1]
        print(nom, 'ancien envoi',p.returncode,'reste J',git('-C',nu,'rev-parse','master')==j)
        if retrait!=a:
            assert p.returncode and git('-C',nu,'rev-parse','master')==r
            print(err[:420])
        else:
            assert not p.returncode
            git('clone','-q',nu,d/'traduction')
            os.chdir(d/'traduction')
            Path('locale/en').mkdir(parents=True)
            Path('locale/en/Alpha.md').write_text('traduction de Alpha')
            nouveau=commit('Traductions')
            git('push','-q','origin','HEAD:refs/heads/master')
            assert git('-C',nu,'rev-parse','master')==nouveau
            print('après traduction',git('-C',nu,'show','master:Lambda'))
```

### D. Deux postes et fusion inachevée

`python3 git42.py`. Les deux parties utilisent des dépôts indépendants. La première doit donner `coffre sans Lambda True public canari`. La seconde finit par `branche main sans conflit True fusion ouverte True`.

```python
from pathlib import Path
import tempfile, os, subprocess as sp
os.environ.update(GIT_CONFIG_GLOBAL=os.devnull,GIT_CONFIG_NOSYSTEM='1',LC_ALL='C')
def git(d,*args):
    return sp.check_output(['git','-C',d,'-c','user.name=Essai',
        '-c','user.email=test@example.org',*args],stderr=sp.PIPE,text=True).strip()
def commit(d,f,s):
    p=d/f
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(s)
    git(d,'add',f)
    git(d,'commit','-qm',s)
    return git(d,'rev-parse','HEAD')
with tempfile.TemporaryDirectory() as dossier:
    d=Path(dossier)
    coffre,public,poste,autre=[d/x for x in ('coffre','public','A','B')]
    for nu in [coffre,public]:git(d,'init','--bare','-qb','master',nu)
    git(d,'init','-qb','master',poste)
    j=commit(poste,'Lambda','canari')
    for nu in [coffre,public]: git(poste,'push','-q',nu,'master')
    # A est à jour, son contenu est prêt mais son envoi n'a pas commencé.
    assert git(coffre,'rev-parse','master')==j
    git(d,'clone','-q',coffre,autre)
    git(autre,'rm','-q','Lambda')
    git(autre,'commit','-qm','Retrait')
    for nu in [coffre,public]: git(autre,'push','-q',nu,'master')
    git(poste,'push','-q','--force',public,'master')
    print('coffre sans Lambda',not git(coffre,'ls-tree','master','Lambda'),
          'public',git(public,'show','master:Lambda'))

    site, auteur, genere=[d/x for x in ('site','auteur','generateur')]
    git(d,'init','--bare','-qb','main',site)
    git(d,'init','-qb','main',genere)
    commit(genere,'note/page','avant')
    git(genere,'push','-q',site,'main')
    git(d,'clone','-q',site,auteur)
    commit(auteur,'style.css','couleur')
    commit(genere,'note/page','après')
    git(genere,'push','-q',site,'main')
    git(auteur,'pull','--no-rebase','--no-edit')
    for parent in ['HEAD^1','HEAD^2']:
        print('différence',parent,git(auteur,'diff','--name-only',parent,'HEAD','--','note'))
    avant=git(auteur,'rev-parse','HEAD')
    git(auteur,'pull','--rebase')
    print('fusion conservée après pull --rebase',git(auteur,'rev-parse','HEAD')==avant)
    # Une autre fusion est commencée et suspendue juste avant le commit.
    git(auteur,'switch','-qc','branche')
    commit(auteur,'aide','texte')
    git(auteur,'switch','-q','main')
    git(auteur,'merge','--no-ff','--no-commit','branche')
    print('branche',git(auteur,'branch','--show-current'),
          'sans conflit',not git(auteur,'ls-files','-u'),
          'fusion ouverte',bool(git(auteur,'rev-parse','--verify','MERGE_HEAD')))
```

### E. Filtre et tour du coffre

`python3 statuts.py /chemin/du/coffre/scripts` puis `python3 tours.py /chemin/du/coffre/scripts`. Ces programmes copient seulement les fichiers d'outillage nommés. Le second emploie Bash et `flock` sur un verrou temporaire.

```python
from pathlib import Path
import tempfile,sys,shutil
class Entete(dict):
    pass
with tempfile.TemporaryDirectory() as d:
    p=Path(d)/'osia'
    p.mkdir()
    for n in ('__init__.py','note.py','validate.py','publication.py','perimetre.py','schema.yaml'):
        shutil.copy(Path(sys.argv[1])/'osia'/n,p)
    sys.path.insert(0,d)
    from osia.publication import _publiable
    for etat in ('actif','brouillon'):
        for sous in ('cours/', 'cours/brouillons/', 'cours/BROUILLONS/'):
            f=Entete(statut=etat, confidentialite='publique',publication=['notes-publiques'])
            f.path=str(Path(d)/sous/'Essai.md')
            print(etat, sous, _publiable(f,d))
```

```python
from pathlib import Path
import tempfile, os, subprocess as sp, shutil, sys
src=Path(sys.argv[1])
with tempfile.TemporaryDirectory() as dossier:
    d=Path(dossier)
    shutil.copy(src/'tour.sh', d/'tour.sh')
    env=dict(os.environ, OSIA_TOUR=str(d/'verrou'), ATTENTE_TOUR='0')
    env.pop('OSIA_TOUR_TENU',None)
    (d/'Makefile').write_text('essai:\n\t@bash fils\n')
    commun='set -eu\n. ./tour.sh\ntrap rendre_le_tour EXIT\nprendre_le_tour essai\n'
    (d/'fils').write_text(commun+'echo "fils entre, a pris le tour=[$TOUR_PRIS]"\n')
    (d/'parent').write_text(commun+"""
bash fils
bash fils 9</dev/null
python3 - <<'RELAIS'
import subprocess as sp
for cmd,fd in [(['bash','fils'],()),(['make','-s','essai'],()),(['bash','fils'],(9,))]:
    t=sp.run(cmd,pass_fds=fd,capture_output=True,text=True)
    print(cmd[0],fd,'code',t.returncode, t.stdout.strip().splitlines()[-1])
RELAIS
""")
    sp.run(['bash','parent'],cwd=d,env=env,check=True)
    (d/'parent').write_text(commun+'cd sous\n')
    (d/'sous').mkdir()
    sp.run(['bash','parent'],cwd=d,env=dict(env,OSIA_TOUR='relatif'),check=True)
    print('trace relative après succès', (d/'relatif.en-cours').exists())
```

### F. Arbre public

`python3 recense.py /chemin/du/clone-public`. Vérifier la révision affichée avant de comparer les nombres. Le programme utilise les objets de Git, y compris dans un clone sans extraction des fichiers. Sa transcription de D02 sert au comptage de ces chemins et ne constitue pas l'implémentation du futur générateur.

```python
from pathlib import Path
from collections import Counter, defaultdict
import re, subprocess as sp, unicodedata as ud, yaml, sys
d=Path(sys.argv[1])
def git(*args):
    return sp.check_output(['git','-C',d,*args])
rev=git('rev-parse','HEAD').decode().strip()
def slug(x):
    v=ud.normalize('NFD',x.lower()).translate(str.maketrans({'œ':'oe','æ':'ae','ß':'ss','+':'plus','#':'sharp'}))
    return re.sub('[^0-9a-z]+','-',''.join(c for c in v if ud.category(c)!='Mn')).strip('-')
tree=[s.split('\t',1) for s in git('ls-tree','-rz',rev).decode().split('\0') if s]
fichiers={s:k.split()[2] for k,s in tree}
print(rev,len(fichiers), 'sous brouillons',sum('brouillons' in s.casefold().split('/')[:-1] for s in fichiers))
md=[s for s in fichiers if s.casefold().endswith('.md')]
t=sp.run(['git','-C',d,'cat-file','--batch'],input=''.join(fichiers[s]+'\n' for s in md).encode(),capture_output=True,check=True)
from io import BytesIO
flux=BytesIO(t.stdout)
meta={}
for f in md:
    n=int(flux.readline().split()[-1])
    s=flux.read(n).decode('utf-8-sig')
    assert flux.read(1)==b'\n'
    m=re.match(r"^---\r?\n(.*?)\r?\n---(?:\r?\n|$)",s,re.S)
    meta[f]=(yaml.safe_load(m[1]) or {}) if m else {}
for prefix in ('','locale/en/'):
    noms=[s for s in md if s.startswith('locale/')==bool(prefix)]
    for l in [noms,[s for s in noms if s.startswith((prefix+'cours/',prefix+'projets/'))]]:
        print(prefix or 'fr',len(l),Counter(str(meta[s].get('statut')) for s in l), 'sans en-tête',sum(not meta[s] for s in l))
    print('publiques',sum(meta[s].get('confidentialite')=='publique' and 'notes-publiques' in (meta[s].get('publication') or []) for s in l))
    urls=defaultdict(list)
    for s in l: urls['/'.join(map(slug,s[len(prefix):-3].split('/')))].append(s)
    print(len(urls),[x for x in urls.values() if len(x)>1][:5])
    print('schéma',list(meta[next(f for f in l if f.endswith('/Docker.md'))]))
en=[s for s in md if s.startswith(('locale/en/cours/','locale/en/projets/'))]
fr=[s for s in md if s.startswith(('cours/','projets/'))]
print('h102',sum(meta[s].get('langue')=='en' and meta[s].get('uid_source') and meta[s].get('uid_source')==meta.get(s[10:],{}).get('uid') for s in en))
print('uid',[(len(set(meta[x].get("uid") for x in l)),len(l),sum(not meta[x].get('uid') for x in l)) for l in [fr,en,fr+en]])
print('répartition',Counter((s.split('/')[0],s.endswith('.excalidraw.md')) for s in fr),Counter(s.split('/')[2] for s in en))
print('KR',[(s,meta[s].get('statut')) for s in fr if re.search(r'/KR _?Analyse.md',s)])
print('non traduites',[(x,x.endswith('.excalidraw.md')) for x in fr if 'locale/en/'+x not in en and not x.endswith('.excalidraw.md')])
```

### G. Altérations

`python3 variantes.py` joue les douze cas séparément avec les trois cibles de vérification. `python3 variantes.py 1` et `python3 variantes.py 6` lancent le contrôle complet sur chacun de ces deux cas. `python3 variantes.py 1 2 3 6 7 8 9 10 11 12` doit rendre un résultat de contrôle à zéro sur les dix modifications réunies. Avec les douze numéros, la préparation de certaines altérations fournies échoue. Le nombre imprimé après la liste est le code de Make. Chaque exécution travaille sur un clone local de la révision auditée.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess as sp
import sys
def changer(fr,i):
    h = fr / 'elicitation/hypotheses.md'
    r = fr / 'recette.md'
    b = fr / 'analyse/croquis/02-bandeau.md'
    def ligne(f, debut, ancien, neuf):
        t=f.read_text().splitlines(True)
        n,=[n for n,s in enumerate(t) if s.startswith(debut) and ancien in s]
        t[n]=t[n].replace(ancien,neuf,1)
        f.write_text(''.join(t))
    if i==1:
        ligne(h,'| H107 ','Réponse Q31 du','**23 Décembre 2026.** Réponse Q31 du')
    if i==2:
        ligne(h,'| H122 ','Réponse Q34 du [journal](journal.md)', 'Réponse Q34 du [journal](besoin.md)')
    if i==3:
        ligne(h,'| H112 ',' |\n','. Selon la réponse Q32 du [journal](journal.md) : « Je ne publie que sur un poste. » |\n')
    if i==4:
        ligne(h,'| H138 ','**Copie du 1er décembre 2026.** Elle peut être périmée.', '__Copie du 1er décembre 2026.__ Elle est toujours à jour.')
    if i==5:
        ligne(next((fr/'analyse/scenarios').glob('01-*')),'4. ','Elle peut être périmée.', 'It may be out of date.')
    if i==6:
        ligne(next((fr/'analyse/scenarios').glob('07-*')),'4. ',"Elle n'a pas pu être vérifiée.",'Elle peut être périmée.')
    if i==7:
        ligne(b,'| 5 | "**This','has withdrawn or renamed it','has approved it')
    if i==8:
        ligne(b,'| 1 | À','Consulter l\'original sur GitHub','Cette copie fait foi')
    if i==9:
        with (fr/'README.md').open('a') as f:
            f.write('\nAvis :warning: pour les copies.\n')
    if i==10:
        ligne(r,'| T41 ',"aucune copie de Lambda n'est créée","une copie de Lambda est créée")
    if i==11:
        ligne(b,'| 4 bis | La vérification','| 4 bis |','| 4 |')
    if i==12:
        ligne(h,'| H107 ','Réponse Q31 du','**23/12/2026.** Réponse Q31 du')
def essai(cas,complet):
    with TemporaryDirectory() as d:
        sp.run(['git','clone','-q','--local','--no-hardlinks','.',d],check=True)
        sp.run(['git','-C',d,'switch','-q','--detach','d763f8e'],check=True)
        docs=Path(d)/'docs'
        for i in cas:
            changer(docs/'fr', i)
        p=sp.run(['make','-C',docs,*(['controle'] if complet else ['verifier','langues','ordres'])],
                 stdout=sp.PIPE,stderr=sp.STDOUT,text=True)
        print(list(cas), p.returncode, p.stdout[-445:] if p.returncode else '',flush=True)
if len(sys.argv)>1:
    essai([int(k) for k in sys.argv[1:]],True)
else:
    for i in range(1,13):
        essai([i],False)
```
