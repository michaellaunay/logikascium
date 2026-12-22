---
titre: "Copies froides des notes : journal d'élicitation"
type: journal
statut: actif
auteurs:
  - "Claude (agent), réponses de Michaël Launay"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-22
metadata_verifiees: false
---
# Journal d'élicitation

Règles de ce fichier :

- on y **ajoute**, on n'y réécrit pas ;
- quand deux réponses se contredisent, la plus récente l'emporte et la contradiction est signalée ;
- ce que l'agent a dû supposer va dans [hypotheses.md](hypotheses.md), et c'est le porteur du projet qui tranche.

Le rôle tenu ici est celui d'un analyste : aucune solution n'est proposée dans ce journal. Les choix techniques sont dans [../decisions/](../decisions/README.md), et ils sont tous à l'état de proposition.

## Entrée 1, 16 décembre 2026 : lecture du brief

Le [brief](../brief.md) mélange cinq choses de nature différente. Les séparer est la première tâche.

| Phrase du brief | Nature | Ce qu'il fallait demander |
| --- | --- | --- |
| « elles ne sont pas référencées par Google » | Désir | Par quels moteurs ? Quelle adresse doit ressortir : celle du site, ou celle de GitHub ? |
| « si le navigateur […] n'a pas activé javascript aucune notes n'est affichée » | Besoin | Que doit-on voir sans JavaScript : le texte, les schémas, de quoi passer d'une note à l'autre ? |
| « pour les notes du répertoire projets ou cours » | Contrainte | Les sous-dossiers ? Les dessins ? Les brouillons ? Les notes d'autres dossiers vers lesquelles elles renvoient ? |
| « un mécanisme de cache "froid" » | Solution | À garder de côté : ce n'est pas un besoin. Mais que veut dire « froid » : qui le refait, et quand ? |
| « une copie non forcément à jour de la note disponible sur github » | Règle | Où le dit-on ? Avec quelle date ? Que devient la phrase quand la copie est à jour ? |
| « très clair pour le référencement ou l'internaute qui voit le cache » | Règle, deux destinataires | Clair pour un moteur, est-ce jusque dans le titre et l'extrait qu'il affiche ? |
| « je suis en train de traduire en anglais les notes de ces deux dossiers » | Contrainte | Où sont les traductions ? Qui les produit ? Sont-elles relues ? |
| « qu'il faudra lié à l'affichage en anglais » | Besoin | Qu'est-ce que l'affichage en anglais : la page d'accueil, le lecteur de notes, les copies ? |
| « j'assume qu'il y ait plus de contenu en français qu'en anglais » | Règle | Que montre-t-on, en anglais, d'une note qui n'est pas traduite ? |
| « réalise une spec détaillée […] dans un répertoire docs/fr/, utilise ma méthologie » | Consigne de réalisation | Rien : c'est une consigne pour l'agent, pas un besoin du site. |

Ce que le brief ne dit pas :

- qui refait les copies, et à quel moment ;
- ce que devient la copie d'une note retirée du domaine public ;
- ce que voit un visiteur dont le navigateur exécute JavaScript : la copie, ou la note du jour ;
- quelle adresse porte une copie, et ce que devient cette adresse quand la note change de nom ;
- si une traduction doit être annoncée comme automatique ;
- à quoi l'on saura que cela marche.

Aucune de ces questions n'est technique. Toutes changent le logiciel.

## Entrée 2, 16 décembre 2026 : ce que l'existant répond déjà

Ce projet n'est pas un démarrage de zéro : il s'ajoute à un site, à un lecteur de notes et à une chaîne de publication qui existent. Avant d'interroger le porteur du projet, l'agent a donc lu l'existant. Les questions ci-dessous n'ont **pas** été posées : un fichier y répond. Le détail et les mesures sont dans [../etat-des-lieux.md](../etat-des-lieux.md).

| # | Question | Réponse trouvée | Où |
| --- | --- | --- | --- |
| C1 | Où est « la note disponible sur GitHub » ? | Dans le dépôt `michaellaunay/NotesPubliques`, branche `master`. Ce dépôt est entièrement dérivé du coffre privé : il est reconstruit et poussé en force à chaque publication, donc aucun numéro de commit n'y survit | `scripts/publier.sh` du coffre, README du dépôt public |
| C2 | Qui publie, et comment ? | L'auteur, par `make publier POUSSER=1` depuis son coffre. Sans `POUSSER`, la commande simule : elle construit sans rien envoyer | idem |
| C3 | Qu'est-ce qui rend une note publique ? | Deux propriétés de son en-tête : `confidentialite: publique`, et `publication` qui contient `notes-publiques`. Le lecteur refuse d'afficher une note qui ne les porte pas | README public ; garde-fou de `js/notes-viewer.js` |
| C4 | Comment retire-t-on une note ? | `depublier`, puis `make index`, un commit, et `make publier POUSSER=1`. L'historique du dépôt public est réécrit : la note disparaît aussi des versions passées | README public |
| C5 | Où sont les traductions ? | Dans `locale/en/` du dépôt public, sous le même chemin et le même nom de fichier que la note française. Une traduction a son propre `uid`, porte `langue: en`, désigne sa source par `uid_source` et retient `empreinte_source`. Son titre et son résumé sont traduits ; le code et les cibles des liens ne le sont pas | `scripts/README.md`, `osia/traduction.py` et `schema.yaml` du coffre |
| C6 | Qui traduit ? | Un modèle de langage, lancé par `make traduire=anglais` (`DOSSIER=projets,cours` pour s'y limiter) ou par chaque publication. Une traduction porte `metadata_verifiees: false` et ne se corrige pas à la main. Une traduction dont la source a disparu est supprimée | idem |
| C7 | Combien de traductions dans les deux dossiers aujourd'hui ? | Aucune n'est publiée au 6 décembre 2026 : les dix notes de `locale/en/` sont toutes dans `Idées et concepts` | dépôt public, commit `aa8cec8` |
| C8 | Comment le site choisit-il sa langue ? | La page d'accueil porte un dictionnaire français et anglais. Le choix du visiteur est mémorisé par son navigateur (`logikascium-lang`) ; à défaut c'est la langue du navigateur. Le lecteur de notes, lui, n'existe qu'en français | `index.html`, `notes.html` |
| C9 | Comment le lecteur affiche-t-il une note ? | Tout se passe dans le navigateur : il demande la liste des fichiers à GitHub, lit le texte de la note, puis met en forme le Markdown, les liens entre notes, les transclusions, les encadrés, les diagrammes Mermaid, les formules et les dessins Excalidraw | `js/notes-viewer.js`, `js/excalidraw-svg.js` |
| C10 | Que voit-on aujourd'hui sans JavaScript ? | Une phrase qui renvoie à GitHub sur la page des notes ; un paragraphe de présentation sur la page d'accueil | balises `noscript` de `notes.html` et `index.html` |
| C11 | Le site aide-t-il les moteurs ? | Non : ni plan du site, ni consignes aux robots, ni adresse canonique. HTTPS est disponible mais n'est pas imposé | essais du 16 décembre 2026 (`/sitemap.xml` et `/robots.txt` répondent 404), réglages GitHub Pages |
| C12 | Comment le site est-il servi ? | Par GitHub Pages, depuis la branche `main` du dépôt `logikascium`, avec une construction Jekyll : un fichier `.md` du dépôt y devient une page. Il n'y a ni programme côté serveur, ni redirection | réglages GitHub Pages ; `principal.md` est servi en `principal.html` |
| C13 | Une note déplacée doit-elle garder ses liens ? | Oui : « un dossier déplacé […] ne doit pas casser les liens déjà diffusés » | commentaire de `js/notes-viewer.js`, commit `ef4a031` |
| C14 | Combien de notes sont concernées ? | 91 notes dans `cours/` et 59 dans `projets/`, 17 dessins, près d'un millier de diagrammes | mesure du 16 décembre 2026 |
| C15 | Sous quelle licence les notes sont-elles publiées ? | CC BY-SA 4.0, sauf mention contraire dans la note | README public |

## Entrée 3, 16 décembre 2026 : première série

Quatre questions, de la plus structurante à la moins structurante. Chaque réponse est recopiée telle qu'elle a été choisie.

| # | Question | Pourquoi elle compte | Réponse |
| --- | --- | --- | --- |
| Q1 | Les copies froides sont mises à jour par qui, et à quel moment ? | Elle décide où vit le générateur et quel âge peut atteindre une copie | **Avec `make publier`.** « `make publier POUSSER=1` enchaîne sur la mise à jour des copies. Une copie n'est en retard que si cette étape échoue, ou si une traduction arrive après coup. » |
| Q2 | Quand vous dépubliez une note, que tolérez-vous pour sa copie froide ? | Elle décide si les copies peuvent être rangées dans le dépôt du site, ou doivent être mises en ligne sans laisser d'historique | **À la prochaine mise à jour.** « La copie disparaît du site quand les copies sont régénérées. Son texte reste lisible dans l'historique Git du dépôt du site. Le plus simple. » |
| Q3 | Un visiteur dont le JavaScript fonctionne arrive sur une copie froide, depuis Google par exemple : que voit-il ? | Elle décide si la copie est une page à part entière ou un simple relais vers le lecteur | **La version à jour, d'office.** « La page remplace son contenu par la note relue sur GitHub. La copie ne sert plus qu'aux robots et aux navigateurs sans JavaScript. » |
| Q4 | Jusqu'où la mention « copie, pas forcément à jour, de la note disponible sur GitHub » doit-elle être visible ? | Elle fixe le titre, la description et le bandeau de chaque copie | **Dans la page.** « Bandeau en tête de page (date de la copie, lien vers l'original sur GitHub) et déclaration aux moteurs par les métadonnées. Titre et extrait affichés par Google restent ceux de la note. » |

Réponses proposées et écartées, pour mémoire :

- Q1 : une commande à part, lancée quand l'auteur le décide ; une tâche automatique chez GitHub.
- Q2 : un retrait immédiat avec historique toléré ; un retrait immédiat et sans trace, comme pour le dépôt public.
- Q3 : la copie qui se vérifie et propose la version à jour ; la copie telle quelle, sans aucun appel à GitHub.
- Q4 : la mention jusque dans l'extrait des résultats de recherche ; la mention jusque dans le titre.

## Entrée 4, 16 décembre 2026 : seconde série

Deux questions, sur l'anglais.

| # | Question | Pourquoi elle compte | Réponse |
| --- | --- | --- | --- |
| Q5 | En affichage anglais, que faire d'une note de `cours/` ou `projets/` qui n'a pas encore de traduction ? | Elle décide du contenu des sommaires anglais et de ce que deviennent les liens entre notes | **Absente de l'anglais.** « L'index anglais ne liste que les notes traduites. Un lien d'une note traduite vers une note non traduite mène à la version française, signalée comme telle. » |
| Q6 | Les traductions sont automatiques et non relues : faut-il le dire au lecteur ? | Elle décide d'un second avis sur les pages anglaises | **Oui, et lier l'original.** « Avis du type "Machine translation, not reviewed — the French original is the reference", avec un lien vers la note française. » |

Réponses écartées : pour Q5, la note listée avec une étiquette « French », ou listée dans une section à part ; pour Q6, un simple « traduit du français », ou rien.

## Entrée 5, 16 décembre 2026 : critère d'arrêt

Le critère était : pouvoir décrire, sans rien inventer, qui fait quoi depuis la modification d'une note jusqu'à la page servie à un visiteur ou à un robot.

Il est atteint pour le chemin principal : l'auteur publie (C2), la publication met à jour les copies (Q1), les copies vivent dans le dépôt du site (Q2), elles sont servies telles quelles à qui n'exécute pas JavaScript et remplacées par la note du jour pour les autres (Q3), elles disent ce qu'elles sont dans la page et dans leurs métadonnées (Q4), et l'anglais ne montre que ce qui est traduit (Q5) en prévenant que la traduction est automatique (Q6).

Il ne l'est pas pour une quarantaine de points de détail : la forme des adresses, ce que dit le bandeau après le remplacement, ce qu'on voit à la place d'un diagramme, le sort d'une adresse quand la note change de nom, ce que fait la commande quand la mise à jour échoue. Aucune question n'a été posée sur ces points, parce qu'un choix par défaut raisonnable existait. Ce choix est écrit dans [hypotheses.md](hypotheses.md) : il est donc contestable, ligne par ligne.

## Entrée 6, 16 décembre 2026 : ce que les réponses ont déplacé

- **Q3 est la réponse la plus rentable.** La question opposait deux pages : la copie, et la note affichée par le lecteur. La réponse en fait une seule : la même adresse sert la copie à ceux qui ne peuvent pas faire mieux, et la note du jour aux autres. Il n'y a donc pas un « site des copies » à côté du lecteur, mais une adresse par note.
- **Q1 et Q2 se lisent ensemble.** On dépublie une note en relançant `make publier POUSSER=1` (C4), et cette commande met à jour les copies (Q1). « À la prochaine mise à jour » veut donc dire, en pratique, « dans la même commande, sauf panne ».
- **Q2 crée une différence assumée avec le dépôt public.** Là-bas, une note retirée disparaît aussi de l'historique. Ici, le texte de sa copie reste dans l'historique du dépôt du site. C'est su et accepté ; la question se reposera le jour où la note à retirer est sensible. Elle figure dans les questions ouvertes de [besoin.md](besoin.md).
- **Q4 ne contredit pas le brief, mais elle le resserre.** Le brief veut que la copie soit « très claire pour le référencement ». La réponse écarte le titre et l'extrait des résultats de recherche : il reste le bandeau dans la page et les métadonnées. Conséquence à vérifier : le bandeau ne doit pas devenir l'extrait affiché par le moteur.
- **Q3 laisse un vide que Q4 ne comble pas.** Une fois la copie remplacée par la note du jour, la page n'est plus une copie : que dit alors le bandeau ? Ni le brief ni les réponses ne le disent. C'est une hypothèse.
- **Q5 ne contredit pas la page d'accueil.** La page d'accueil anglaise renvoie déjà à des notes françaises en le signalant (« in French »). Q5 parle des sommaires, qui ne listent que les traductions ; les liens isolés suivent la seconde phrase de la réponse : ils mènent au français, et le disent.

## Entrée 7, 16 décembre 2026 : ce que la contre-lecture a dit de ce journal

Trois contre-lecteurs ont attaqué la spécification ([contre-lecture](../contre-lecture/README.md)). Quatre de leurs remarques visent ce journal. Elles sont consignées ici sans réécrire les entrées qu'elles visent : c'est la règle du fichier.

| Remarque | Elle est fondée ? | Ce qu'il faut en retenir |
| --- | --- | --- |
| L'en-tête du journal dit qu'« aucune solution n'est proposée », et les entrées 3 et 4 listent des « réponses proposées et écartées » qui sont des solutions | Oui | Les six questions ont été posées sous forme de choix, et un choix a la forme d'une solution : « une commande à part », « une tâche automatique chez GitHub ». La méthode demande à l'analyste de ne rien proposer pendant l'élicitation. **L'écart est réel** : les réponses Q1 à Q6 ont été choisies parmi des options écrites par l'agent, et non dictées. Elles restent les réponses du porteur du projet ; il peut les reformuler avec ses mots |
| L'élicitation s'est arrêtée avant son critère : l'entrée 5 laisse « une quarantaine de points de détail » sans question | Oui | Deux séries, six questions. Le reste est devenu des hypothèses : il y en a 93, dont huit marquées d'une étoile. La question que [besoin.md](besoin.md) classe première, les brouillons, n'a jamais été posée. La suite normale de ce journal est une troisième série, sur les huit étoiles |
| L'entrée 1 annonce « cinq choses de nature différente » et son tableau en montre six | Oui | Six : désir, besoin, contrainte, solution, règle, consigne de réalisation |
| Les constats C1, C2, C5 et C6 ont pour source des fichiers du coffre, alors que la consigne proposée aux agents interdit de lire le coffre | Oui, en partie | Seuls des fichiers d'outillage du coffre ont été lus : son `Makefile`, la présentation de ses programmes, le programme de publication, celui de traduction et le schéma des en-têtes. Aucune note privée n'a été lue. La consigne proposée dans la [mise en place](../mise-en-place.md) a été corrigée pour le dire : l'outillage se lit, les notes non |

Aucune réponse du porteur du projet n'est modifiée par cette entrée.

## Entrée 8, 17 décembre 2026 : ce qu'un autre modèle a dit des huit étoiles

La méthode demande que le contre-lecteur soit, si possible, un autre modèle que l'auteur. Le 17 décembre 2026, Codex a lu la spécification enregistrée la veille, sans rien y changer, et rendu un [rapport](../contre-lecture/rapport-codex.md). Ce qui en a été fait est dans la [contre-lecture](../contre-lecture/README.md). Sa section 6 donne un avis sur chacune des huit hypothèses à étoile.

**Ce sont les avis d'un contre-lecteur. Ils ne tiennent pas lieu de réponse** : ils sont consignés ici pour que la troisième série de questions se pose avec deux avis sous les yeux, celui de l'auteur de la spécification et celui de son contre-lecteur.

| Hypothèse | Ce que la spécification suppose | L'avis du contre-lecteur | Ce qui a été repris sans attendre la réponse |
| --- | --- | --- | --- |
| H01, les brouillons | Toutes les notes du périmètre ont une copie, et toutes sont proposées aux moteurs de recherche | Garder toutes les copies, avec leur statut visible. Ne pas proposer les brouillons aux moteurs de recherche, sauf exceptions nommées. Il resterait 93 notes proposées, dont 3 projets : si le but est de faire connaître Kunereti, choisir les pages de présentation à proposer | Les nombres : 57 brouillons, dont 56 dans `projets/`. H01 et la décision D07 disent ce que ce choix changerait |
| H04, les diagrammes sans JavaScript | Ils se lisent en texte ; les tracer à l'avance est une évolution | Décider après la mesure du lot 0. Préférer des tracés faits à l'avance, rangés sur le site, refaits seulement quand le diagramme change ; garder le texte en repli | La mesure du lot 0 est précisée : un premier tracé complet, puis une mise à jour où trois diagrammes ont changé. Le nombre est corrigé : 972 diagrammes, et non 983 |
| H09, la forme des adresses | `/note/fr/cours/docker.html` | La garder, en anglais aussi. Régler les deux notes de Kunereti par une exception déclarée | L'exception est écrite comme seconde option dans la décision D02 (H11) |
| H15, le bandeau après le remplacement | Il change de texte et ne disparaît jamais | Le garder, avec le jour de la copie et l'heure réelle de la vérification | L'heure affichée est celle où GitHub a répondu, pas celle où la page s'ouvre (H53) |
| H16, la note retirée ou renommée | La page cherche l'original par son nom ; faute de le trouver, elle masque le texte | Suivre l'identifiant. Ne masquer qu'après un constat sûr ; une panne laisse la copie lisible, « non vérifiée » | La page ne conclut plus rien d'une liste gardée ou incomplète, et n'affiche jamais une autre note à la place (H20, H97). Faire publier par la chaîne la liste des notes publiques est une question nouvelle |
| H26, écrire sur le site sans relecture | La mise à jour écrit sur la branche servie | Garder la commande unique de la réponse Q1. Relire les changements du générateur plutôt que chaque publication. Le compte rendu vient après l'envoi : il n'empêche pas une erreur | H26 n'a pas bougé. Une seule mise à jour à la fois, aucun envoi forcé, et une commande qui dit si l'hébergeur a suivi (H95, H96) |
| H28, le lecteur conduit à la copie | Oui, d'office | Oui, en cherchant d'abord dans le registre des copies, que le site sert ; garder le lecteur pour le reste | C'est écrit (H103) : un ancien lien conduit à sa copie même quand GitHub ne répond pas |
| H35, l'anglais dans le lecteur | Le lecteur apprend à lire les traductions | Livrer ensemble, sur les copies, les sommaires, les avis et la vérification dans les deux langues ; le reste du lecteur peut suivre | L'anglais passe avant la mise en service si une note du périmètre est traduite d'ici là (H104) |

Ce que cette contre-lecture change à l'élicitation :

- **Aucune réponse du porteur du projet n'est modifiée.** Les réponses Q1 à Q6 sont celles des entrées 3 et 4.
- Douze hypothèses sont nées (H94 à H105) et quatorze ont été reprises : il y en a 105, dont toujours huit à étoile. La phrase de l'entrée 7 qui en compte 93 était juste ce jour-là.
- **La troisième série reste à poser.** Elle porte sur les huit étoiles, auxquelles la contre-lecture ajoute cinq questions : ce sont les questions 14 à 18 de [besoin.md](besoin.md).
- Deux remarques bloquantes montraient que la réponse Q2 n'était pas tenue dans deux enchaînements : une note retirée restait lisible, ou revenait en ligne. La réponse n'a pas changé ; ce sont les règles qui la servent qui ont été corrigées (H94, H95).

Pour vérifier ce que le rapport dit de la chaîne de publication, l'agent a relu `scripts/publier.sh`, `scripts/traduire.sh`, `scripts/osia/traduction.py` et `scripts/osia/schema.yaml`, et lu des passages de `scripts/osia/normaliser.py`, `scripts/osia/publication.py`, `scripts/osia/cli.py` et `scripts/fill_dates_from_git.py`. Ce sont des fichiers d'outillage du coffre. Aucune note du coffre n'a été lue, et rien n'y a été modifié.

## Entrée 9, 18 décembre 2026 : ce que le même contre-lecteur a dit de la reprise

Le soir du 17 décembre 2026, Codex a relu la spécification reprise, toujours sans rien y changer, et rendu un [second rapport](../contre-lecture/rapport-codex-reprise.md). Le porteur du projet l'a remis à l'auteur le 18. Ce qui en a été fait est dans la [contre-lecture](../contre-lecture/README.md).

**Ce sont encore les avis d'un contre-lecteur.** Le rapport le dit lui-même : ses avis « restent des propositions ». Il relit les 41 remarques du premier rapport, et en range six parmi les choix « que la technique ne tranche pas ». Ils sont consignés ici, pour que la troisième série les pose.

| Remarque du premier rapport | Le choix | L'avis du contre-lecteur | Où la question est posée |
| ---: | --- | --- | --- |
| 2 | Le nom d'une note non publiée, tel qu'une note publique l'écrit dans son propre texte | Le garder, le dire dans la règle, l'essayer avec un nom qui n'est pas le titre de la note refusée | [Besoin](besoin.md), question 20 |
| 14 | La liste des notes publiques, que la chaîne de publication publierait elle-même | Sans elle, dire la copie « non vérifiée » quand le site ne peut pas établir où mène un autre nom | Question 18 |
| 17 | Le texte du bandeau | Garder, en anglais, le lien explicite vers la note française | Question 17 |
| 23 | Les deux notes qui recevraient la même adresse | Ne pas supposer le renommage ; essayer aussi l'exception | Question 15 |
| 24 | Les brouillons | Séparer deux décisions : leur donner une copie, les proposer aux moteurs de recherche | Question 1, reformulée |
| 32 | Une adresse reprise par une autre note | Un favori ancien peut ouvrir une autre note : le risque est à accepter expressément | Question 19 |

Ce que cette contre-lecture change à l'élicitation :

- **Aucune réponse du porteur du projet n'est modifiée.** Le rapport le constate aussi : les réponses Q1 à Q6 sont celles des entrées 3 et 4.
- **Deux questions du besoin étaient mal posées**, et c'est le contre-lecteur qui l'a vu. La question 1 liait deux décisions, copier un brouillon et le proposer aux moteurs de recherche. La question 6 prêtait à la réponse Q1 ce qu'elle ne dit pas : Q1 demande que les copies se refassent quand l'auteur publie ; écrire sans relecture sur la branche que l'hébergeur sert est une supposition de l'agent (H26). Les deux sont reformulées dans [besoin.md](besoin.md).
- Cinq hypothèses sont nées (H106 à H110) et seize ont été reprises : il y en a 110, dont toujours huit à étoile. La phrase de l'entrée 8 qui en compte 105 était juste ce jour-là.
- **La troisième série reste à poser.** Elle porte sur les huit étoiles et sur dix questions, les questions 14 à 23 de [besoin.md](besoin.md). Cinq sont nouvelles : une adresse reprise par une autre note (H66), le nom d'une note non publiée (H98), le tour de publication dans le coffre (H107), ne plus envoyer les copies soi-même (H106), les deux CV (H91).
- Deux remarques montraient que la réponse Q2 n'était pas encore tenue dans deux enchaînements, tous deux écrits par la reprise : des copies envoyées par l'auteur après sa relecture, alors qu'une note avait été retirée entre-temps ; une commande qui renonçait devant une mise à jour en cours, et dont le retrait n'était plus attendu par personne. La réponse n'a pas changé ; ce sont les règles qui la servent (H106, H107).
- **La réponse Q1 est servie par une règle de plus, qui demande quelque chose au coffre.** « Avec make publier » : pour qu'aucune page déjà dépassée ne parte, `make publier` et `make traduire` devraient attendre leur tour avant de construire ce qu'elles envoient. C'est une modification hors du dépôt du site : elle est posée comme une question, la 21.

Pour vérifier ce que le rapport dit de la chaîne de publication, l'agent a relu `scripts/publier.sh`, `scripts/traduire.sh` et le `Makefile` du coffre, et lu dans `scripts/osia/schema.yaml` ce qui est exigé d'un identifiant. Ce sont des fichiers d'outillage. Aucune note du coffre n'a été lue, rien n'y a été modifié, et aucune commande de publication ou de traduction n'a été lancée. Les mesures sur les notes ont été refaites sur le dépôt public, à l'enregistrement `aa8cec8`.

## Entrée 10, 19 décembre 2026 : ce que le même contre-lecteur a dit de la seconde reprise

Le soir du 18 décembre 2026, Codex a relu la seconde reprise, enregistrée le jour même, toujours sans rien y changer, et rendu un [troisième rapport](../contre-lecture/rapport-codex-troisieme.md). Le porteur du projet l'a remis à l'auteur le 19. Ce qui en a été fait est dans la [contre-lecture](../contre-lecture/README.md).

**Ce sont encore les avis d'un contre-lecteur.** Trois d'entre eux touchent à ce que le porteur du projet doit trancher, et un quatrième à une décision proposée. Ils sont consignés ici, pour que la troisième série les pose.

| Sujet | L'avis du contre-lecteur | Ce que l'analyse suppose | Où la question est posée |
| --- | --- | --- | --- |
| Un poste de publication, ou plusieurs | Réserver d'abord à un seul poste les envois des notes, des traductions et des copies. Pour plusieurs postes, une file ou un verrou commun | Un seul poste (H112). Entre deux postes, la mise à jour repose la question à GitHub après son envoi : cela rattrape l'état final du site, pas l'envoi de pages déjà dépassées (H111) | [Besoin](besoin.md), question 24, nouvelle |
| Le tour de publication, pris dans le coffre | Garder le tour complet | Inchangé (H107) | Question 21, reformulée |
| Ne plus envoyer les copies soi-même | Garder la règle | Inchangé (H106) | Question 22 |
| Une copie gardée, dont un lien mène à une copie supprimée | Renoncer aux copies qui pointent dans le vide, puis recalculer les liens et le garde-fou sur le volume jusqu'à ce que plus rien ne bouge | La copie est gardée, son lien mène à la page introuvable, et le compte rendu la nomme (H115). Supprimer de proche en proche pourrait dépasser le quart des copies et arrêter la mise à jour : la note retirée resterait en ligne | Décisions [D04](../decisions/D04-mise-a-jour-a-la-publication.md) et [D05](../decisions/D05-ne-reecrire-que-ce-qui-change.md), options écartées |

Ce que cette contre-lecture change à l'élicitation :

- **Aucune réponse du porteur du projet n'est modifiée.** Le rapport le constate encore : les réponses Q1 à Q6 sont, mot pour mot, celles des entrées 3 et 4.
- **Une question du besoin promettait trop**, et c'est le contre-lecteur qui l'a vu. La question 21 disait que, sans modification du coffre, « le site finit toujours par suivre ». Ce n'est vrai que sur un poste, et tant que les commandes vont à leur terme. Elle est reformulée dans [besoin.md](besoin.md).
- Cinq hypothèses sont nées (H111 à H115) et treize ont été reprises : il y en a 115, dont toujours huit à étoile. La phrase de l'entrée 9 qui en compte 110 était juste ce jour-là.
- **La troisième série reste à poser.** Elle porte sur les huit étoiles et sur onze questions, les questions 14 à 24 de [besoin.md](besoin.md). Une est nouvelle : publiez-vous depuis plusieurs postes (H112) ?
- Deux remarques montraient que la réponse Q2 n'était pas encore tenue dans deux enchaînements. Entre deux postes, quand la note retirée venait d'être publiée et n'avait pas encore sa copie, la mise à jour qui suivait le retrait n'avait rien à envoyer, et l'envoi préparé avant lui passait. À la mise en service, la chaîne de publication n'était reliée au site qu'en dernier : un retrait publié entre le premier envoi des copies et ce moment n'était suivi d'aucune mise à jour. La réponse n'a pas changé ; ce sont les règles qui la servent (H111, H113).
- **La réponse Q1 demande une chose de plus au coffre.** « Avec make publier » : pour qu'une publication arrêtée entre l'envoi des notes et la mise à jour des copies ne passe pas inaperçue, la chaîne de publication doit laisser sur le poste une trace du tour qu'elle prend (H114). C'est dans la [mise en place](../mise-en-place.md), avec le reste de ce qui est demandé au coffre.

Cette fois, l'agent n'a lu aucun fichier du coffre : rien de ce que ce rapport fait reprendre ne dépend d'un fait nouveau sur son outillage. Ce que le rapport dit de `scripts/publier.sh` et de `scripts/traduire.sh`, aux lignes que la mise en place cite déjà, n'a pas été vérifié de nouveau. Dans le dépôt du site, l'agent a relu dans `js/notes-viewer.js` la règle qui arrête les inclusions en boucle, pour l'écrire telle qu'elle est. Aucune commande de publication ou de traduction n'a été lancée. Le modèle des ordres de passage a été rejoué avec le changement que le rapport décrit, avant d'être repris : ses nombres sont ceux du rapport.
## Entrée 11, 19 décembre 2026 : ce que le même contre-lecteur a dit de la troisième reprise

Le matin du 19 décembre 2026, Codex a relu la troisième reprise, enregistrée quelques heures plus tôt, toujours sans rien y changer, et rendu un [quatrième rapport](../contre-lecture/rapport-codex-quatrieme.md). Le porteur du projet l'a remis à l'auteur dans la journée. Ce qui en a été fait est dans la [contre-lecture](../contre-lecture/README.md).

**Ce sont encore les avis d'un contre-lecteur.** Un seul touche à ce que le porteur du projet doit trancher ; les trois autres confirment ce que l'analyse suppose. Ils sont consignés ici, pour que la troisième série les pose.

| Sujet | L'avis du contre-lecteur | Ce que l'analyse suppose | Où la question est posée |
| --- | --- | --- | --- |
| Une image ou un dessin remplacé, quand la copie de la note est gardée | Trancher explicitement si corriger un fichier, c'est retirer son ancienne version : la réponse Q2 ne parle que du retrait d'une note | Corriger n'est pas retirer : la copie gardée montre l'ancienne version, et le compte rendu le dit (H118) | [Besoin](besoin.md), question 25, nouvelle |
| Un poste de publication, ou plusieurs | Garder le garde-fou sur le volume tel qu'il est, et dire sa limite : entre deux postes, la reprise qui défait un envoi dépassé peut s'arrêter sur lui | Inchangé (H72, H111, H112) : la limite est écrite | Question 24, complétée |
| Le tour de publication, et l'envoi par la commande | Garder l'architecture proposée | Inchangé (H106, H107) | Questions 21 et 22 |
| Une copie gardée, dont un lien mène à une copie supprimée | Il retient l'objection de l'auteur à la suppression de proche en proche | Inchangé (H115) : le lien reste, et le compte rendu le compte | — |

Ce que cette contre-lecture change à l'élicitation :

- **Aucune réponse du porteur du projet n'est modifiée.** Le rapport le constate encore : les réponses Q1 à Q6 sont inchangées.
- Trois hypothèses sont nées (H116 à H118) et onze ont été reprises : il y en a 118, dont toujours huit à étoile. La phrase de l'entrée 10 qui en compte 115 était juste ce jour-là.
- **La troisième série reste à poser.** Elle porte sur les huit étoiles et sur douze questions, les questions 14 à 25 de [besoin.md](besoin.md). Une est nouvelle : remplacer une image, est-ce la retirer (H118) ?
- Deux remarques montraient que la réponse Q2 n'était pas encore tenue dans deux enchaînements, cette fois sur un seul poste. Un envoi dont la réponse se perdait était dit échoué dès que la branche du site n'avait pas changé ; il pouvait aboutir ensuite, après la publication qui retirait la note, quand cette publication n'avait rien à envoyer. Et un site dont le réglage du périmètre avait disparu passait pour un site qui n'a pas encore ouvert : chaque publication réussissait sans rien toucher. La réponse n'a pas changé ; ce sont les règles qui la servent (H116, H117).
- **La réponse Q1 demande une chose de plus au coffre.** La trace du tour doit être écrite avant l'envoi des notes, et non après : sinon la commande suivante peut dire qu'aucun envoi n'était parti alors qu'il l'était (H114). C'est dans la [mise en place](../mise-en-place.md).

Ce que l'agent a lu et rejoué. Dans le coffre, un seul fichier d'outillage, et aucune note : `scripts/publier.sh`, lignes 236 à 345, pour savoir ce qu'une publication fait de la branche du dépôt public. Elle construit un dépôt neuf et l'envoie en force : la branche change d'enregistrement à chaque publication. Aucune commande de publication ou de traduction n'a été lancée. L'envoi tardif a été rejoué dans un dépôt provisoire, avec un vrai envoi de Git que le dépôt distant retient : la branche se lit dans son état d'avant, puis l'envoi aboutit ; si la branche a avancé entre-temps, Git le refuse. Le programme que le rapport donne en annexe a été rejoué : ses nombres sont ceux du rapport, et ceux de la décision D04. Rien n'a été essayé chez GitHub.

## Entrée 12, 20 décembre 2026 : ce que le même contre-lecteur a dit de la quatrième reprise

Le 19 décembre 2026, en fin de matinée, Codex a relu la quatrième reprise, toujours sans rien y changer, et rendu un [cinquième rapport](../contre-lecture/rapport-codex-cinquieme.md). Il dit porter sur « la reprise du 19 décembre 2026, après `fabf66b` » : c'est la quatrième reprise telle qu'elle était sur le poste, peu avant son enregistrement. Le porteur du projet l'a remis à l'auteur le 20. Ce qui en a été fait est dans la [contre-lecture](../contre-lecture/README.md).

**Ce sont encore les avis d'un contre-lecteur.** Un seul ouvre une question que le porteur du projet doit trancher ; les autres gardent ce que l'analyse suppose, ou le précisent. Ils sont consignés ici, pour que la troisième série les pose.

| Sujet | L'avis du contre-lecteur | Ce que l'analyse suppose | Où la question est posée |
| --- | --- | --- | --- |
| Un envoi des notes resté sans réponse | Une reprise des copies ne le ferme pas : garder sa note, laisser la ligne « Notes » à confirmer, dire comment reprendre la publication. Ce qui le ferme est une avance réelle de la branche publique | Suivi (H120). Ce projet ne peut que le voir : le fermer demande trois choses à la chaîne de publication, dans le coffre | [Besoin](besoin.md), question 26, nouvelle |
| Une image ou un dessin remplacé, quand la copie de la note est gardée | Garder le choix proposé, sous réserve de la réponse ; dire ce qu'il advient d'une image seulement liée, d'une image que deux copies montrent, et des mêmes octets rangés sous un autre chemin | Inchangé (H118), et précisé sur ces trois cas | Question 25, complétée |
| Un poste de publication, ou plusieurs | La question reste ouverte ; il ne demande rien de plus | Inchangé (H112) | Question 24 |
| Qui ferme un envoi au dépôt du site resté sans réponse | Garder l'enregistrement sans changement ; confier toutes les fermetures à la reprise lancée depuis le coffre, même celle d'un envoi parti de l'exemplaire de l'auteur | Suivi (H116) : dans son exemplaire, la commande ne ferme rien, et rien ne part par-dessus un envoi en suspens | Question 22, inchangée : l'auteur n'envoie toujours pas les copies lui-même |

Ce que cette contre-lecture change à l'élicitation :

- **Aucune réponse du porteur du projet n'est modifiée.** Le rapport le constate encore : les réponses Q1 à Q6 sont inchangées.
- Trois hypothèses sont nées (H119 à H121) et treize ont été reprises : il y en a 121, dont toujours huit à étoile. La phrase de l'entrée 11 qui en compte 118 était juste ce jour-là.
- **La troisième série reste à poser.** Elle porte sur les huit étoiles et sur treize questions, les questions 14 à 26 de [besoin.md](besoin.md). Une est nouvelle : voulez-vous que la chaîne de publication ferme elle-même un envoi des notes resté sans réponse (H120) ?
- Deux remarques montraient que la réponse Q2 n'était pas encore tenue dans deux enchaînements, sur un seul poste, tous deux dans ce que la quatrième reprise venait d'écrire. Quand GitHub refusait l'enregistrement sans changement, la reprise tenait l'envoi en suspens pour fermé ; or un refus a d'autres causes qu'une branche qui avance, et l'envoi pouvait aboutir ensuite, après le retrait. Et l'état de la branche que le poste notait avant d'envoyer n'était pas toujours celui que GitHub recevait : un envoi classé sans suite pouvait aboutir lui aussi. La réponse n'a pas changé ; ce sont les règles qui la servent (H116, H119).
- **La réponse Q1 demande deux choses de plus au coffre.** « Avec make publier » : la liste des envois du poste ne s'efface plus d'un tour à l'autre, et la note d'un envoi n'en sort que lorsqu'il est fermé (H114) ; et un envoi des notes resté sans réponse ne peut être fermé que par la chaîne de publication (H120). C'est dans la [mise en place](../mise-en-place.md).
- **Une phrase de l'entrée 11 était inexacte.** Elle disait que la branche du dépôt public « change d'enregistrement à chaque publication ». Relu le 20 décembre 2026 : dans le réglage par défaut de la chaîne, deux publications d'un même état du coffre donnent le même enregistrement dès qu'aucune traduction n'est à joindre. Aujourd'hui les traductions font dater chaque publication ; c'est un état de fait, pas une règle. La même entrée citait les lignes 236 à 345 d'un fichier qui en compte 340.

Ce que l'agent a lu et rejoué. Dans le coffre, un seul fichier d'outillage, et aucune note : `scripts/publier.sh`, lignes 28 à 62 et 263 à 340, pour savoir de quoi une publication fait son enregistrement. Aucune commande de publication ou de traduction n'a été lancée. Le programme que le rapport donne en annexe a été rejoué : ses deux résultats sont ceux du rapport. Les deux enchaînements ont ensuite été rejoués autrement, avec Git 2.53.0, dans des dépôts provisoires : un enregistrement sans changement refusé, puis l'envoi retenu accepté ; un état noté, un autre reçu ; un contrôle fait au moment d'envoyer, qui arrête l'envoi avant qu'il parte ; l'envoi « sous condition » de Git, qui remplace la branche quand l'enregistrement envoyé n'en descend pas ; un enregistrement sans changement fait sur place, qui porte la copie, puis fait à part, qui ne la porte pas ; deux publications identiques, dont la seconde ne déplace pas la branche ; un envoi en force, dans les deux ordres. Les gestes par lesquels l'auteur reprend son exemplaire après un envoi qui n'a pas abouti ont été rejoués de même, dans les deux issues. Sur le site en ligne, l'agent a demandé trois adresses de `docs/`, pour constater que ce dossier y est servi depuis le 19 décembre. Le modèle des ordres de passage a été relancé : ses vingt-huit nombres n'ont pas changé. Aucun envoi n'a été essayé chez GitHub.

## Entrée 13, 21 décembre 2026 : ce que le même contre-lecteur a dit de la cinquième reprise

Le 21 décembre 2026, Codex a relu la cinquième reprise, toujours sans rien y changer, et rendu un [sixième rapport](../contre-lecture/rapport-codex-sixieme.md). Il dit avoir commencé ses essais sur la reprise du 20 décembre, puis vérifié que les fichiers examinés sont ceux de l'enregistrement `fc290b7`, fait entre-temps. Le porteur du projet l'a remis à l'auteur le même jour. Ce qui en a été fait est dans la [contre-lecture](../contre-lecture/README.md).

**Ce sont encore les avis d'un contre-lecteur.** L'un d'eux répond à une question que le porteur du projet doit trancher : c'est un avis, pas la réponse. Ils sont consignés ici, pour que la troisième série les pose.

| Sujet | L'avis du contre-lecteur | Ce que l'analyse suppose | Où la question est posée |
| --- | --- | --- | --- |
| La chaîne de publication doit-elle fermer elle-même un envoi des notes resté sans réponse ? | **Oui**, en gardant les mesures proposées et en y ajoutant une règle : une fois qu'un envoi a pu partir d'un état de la branche publique, aucune publication ne doit plus y ramener la branche. Il propose un numéro de publication, jamais réutilisé, dans chaque enregistrement | Suivi, par un autre moyen (H123) : chaque publication se termine par un enregistrement fait à l'instant, marqué d'un jeton tiré au hasard. **C'est toujours une demande faite au coffre, et une question** | [Besoin](besoin.md), question 26, complétée |
| Reprendre son exemplaire après un envoi qui n'a pas abouti | Garder les mises de côté de Git, en désignant chacune par son identité | Non suivi : une commande du générateur, `make copies JETER=1`, puis la mise à jour ordinaire de l'exemplaire (H122). Le prix est écrit dans la [mise en place](../mise-en-place.md) | Aucune question : c'est un choix de l'analyse, que le porteur du projet peut renverser |
| Un poste de publication, ou plusieurs | Il ne demande rien de plus ; sa règle est proposée pour un seul poste | Inchangé (H112). Un jeton tiré au hasard vaut aussi pour plusieurs postes | Question 24 |
| Une image ou un dessin remplacé, quand la copie de la note est gardée | Garder la question ; admettre, pour garder une copie, un fichier identique que la même mise à jour écrit | Suivi (H115) ; la question n'est pas modifiée | Question 25 |
| Faire lire le Markdown des contrôles par un lecteur de Markdown | Employer un même lecteur pour les titres, le texte visible des cellules et les cibles des liens | Suivi : markdown-it-py, celui qu'il a employé. **C'est une dépendance de plus pour qui lance les contrôles** | [Mise en place](../mise-en-place.md), « Contrôler » : proposée, comme le reste |

Ce que cette contre-lecture change à l'élicitation :

- **Aucune réponse du porteur du projet n'est modifiée.** Le rapport le constate encore : les réponses Q1 à Q6 sont inchangées.
- Trois hypothèses sont nées (H122 à H124) et dix ont été reprises : il y en a 124, dont toujours huit à étoile. La phrase de l'entrée 12 qui en compte 121 était juste ce jour-là.
- **La troisième série reste à poser.** Elle porte toujours sur les huit étoiles et sur treize questions, les questions 14 à 26 de [besoin.md](besoin.md). Aucune n'est nouvelle. La question 26 demande trois choses à la chaîne de publication ; la troisième est celle que ce rapport a fait écrire.
- Trois remarques montraient que la réponse Q2 n'était pas encore tenue, ou ne l'était qu'en exposant le travail de l'auteur. Les gestes écrits pour reprendre son exemplaire pouvaient emporter un travail qu'il avait mis de côté. Une commande arrêtée entre deux écritures laissait préparé, dans cet exemplaire, le retour d'une copie retirée. Et une branche revenue à un état qu'elle avait déjà porté laissait aboutir un envoi que le poste avait dit sans suite, avec la note retirée. La réponse n'a pas changé ; ce sont les règles qui la servent (H106, H116, H120, H122, H123).
- **La réponse Q1 demande une chose de plus au coffre.** « Avec make publier » : chaque publication se termine par un enregistrement que la branche publique n'a jamais porté (H123). C'est dans la [mise en place](../mise-en-place.md).
- **La réponse Q3 s'étend à ce qu'une note inclut.** « La version à jour, d'office » : dans le navigateur, un passage inclus dont la note n'est plus publique est retiré comme le serait la note elle-même, même quand la mise en forme échoue (H124).
- **Une phrase de l'entrée 12 est à compléter.** Elle dit que fermer un envoi des notes « demande trois choses à la chaîne de publication ». La troisième n'est plus la même : faire avancer la branche à la publication suivante ne suffit pas, il faut qu'elle ne revienne jamais à un état qu'elle a porté. L'entrée 12 n'est pas réécrite ; le détail est à la question 26.

Ce que l'agent a lu et rejoué. Dans le coffre, un seul fichier d'outillage, et aucune note : `scripts/publier.sh`, lignes 28 à 62 et 241 à 340, relu pour savoir ce qu'une publication fait de la branche publique quand rien n'a changé. Aucune commande de publication ou de traduction n'a été lancée. Le programme que le rapport donne en annexe a été rejoué : ses trois résultats sont ceux du rapport. Avec Git 2.53.0, dans des dépôts provisoires, ont été rejoués ensuite : les cinq gestes de reprise d'avant, dans les cinq variantes du rapport, puis les gestes retenus, dans les mêmes ; la mise à jour d'un exemplaire qui porte un travail préparé, un travail retouché et un travail mis de côté ; la proposition du rapport, qui tient ; les deux écritures qui placent un envoi dans l'exemplaire, arrêtées entre elles, dans l'ancien ordre puis dans le nouveau ; une branche qui quitte un état, y revient, et laisse aboutir l'envoi retenu, puis qui revient aux mêmes fichiers sous un enregistrement neuf, et le refuse ; une relecture en retard ; un contrôle de départ absent, ou sans droit d'exécution. La règle des deux langues a été énumérée sur 225 configurations. Les neuf spécifications faussées du rapport ont été refaites, puis seize autres, puis trente-sept encore contre les contrôles rebâtis. Le modèle des ordres de passage a été relancé : ses vingt-huit nombres n'ont pas changé. Aucun envoi n'a été essayé chez GitHub.

## Entrée 14, 22 décembre 2026 : ce que le même contre-lecteur a dit de la sixième reprise

Le 21 décembre 2026, Codex a relu la sixième reprise, toujours sans rien y changer, et rendu un [septième rapport](../contre-lecture/rapport-codex-septieme.md). Il dit avoir fait ses essais pendant que le sixième rapport, puis la reprise, étaient enregistrés (`e4406e2`, puis `83d6522`), et avoir comparé les dossiers examinés à ceux de cette reprise : ils sont identiques. Le porteur du projet l'a remis à l'auteur le 22. Ce qui en a été fait est dans la [contre-lecture](../contre-lecture/README.md).

**Ce sont encore les avis d'un contre-lecteur.** L'un d'eux répond de nouveau à une question que le porteur du projet doit trancher : c'est un avis, pas la réponse. Ils sont consignés ici, pour que la troisième série les pose.

| Sujet | L'avis du contre-lecteur | Ce que l'analyse suppose | Où la question est posée |
| --- | --- | --- | --- |
| La chaîne de publication doit-elle fermer elle-même un envoi des notes resté sans réponse ? | **Oui encore**, pour un seul poste, en liant à la question la condition sur l'état attendu de l'envoi en force, que la mise en place demandait déjà à part | Suivi : la question demande désormais quatre choses ensemble. **C'est toujours une demande faite au coffre, et une question** | [Besoin](besoin.md), question 26, complétée |
| Rendre à l'auteur ce qu'il avait préparé, quand il met son exemplaire à jour | Un réglage de Git, donné avec la commande, qui fait rendre aussi ce qui était préparé ; à défaut, suspendre la reprise quand quelque chose est préparé | Non suivi pour le réglage : essayé, il laisse une mise de côté de trop dans un cas courant, les commandes que Git propose après un arrêt ne le reprennent pas, et il demande Git 2.52. Suivi pour le défaut : rien n'est préparé hors des copies au moment de la mise à jour, et la commande le vérifie (H122) | Aucune question : c'est un choix de l'analyse, que le porteur du projet peut renverser |
| Croire ce que GitHub rend du dépôt public | Garder la dernière publication acquise, et refuser de la remplacer par une lecture plus ancienne, ou dont l'ordre est inconnu ; pour une publication venue d'ailleurs, dire comment la reconnaître pour nouvelle, ou demander une reprise explicite | Suivi pour ce que le poste sait dépassé (H125). **Non suivi pour un état que le poste n'a jamais vu** : il est cru. Depuis un seul poste, il n'y en a pas ; depuis deux, chaque publication de l'autre deviendrait une panne | Question 24, sur le nombre de postes : sa réponse dit si cette limite compte |
| Une branche du site réécrite exprès | Refuser une lecture plus ancienne que le dernier état certain, ou sans rapport avec lui, tant qu'une réécriture voulue n'est pas reconnue | Suivi : un geste de l'auteur l'admet, `make copies POUSSER=1 ADMETTRE=` suivi du début du nom que le compte rendu lui donne (H87, H125). **C'est un geste nouveau, proposé comme le reste** | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), « Une lecture en retard » |
| L'exemplaire de l'auteur, pendant qu'une commande y écrit | Le choix simple : réserver les deux écritures à un exemplaire que l'auteur laisse tranquille jusqu'au retour de la commande. Sinon, garder la trace du placement en cours, et prévoir sa reprise | Suivi, par le choix simple : la consigne est écrite, et la commande constate après coup ce qu'elle trouve (H106) | Aucune question |
| Les règles des contrôles sur les caractères | Les limiter à ce que les programmes interprètent, pour permettre une espace typographique dans la prose et une lettre grecque dans un bloc de code | Non suivi : la spécification n'emploie ni l'une ni l'autre, et une règle sans exception se vérifie de tête | [Mise en place](../mise-en-place.md), « Contrôler » : proposée, comme le reste |

Ce que cette contre-lecture change à l'élicitation :

- **Aucune réponse du porteur du projet n'est modifiée.** Le rapport le constate encore : les six réponses des entrées 3 et 4 sont inchangées, et il dit n'avoir trouvé aucune décision nouvelle sur les questions 24 à 26.
- Une hypothèse est née (H125) et dix-neuf ont été reprises : il y en a 125, dont toujours huit à étoile. La phrase de l'entrée 13 qui en compte 124 était juste ce jour-là.
- **La troisième série reste à poser.** Elle porte toujours sur les huit étoiles et sur treize questions, les questions 14 à 26 de [besoin.md](besoin.md). Aucune n'est nouvelle. La question 26 demande désormais quatre choses à la chaîne de publication ; la phrase de l'entrée 13 qui en compte trois était juste ce jour-là.
- Deux remarques montraient que la réponse Q2 n'était pas encore tenue. Sans aucun envoi en suspens, une lecture en retard du dépôt public faisait refaire, puis envoyer, la copie d'une note retirée. Et un enregistrement de l'auteur qui emportait une copie, replacé par-dessus son retrait, la remettait en ligne avec son prochain envoi. Une troisième touchait son travail plutôt que le site : mettre son exemplaire à jour pouvait changer ce qu'il avait préparé pour son prochain enregistrement. La réponse n'a pas changé ; ce sont les règles qui la servent (H106, H122, H125).
- **La réponse Q1 ne demande rien de plus au coffre pour cela.** « Avec make publier » : l'état que le poste tient pour acquis est celui que la chaîne remet à la mise à jour des copies, une fois son envoi accepté (H125). Deux demandes déjà faites sont précisées : le tour de publication tient tant que vit un programme que la commande a lancé (H107), et la condition posée à l'envoi en force est jointe à la question 26. C'est dans la [mise en place](../mise-en-place.md).
- **La réponse Q3 s'étend encore.** « La version à jour, d'office » : dans le navigateur, la page vérifie d'abord ce qu'elle montre déjà, en retire aussitôt ce dont le retrait est établi, même quand la lecture d'une autre note échoue, et refait le choix de langue d'un passage inclus quand sa traduction arrive (H54, H83, H93, H124).

Ce que l'agent a lu et rejoué. Dans le coffre, rien : aucun fichier, d'outillage ou autre. Aucune commande de publication ou de traduction n'a été lancée. Le programme que le rapport donne en annexe a été rejoué trois fois : ses onze résultats sont ceux du rapport. Avec Git 2.53.0, dans des dépôts provisoires, ont été rejoués ensuite : la mise à jour d'un exemplaire où un même fichier est préparé, puis retouché, dans les trois cas du rapport, et après un refus ; le réglage qu'il propose, avec et sans enregistrement de l'auteur à replacer, puis après un arrêt ; le geste retenu, rien n'étant préparé, avec ses arrêts ; un renommage, un fichier à la place d'un dossier et l'inverse, une règle d'exclusion retirée sans être enregistrée, un dépôt Git créé dans la zone ; un changement de branche avant les deux écritures qui placent un envoi, puis entre elles, et l'opération groupée que Git refuse ; un enregistrement de l'auteur qui emporte une copie, puis le retrait de celle-ci ; un verrou que garde un programme lancé ; un contrôle de départ qui reçoit zéro ligne, ou une ; un envoi en force retardé, avec et sans condition. La règle des deux langues a été énumérée de nouveau, par un programme désormais rangé dans le dépôt. Les huit spécifications faussées du rapport ont été refaites : sept passaient la cible entière, comme il le dit. Le modèle des ordres de passage a été relancé : ses vingt-huit nombres n'ont pas changé. Dans la documentation installée sur le poste, deux pages ont été lues : celle des réglages de Git, et les notes de version de Git 2.52.0. Aucun envoi n'a été essayé chez GitHub : la lecture en retard reste simulée.

## Entrée 15, 22 décembre 2026 : ce que le même contre-lecteur a dit de la septième reprise

Le 22 décembre 2026, Codex a relu la septième reprise, toujours sans rien y changer, et rendu un [huitième rapport](../contre-lecture/rapport-codex-huitieme.md). Il dit que le septième rapport, puis la reprise, ont été enregistrés pendant sa lecture (`343ac9f`, puis `e62918a`), et que les dossiers qu'il a examinés sont ceux de cette reprise. Le porteur du projet l'a remis à l'auteur le même jour. Ce qui en a été fait est dans la [contre-lecture](../contre-lecture/README.md).

**Ce sont encore les avis d'un contre-lecteur.** Trois d'entre eux touchent à des questions que le porteur du projet doit trancher : ce sont des avis, pas des réponses. Ils sont consignés ici, pour que la troisième série les pose.

| Sujet | L'avis du contre-lecteur | Ce que l'analyse suppose | Où la question est posée |
| --- | --- | --- | --- |
| La chaîne de publication doit-elle fermer elle-même un envoi des notes resté sans réponse ? | **Oui encore**, pour un seul poste ; et réunir la quatrième mesure aux trois autres avant de poser la question | Suivi : la question donne les quatre ensemble, et dit ce que chacune évite. **C'est toujours une demande faite au coffre, et une question** | [Besoin](besoin.md), question 26, réécrite |
| Croire ce que GitHub rend du dépôt public | Une fois la mémoire du poste tenue, ne plus tenir pour acquise une publication qu'il n'a jamais vue ; donner un moyen d'établir ce repère depuis une publication que la chaîne atteste ; pour plusieurs postes, une preuve d'ordre commune, ou une confirmation | **Suivi, contre le refus de l'entrée 14** : le poste ne tient un état du dépôt public que de ce qu'il a publié, et aucune lecture ne l'écrit (H125). Le moyen est la publication elle-même. Rien n'est construit pour plusieurs postes : une publication faite d'un autre poste arrête celui-ci jusqu'à ce qu'il publie à son tour | Question 24, sur le nombre de postes, complétée : sa réponse dit ce que cette règle coûte |
| Mettre à jour l'exemplaire de l'auteur sans rien lui faire perdre | Garder le geste qui replace ses enregistrements, en comparant ce que Git ne suit pas aux chemins de tous les états par lesquels ce geste passe ; pour une garantie plus forte, préparer la mise à jour à part | **Corrigé autrement** : le geste devient une fusion, faite en une fois et sans mise de côté, qui ne passe par aucun de ces états (H122). Elle laisse un enregistrement de fusion dans un historique qui n'en compte aucun aujourd'hui. **C'est un choix de l'analyse, que le porteur du projet peut renverser** | Question 27, nouvelle |
| Une branche du site réécrite exprès | Lier l'admission au couple que forment l'état acquis et l'état lu, par leurs noms entiers, et garder les sommets déjà quittés | Suivi : `ADMETTRE` prend les deux noms, et le poste garde les états qu'il a quittés (H87, H125). L'entrée 14 décrit le geste d'alors, qui tenait au début d'un nom | [D04](../decisions/D04-mise-a-jour-a-la-publication.md), « Une lecture en retard » |
| Pendant qu'un envoi des notes attend sa réponse | Suspendre au moins les ajouts et les remplacements de copies | Suivi, plus largement : aucune copie ne change, et la commande le dit (H120) | Aucune question : c'est un choix de l'analyse |
| Les règles des contrôles sur les caractères | Les laisser à l'auteur ; ne pas étendre les interdictions aux différences qui ne sont que décoratives | Suivi : une alerte de GitHub reste admise, et le fichier d'accueil de la spécification en porte une | [Mise en place](../mise-en-place.md), « Contrôler » |

Ce que cette contre-lecture change à l'élicitation :

- **Aucune réponse du porteur du projet n'est modifiée.** Le rapport le constate encore : les six réponses des entrées 3 et 4 sont inchangées.
- Aucune hypothèse n'est née, et quatorze ont été reprises : il y en a toujours 125, dont huit à étoile.
- **La troisième série reste à poser.** Elle porte sur les huit étoiles et sur quatorze questions, les questions 14 à 27 de [besoin.md](besoin.md). Une est nouvelle, la 27 ; la 24 est complétée, et la 26 réécrite. La phrase de l'entrée 14 qui en compte treize était juste ce jour-là.
- Deux remarques montraient que la réponse Q2 n'était pas encore tenue, dans ce que la septième reprise venait d'écrire pour la tenir. Une publication faite avant que le poste tienne sa mémoire, relue en retard, était crue, et faisait refaire la copie d'une note retirée. Et une mise à jour faite pendant qu'un envoi des notes attendait sa réponse créait la copie d'une note que cet envoi retirait. Une troisième touchait le travail de l'auteur plutôt que le site : mettre son exemplaire à jour effaçait un brouillon que Git ne suit pas. La réponse n'a pas changé ; ce sont les règles qui la servent (H120, H122, H125).
- **La réponse Q1 demande une chose de plus à la mise en service.** « Avec make publier » : c'est en publiant que le poste apprend ce que porte le dépôt public. La chaîne remet à la mise à jour qu'elle lance le nom de l'enregistrement que GitHub vient d'accepter ; un poste qui n'a encore rien publié ainsi ne met aucune copie à jour, et dit de publier d'abord. L'étape 8 du scénario 19 est donc devenue une publication (H125). Une demande déjà faite au coffre est précisée : le programme qui lance un client Git lui passe le fichier du verrou (H107). C'est dans la [mise en place](../mise-en-place.md).
- **La réponse Q3 s'étend encore.** « La version à jour, d'office » : dans le navigateur, une note qui a changé de dossier n'échappe plus à la vérification de ce qu'elle inclut ; une traduction qui arrive, et que la règle écarte, fait retirer aussitôt le passage français qu'elle devait remplacer ; et une seule vérification écrit dans la page (H93, H97, H115, H124).

**Deux corrections ont changé de forme pendant cette reprise, avant tout enregistrement.** Pour l'exemplaire de l'auteur, la première écrite était celle que le rapport propose : garder le geste, et étendre la comparaison à ses états intermédiaires. Rejouée, elle laissait une perte possible après un arrêt sur un conflit, et arrêtait l'auteur pour un fichier que Git n'aurait pas touché ; elle a été remplacée par la fusion. Pour la mémoire du poste, la première écrite faisait de la liste des envois, que tient la chaîne, la condition de tout ; c'est l'étape qui lance la mise à jour qui l'est, et la liste n'est qu'un confort. Les deux sont dites dans la contre-lecture, parmi les constats de l'auteur.

Ce que l'agent a lu et rejoué. Dans le coffre, rien : aucun fichier, d'outillage ou autre. Aucune commande de publication ou de traduction n'a été lancée, et rien n'a été essayé chez GitHub ni dans un navigateur. Le programme que le rapport donne en annexe a été rejoué trois fois : ses dix résultats sont ceux du rapport. Avec Git 2.53.0, dans des dépôts provisoires, ont été rejoués ensuite : les deux brouillons du rapport et un troisième, sous le geste d'avant, sous la comparaison que le rapport propose, puis sous une fusion ; un dossier renommé par l'état reçu, sous trois réglages de Git, puis après un arrêt sur un conflit, repris avec et sans le réglage ; une fusion qui écarte une copie, replacée, puis fusionnée ; la sortie du dernier enregistrement, un autre fichier étant préparé ; le réglage que le septième rapport proposait, donné à deux commandes ; le geste retenu, dans une fusion propre et une simple avance, un conflit abandonné puis repris, une retouche que l'état reçu contredit, la règle non tenue, un fichier ou un dossier sur le chemin, les réglages contraires chez l'auteur, un exemplaire sans enregistrement commun avec l'état reçu, et les deux issues d'un envoi resté sans réponse ; l'admission d'une réécriture après deux histoires sans lien, puis après un ménage de Git ; et, avec `flock` 2.41.3 et Node 22.22.1, un vrai envoi de Git lancé par un interpréteur de commandes, par Node et par Python. La mémoire du poste a été jouée sur un modèle réduit, sous la règle d'avant puis sous la nouvelle. Dans l'historique du dépôt du site, une chose a été comptée : il ne contient aucun enregistrement de fusion. La règle des deux langues a été énumérée de nouveau, par le programme du dépôt, récrit. Les huit spécifications faussées du rapport ont été refaites avant toute correction : toutes passaient la cible entière, comme il le dit. Le modèle des ordres de passage a été relancé : ses vingt-huit nombres n'ont pas changé. Aucune page de documentation n'a été relue en ligne. La lecture en retard reste simulée.
