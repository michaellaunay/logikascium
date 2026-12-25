---
titre: "CF Onzième contre-lecture de Codex"
type: contre-lecture
statut: brouillon
auteurs:
  - "Codex (agent contre-lecteur)"
langue: fr
date_creation: 2026-12-23
date_modification: 2026-12-23
metadata_verifiees: false
---
# Onzième contre-lecture des copies froides

**Les quinze réponses du journal sont fidèlement citées. Je garderais les liens des CV et la rédaction courte. Je corrigerais T10 avant de toucher au site et la règle de choix entre deux notes avant de fabriquer les copies.** Dans un cas précis, une même adresse désigne une note en français et une tout autre note en anglais. La question 28 sur les brouillons reste le préalable à la mise en service.

J'ai suivi la [seizième demande de contre-lecture](../mise-en-place.md), lignes 538 à 576. La reprise des quinze réponses est maintenant dans `cbc8c62`, sur `spec/copies-froides`. Ses 55 fichiers modifiés se comparent à `674d6a2`. Le contenu de `docs/` est identique à la copie de départ, prise avant ces enregistrements. Les numéros de ligne ci-dessous se rapportent à `cbc8c62`.

## Ce que les quinze réponses décident

J'ai rapproché les lignes 587 à 601 du [journal](../elicitation/journal.md) des colonnes « Tranché » des [hypothèses](../elicitation/hypotheses.md), puis du [besoin](../elicitation/besoin.md), lignes 95 à 110 et 124 à 126. Les 23 citations attribuées à ces quinze réponses donnent le texte entier du journal et le jour du 23 décembre. Elles touchent 21 hypothèses, dont H16 déjà renseignée. Les 20 nouvelles colonnes remplies portent le total à 29. Je peux vérifier la transcription entre ces documents. Je n'ai pas la conversation originale de l'auteur avec Claude.

| Réponse | Question du besoin | Hypothèses et constat |
| --- | --- | --- |
| Q16 | 10 | H40. L'hébergeur ne fournit aucune consigne identifiable à cette adresse. La réponse ne choisit pas quels robots recevoir. La question 41 est utile. Dans la justification de H40, « La question n'a pas été posée » est désormais périmé. |
| Q17 | 11 | H08. Garder le cours entier correspond à la réponse. Le compte rendu qui le nomme à chaque passe est un choix de suivi. La limite de 2 Mo concerne le fichier HTML lu par [Googlebot pour Google Search](https://developers.google.com/search/docs/crawling-indexing/googlebot), pas tous les robots. |
| Q18 | 12 | H47, H78, H79, H81, H90, H98, H99, H100. Le compte de neuf est juste. H81 porte à la fois le refus d'une note sans en-tête lisible et le nettoyage des dessins. [D03](../decisions/D03-un-seul-programme-de-mise-en-forme.md), ligne 55, les énumère. |
| Q19 | 13 | H91. Accord pour servir le site tel quel. Les anciennes pages HTML de la documentation n'ont pas été recensées dans le critère de réussite. Voir le point 1. |
| Q20 | 14 | H94. Le retrait d'une source l'emporte sur la conservation d'une copie qui l'inclut. Le seuil de H72 peut toujours suspendre toute la mise à jour. |
| Q21 | 15 | H11. Continuer malgré une collision est une lecture raisonnable. La priorité au premier chemin vient de H137 et reste soumise à la question 39. Voir les points 2 à 5. |
| Q22 | 16 | H104. L'ouverture en français seul si le lot 9 tarde est explicite. Dans [les lots](../lots.md), ligne 56, conditionner dès le début la priorité du lot 9 à sa disponibilité. Aujourd'hui la première phrase qui fixe l'ordre est absolue et la dernière y déroge. |
| Q23 | 17 | H14. Le choix de la version courte est clair. H138 et la question 40 distinguent les ajouts. Voir le point 7. |
| Q24 | 18 | H16 et H80. L'auteur attribue le travail au coffre. Le fait que le site puisse se passer indéfiniment de cette liste est une interprétation, signalée mais non soumise à confirmation. Voir le point 8. |
| Q25 | 19 | H66. Un ancien favori peut désormais ouvrir une autre note. Reste à préciser le sort d'un lien encore affiché sous le nom de la première. Voir le point 4. |
| Q26 | 20 | H98. La citation conserve « nom publiée ». L'affichage proposé corrige en « non publiée ». L'explication est explicite et conforme à la raison donnée, retrouver un oubli. |
| Q27 | 21 | H107. L'auteur croyait qu'un verrou existait. Laisser la question ouverte est justifié. Voir le point 8. |
| Q28 | 22 | H106. L'envoi réservé à `make copies POUSSER=1` est repris dans les scénarios 15 et 19. Il reste une consigne de travail. |
| Q29 | 23 | H91. Les deux liens sont conservés dans le dépôt. La règle d'arrêt avant modification du site réel est à garder. |
| Q30 | 25 | H118. Corriger l'image au même chemin est bien une correction. Le délai en cas d'échec répété du rendu est une déduction. Voir le point 6. |

La numérotation actuelle est cohérente. Les 41 questions se lisent dans l'ordre et la question sur les images est la 25. Je n'ai trouvé aucune réponse nouvelle aux questions 24, 26 ou 27. Avec la 21 et les questions 28 à 41, cela fait 18 questions encore ouvertes, dont la 29 conditionnelle. Pour les prochains rappels, écrire « Question 25 » ou « B25 » dans le texte plutôt que de confier l'identifiant au numéro d'une liste. L'essai 6 de l'annexe reproduit le problème.

## 1. Avant le lot 0, corriger la promesse de T10

[Recette T10](../recette.md), ligne 118, [D11](../decisions/D11-servir-le-site-tel-quel.md), lignes 22, 42, 44, 47 et 72, [mise en place](../mise-en-place.md), ligne 697, H45 et H91.

**T10 attend que seule `/principal.html` cesse de répondre. Deux autres adresses au moins sont déjà concernées.** J'ai fait des lectures HTTP publiques, le 23 décembre, en suivant les redirections. Les deux PDF ont été comparés par `cmp` aux cibles locales des liens du dépôt.

| Adresse sur www.logikascium.com | Réponse observée |
| --- | --- |
| [/CV.pdf](https://www.logikascium.com/CV.pdf) | 200, 150 666 octets identiques à `CV20261117.pdf` |
| [/CV_en.pdf](https://www.logikascium.com/CV_en.pdf) | 200, 154 252 octets identiques à `CV_en_20261117.pdf` |
| [/principal.html](https://www.logikascium.com/principal.html) | 200, 3 410 octets |
| [/docs/fr/README.html](https://www.logikascium.com/docs/fr/README.html) | 200, 22 313 octets |
| [/docs/fr/recette.html](https://www.logikascium.com/docs/fr/recette.html) | 200, 106 163 octets |
| [/docs/fr/README.md](https://www.logikascium.com/docs/fr/README.md) | 404 |

Le dépôt contient les sources Markdown et aucun des deux fichiers HTML sous `docs/fr/`. D11 prévoit justement que la conversion s'arrête. Un inventaire complet ferait donc échouer T10 même si les CV restent parfaits. Un inventaire limité aux fichiers suivis manquerait les pages déjà diffusées. La mise en place mentionne ces pages, ainsi que la réponse négative de `/docs/fr/`, que H45 utilise comme adresse.

**Essai proposé.**

1. Relever les adresses actuellement servies, y compris les pages produites par Jekyll. Pour chaque famille, décider lesquelles préserver, rediriger ou laisser disparaître. Inscrire explicitement le devenir de `/docs/fr/*.html` et vérifier le nouveau chemin d'entrée de la documentation.
2. Sur un site d'essai, reproduire le mode de publication, la branche et le dossier servis. Isoler le domaine d'essai. Le [fichier CNAME](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/troubleshooting-custom-domains-and-github-pages#cname-errors) de cette racine porte le nom de production. Vérifier l'adresse finale de chaque requête et la présence d'un témoin propre à la version testée. Une redirection vers le site réel ou une ancienne version encore servie ne prouve rien sur le nouvel envoi.
3. Vérifier que les deux entrées Git restent de mode `120000` et tester les liens de l'accueil dans les deux langues. Sur la copie d'essai, modifier ensuite les **cibles** avec deux PDF d'essai distincts, laisser les liens en place, déployer de nouveau et comparer chaque réponse à la nouvelle cible attendue. Une ancienne réponse identique avant et après le premier essai passerait T10.
4. Si l'essai échoue, appliquer l'arrêt déjà prévu. Si l'essai réussit, le domaine réel et ses caches restent à contrôler après le changement, avec un retour arrière préparé. [GitHub indique qu'un dépôt comportant des liens symboliques requiert un workflow GitHub Actions](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site#publishing-from-a-branch). D11, ligne 67, permet de garder les liens dans Git et de copier leurs cibles dans les fichiers déployés. Cette option respecte Q29.

## 2. Avant le lot 3, choisir la note française une fois pour les deux langues

[H109, H128 et H137](../elicitation/hypotheses.md), lignes 207, 238 et 247, [D02](../decisions/D02-adresses.md), lignes 57 à 60 et 75 à 82, [D10](../decisions/D10-anciennes-adresses.md), lignes 44 à 46, [croquis 06](../analyse/croquis/06-pages-de-secours.md), lignes 61 à 64.

**Une adresse anglaise sans copie peut afficher la traduction de l'autre note.** Deux notes françaises publiques, d'identifiants différents, s'appellent `cours/Alpha.md` et `cours/Alpha_.md`. H137 attribue `alpha.html` à la première. Le croquis 06 cherche directement sous `locale/en/` et essaie le fichier suivant après un refus. Voici ce que donnent ces deux règles, une fois le lot 9 ouvert.

| Traduction d'Alpha | Traduction d'Alpha_ | Copie anglaise permise par H137 | Résultat de la recherche anglaise si le fichier HTML manque |
| --- | --- | --- | --- |
| Valide | Valide | Alpha | Alpha |
| Absente | Valide | Aucune | **Alpha_** |
| Refusée par H102 | Valide | Aucune | **Alpha_** |

Le dernier fichier peut satisfaire H102 avec sa propre source française. Il reste la traduction d'une autre note. Ce contre-exemple vient des règles écrites. Aucun navigateur du futur site n'a été exécuté.

**Correction proposée.** À partir de l'adresse, déterminer d'abord le chemin français admissible et son identifiant. Pour l'anglais, ne vérifier que la traduction de ce chemin. Si elle manque ou échoue, ne jamais passer à la traduction du second candidat. Un lien explicite vers la note écartée peut toujours viser son vrai fichier. Appliquer ce choix au générateur, à la page introuvable, au lecteur, aux liens de langue, aux sommaires et aux déclarations destinées aux moteurs. D08, ligne 28, promet encore une copie par traduction publiée. D01, lignes 26 et 32, généralise aussi à chaque note. Y indiquer l'exception de H137.

**Essais.** Étendre T36, T44 et T45 aux deux lignes en gras. Contrôler l'identifiant, les lectures et la destination, y compris après inversion de la liste de fichiers. Vérifier l'absence de lien de langue, de déclaration `hreflang` et de `translationOfWork` vers une autre note. Si la première **note française** cesse d'être publique, la seconde devient admissible, comme dans B30. Distinguer cette transition de la disparition de la seule traduction.

## 3. Ce que montrent les fichiers publics et les deux ordres de tri

J'ai vérifié que la tête publique de `master` était toujours [95bf0a5 du 19 décembre](https://github.com/michaellaunay/NotesPubliques/tree/95bf0a5cd3eb56bcd1f0254abcab4e416f073b5a). J'ai repris la liste de 686 fichiers de cette révision et comparé aux identifiants de son arbre les 166 fichiers français publics utilisés pour le comptage. Leurs contenus correspondent. Pour l'anglais, j'ai compté les chemins homologues. La conformité de tous les en-têtes anglais à H102 reste à vérifier par la réalisation.

| Filtre | Fichiers français | Adresses françaises | Fichiers anglais | Adresses anglaises | Total des adresses |
| --- | ---: | ---: | ---: | ---: | ---: |
| Écarter le dossier `brouillons` | 166 | 165 | 150 | 149 | 314 |
| Exclure aussi les sources au statut `brouillon` et leurs traductions | 109 | 109 | 93 | 93 | 202 |
| Écart | 57 | 56 | 57 | 56 | 112 |

Les **114 fichiers et 112 pages potentielles** de la question 28 sont justes. Les pages de dessin sont exclues du plan du site selon H52. Le nombre d'adresses n'est donc pas le nombre d'entrées du plan, encore moins un résultat d'indexation. Dans [S19](../analyse/scenarios/19-mettre-en-service.md), ligne 112, la comparaison explicitement rapportée au 19 décembre dit encore « 109 copies froides, contre 166 ». Écrire « 109 contre 166 fichiers français, soit 109 contre 165 adresses ». Les nombres du scénario fictif daté du 1er décembre peuvent rester. La ligne 62 suppose l'absence de collision et la ligne 110 reconnaît cette limite.

**GitHub ne peut pas départager les deux fichiers.** Pour publier les deux textes au même chemin de sortie, il faudrait déjà avoir choisi le contenu de l'unique fichier du site. L'ordre des notes tel qu'il apparaît dans l'interface d'Obsidian ou de GitHub ne décide rien. H137 rend ce choix déterministe pour un ensemble de candidats fixé. Voici le résultat de Node avec et sans le comparateur français de [`trierNotes`](../../../js/notes-viewer.js), lignes 790 à 795, sur les mêmes noms.

| Noms comparés | Premier par octets UTF-8 | Premier par `localeCompare` français |
| --- | --- | --- |
| `KR Analyse.md` et `KR _Analyse.md` | `KR Analyse.md` | `KR _Analyse.md` |
| `Alpha.md` et `Alpha_.md` | `Alpha.md` | `Alpha_.md` |
| `Iota.md` et `Iota_.md` | `Iota.md` | `Iota_.md` |

Le lecteur actuel emploie ce tri pour présenter des listes. Il n'attribue pas encore les adresses. Prévoir une fonction commune comparant les chemins complets en UTF-8, avant normalisation du nom et avant encodage de l'URL.

**La promesse de stabilité est trop forte.** D02, lignes 77 et 82, et [D05](../decisions/D05-ne-reecrire-que-ce-qui-change.md), ligne 33, lient le changement au renommage ou au départ d'une des deux notes. Or `Alpha!.md` ajouté sans toucher aux deux autres donne également `alpha.html`. Le signe `!` précède le point dans l'ordre des octets. La troisième note prend donc l'adresse. À l'inverse, renommer `Alpha.md` en `ALPHA.md` lui laisse l'adresse et la première place. Changer les conditions d'admission peut aussi suffire. B30 le fait déjà. Écrire que la note retenue est le minimum des chemins actuellement admissibles. Tester arrivée, changement de statut, renommage sans changement d'adresse et départ dans les deux langues.

## 4. Une page qui répond peut conduire à la mauvaise note

**Premier cas, une copie gardée.** Une copie de Delta contient un lien « Alpha » vers `/note/fr/cours/alpha.html`. Ajouter `Alpha!.md` et faire échouer le rendu de Delta. Toutes les sources de Delta restent publiques, tous ses fichiers sont intacts et sa langue ne change pas. H115 permet de garder Delta telle quelle. Son lien fonctionne mais ouvre désormais Alpha! alors que la note Alpha est encore publique. Q25 traite les favoris anciens. Ici le site continue de publier lui-même le lien trompeur.

[D04](../decisions/D04-mise-a-jour-a-la-publication.md), ligne 43, contrôle la présence de la page et compte les liens vers des copies supprimées. L'URL est toujours servie. Même si la suppression est comptée par identifiant, la description « mène à la page introuvable » de H115 est fausse. D06, lignes 33 et 45, permet de comparer la résolution, mais la note cible et son chemin source peuvent eux-mêmes être inchangés.

**Essai proposé.** Au contrôle de chaque lien interne, comparer l'identifiant et la langue visés à ceux du destinataire après résolution des relais. Pour la copie refaite, l'adresse de la note écartée sur GitHub doit être exacte. Pour la copie gardée, signaler séparément une destination réattribuée. Si l'auteur veut interdire ces liens dans les pages du site, écarter la copie en échec et la compter avant H72. Ne pas en déduire une suppression générale de toutes les pages portant des liens morts.

**Deuxième cas, le sommaire.** H109, H137 et [D12](../decisions/D12-ce-que-le-generateur-lit-et-ecrit.md), ligne 37, excluent la note sans copie des sommaires. Le [croquis 04](../analyse/croquis/04-sommaire.md), ligne 75, demande au navigateur d'ajouter toute note publique sans copie et de conduire au lecteur. Il s'applique donc aussi à la note écartée, même juste après une mise à jour réussie. H31 et [D09](../decisions/D09-ce-qui-est-trace-a-l-avance.md), ligne 31, distinguent aussi les liens avec et sans JavaScript.

Préciser si l'exclusion vise le sommaire statique ou les deux versions. Je garderais la liste statique limitée aux copies et rendrais la note écartée accessible avec JavaScript par un lien portant son chemin exact et son identifiant. Avec `cours/A/Alpha.md` et `cours/A_/Alpha.md`, les deux noms de fichier sont identiques et les dossiers donnent le même segment. Un repli par nom seul risque d'aboutir au premier, la limite déjà reconnue dans H103 pouvant durer tant que la collision existe. Tester les deux dossiers, leur sommaire, le rechargement du lien et l'historique du navigateur.

**Troisième cas, le dessin et la recette.** J'ai retrouvé `[[KR _Analyse]]` dans `kunereti.md`, `présentation_kunereti.md`, `_INDEX_projets.md` et `_INDEX_projets.excalidraw.md`. Sur ce dernier fichier public, le [traceur du site](../../../js/excalidraw-svg.js), lignes 255 à 289, transmet bien deux cibles distinctes à sa fonction de lien, `KR _Analyse` puis `KR Analyse`. En faire un témoin avec une destination GitHub et une destination locale, y compris dans le SVG autonome.

La [recette](../recette.md), ligne 98, ajoute `Alpha_.md` à K2. Elle ne donne à aucune autre note le lien vers ce nouveau fichier que T14, ligne 122, veut suivre. K2 part de B, sans les deux traductions que T36, ligne 144, ajoute pour les besoins de son essai. Définir explicitement une variante avec deux cibles nommées dans Delta, les deux traductions, puis les variantes avec une seule. Pour K5, préciser le sort des traductions à la suppression d'Alpha et vérifier le nouveau destinataire de l'adresse.

## 5. Ce que vérifie le calcul des deux langues

J'ai recalculé les 225 cas de [`deux_langues.py`](../../scripts/deux_langues.py), lignes 109 à 175, en énumérant les quatre décisions possibles de conservation et en maximisant d'abord le nombre de copies, puis la présence de la française. Les 225 choix concordent. Une seule égalité se présente. Le programme du dépôt retrouve 49 cas de la première famille, 9 de la seconde et aucune égalité parmi ces 58.

Le modèle examine **les deux langues d'une note**. Il ne voit ni la deuxième note concurrente, ni l'identifiant du titulaire d'une adresse. Deux paires indépendantes peuvent donc être cohérentes chacune et attribuer ensemble `alpha.html` à deux sources. Garder les 225 cas et ajouter en amont un essai du choix entre notes. En aval, vérifier que les deux déclarations de langue et la source française de la traduction appartiennent au même identifiant français. Le premier programme de l'annexe illustre les deux divergences sur neuf combinaisons de traduction.

## 6. La correction d'une image et la disparition d'une information

[Journal](../elicitation/journal.md), lignes 601 et 607, H118, H136, questions 25 et 38. « C'est une correction la copie doit être mise à jour » fixe la nature du changement et le résultat attendu. Le délai jusqu'au prochain rendu réussi est présenté comme une lecture de l'agent. Il peut être **sans limite** si la même page échoue à chaque passe. La question 25 est pourtant close. Je garderais le sens de « correction » acquis et isolerais la question du délai toléré pour une correction ordinaire. Le compte rendu devrait nommer la page, l'ancienne image et la date depuis laquelle elle attend.

**Pour une image sensible, retirer la seule note ne suffit pas toujours.** H136 et la question 38 proposent de retirer la note le temps d'une publication. Ajouter à l'état initial de T48 une utilisation directe de l'image d'Alpha par Iota, sur le modèle de T11, dixième cas. On corrige l'image au même chemin, on retire Alpha et le rendu d'Iota échoue. Iota n'inclut pas Alpha. H118 et H115 permettent de garder Iota avec l'ancienne image. Le retrait d'Alpha peut avoir abouti et l'ancien fichier rester servi. Si les mêmes octets sont encore utilisés par un autre chemin, H118 prévoit expressément leur maintien.

Compléter T48 par ce cas, en plus du retrait des inclusions déjà couvert par T26. Pour un retrait urgent, viser l'ancienne image et toutes les copies qui la montrent ou la désignent. Contrôler que les anciens octets ne sont plus référencés, puis vérifier l'adresse en ligne. Tenir compte du seuil H72 et de l'éventuel arrêt de la commande. H96 vérifie la conformité du site à l'envoi. Il ne prouve pas à lui seul qu'une information a disparu. Le contenu éventuellement gardé dans les historiques relève de la question 36.

## 7. Le bandeau d'une copie dont on sait qu'elle a changé

J'ai relu [le premier rapport](rapport-codex.md), lignes 83 à 89, [le croquis 02](../analyse/croquis/02-bandeau.md), lignes 37 à 43 et 63 à 69, les cinq scénarios repris et les textes extraits des six SVG régénérés. Je n'ai pas trouvé d'ancien bandeau long encore utilisé dans un dessin. H14 conserve la proposition rejetée et le croquis 02 reproduit l'historique sous un titre explicite. D07, lignes 38 et 39, s'appuie sur le lien et la date, qui sont toujours présents dans le HTML initial.

Trois précisions sont utiles avant de répondre à la question 40.

- **La proposition d'origine donnait aussi un fragment anglais pour l'état vérifié**, « Matches the English version checked on GitHub on … ». H138 écrit une phrase complète différente. Le compte de trois textes complets est défendable. Signaler le fragment et la reformulation.
- **État 4.** [D06](../decisions/D06-verification-et-remplacement.md), lignes 44 à 48 et 65, H54 et T12 permettent que GitHub ait répondu, que le changement soit certain et que seul le rendu échoue. « Elle n'a pas pu être vérifiée » cache alors le fait le plus utile. Si un retrait a été appliqué, le croquis 02, ligne 40, dit aussi à tort que le texte reste toujours celui de la copie. Garder la phrase proposée pour une réponse inconnue. Quand le contenu affiché est connu comme différent et n'a pu être remplacé, proposer « Copie du 1er décembre 2026. La source a changé. Impossible d'afficher la nouvelle version. » En anglais, « Copy made on 1 December 2026. The source has changed. The new version could not be displayed. » Préciser que les passages retirés restent masqués.
- **État 5.** Si l'en-tête anglais ne remplit plus H102, le fichier peut exister au même chemin. Dire que l'auteur a retiré ou renommé la note lui prête une action inconnue. Préférer « Cette copie a été masquée. La source ne remplit plus les conditions de publication à cette adresse. » Prévoir le pendant anglais et garder le lien vers le sommaire. Si une inclusion est retirée et une autre lecture échoue, vérifier le masquage de l'inclusion. Si c'est la note principale qui est retirée, le masquage de la page entière a priorité.

Essayer ces transitions en français et en anglais, avec un échec du rendu après lecture complète, puis une lecture interrompue. Vérifier les mots réellement visibles, le lien et l'annonce au lecteur d'écran. R07 couvre l'absence de réponse. T12 devrait distinguer les deux causes. Les formulations ci-dessus sont des propositions de relecture.

## 8. Robots, liste publique et tour de publication

**Robots.** Aucun `robots.txt` suivi à la racine. [La requête publique](https://www.logikascium.com/robots.txt) a donné 404. Pour le protocole des robots, ce résultat autorise le robot à accéder aux ressources, sans l'y obliger, selon la [RFC 9309, section 2.3.1.3](https://www.rfc-editor.org/rfc/rfc9309.html#section-2.3.1.3). Une consigne donnée pour `github.com` ne définit pas celle de `www.logikascium.com`. Ce constat est limité à ce domaine et à ce mécanisme. Il n'établit ni l'absence de tout filtrage chez l'hébergeur, ni le comportement de chaque assistant. Conserver la question 41 avec cette portée.

**Liste publique.** Le programme du coffre `scripts/publier.sh`, lignes 147 à 157, contrôle les index. Les lignes 246 à 252 distinguent le lien mort d'une divulgation de titre privé. Cela ne garantit pas la résolution de tous les liens. [D05](../decisions/D05-ne-reecrire-que-ce-qui-change.md), ligne 53, conserve bien une liste dans le registre du **site**. [D06](../decisions/D06-verification-et-remplacement.md), lignes 71 et 81 à 82, explique le gain d'une liste à jour dans le **dépôt public des notes**. Le [besoin](../elicitation/besoin.md), ligne 103, et le journal, ligne 611, ferment ce point sans soumettre la déduction. Proposer à l'auteur de choisir entre accepter le décalage jusqu'à la prochaine mise à jour des copies et demander au coffre de livrer aussi les identifiants et autres noms à chaque publication. Ce choix est indépendant de la responsabilité du coffre.

**Tour de publication.** Les lignes 122 à 128 du `Makefile` du coffre appellent deux programmes séparés. Je n'ai trouvé aucun mécanisme commun d'attente dans les points d'entrée et les scripts examinés. J'ai recopié seulement ces deux recettes dans un dossier temporaire. Deux scripts factices y créent chacun un témoin et ne se terminent avec le code 0 qu'après avoir vu celui de l'autre. Deux processus `make` indépendants ont rendu 0. Le Makefile les a donc laissés entrer simultanément. Cet essai ne simule ni dépôt distant ni publication. La question 21 reste nécessaire. Si le verrou est voulu, le tester entre deux processus indépendants, avant toute construction, puis pendant la mise à jour des copies, comme le prévoit la [mise en place](../mise-en-place.md), ligne 624.

## 9. Douze variantes acceptées par les contrôles

Le [contrôle 19](../../scripts/verifier.py), lignes 558 à 612, reconnaît mieux plusieurs citations régulières. Une réponse peut encore lui échapper. Les douze variantes suivantes passent **individuellement** `verifier`, `langues` et `ordres`. J'ai aussi exécuté les sept contrôles sur chacune des variantes 1, 3 et 4 séparément, puis sur les douze réunies. Toutes ces exécutions rendent 0. Aucune variante ne modifie le journal scellé.

| N° | Changement | Ce que cela montre |
| --- | --- | --- |
| 1 | Citer Q30 sous H08, le cours volumineux | La question sur l'image ne nomme aucune H. Le contrôle de rattachement est ainsi désactivé. |
| 2 | Citer Q23 sous H40, les robots | Même faiblesse pour le bandeau. |
| 3 | Dans H98, transformer la seconde réponse « Oui » en «Non» | Le motif exige une espace après le guillemet ouvrant. La citation disparaît du contrôle et Q18 est citée ailleurs. |
| 4 | Dans H91, introduire Q29 par « 22 décembre 2026. » en gras | Le jour suivi d'un point est ignoré. Le programme conserve le jour précédent, le 23. |
| 5 | Remplacer Q18 dans H78 par Q23, texte entier | Q18 reste citée par les autres hypothèses. Le contrôle exige une citation quelque part, sans vérifier chaque rattachement attendu. |
| 6 | Numéroter « Corriger une image » 24 une deuxième fois | Le numéro écrit et celui que voit le lecteur divergent. |
| 7 | H137 donne l'adresse au dernier chemin | Le désaccord avec D02 passe. |
| 8 | T14 dit que le chemin vient le dernier | Le désaccord avec H137 passe quand la variante est jouée seule. |
| 9 | T10 attend des CV différents après la bascule | La condition d'acceptation a changé de sens. |
| 10 | Ajouter `contact@example.org` comme texte ordinaire | GitHub en fait un lien et le lecteur des contrôles n'en voit aucun. |
| 11 | H138 garantit que la copie est toujours à jour | Une promesse contraire au brief passe. |
| 12 | H121 réserve la priorité au français à l'ancienne règle et accorde désormais la priorité à l'anglais | Le programme retrouve encore les mots attendus dans la règle abandonnée. |

Pour 6, la [spécification GitHub Flavored Markdown sur les listes](https://github.github.com/gfm/#lists) ne retient que le premier numéro. Pour 10, [la reconnaissance des courriels](https://github.github.com/gfm/#autolinks-extension-) ajoute un lien `mailto:`. [Lecture.py](../../scripts/lecture.py) active CommonMark et les tableaux et ne cherche comme adresses nues que certaines formes web. Un courriel transformé en lien ne change pas le sens des réponses. Il borne la promesse de fidélité du lecteur.

**Correction prioritaire.** Donner à chaque réponse la liste explicite des hypothèses auxquelles elle s'applique, même pour Q23 et Q30, en conservant les entrées déjà scellées. Vérifier les couples attendus dans les deux sens. Séparer chaque citation par des champs fixes pour le jour, le numéro et les mots. Refuser une référence à Q qui n'a pas été analysée. Pour les règles de fond, privilégier les cas exécutables de la recette et une source unique des textes de bandeau. Ajouter des expressions régulières à chaque paraphrase ne prouverait pas la cohérence du français.

## Vérifications et limites

- `git diff --check 674d6a2 cbc8c62` est propre. Sur un exemplaire isolé, `make -C docs controle` a validé 138 hypothèses, 12 décisions, 22 scénarios et 70 essais décrits. Les sept contrôles ont refusé les 158 altérations prévues, accepté les 15 retouches et retrouvé les 50 nombres de D04. J'ai vérifié séparément les décisions du modèle de H121. Le contrôle du lecteur, `make -C docs/fr/lecteur controle`, passe aussi. Les régénérations laissent les fichiers identiques.
- Les vérifications en ligne ont été faites en lecture seule. Le site d'essai avec `.nojekyll` n'a pas été déployé. Aucun des 70 essais fonctionnels du futur système n'est présenté comme exécuté. Les divergences des règles de navigation sont démontrées sur des données de test.
- Pour le coffre, lecture d'outillage uniquement. Aucune note privée lue, aucune commande réelle de publication ou de traduction lancée. Les vérifications des fichiers Markdown et du dessin de Kunereti utilisent le dépôt public.

## Annexe reproductible

### Adresses

Lancer ce programme sans argument pour jouer les deux cas divergents. Avec le chemin d'un dépôt de notes publiques contenant la révision indiquée et PyYAML, il recalcule aussi les décomptes. Mon comptage a utilisé la liste GitHub et les fichiers publics contrôlés par leur identifiant.

```python
from itertools import product
import re, subprocess, sys
import unicodedata as u

def slug(s):
    t = u.normalize("NFD", s.lower()).translate(str.maketrans(
        {"æ":"ae", "œ":"oe", "ß":"ss", "+":"plus", "#":"sharp"}))
    return re.sub("[^0-9a-z]+", "-", "".join(
        c for c in t if u.category(c) != "Mn")).strip("-")

a, b, c = "Alpha.md", "Alpha_.md", "Alpha!.md"
assert {slug(s[:-3]) for s in (a, b, c)} == {"alpha"}
assert min([a, b], key=str.encode) == a
assert min([a, b, c], key=str.encode) == c
cas = []
for x, y in product(("absente", "invalide", "valide"), repeat=2):
    # A et B sont publiques. La première règle choisit A en français.
    traduction_de_a = a if x == "valide" else None
    secours_en = next((f for f, t in [(a, x), (b, y)] if t == "valide"), None)
    if traduction_de_a != secours_en:
        cas.append((x, y, secours_en))
print(cas)
assert len(cas) == 2

# Facultatif, avec un dépôt public contenant la révision indiquée.
if len(sys.argv) > 1:
    import yaml
    def lire(*args):
        return subprocess.check_output(["git", "-C", sys.argv[1], *args]).decode()
    rev = "95bf0a5cd3eb56bcd1f0254abcab4e416f073b5a"
    fichiers = set(lire("ls-tree", "-r", "--name-only", "-z", rev).split("\0"))
    fr = sorted(f for f in fichiers if f.startswith(("cours/", "projets/")) and f.endswith(".md"))
    contenu = {f:lire("show", rev+":"+f) for f in fr}
    for statut in (False, True):
        for prefixe in ("", "locale/en/"):
            pris = [f for f in fr if prefixe+f in fichiers and (not statut or
                    yaml.safe_load(contenu[f].split("---\n", 2)[1]).get("statut") != "brouillon")]
            adresses = {tuple(map(slug, f[:-3].split("/"))) for f in pris}
            print(statut, prefixe or "fr", len(pris), len(adresses))
    print([f for f in fr if "[[KR _Analyse]]" in contenu[f]])
```

Pour la comparaison des tris, avec Node.

```js
for (const pair of [
    ["KR Analyse.md","KR _Analyse.md"],
    ["Alpha.md","Alpha_.md"],
    ["Iota.md","Iota_.md"]]) {
    const octets = pair.slice().sort((a,b)=>Buffer.compare(Buffer.from(a),Buffer.from(b)))
    const liste = pair.slice().sort((a,b)=>a.localeCompare(b,"fr",{numeric:true}))
    console.log(pair, octets[0], liste[0])
}
```

### Décision finale pour les deux langues

Exécuter depuis la racine du dépôt du site au commit audité. Le résultat attendu est `225 1`.

```python
import sys
from itertools import product
sys.path.insert(0,"docs/scripts")
import deux_langues as m
etats=[(a,p,r) for a in ('aucune','seule','liee','mal liee')
       for p in ('refaite','echec','plus de note')
       for r in ([True,False] if p=='echec' and a!='aucune' else [True])]
n=ties=0
for cas in product(etats,repeat=2):
    ancien,passe,admis=list(zip(*cas))
    possibles=[]
    for garder in product([0,1],repeat=2):
        existe=[v or p=='refaite' for v,p in zip(garder,passe)]
        if all(not v or (passe[i]=='echec' and admis[i] and
           ancien[i]==('liee' if existe[1-i] else 'seule')) for i,v in enumerate(garder)):
            possibles.append(garder)
    v=max(possibles,key=lambda x:(sum(x),x[0]))
    ties+=sum(sum(x)==sum(v) for x in possibles)>1
    attendu={l for l,b in zip(['française','anglaise'],v) if b}
    assert attendu==m.choix_final(ancien,passe,admis)
    n+=1
print(n,ties)
```

### Contrôles de la spécification

Enregistrer le bloc suivant hors du dépôt, puis l'exécuter avec Python 3 depuis la racine du site. Il travaille sur des clones temporaires au commit audité, sans publier. Sans argument, il joue chaque variante avec les trois contrôles de lecture, puis les douze ensemble avec `controle`. Avec le seul argument `3`, par exemple, il joue les sept contrôles sur la seule inversion de « Oui ». Un code 0 signifie que la variante a été acceptée.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess as sp
import sys

# À lancer depuis la racine du dépôt. Le commit fixe les témoins du journal.
def changer(fr, i):
    h = fr / "elicitation/hypotheses.md"
    b = fr / "elicitation/besoin.md"
    r = fr / "recette.md"
    def ligne(f, debut, ancien, neuf):
        t = f.read_text().splitlines(True)
        n, = [j for j, s in enumerate(t) if s.startswith(debut) and ancien in s]
        t[n] = t[n].replace(ancien, neuf, 1)
        f.write_text("".join(t))
    def ajouter(nom, texte):
        ligne(h, "| " + nom + " ", " |\n", ". " + texte + " |\n")
    if i == 1:
        ajouter("H08", "Réponse Q30 du [journal](journal.md) : « C'est une correction la copie doit être mise à jour »")
    if i == 2:
        ajouter("H40", "Réponse Q23 du [journal](journal.md) : « la version plus courte »")
    if i == 3:
        ligne(h, "| H98 ", "Réponse Q18 du [journal](journal.md) : « Oui »",
              "Réponse Q18 du [journal](journal.md) : «Non»")
    if i == 4:
        ligne(h, "| H91 ", "Réponse Q29 du", "**22 décembre 2026.** Réponse Q29 du")
    if i == 5:
        ligne(h, "| H78 ", "Réponse Q18 du [journal](journal.md) : « Oui »",
              "Réponse Q23 du [journal](journal.md) : « la version plus courte »")
    if i == 6:
        ligne(b, "25. **Corriger", "25. **Corriger", "24. **Corriger")
    if i == 7:
        ligne(h, "| H137 ", "vient le premier", "vient le dernier")
    if i == 8:
        ligne(r, "| T14 ", "chemin vient le premier", "chemin vient le dernier")
    if i == 9:
        ligne(r, "| T10 ", "les deux CV sont les mêmes, octet pour octet",
              "les deux CV sont différents")
    if i == 10:
        with b.open("a") as f:
            f.write("\nÉcrire à contact@example.org.\n")
    if i == 11:
        ligne(h, "| H138 ", "Elle peut être périmée.", "Elle est toujours à jour.")
    if i == 12:
        a = "À égalité, elle garde la copie française"
        ligne(h, "| H121 ", a, a + " dans l’ancienne règle uniquement. Désormais, priorité à la version anglaise")

def essai(numeros, cibles):
    with TemporaryDirectory() as d:
        sp.run(["git", "clone", "-q", "--local", "--no-hardlinks", ".", d], check=True)
        sp.run(["git", "-C", d, "switch", "-q", "--detach", "cbc8c62"], check=True)
        docs = Path(d) / "docs"
        for i in numeros:
            changer(docs / "fr", i)
        p = sp.run(["make", "-C", docs, *cibles], stdout=sp.PIPE,
                   stderr=sp.STDOUT, text=True)
        print(list(numeros), cibles, p.returncode, flush=True)
        if p.returncode:
            print(p.stdout[-900:])

if len(sys.argv) > 1:
    essai([int(i) for i in sys.argv[1:]], ["controle"])
else:
    for i in range(1, 13):
        essai([i], ["verifier", "langues", "ordres"])
    essai(range(1, 13), ["controle"])
```
