---
titre: "CF Neuvième contre-lecture de Codex"
type: contre-lecture
statut: brouillon
auteurs:
  - "Codex (agent contre-lecteur)"
langue: fr
date_creation: 2026-12-23
date_modification: 2026-12-23
metadata_verifiees: false
---
# Neuvième contre-lecture des copies froides

**Les huit réponses sont bien consignées. Je garderais les réponses en l'état et je rouvrirais trois points avant de réaliser le cache.** La question posée sur les brouillons visait expressément les 57 notes qui portent ce statut. Le traitement proposé les rendrait toutes indexables. La condition portant sur le téléchargement du Markdown a été assouplie. Enfin, la procédure actuelle de correction des traductions produit justement une révision que la future mise à jour des copies refuserait.

Le dernier commit traite aussi d'une neuvième réponse, sur le retrait d'une note sensible. **La promesse d'effacement dans le dépôt public est trop large.** J'ai reproduit le maintien d'un ancien texte dans l'historique reconstruit, avant même tout envoi à GitHub. Je n'ai constaté aucune divulgation réelle.

| Priorité | Ce qui motive l'avis | Proposition |
| --- | --- | --- |
| Avant toute décision d'indexation | Q7, H01, H126. L'outillage tranche par dossier. La réponse portait sur des statuts. | Faire confirmer le sort des 57 notes et des 57 traductions correspondantes, avec les deux décomptes de la section 2. |
| Avant de s'appuyer sur un retrait | Q15, H87, H134. Un ancien chemin peut garder tout le texte dans la branche reconstruite. | Corriger C25 et la question 36, essayer les anciens chemins, distinguer retrait courant et suppression de l'historique. |
| Avant la reprise automatique de l'exemplaire | H122. Un conflit entre fichier et dossier écrase une sauvegarde ignorée. L'abandon de la fusion la supprime. | Détecter le conflit avant de toucher à l'exemplaire et neutraliser les options de fusion de la branche. |
| Avant les lots du lecteur et de l'anglais | Q9, Q12, Q13. Une adresse peut déjà être occupée. Une correction humaine peut rester inconnue de H125. Une visite peut ne déclencher aucune lecture sur GitHub. | Compléter T44 et T36, intégrer le geste de relecture et fixer le contrat de téléchargement. |

## 1. Ce que disent les réponses

J'ai comparé `ef62030`, reprise du [huitième rapport](rapport-codex-huitieme.md), `d352e55`, reprise des huit réponses, et `370917d`, correction de la lecture de Q7 après la réponse sur la note sensible. Toutes les lignes de fichier citées sont celles de `370917d`, sauf mention contraire. Le [journal](../elicitation/journal.md) est ma source pour les paroles de l'auteur. Je n'ai pas la conversation originale de Claude pour vérifier la transcription elle-même. La numérotation des réponses du journal diffère de celle des questions du [besoin](../elicitation/besoin.md).

| Besoin | Journal | Ce qui est acquis | Ce que je laisserais à confirmer ou à compléter |
| --- | --- | --- | --- |
| 1 | Q7, ligne 339 | Un brouillon ne doit jamais être publié ni avoir de copie. | La question rappelée ligne 335 nommait le statut. H01, H126 et H127 retiennent le dossier seul. Garder la définition en attente de la question 28. |
| 2 | Q8, ligne 384 | Le lecteur interprète ce qu'il sait lire. Sinon il donne le texte. | H04 et D09 couvrent Mermaid et les langages inconnus. H133 excepte Excalidraw et les images. L'auteur a cité Excalidraw et SVG. Question 31 à conserver. |
| 3 | Q9, ligne 385 | La forme de l'adresse convient à condition de vérifier les deux parcours avec et sans copie. | T44 est un essai piloté dans un navigateur. Ajouter aussi l'essai unitaire demandé. Le détour par une page 404, le changement d'adresse et l'extension hors périmètre viennent de H128. |
| 4 | Q10, ligne 386 | Après remplacement, seulement le lien vers la source, la date de création et celle de mise à jour. | H130 et H131 sont fidèles sur le fond. L'accord, la ponctuation, la langue, les dates absentes et le cas de la copie identique sont des choix identifiés, questions 32 et 33. |
| 5 | Q11, ligne 387 | Masquer l'ancienne copie si la note est retirée ou renommée. | H16 continue à afficher une note déplacée, de même nom et de même identifiant. Ce choix se défend si le nouveau chemin est admis. Le texte sur l'écran et les autres endroits où la note est nommée doivent être traités ensemble. |
| 6 | Q12, ligne 388 | La relecture française a lieu à la publication. L'auteur vérifiera les traductions manuellement. | L'envoi des copies anglaises avant cette vérification, son moment et la valeur de `metadata_verifiees` ne sont pas explicitement décidés. La question 34 ne couvre que le signalement. |
| 7 | Q13, ligne 389 | Accord conditionné à l'affichage de la copie suivi du téléchargement de la note. | H28 marque l'accord. H129 et T44 autorisent zéro téléchargement du Markdown, voire zéro appel réseau selon H20. La question 35 doit exposer les deux écarts. |
| 8 | Q14, ligne 390 | Le traitement dynamique de l'anglais appartient au projet. | H35, D08 et T36 le reprennent. L'ouverture éventuelle en français seul avant le lot 9 reste un choix distinct, question 16. |

La question 9 du besoin correspond à **Q15**, ligne 444. Elle parle d'historique du site, la réponse parle de `NotesPubliques`. La réponse Q2 du 16 décembre acceptait explicitement l'historique du site pour un retrait ordinaire. Elle fournit une base au maintien de ce choix. Q15 ne tranche pas séparément le cas d'une publication accidentelle. Je laisserais cette partie de H87 avec H134 en attente de la question 36.

Les entrées 16 à 18 ont été ajoutées au journal. L'ancienne lecture de Q7 y a sa place. Je n'ai trouvé ni demande opérationnelle encore active de revoir les 67 statuts, ni règle actuelle retirant une copie au seul motif du statut, ni interdiction actuelle de corriger les traductions. L'en-tête des [hypothèses](../elicitation/hypotheses.md) explique désormais la portée historique des étoiles. Le [README](../README.md) distingue les ajouts de l'agent. Le chiffre de neuf réponses reçues est exact. Il ne suffit pas à valider les conséquences que les questions 28 et 30 à 36 réservent encore.

## 2. Quels fichiers seraient copiés

### 2.1. La même collision dans les deux langues

J'ai lu [l'arbre public du 19 décembre](https://github.com/michaellaunay/NotesPubliques/tree/95bf0a5cd3eb56bcd1f0254abcab4e416f073b5a), encore désigné par `master` lors de ma lecture. La liste GitHub est complète, avec 686 fichiers. Aucun composant de dossier ne s'appelle `brouillons`, majuscules comprises. J'ai comparé les identités Git des 463 fichiers Markdown hors `locale/` à celles de la copie publique du premier audit. Les 463 correspondent. J'ai relu leurs en-têtes sur cette copie publique et rapproché leurs chemins des 160 chemins anglais. Je n'ai pas revalidé les 160 en-têtes anglais.

| Lecture de Q7 | Notes françaises | Dessins français à en-tête | Traductions ayant une source admise | Total de fichiers candidats | Adresses distinctes avant correction |
| --- | ---: | ---: | ---: | ---: | ---: |
| Écarter le dossier, comme le fait la chaîne | 150 | 16 | 150 | 316 | 314 |
| Écarter aussi le statut `brouillon` de la source | 93 | 16 | 93 | 202 | 202 |

Ce sont des **candidats** si les deux langues sont livrées et si les autres contrôles passent. J'ai appliqué [D02](../decisions/D02-adresses.md) séparément à chaque langue. Il y a 165 adresses françaises pour 166 fichiers et 149 anglaises pour 150. `KR Analyse.md` et `KR _Analyse.md` donnent toutes deux `kr-analyse.html` sous `/note/fr/projets/kunereti/analyse/` et sous `/note/en/projets/kunereti/analyse/`. H11 arrête la mise à jour. Il n'y aura donc pas une première livraison de 314 pages. **Une seule décision sur la source française règle les deux collisions** si elle est appliquée aussi à la traduction et à la recherche sans copie.

Les 57 statuts se répartissent bien entre un cours et 56 notes de Kunereti. Le relevé de 109 fichiers sous l'ancienne lecture et celui de 166 sous la nouvelle, dans l'[état des lieux](../etat-des-lieux.md), lignes 194 et 223, sont corrects pour le français. Les 164 du scénario 19 appartiennent à son exemple daté du 1er décembre. Dans [D08](../decisions/D08-anglais.md), ligne 29, « les dix traductions publiques » mérite la date du relevé de décembre ou un renvoi au relevé des 160, cité dès la ligne suivante.

**Question 28 proposée.** « Les 57 notes marquées `statut: brouillon` sont hors des dossiers `brouillons/` et ont toutes une traduction. Autorisez-vous la copie et l'indexation de ces 114 pages dès l'ouverture, sous réserve des autres contrôles ? » Répondre oui au critère du dossier conserve la règle actuelle. Répondre non demande de préciser la publication dans le coffre, le lecteur et les traductions en plus des copies. Il serait prématuré de classer définitivement la question 29 sans objet avant cette réponse.

### 2.2. Dossier et statut dans la chaîne effective

La seconde lecture de Claude est bien fondée techniquement. Dans les fichiers d'outillage du coffre, `scripts/osia/schema.yaml`, lignes 25 à 35, et `perimetre.py`, lignes 77 à 101, désignent `brouillons` à toute profondeur, sans distinguer les majuscules. `publication.py`, lignes 39 à 51, ajoute le contrôle du chemin aux deux propriétés de publication et ne teste pas le statut. `scripts/README.md`, lignes 254 à 267, prescrit de sortir une note du dossier pour la publier. La réponse Q7 ne définit pourtant pas elle-même le mot. Le changement de l'outillage donne une indication forte sur le choix probable de l'auteur.

Deux précisions éviteraient de promettre plus que ce qui est vérifié.

- Le contrôle du générateur peut être plus strict. H98 exige un identifiant et une liste dont un élément vaut exactement `notes-publiques`. La fonction `_publiable` seule utilise une appartenance Python et ne vérifie pas l'identifiant. D'autres validations existent dans le coffre. Éviter la formule « n'ajoute pas de règle à lui » du journal, ligne 471, sans vérifier l'équivalence de la chaîne entière.
- H126 vise aussi les images et les dessins bruts. [D12](../decisions/D12-ce-que-le-generateur-lit-et-ecrit.md), lignes 31, 38 et 75, pose l'interdit général, mais la règle locale du fichier sans en-tête ne le rappelle pas. H64 et H100 non plus. Le lecteur actuel cherche les pièces jointes par chemin puis par nom (`js/notes-viewer.js`, lignes 229 et suivantes). **Filtrer les chemins avant chaque résolution**, y compris les replis par nom, la liste des autres noms et les fichiers à télécharger. Essayer une note publique qui montre et lie `cours/P/BROUILLONS/carte.png`, puis un dessin brut et deux images homonymes dont une seule est permise. Exiger zéro copie de ces fichiers interdits, zéro nom obtenu du fichier refusé et aucune requête de son contenu. T5 et R14 éprouvent d'abord la note Thêta.

### 2.3. Ce que la publication retire vraiment

**Correction nécessaire de C25**, [journal, lignes 448 à 459](../elicitation/journal.md), [état des lieux, lignes 217 à 224](../etat-des-lieux.md), H134, question 36 et [D12, lignes 65 et 71](../decisions/D12-ce-que-le-generateur-lit-et-ecrit.md). Le mode miroir est le mode ordinaire décrit par `scripts/publier.sh`. Le programme qui produit les exclusions visite les chemins présents aujourd'hui (`scripts/osia/publication.py`, lignes 54 à 106). Le script applique la liste à tous les commits puis enlève les chemins dont un composant est `brouillons` (`scripts/publier.sh`, lignes 172 à 193). Sa propre remarque, lignes 186 à 190, dit bien pourquoi une liste du jour ne suffit pas pour l'historique.

J'ai exécuté ces filtres dans un dépôt artificiel de deux commits. Deux fichiers publics subsistent à la pointe. Le tableau porte sur ce que `git grep` retrouve dans **les commits accessibles depuis cette pointe après filtrage**.

| Ce qui arrive au fichier fictif | Ancien texte dans l'historique reconstruit |
| --- | --- |
| Il reste au même chemin et ce chemin figure dans les exclusions | Absent |
| Il se trouvait déjà sous `cours/BROUILLONS/`, image comprise | Absent |
| Il change de nom et seul son nouveau chemin est exclu | Présent à l'ancien chemin |
| Il est supprimé avant la construction | Présent à l'ancien chemin |
| Il quitte `cours/` pour `cours/BROUILLONS/` | Présent au chemin qu'il avait dans `cours/` |
| Une ancienne version portait un texte privé fictif. La version actuelle au même chemin est publiable | Présent dans la version antérieure |

Après ajout des trois anciens chemins aux exclusions, leurs trois témoins disparaissent. Le dernier reste, puisqu'il partage le chemin de la version à publier. L'expérience porte sur la sélection par chemins, sans lancement des autres étapes du coffre. Elle ne permet pas de dire qu'une de ces situations a eu lieu dans les notes de l'auteur. [GitHub recommande explicitement de traiter les anciens chemins](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).

**Formulation proposée pour C25.** « À chaque reconstruction en mode miroir, la chaîne retire de la branche reconstruite les chemins actuellement exclus et les chemins interdits par dossier. La disparition d'un fichier de la version courante ne prouve pas l'absence de ses textes antérieurs. » Ajouter les six cas à la recette de l'outillage, avec un témoin textuel unique, et faire vérifier l'historique reconstruit avant envoi. Si l'exigence est de ne publier que la version courante validée, évaluer le mode `instantane` déjà prévu par `publier.sh`, lignes 222 et suivantes. Cette mesure change ce que contient la nouvelle branche. Elle n'efface pas les copies déjà distribuées.

### 2.4. La question 36 mélange trois décisions

1. **Que doit cesser de servir le site ?** Une dépublication ordinaire, une publication accidentelle et la suppression d'un paragraphe sensible dans une note qui reste publique demandent-elles le même délai ? Inclure les extraits dans d'autres copies, les traductions, les images, le registre et les pages relais. Prévoir qui intervient si H72 suspend le retrait pour son volume ou si H120 bloque la mise à jour.
2. **Que peut conserver chaque historique ?** Distinguer celui des notes et celui du site. L'auteur accepte-t-il aussi l'historique du site en cas d'erreur ? A-t-il besoin de pouvoir déclencher un retrait exceptionnel ? Le rappel systématique dans le compte rendu est un choix indépendant.
3. **Quelles preuves sont attendues ?** Constater une absence sur le site, chercher le témoin dans les branches publiées, puis signaler les limites sur les clones, les demandes de fusion et les vues en cache. [La documentation de GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) ne garantit pas la disparition de toutes les copies après un envoi forcé. C29 le dit déjà. La phrase de D12, ligne 65, « ne reste nulle part » le contredit.

Si l'historique des copies est refusé, une autre option mérite de figurer dans D12. Un déploiement de [GitHub Pages par artefact](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages) peut servir les mêmes chemins du site sans enregistrer le HTML fabriqué sur la branche source. Cela change surtout D04, le registre de la livraison précédente, la conservation des artefacts et le contrôle de mise en ligne. Un autre sous-domaine n'est pas une nécessité technique. Cela ne purge ni les artefacts antérieurs ni les caches externes. Le choix reste à faire avant d'écrire des copies sur une branche publique.

## 3. De l'adresse à la note affichée

### 3.1. Deux promesses différentes dans Q9 et Q13

La [ligne 12 du besoin](../elicitation/besoin.md) demande de charger la note. H129 lit « télécharger » comme « vérifier et télécharger si nécessaire ». [D06, étapes 1 à 5](../decisions/D06-verification-et-remplacement.md), H20 et les [essais T44 et R11](../recette.md) permettent trois parcours, même quand GitHub est disponible.

| Ouverture avec JavaScript | Question à GitHub sur la publication | Lecture du Markdown de la note |
| --- | --- | --- |
| Liste encore valable, qui confirme tous les éléments | Aucune | Aucune |
| Liste absente, copie trouvée identique | Oui | Aucune |
| Note modifiée sous le même identifiant et toujours publique | Oui, avec liste fraîche avant remplacement | Oui |

D06, lignes 86 et 87, et la question 35 disent qu'il y a une interrogation à chaque ouverture et qu'un visiteur avec JavaScript ne lit plus une note retirée. La ligne 92 donne l'exception de cinq minutes. R11 l'essaie. Le cas le plus utile à montrer à l'auteur est un retrait une minute après la première visite, suivi d'une seconde ouverture par un ancien lien. **L'ancienne copie peut encore se dire à jour avec l'heure de la première visite, sans interrogation sur la seconde.**

Je proposerais à l'auteur de distinguer deux choix. D'abord, faut-il demander la révision actuelle à chaque ouverture ou tolérer cinq minutes ? Ensuite, devant une révision vérifiée et une empreinte inchangée, faut-il encore télécharger le texte ? En attendant, conserver le « si » de Q13 dans H28 et le README. Mon avis est de vérifier la publication à chaque ouverture si le retrait rapide prime, et de ne relire le corps inchangé qu'à la demande expresse de l'auteur. Documenter le coût dans une salle de cours et la conduite à tenir en cas de refus. Cet avis n'est pas une réponse de l'auteur.

T44 est une bonne vérification de bout en bout. C'est aussi un texte à exécuter à la réalisation. Pour satisfaire la demande de test unitaire, isoler la décision du programme commun. Lui donner l'adresse, le registre, la publication, la liste et les en-têtes factices. Contrôler le fichier retenu, son identité, la langue, la destination, la partie visée et les lectures demandées. Vérifier les exemples de D02 avec des adresses **écrites à l'avance**. Si la même fonction produit l'entrée et le résultat attendu, une erreur commune aux deux sens peut passer. Garder T44 pour l'ordre d'affichage, les requêtes observées et la réponse réelle du serveur de test.

### 3.2. Quand la page introuvable ne reçoit pas la demande

[D01](../decisions/D01-une-note-une-adresse.md), lignes 29 à 32, [D10](../decisions/D10-anciennes-adresses.md), [croquis 06](../analyse/croquis/06-pages-de-secours.md), H97, H103, H128. Une [page 404 de GitHub Pages](https://docs.github.com/fr/pages/getting-started-with-github-pages/creating-a-custom-404-page-for-your-github-pages-site) aide pour une adresse sans fichier. Elle ne s'exécute pas quand un fichier, même périmé, y répond déjà.

| Cas à ajouter à T44 ou T36 | Ce que permet le texte actuel | Résultat que je demanderais |
| --- | --- | --- |
| **D5 sur une copie de B**. Une nouvelle note publique reprend `cours/Alpha.md` avec un autre identifiant. | L'ancien HTML répond 200. H97 masque la copie et refuse de lui substituer une autre identité. La page 404 n'est jamais servie. La nouvelle note n'a pas encore sa copie. | Garder le masquage. Restreindre la promesse de la ligne 12 à une identité stable, ou proposer un lien distinct vers la nouvelle note vérifiée, sans redirection automatique ambiguë. |
| **Relais occupé**. Alpha devient Bêta, puis une autre note reprend le nom Alpha avant la prochaine mise à jour. | Le relais existant conduit à Bêta. H66 ne le remplace qu'à la mise à jour. | Signaler la limite dans la question 19. Tester l'ancienne adresse, le registre d'avant et le registre d'après. |
| **Exception de Kunereti**, si elle est retenue. L'exception est définie par identifiant et aucune copie n'est servie. | T14 et T36 couvrent l'attribution. H128 veut déduire le fichier des chemins avant d'en lire l'identifiant. Deux chemins donnent ici le même nom et aucun ne donne le nom d'exception. | Rendre le réglage disponible au lecteur même sans registre, résoudre les deux identités après contrôle, ou préférer le renommage. Tester dans les deux langues. |
| **Copie manquante, registre d'hier, liste en mémoire**. La 404 a trouvé Iota sur une liste fraîche, mais le lecteur reprend une liste plus ancienne. | Le croquis lui dit que la copie manque. Il ne précise ni la publication transmise ni la durée de cette indication. Le lecteur peut manquer Iota, la redemander dans une autre version ou retomber sur un homonyme. | Transmettre un chemin exact vérifié, une langue, un identifiant et la révision. Revalider ces données. Interdire le repli par nom et la redirection vers une copie pour ce seul trajet. Vérifier aussi rechargement, retour et clic vers une autre note. |
| **Ouverture française avant le lot 9**, avec une traduction publique. | H104 autorise ce lancement. H128 demande déjà au lecteur d'afficher la traduction. Le lecteur bilingue arrive au lot 9. | Préciser le comportement anglais avant ce lot, ou rendre le lot 9 nécessaire à cette promesse. L'état A de T44 n'a aucune traduction. T36 couvre bien le cas anglais une fois le lot livré. |

Le parcours normal de la boucle alléguée est fermé. Le lecteur averti ne repart pas, même quand le registre connaît Iota. T44 le demande. Je n'ai pas trouvé de boucle imposée par les règles. Je contrôlerais que l'avertissement subsiste si la page du lecteur est rechargée alors que le défaut du serveur persiste. H69 donne le registre comme source pour l'anglais de la page introuvable. Il faut donner explicitement priorité à la recherche de H128 quand ce registre n'existe pas encore ou ignore la traduction.

**Coût et noms affichés.** D10 donne une borne de deux questions et une lecture. T44 distingue la lecture de l'en-tête et celle du texte par le lecteur. T36 demande aussi l'en-tête français. Compter séparément les requêtes de liste et de contenu sur l'ensemble des navigations. Le chemin brut ne devient un lien de lecteur qu'après contrôle, y compris celui du français en anglais. Le lecteur actuel appelle `fildAriane(chemin)` dans son refus (`js/notes-viewer.js`, lignes 484 à 492). Conserver le contrôle jusque dans ce refus si la note change entre les deux pages. Restreindre la promesse « ni dans une adresse » aux adresses que le site fabrique. Il ne peut pas retirer de la demande d'origine une chaîne déjà tapée par le visiteur.

### 3.3. Ce que voit le lecteur

- **Q8.** [D09, lignes 37 à 42](../decisions/D09-ce-qui-est-trace-a-l-avance.md), distingue Mermaid, texte, dessin et image. Je garderais le dessin prêt à lire quand il est déjà disponible, avec accord sur H133. Ajouter une erreur de syntaxe et une bibliothèque indisponible avec JavaScript activé. N'enlever le texte qu'après réussite du tracé. Le lecteur actuel lance `mermaid.run` sans attendre sa fin (`js/notes-viewer.js`, ligne 535). La fin du tracé compte aussi pour le retour à l'endroit lu.
- **Q10.** Le [croquis 02](../analyse/croquis/02-bandeau.md), le [scénario 6](../analyse/scenarios/06-lire-une-note-modifiee.md), D01, D06, R06, R08 et R11 s'accordent pour le texte 3. L'ancienne phrase datée, ligne 52 du croquis, est un rappel historique. Le dessin sans dates s'arrête après l'adresse, Gamma donne son nouveau chemin et Zêta anglaise donne celui de la traduction. Ajouter le cas où seule la date de modification existe, pour éviter « adresse, et mise à jour… ». Fixer la phrase anglaise dans ce cas aussi. Les dates de la traduction sont celles de son en-tête. Le traducteur part des métadonnées françaises (`traduction.py`, lignes 834 à 855). Elles ne prouvent pas le jour de la traduction ou de sa relecture.
- **Q11.** Pour D8, Thêta se retrouve au même nom, avec le même identifiant et les mêmes propriétés, sous `cours/brouillons/`. Le chemin suffit à l'écarter. L'étape 2 de D06 et l'exception de l'étape 3 ne doivent pas attendre l'étape 5 pour l'exclure. Rejouer R08 avec la lecture du fichier refusée après réception d'une liste fraîche. Exiger zéro lecture sous le dossier interdit. Masquer aussi le titre de l'onglet, le fil d'Ariane, le lien du pied de page et l'avis anglais qui pourraient encore nommer la source, en plus des quatre éléments du [scénario 8](../analyse/scenarios/08-ouvrir-une-note-retiree.md), ligne 41.
- **Réponses tardives.** D06, ligne 64, rend caduque la première vérification dès le début de la suivante. Je n'ai pas trouvé de chemin conforme qui autorise encore deux écritures concurrentes. Lier aussi à la vérification active les tâches déjà lancées pour les dessins et les diagrammes. Une réponse de liste tardive et un tracé tardif sont deux essais différents.
- **Q14.** En plus de T36 et R09, essayer le passage en anglais d'une traduction sans copie dont la source française cesse d'être publique entre la 404 et le lecteur. Le second contrôle doit retirer le contenu et tout lien dérivé de cette source. Aucun bandeau ne doit présenter comme une copie un texte qui vient d'être chargé directement par le lecteur.

## 4. Une traduction que l'auteur vient de corriger

**L'écart le plus concret entre les nouvelles réponses et la reprise précédente est ici.** Le [besoin](../elicitation/besoin.md), ligne 69, situe le travail dans le coffre. Le tableau de [mise en place](../mise-en-place.md), ligne 488, conclut qu'il suffit de marquer l'en-tête. Or `scripts/README.md` du coffre, ligne 500, situe les corrections directement dans `locale/<code>/` **du dépôt public**. [Le commit public étudié](https://github.com/michaellaunay/NotesPubliques/commit/95bf0a5cd3eb56bcd1f0254abcab4e416f073b5a) est justement une fusion qui porte sur 139 fichiers anglais. Ce fait ne démontre ni une relecture humaine de tous ces fichiers ni leur validation par la future chaîne.

### 4.1. Le chemin manquant entre relecture et copie

1. La publication sur un poste donne J. Le poste tient J pour acquis. L'avis anglais indique une traduction non relue.
2. Sur le même poste, l'auteur corrige une traduction dans le dépôt public et y envoie R, selon la documentation actuelle. Le français n'a pas changé. Cet envoi n'a pas emprunté le tour et le registre de H114.
3. Il synchronise le cache des traductions. `scripts/traduire.sh`, lignes 41 à 54 et 68 à 72, lit un clone du dépôt public et peut terminer sans créer aucun commit. `MEMORISER=1` ne constitue pas un envoi reconnu.
4. Le navigateur qui reçoit une liste fraîche peut voir R. La reprise des copies, [D04](../decisions/D04-mise-a-jour-a-la-publication.md), lignes 128 à 131, refuse R comme état inconnu. L'ancien avis reste dans le HTML servi sans JavaScript. Répéter la reprise ne change rien.

Cette séquence est une conséquence des règles proposées. Je n'ai pas envoyé de correction sur GitHub. Une nouvelle publication complète reconnue peut débloquer la reprise. **Le problème se pose avec un seul poste** et un geste documenté de l'auteur.

Deux solutions cohérentes. La plus petite est de documenter la publication complète à faire après correction, qui relit exactement la révision corrigée, en conserve la traduction et enregistre le nouvel état. La plus directe est de faire passer la livraison des corrections par une commande qui prend le tour, vérifie la source et la destination, note l'envoi avant son départ et enchaîne sur les copies comme la traduction automatique. Dans les deux cas, tenir compte d'une modification concurrente et d'un refus de lecture. Ne pas élargir H125 à toute révision inconnue.

**Essai complémentaire à R09 et T43.** Faire corriger uniquement le texte anglais et son indication de relecture, sans modifier la note française. Faire réussir la mémorisation sans changement à envoyer, constater le refus de R avant la publication reconnue, puis jouer le parcours retenu. Vérifier la révision acquise, le texte et l'avis avant et après mise à jour, avec et sans JavaScript. Changer ensuite la source et essayer une traduction nouvellement produite, puis le retour à un texte source déjà connu.

### 4.2. Ce que prouve l'en-tête

- `scripts/osia/validate.py`, lignes 227 à 229, parle de métadonnées relues par un humain. `traduction.py`, ligne 854, écrit `false` pour une production automatique. L'inverse, « l'auteur a relu tout le texte », ne découle pas de ces deux faits. H132 constitue une **nouvelle convention éditoriale**. La question 34 le reconnaît. Tant que la convention reste ouverte, je réserverais « reviewed by the author » à une attestation explicite portant sur la traduction affichée.
- `memoriser`, lignes 883 à 905, conserve les traductions à jour, corrigées ou non. `_revue`, lignes 908 à 922, peut rendre une version antérieure conservée, avec son en-tête. Les lignes 977 à 1005 montrent aussi que la mémorisation peut être suivie d'un travail de traduction s'il reste des notes à traiter. Distinguer une traduction produite à neuf, une version retrouvée et une traduction simplement enregistrée en mémoire.
- **Question à ajouter à la 34.** « Une traduction peut-elle être proposée aux moteurs et recevoir sa copie avant votre relecture si l'avis le dit, ou doit-elle attendre cette relecture ? » Q6 et le brief rendent la première lecture plausible. Q12 confirme que l'auteur vérifiera les traductions et ne dit pas quand. Si la seconde réponse est retenue, l'effet s'étend au lecteur, à la 404, aux sommaires et au plan du site, au-delà de l'avis.

Les références opérationnelles anciennes de la mise en place sont à rafraîchir. Dans la version lue du coffre, la reprise des traductions est aux lignes 290 à 303 de `publier.sh`, la décision de pousser aux lignes 371 à 382 et l'envoi forcé ligne 382. Dans `traduire.sh`, voir les lignes 77 à 88. La condition sur une valeur non vide et le cas de lecture en échec après découverte d'une branche demeurent des points à traiter avant de compter sur cette reprise.

## 5. Reprise après le huitième rapport

### 5.1. Une sauvegarde perdue pendant la fusion

[H122](../elicitation/hypotheses.md), [moyens Git, lignes 113 à 116](../decisions/README.md), [mise en place, lignes 500 à 527](../mise-en-place.md), T42, question 27. Sur Git 2.53.0, les deux pertes du rapport précédent et le troisième cas de Claude ne se reproduisent plus avec la fusion. L'annexe les conserve comme témoins. Le fichier personnel suivant existe **avant** les vérifications, l'index n'a aucune modification préparée, et aucune commande concurrente ne touche au dossier.

1. L'exemplaire écarte les chemins correspondant à `*~*`. L'auteur a enregistré un fichier `essai` et garde un brouillon non suivi `essai~HEAD` à côté. De son côté, la branche du site ajoute `essai/index`.
2. Les cinq lectures prévues réussissent. Le chemin entrant `essai/index` et le chemin personnel `essai~HEAD` ne sont ni égaux ni parents l'un de l'autre. Le conflit concerne le fichier **suivi** `essai`.
3. La fusion range la version locale du fichier en conflit sous `essai~HEAD`, à la place du brouillon, puis rend le code 1. `git merge --abort` rend 0 et supprime `essai~HEAD`. L'original de ce brouillon non enregistré est perdu. Le fichier suivi se retrouve, lui, dans son état initial.

| Variante | Fusion | Après abandon |
| --- | --- | --- |
| Aucun brouillon | Conflit normal, Git crée le chemin de secours | Chemin enlevé |
| Brouillon ignoré présent | Écrasé par le contenu local | Absent |
| Même brouillon non ignoré | Git refuse la fusion avant d'écraser | Brouillon intact, aucune fusion à abandonner |
| Dossier local contre fichier reçu | Le chemin `essai~` suivi du nom complet du commit reçu est écrasé par le contenu distant | Absent |

La règle de la ligne 505, « ce sont ceux que la mise à jour écrit », est fausse. **Git peut inventer un chemin pour matérialiser le conflit.** Ce n'est pas le cas limite de la ligne 527 où l'auteur crée le fichier après comparaison. J'ai ajouté, dans l'essai, `git -c merge.directoryRenames=false merge-tree --write-tree --name-only -z HEAD REÇU`. Sur les quatre variantes, le code est 1 et le chemin de secours figure dans les conflits. Voir [la documentation de Git 2.53](https://github.com/git/git/blob/v2.53.0/Documentation/git-merge-tree.adoc).

Je garderais la fusion, avec arrêt du geste automatique sur un conflit prévisible. Pour une résolution manuelle, travailler dans un autre exemplaire propre ou mettre le travail personnel à l'abri avant de commencer. Une prédiction réutilise les réglages effectifs du dépôt et ne voit pas un changement fait ensuite. Je n'en déduis pas une garantie générale. Ajouter les deux sens du conflit à T42. La question 27 doit aussi mentionner le coût de la résolution d'un conflit dans l'exemplaire de travail et les limites de l'abandon.

### 5.2. Un code de succès ne suffit pas

La phrase « ne dépend pas des réglages de l'auteur » de H122 est trop forte. J'ai donné à [`branch.main.mergeOptions`](https://git-scm.com/docs/git-config) trois valeurs sur un historique divergent simple, en gardant exactement le geste de la ligne 506. À l'arrivée la branche porte une nouvelle version d'Alpha. Le travail de l'auteur porte sur un autre fichier.

| Réglage | Code | Ce que porte la branche locale après le geste |
| --- | ---: | --- |
| Aucun | 0 | Deux parents, nouvelle Alpha |
| `--squash` | 0 | Ancien sommet, nouvelle Alpha préparée dans l'index |
| `--no-commit` | 0 | Ancien sommet, fusion en cours, nouvelle Alpha préparée |
| `-s ours` | 0 | Deux parents, mais ancienne Alpha. Le test d'ascendance du reçu réussit. |

Ce dernier essai montre une **intégration incomplète locale**. Je n'ai pas montré que la vérification d'avant envoi laisserait partir l'ancienne Alpha. Sur ce jeu, ajouter `-c branch.main.mergeOptions=` a rétabli le résultat attendu dans les trois cas. Viser le nom réel de la branche. Avant de passer à la suite, contrôler aussi qu'aucune fusion ne reste en cours, que le reçu est intégré et que la zone correspond à celle du reçu lorsque l'auteur n'y a pas touché. Vérifier la préservation des modifications étrangères à cette zone.

### 5.3. Ce que la mémoire protège et quand la reprise ne suffit pas

**Le cas du rapport précédent est corrigé.** Après J puis J2, la lecture de J0 inconnue ne déplace plus l'état acquis. L'envoi du site exige encore une vérification de sa propre branche. J'ai trouvé les limites suivantes.

- **T43, dernière partie, ligne 145.** Il demande de couper juste avant et juste après chaque écriture du fichier de mémoire, puis d'obtenir J2 avec deux reprises. Couper juste avant de noter l'intention d'envoyer J2, ou juste après cette écriture mais avant l'appel à Git, laisse le serveur à J. Les deux reprises lisent J avec exactitude. Aucune ne publie des notes. Le premier cas laisse l'ancien état acquis, le second laisse une tentative à fermer. **Seule une nouvelle publication peut créer J2 dans ces deux cas.** Garder l'attente de T43 pour le cas où le serveur a reçu J2. Distinguer aussi le refus, la perte de réponse et l'arrêt après écriture de l'acceptation. Le remplacement commun de la liste et de l'état acquis corrige bien le défaut des deux fichiers.
- **Toute première publication sans réponse.** Le poste a noté l'envoi J, sans état acquis précédent. La relecture exacte montre J. D04, ligne 129, et H120 reconnaissent la tentative, tandis que la ligne 131 refuse toute lecture sur ce poste et la ligne 56 dit de publier d'abord. Donner priorité à la preuve d'une tentative notée, puis traiter l'absence de repère. Restreindre l'interdiction de départ aux mises à jour des copies. La chaîne doit pouvoir faire sa première publication ou établir un nouveau repère par une publication contrôlée.
- **Envoi des notes en suspens.** D04, ligne 39, demande le plan de l'étape 4 avant d'avoir lu le réglage, le registre et le site. L'étape 4 fabrique à blanc, ce que H120 interdit tant que l'envoi attend. Les mêmes lignes parlent d'une commande sans envoi qui ne fait que dire la liste, tandis que le tableau ligne 57 et H25 lui font refaire les copies locales. Définir un diagnostic minimal en lecture seule qui commence par le périmètre et le registre, et qui sait ne rien trouver avant l'ouverture. Préciser le sort de `make copies` sans option sous H120. T41 essaie le refus d'envoyer depuis l'exemplaire de l'auteur. Ajouter la préparation locale et le cas de deux envois de notes encore notés, dont seul le plus ancien est retrouvé. Je n'ai trouvé aucune autorisation de publier des copies en passant outre le refus.
- **Fermeture de l'envoi du site.** D04, lignes 91 à 109, traite maintenant les présences et la fermeture retrouvée sur la même relecture, avant d'effacer une ligne. Pour un historique complet, je n'ai pas retrouvé le double classement du rapport précédent. En cas d'historique incomplet, la dernière ligne « en suspens » ne doit pas être devancée par une conclusion d'absence. Exiger une preuve d'absence avant la ligne 3, y compris si l'on voit la fermeture mais qu'il manque un parent. T37 et T40 doivent garder ces deux vérifications distinctes.
- **Verrou H107.** J'ai lancé un vrai client Git vers un dépôt local via deux pilotes Python, avec attente avant l'annonce. Le premier transmet le descripteur du verrou au second. Si le second l'omet, un autre tour peut entrer alors que Git vit encore. Transmis aux deux passages, le verrou tient. La règle corrigée couvre ce cas. L'essai depuis les véritables points d'entrée reste à faire.

### 5.4. Un ancien sommet absent de l'exemplaire réservé

La syntaxe `ADMETTRE=ACQUIS..LU` et la conservation des anciens sommets répondent à la réutilisation d'une admission connue. Un nom de commit ne garantit cependant pas que le poste en garde les objets dans le bon exemplaire.

J'ai cloné un serveur local à S0 dans l'exemplaire réservé. L'auteur a envoyé S1 depuis son exemplaire, où le pas 5 de D04 place justement l'envoi accepté. Sans nouvelle lecture de l'exemplaire réservé, le site a reçu une nouvelle fin S2 repartant de S0, d'un seul envoi, sans réutiliser de sommet. Dans l'exemplaire réservé qui vient de recevoir S2, `git merge-base --is-ancestor S1 S2` rend 128 et `git update-ref` vers S1 aussi. Cet exemplaire n'a jamais reçu S1. Refaire une lecture de S2 ne l'aide pas. Après transfert local de S1 depuis l'exemplaire de l'auteur, les codes sont 1 et 0 comme attendu.

**Conserver la référence et les objets au moment où S1 devient acquis**, y compris après un envoi depuis l'exemplaire de l'auteur, au plus tard avant toute réécriture voulue. Ne publier le nouveau repère local qu'après avoir assuré la conservation. Rejouer avec un arrêt entre conservation et mise à jour du fichier de mémoire. En cas d'objet manquant, signaler le besoin d'un autre exemplaire. Je n'ai pas trouvé de double admission du même passage lorsque l'historique exigé reste disponible et que H123 est tenu. Le maintien de ces objets localement est à inclure dans la question sur une purge exceptionnelle.

### 5.5. Le modèle autorise une reprise qu'interdit H125

Le programme [ordres_de_passage.py](../../scripts/ordres_de_passage.py), lignes 87 à 109, permet au premier poste de repartir sur la publication du second. Les 28 valeurs de D04 sont justes pour ce programme. La question 24 et D04, ligne 175, disent encore que le premier peut corriger son envoi. H125 et les lignes 46 et 130 de D04 prescrivent ici un arrêt.

J'ai fait une expérience sur une copie de la fonction `ordres`. Dans `repartir`, ligne 89, remplacer la condition par `if (not tour_commun and bati != source) or reprises >= reprises_max:`. Cela emprunte la sortie signalée dès que l'autre poste a changé la source. Pour chaque départ, appeler `ordres(False, None, True, 2, depart)`, puis `bilan`. Compter aussi les fins où les deux premiers champs du monde diffèrent, même en cas d'erreur signalée.

| Site au départ | Modèle | Ordres | Envoi dépassé | Arrêt signalé | Fin en retard | Dont silencieuse |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| A | Actuel | 2 128 | 1 260 | 0 | 0 | 0 |
| A | Avec le refus | 40 | 18 | 33 | 0 | 0 |
| D | Actuel | 1 967 | 1 288 | 0 | 0 | 0 |
| D | Avec le refus | 43 | 24 | 36 | 6 | 0 |

Le second poste retire Lambda avant que le site l'ait reçue. Il ne voit rien à retirer du site, donc ne change pas sa branche. Le premier poste, qui avait déjà vérifié le départ, y envoie Lambda. Au constat, il refuse la publication du second et s'arrête. **Une commande qui va à son terme et signale le défaut peut laisser le site en retard jusqu'à une nouvelle action**, sans panne ni dépassement du quart. Faire reprendre le site par le poste qui a publié le retrait. Modifier la question 24 et distinguer les fins signalées des corrections effectives. Les ordres se raccourcissent lors des arrêts. Ces nombres ne mesurent aucune fréquence. H112 reste l'hypothèse de fonctionnement normal.

## 6. Contrôles de la spécification

`make -C docs controle` et `make -C docs/fr/lecteur controle` passent sur une copie de travail. Aucun changement dans les fichiers régénérés. Je retrouve 134 hypothèses, 12 décisions, 22 scénarios et 66 essais écrits. Les sept contrôles se terminent à 0, dont les 124 altérations à refuser et les neuf retouches à accepter. **Les 66 essais fonctionnels restent à exécuter.**

J'ai recalculé le choix des langues par les quatre présences finales possibles, puis comparé les ensembles maximaux et le choix final à [deux_langues.py](../../scripts/deux_langues.py), dans les deux ordres. Accord sur les 225 cas, dont 49 sous le premier filtre et neuf sous celui de la paire renommée. L'unique égalité donne bien le français. Ce calcul juge la cohérence des deux pages une fois les règles d'admission appliquées. Il ne distingue pas une traduction relue, un changement limité à l'avis et une correction qui n'a pas franchi H125. Essayer aussi une note renommée **sans changement d'adresse**, par exemple `École.md` devenant `Ecole.md`. H115 exige encore de comparer le chemin. Les neuf cas de déplacement des deux adresses ne jouent pas celui-ci.

J'ai essayé les modifications suivantes, chacune seule dans une copie de `370917d`. **Les sept passent la cible complète.** Les trois premières montrent la limite d'un contrôle de structure face aux réponses de l'auteur. Les autres concernent des propriétés que les programmes cherchent déjà à contrôler.

| Fichier | Modification exacte ou emplacement | Amélioration |
| --- | --- | --- |
| `elicitation/journal.md` | En Q7, remplacer « les brouillons ne doivent pas être caché » par « les brouillons doivent être caché ». | Vérifier le maintien à l'identique des réponses antérieures par rapport à une version de référence, en autorisant l'ajout d'une rectification datée. |
| `elicitation/hypotheses.md` | Vider la cellule « Tranché » de H09, sans supprimer sa colonne. | Pour chaque réponse enregistrée comme reçue, contrôler le lien vers Q et la présence de la conclusion ou de la réserve. |
| `recette.md` | Fin de T44, remplacer « Le navigateur n'a demandé qu'une fois l'adresse de la copie » par « Le navigateur n'a demandé que deux fois l'adresse de la copie ». | Faire de la limite de navigation une assertion du test. Une recherche de mots ne juge pas la propriété. |
| `recette.md` | Ajouter `[Lots](analyse//../lots.md)`. | L'objet `URL` de Node donne `/docs/fr/analyse/lots.md`, inexistant, depuis `/docs/fr/recette.html`. Le contrôle trouve `/docs/fr/lots.md` après réduction des barres. Conserver les segments vides pour la résolution ou refuser les doubles barres internes. |
| `elicitation/hypotheses.md` | En H121, prolonger « À égalité, elle garde la copie française » par « dans l'ancien modèle. Désormais, à égalité, elle garde la copie anglaise ». | Le texte historique satisfait la recherche. La minuscule de la seconde proposition échappe au motif. Isoler la valeur courante. |
| `recette.md` | T36, remplacer « la copie française est gardée, la copie anglaise supprimée » par « la copie anglaise est gardée, la copie française supprimée. Avant, la copie française est gardée, la copie anglaise supprimée ». | Une ancienne attente dans la même cellule suffit. Comparer un résultat unique et structuré au calcul. |
| `recette.md` | T36, inverser le choix de la même façon, puis mettre la seule phrase correcte, précédée de « Ancien résultat, », dans la dernière cellule de références. | `deux_langues.py` cherche dans la ligne réunie. Limiter la lecture à la cellule attendue et vérifier la valeur courante. |

Pour le lien, [lecture.py](../../scripts/lecture.py), lignes 163 à 183, et [verifier.py](../../scripts/verifier.py) doivent conserver la structure que traite le [parseur d'URL](https://url.spec.whatwg.org/#url-parsing). Le contrôle des lignes de tableau perdues a, de son côté, bien refusé deux variantes avec des barres écrites sous forme d'entités, dont une en gras.

## 7. Suivi du rapport précédent et limites

Les numéros renvoient à la section « Huitième rapport de Codex » du [suivi de Claude](README.md), lignes 733 à 758. J'ai regroupé les points qui portent sur la même règle.

| N° | Correction retrouvée | Avis après relecture |
| --- | --- | --- |
| 1 | H122, moyens Git, T42 | Les deux pertes initiales sont corrigées. Le conflit de la section 5.1 reste à traiter. |
| 2 et 3 | H106, D04 pas 2, moyens Git ligne 114, T33 | La comparaison de chaque commit local à ses parents voit l'ajout caché par la fusion. L'intégration ordinaire préserve l'historique local. Contrôler aussi le résultat de la fusion, section 5.2. |
| 4 à 6 | Mise en place, lignes 513, 523, 525, H106 | Distinction entre `pull` et `rebase`, vérification avant de séparer un commit et constat final retrouvés. |
| 7 et 8 | H114, H125, D04, [scénario 19](../analyse/scenarios/19-mettre-en-service.md) étape 8, T43 | L'inconnue J0 est refusée et la publication initiale est prévue. Compléter T43 avec la coupure avant envoi. |
| 9 | H120, D04, T41, croquis 05 | La suspension de tous les changements sur le site ferme le cas. Préciser le calcul du diagnostic et la préparation locale. |
| 10 | H87, H125, T43 | Les deux noms entiers et la mémoire des états quittés sont écrits. Conserver les objets avant la réécriture, section 5.4. |
| 11 à 13 | H107, H116, D04, T37, T40 | Transmission explicite et classement commun retrouvés. Le contrôle de la relecture précède la décision aux deux endroits. |
| 14 et 15 | H97, H124, D06 étapes 2 et 3, T12 | Déplacement et identité des inclusions corrigés. Ajouter le déplacement dans un dossier interdit avec panne de lecture. |
| 16 et 17 | H93, H94, D06 étape 3 bis, D08, T36 | Une première traduction invalide fait écarter le passage français et empêche de garder la copie anglaise. |
| 18 à 20 | H115, H124, D05, D06, D12, T12 et T26 | Vérification active unique, marques par occurrence et usages multiples écrits. Étendre aux rendus asynchrones. |
| 21 à 23 | H121, T36, `make langues` | Décomptes et ordre des langues confirmés indépendamment. Les déclarations contradictoires sont exclues avant le choix. |
| 24 | `lecture.py`, `verifier.py`, `deux_langues.py`, `make eprouver` | Les variantes antérieures ont une suite. Les cas complémentaires sont en section 6. |
| 25 et 26 | Questions 26 et 27, [nouvelle demande](../mise-en-place.md) | Les quatre mesures de la 26 sont réunies. La demande actuelle compte bien cinq propositions écartées. |

**Les cinq écarts.** Je garderais la fusion plutôt que le rebasage corrigé, et je n'interdirais pas toute fusion locale. Je reviens sur le rejet de la préparation à part pour les conflits, où un contrôle préalable a une utilité démontrée. Pour un seul poste, la publication comme preuve suffit sous réserve d'intégrer la correction manuelle des traductions. L'ordre commun entre postes reste à étudier si la réponse à la question 24 change H112. Je soutiens enfin la suspension complète en présence d'un envoi de notes incertain, avec une procédure explicite de reprise des retraits urgents.

**Périmètre de l'audit.** Les essais Git ont porté sur des dépôts temporaires et des serveurs locaux. J'ai lu des fichiers d'outillage du coffre, `Makefile` pour ses commentaires sur la traduction, `scripts/README.md`, `publier.sh`, `traduire.sh` et, sous `scripts/osia/`, des passages de `schema.yaml`, `perimetre.py`, `publication.py`, `validate.py`, `normaliser.py` et `traduction.py` ou les résultats d'une recherche ciblée dans ces fichiers. Aucune note privée lue, aucune commande du coffre lancée. Les lectures GitHub ont porté sur les références, le commit et l'arbre publics et sur la documentation. Aucun essai d'envoi ni de déploiement chez GitHub. Les observations sur le navigateur sont une lecture des parcours, sans réalisation du cache. Je n'ai modifié ni la spécification ni les programmes.

## Annexe. Reproduire les essais locaux

Exécuter le bloc avec Python 3, assertions actives, Git et `git-filter-repo`. J'ai utilisé Git 2.53.0 et `git filter-repo --version` donne `5df1b13a5cfd`. Le bloc crée uniquement des dépôts factices dans un répertoire temporaire, avec le protocole local. Les marqueurs textuels du premier essai remplacent le corps des notes et la liste d'exclusions est fournie à la main. Le bloc joue les filtres par chemins, les contrôles Git pertinents de H122, les réglages de fusion et la conservation de l'ancien sommet. Il ne lance aucune chaîne réelle.

```python
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import os

with TemporaryDirectory() as root:
    maison = Path(root).resolve()
    env = dict(PATH=os.environ["PATH"], HOME=str(maison), GIT_CONFIG_NOSYSTEM="1",
               GIT_ALLOW_PROTOCOL="file", GIT_AUTHOR_NAME="Essai", GIT_COMMITTER_NAME="Essai",
               GIT_AUTHOR_EMAIL="essai@example.invalid", GIT_COMMITTER_EMAIL="essai@example.invalid",
               LC_ALL="C")
    def git(*args, texte=None, ok=True):
        p = run(["git", *args], input=texte, text=True, capture_output=True,
                cwd=repo, env=env, check=ok)
        return p.stdout.rstrip("\n") if ok else p

    def e(nom, texte):
        p = repo / nom
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(texte + "\n")

    def init(n):
        global repo
        repo = maison / n
        repo.mkdir()
        git("init", "-q", "-b", "main")

    def avancer(nom):
        git("add", "-A")
        git("commit", "-qm", nom)
        return git("rev-parse","HEAD")

    # Jeu synthétique. Les exclusions représentent la liste des chemins du jour.
    init("miroir")
    e("cours/Meme.md", "TEMOIN-FIXE")
    e("cours/Revue.md", "TEMOIN-ANCIEN-PRIVE")
    e("cours/Avant.md", "TEMOIN-RENOMME")
    e("cours/Supprimee.md", "TEMOIN-RETIRE")
    e("cours/Projet.md", "TEMOIN-DEPLACE")
    e("cours/BROUILLONS/a.png", "TEMOIN-IMAGE")
    e("cours/Gardee.md", "Texte public")
    avancer("un")
    git("mv","cours/Avant.md","cours/Apres.md")
    git("mv","cours/Projet.md","cours/BROUILLONS/Projet.md")
    git("rm","-q","cours/Supprimee.md")
    e("cours/Meme.md","privée")
    e("cours/Revue.md","version publique")
    e("cours/Apres.md","privée")
    e("cours/Gardee.md","Texte public mis à jour")
    avancer("deux")
    exclusions = maison/"exclusions"
    exclusions.write_text("cours/Meme.md\ncours/Apres.md\ncours/BROUILLONS/Projet.md\n")
    def fil(*opts):
        git("filter-repo","--quiet","--force",*opts)
    fil("--path","cours/","--path-rename","publication/:","--message-callback",'return b"Publication"')
    fil("--paths-from-file",exclusions,"--invert-paths")
    fil("--invert-paths","--path-regex","(?i)(^|/)(brouillons)(/|$)")
    print("pointe",git("ls-tree","-r","--name-only","HEAD").splitlines())
    def temoins():
        return [(l.split(":",1)[1]) for c in git("rev-list","HEAD").splitlines()
                for l in git("grep","-F","TEMOIN-",c,ok=False).stdout.splitlines()]
    print("historique",temoins())
    exclusions.write_text("cours/Avant.md\ncours/Supprimee.md\ncours/Projet.md\n")
    fil("--paths-from-file",exclusions,"--invert-paths")
    print("après retrait des anciens chemins",temoins())

    zone = ("--", "note", "sitemap.xml")
    def verifier(recu):
        assert git("symbolic-ref","HEAD")=="refs/heads/main" and not git("ls-files","--unmerged")
        git("reset", "-q", "HEAD", *zone)
        git("clean", "-q", "-fdx", *zone)
        chemins = git("ls-files", "-z", *zone)
        git("checkout-index", "-q", "-f", "-z", "--stdin", texte=chemins)
        assert not git("ls-files","--others","--directory",*zone)
        git("diff","HEAD","--quiet",*zone)
        assert not git("diff","--cached","--name-only")
        for c in git("rev-list",recu+"..HEAD").splitlines():
            parents=git("show","-s","--format=%P",c).split()
            assert any(not git("diff-tree","-r","--name-only",p,c,*zone) for p in parents)
        assert git("merge-base","--is-ancestor",recu,"HEAD",ok=False).returncode==1
        communs=git("merge-base","--all","HEAD",recu).splitlines()
        assert communs
        libres=[x.rstrip("/") for x in git("ls-files","--others","-z").split("\0") if x]
        for c in communs:
            for x in git("diff","--no-renames","--name-only","-z",c,recu).split("\0"):
                if x:
                    assert not any(x==y or x.startswith(y+"/") or y.startswith(x+"/") for y in libres)
    def fusion(recu):
        return git("-c","merge.directoryRenames=false","merge","--ff","--no-autostash",
                   "--no-overwrite-ignore","--no-edit",recu,ok=False)

    for i,typ in enumerate(("suppression","intermediaire","exclusions")):
        init("ancien"+str(i))
        nom="build/essai"
        e("note/alpha","copie")
        e("article","initial")
        if typ!="exclusions":e(".gitignore","build/")
        if typ!="intermediaire":
            e(nom,"ancien")
            git("add","-f",nom)
        base=avancer("base")
        git("commit","--allow-empty","-qm","fermeture")
        recu=git("rev-parse","HEAD")
        git("switch","-qc","auteur",base)
        git("branch","-M","main")
        if typ=="intermediaire":
            e(nom,"ancien")
            git("add","-f",nom)
            avancer("intermediaire")
        git("rm","-q","--cached",nom)
        if typ=="exclusions": e(".gitignore","build/")
        avancer("sortie")
        e(nom,"brouillon")
        e("article","retouche")
        verifier(recu)
        p=fusion(recu)
        assert p.returncode==0
        assert (repo/nom).read_text().strip()=="brouillon" and (repo/"article").read_text().strip()=="retouche"
        print(typ,"intact")

    for i,typ in enumerate(("temoin","ignore","libre","oppose")):
        init("conflit"+str(i))
        e(".gitignore","*~*\n" if typ!="libre" else "")
        e("note/alpha","ancienne")
        base=avancer("base")
        e("essai" if typ=="oppose" else "essai/index","distant")
        recu=avancer("distant")
        git("switch","-qc","auteur",base)
        git("branch","-M","main")
        e("essai/index" if typ=="oppose" else "essai","local")
        local=avancer("local")
        nom="essai~"+(recu if typ=="oppose" else "HEAD")
        secours=repo/nom
        if typ!="temoin": e(nom,"brouillon")
        verifier(recu)
        rep=git("-c","merge.directoryRenames=false","merge-tree","--write-tree",
                "--name-only","-z","HEAD",recu,ok=False)
        assert rep.returncode==1 and nom in rep.stdout.split("\0")
        p=fusion(recu)
        def lire():return secours.read_text().strip() if secours.is_file() else "absent"
        avant=lire()
        arret=git("merge","--abort",ok=False)
        print(typ,p.returncode,avant,arret.returncode,lire())

    for i, option in enumerate(["","--squash","--no-commit","-s ours"]*2):
        init("choix"+str(i))
        e("note/alpha","ancienne")
        e("article","brouillon initial")
        base=avancer("base")
        e("note/alpha","nouvelle")
        recu=avancer("recu")
        git("switch","-q","-c","auteur",base)
        git("branch","-M","main")
        e("billet","local")
        local=avancer("billet")
        e("article","retouche")
        if option: git("config","branch.main.mergeOptions",option)
        verifier(recu)
        if i>=4:
            p=git("-c","branch.main.mergeOptions=","-c","merge.directoryRenames=false",
                  "merge","--ff","--no-autostash","--no-overwrite-ignore","--no-edit",recu,ok=False)
        else:
            p=fusion(recu)
        n=len(git("show","-s","--format=%P").split())
        contenu=git("show","HEAD:note/alpha")
        print(option or "normal","neutralisé", i>=4, p.returncode, n, contenu)
        if i>=4 or not option: assert (p.returncode,n,contenu)==(0,2,"nouvelle")
        assert (repo/"article").read_text().strip()=="retouche"

    init("auteur")
    auteur = repo
    e("article","public")
    s0 = avancer("base")
    serveur=maison/"depot.git"
    reserve=maison/"reserve"
    git("clone","--bare","--no-local","-q",auteur,serveur)
    git("clone","--no-local","-q",serveur,reserve)
    e("note/alpha","copie")
    acquis=avancer("envoye par l'auteur")
    git("push","-q",serveur,"main")
    ref="refs/heads/main"
    lu=git("commit-tree",s0+"^{tree}","-p",s0,"-m","fin nouvelle")
    git("push","-q","--force-with-lease="+ref+":"+acquis,serveur,lu+":"+ref)
    repo=reserve
    git("fetch","-q","origin")
    assert git("rev-parse","origin/main")==lu
    etiquette="refs/copies/quitte"
    def lecture():
        return (git("merge-base","--is-ancestor",acquis,lu,ok=False).returncode,
                git("update-ref",etiquette,acquis,ok=False).returncode)
    print("réserve seule",lecture())
    git("fetch","-q",auteur,ref+":"+etiquette)
    print("après conservation locale",lecture())
```
