---
titre: "CF Contre-lecture"
type: contre-lecture
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-17
metadata_verifiees: false
---
# Contre-lecture

La méthode veut un auteur et un contre-lecteur hostile, en lecture seule, qui rend une liste et ne corrige rien. Le 16 décembre 2026, trois contre-lecteurs ont lu chacun une partie de la spécification, sans se concerter et sans avoir assisté à la conversation. Ils ont rendu **90 remarques : 4 bloquantes, 47 importantes, 39 mineures**.

Le 17 décembre 2026, un autre modèle, Codex, a lu la spécification enregistrée ce jour-là, à la demande du porteur du projet. Son rapport ne numérote pas ses remarques : ce fichier en compte **41, dont deux qu'il dit bloquantes et une importante**. Les deux bloquantes montraient qu'une note retirée pouvait rester lisible, ou revenir en ligne, alors que tous les essais prévus réussissaient.

| Rapport | Ce qui a été lu |
| --- | --- |
| [L'analyse](rapport-analyse.md) | Brief, élicitation, glossaire, scénarios, fiches, objets, tableaux |
| [Les décisions](rapport-decisions.md) | Les douze fiches, l'état des lieux, les croquis, confrontés au code du site et au dépôt public |
| [La méthode](rapport-methode.md) | Les neuf notes de méthode, la recette, les lots, la mise en place, les quatre programmes |
| [Codex](rapport-codex.md) | Toute la spécification enregistrée, le lecteur du site, les 536 fichiers du dépôt public, la méthode, l'outillage de publication et de traduction du coffre |

Chacun des trois premiers rapports donne la demande faite à son contre-lecteur, puis son texte tel qu'il a été rendu. Celui de Codex est tel qu'il a été rendu ; la demande qui lui a été faite n'y figure pas.

## Limites

- **Les trois premiers contre-lecteurs sont de la même famille de modèle que l'auteur.** La méthode recommande un autre modèle : cette lecture-là a été faite le 17 décembre 2026, par Codex. Elle a trouvé ce que les trois premiers n'avaient pas vu.
- **Ce que le rapport de Codex a fait réécrire n'a pas été contre-lu** : douze hypothèses nouvelles et quatorze reprises, onze décisions, sept essais nouveaux et vingt-sept repris, seize scénarios, douze fiches, le croquis 05, le vérificateur. Seuls l'auteur et les programmes de contrôle les ont relus. Une demande est prête pour cela dans la [mise en place](../mise-en-place.md).
- Chacun des trois premiers contre-lecteurs devait s'en tenir à trente remarques : il peut en rester.
- Les trois premiers n'ont rien vérifié en ligne. Codex cite la documentation de GitHub, de Google et de schema.org ; l'auteur en a relu deux pages le 17 décembre 2026, celle de GitHub sur la publication d'un site depuis une branche et celle de Google sur le plan d'un site. Les autres restent à revérifier.
- Les mesures de Codex portent sur la mise en forme avant nettoyage ; l'auteur les a refaites de la même façon, et retrouvées. Ni l'un ni l'autre n'a mesuré une page finale dans un navigateur.
- Personne n'a exécuté de commande de publication ou de traduction. Ce que le rapport dit de l'outillage du coffre a été vérifié en lisant les programmes, sans provoquer les pannes.

## Ce qui a été fait de chaque remarque

**Des trois premiers rapports**, aucune remarque n'a été écartée. Vingt hypothèses en sont nées (H73 à H92), une vingt et unième en réécrivant la recette (H93), et deux hypothèses ont reçu une étoile (H16, H26). Dix remarques restent ouvertes en tout ou en partie : elles portent les mots « laissé », « en partie », « reconnu », « dit tel quel » ou « refait ».

**Du rapport de Codex**, douze hypothèses sont nées (H94 à H105) et quatorze ont été reprises. Trois propositions n'ont pas été suivies telles quelles (remarques 2, 5 et 32) ; quatre choix sont laissés au porteur du projet (remarques 14, 17, 23 et 38) ; une remarque porte sur un programme du coffre, que ce projet ne modifie pas (remarque 34).

### Rapport sur l'analyse

| N° | Gravité | Remarque | Ce qui en a été fait | Où |
| ---: | --- | --- | --- | --- |
| 1 | Bloquant | La date de copie montrée dans les scénarios contredit la règle des dates | **Corrigé.** Une copie garde le jour où elle a été écrite : celle de « Docker » est du 1er décembre 2026 dans les scénarios, les croquis et les comptes rendus | analyse.md, S01, S13 |
| 2 | Important | Rien n'arrête l'auteur qui publie une note par erreur ; le second contrôle refait le premier | **Dit tel quel** au scénario 14. Le compte rendu nomme chaque page nouvelle (H73). Écrire sans relecture sur la branche servie devient une hypothèse à étoile (H26) | S12, S14, H26, H73 |
| 3 | Important | L'alerte inscrit la fuite dans l'historique public du site | **Corrigé.** Le message de l'enregistrement ne donne que des nombres (H61) ; l'alerte dit que l'ancienne copie reste dans l'historique | S14, D04, H61 |
| 4 | Important | Le bandeau le plus fréquent dit « Note à jour » sans jour ni date de copie | **Corrigé** : « Copie du 1er décembre 2026, à jour. Vérifié le 8 décembre 2026 à 15 h 32 ». **Laissé** : une page restée ouverte ne se revérifie pas ; son bandeau porte le jour et l'heure de sa vérification | S05, H53 |
| 5 | Important | Aucun scénario pour le robot qui exécute JavaScript | **Hypothèse** H74. Une mesure est inscrite au lot 0 | H74, lots.md |
| 6 | Important | Le cas d'utilisation 2 n'a pas de scénario d'échec ; la copie plaide pour GitHub | **Corrigé** : scénario 20. L'échantillon et les dates du constat sont fixés d'avance (H92) | S20, H92, D07 |
| 7 | Important | Le visiteur anglophone est conduit dans des impasses françaises | **En partie.** Corrigé : le bandeau anglais ne dispute plus l'autorité à l'avis de traduction ; « French original » conduit en haut de la copie française (H59). Assumé, et écrit : une copie française sans traduction ne porte aucune mention en anglais (H88) | S09, S10, S11, H88 |
| 8 | Important | H16 rétablit le « retrait immédiat » que la réponse Q2 avait écarté | **Hypothèse à étoile.** H16 dit maintenant que les réponses Q2 et Q3 tirent en sens contraire, et son prix : une note renommée est masquée jusqu'à la mise à jour | H16 |
| 9 | Important | La note sensible retirée : écartée, ouverte, et sans réponse par défaut | **Hypothèse** H87 | H87, besoin.md |
| 10 | Important | Des décisions présentées comme des hypothèses ; `make copies` sans règle | **Corrigé.** H26 dit elle-même qu'elle est une décision, et reçoit une étoile. `make copies` a sa règle dans H25 | H25, H26 |
| 11 | Important | Scénario 19 : une vérification impossible à ce moment ; personne ne relie la chaîne de publication | **Corrigé** : l'ancien lien est essayé une fois le site en ligne (étape 9) ; l'auteur relie la chaîne (étape 12) | S19 |
| 12 | Important | Le comportement du traducteur automatique n'est établi nulle part | **Corrigé** : ses commandes sont relevées dans l'état des lieux. Le scénario 18 limite la traduction à une note ; le scénario 11 dit pourquoi elle n'a pas été refaite | etat-des-lieux.md, S11, S18 |
| 13 | Important | Une note déplacée hors du périmètre, ou vers lui | **Hypothèse** H75 ; essai T20 | H75, T20 |
| 14 | Important | « Habillage » : un mot, deux effets opposés | **Corrigé.** Le mot est écarté ; « modèle de page » entre au glossaire et parmi les objets ; H65 sépare la feuille de style du modèle | glossaire.md, H65, S15 |
| 15 | Mineur | Scénario 8 : deux calendriers à la fois | **Corrigé** : le scénario se passe le 18 janvier 2027 | S08 |
| 16 | Mineur | Plan du site : le scénario 4 contredit H52 | **Corrigé** : les copies de dessins n'y figurent pas, et le scénario le dit | S04, H52 |
| 17 | Mineur | « Langue d'affichage » : le glossaire contredit le constat C8 | **Corrigé** | glossaire.md |
| 18 | Mineur | Six définitions du glossaire que les scénarios démentent | **Corrigé**, toutes les six | glossaire.md |
| 19 | Mineur | Le tableau des synonymes range un mot sous deux termes | **Corrigé** | glossaire.md |
| 20 | Mineur | « Index », mot écarté, employé dans quatre scénarios ; anomalie sans action | **Corrigé** : « note d'index » entre au glossaire ; l'oubli est consigné | glossaire.md, controles.md |
| 21 | Mineur | Deux mots à deux sens dans un scénario ; un nombre faux dans une fiche | **Corrigé** : « son tracé demande JavaScript » ; l'adresse d'une copie supprimée n'est plus appelée « ancienne adresse » ; quatorze dessins dans la fiche 02 | S02, S16, glossaire.md |
| 22 | Mineur | « Note à jour » et « Lecteur de notes » ont chacun deux sens | **Corrigé** : définitions reprises ; d'une copie identique à son original, on dit qu'elle est « à jour » | glossaire.md |
| 23 | Mineur | La vérification « porte sur » les liens, sans que rien le permette | **Corrigé** : la copie retient la liste des notes que visent ses liens | glossaire.md, objets.md |
| 24 | Mineur | CRUD, scénario 10 : une lecture attribuée à une copie qui n'existe pas | **Corrigé** : la lettre revient à la page introuvable | S10 |
| 25 | Mineur | CRUD, scénario 14 : une modification sans lettre ; des liens morts que le logiciel crée | **Corrigé** | S14, S16, controles.md |
| 26 | Mineur | CRUD : des lettres que l'étape citée ne justifie pas | **Corrigé** : les étapes où un compte rendu est écrit nomment le générateur ; au scénario 18, la page d'accueil lit le registre des copies | S12, S18 |
| 27 | Mineur | « (in French) » et « in French » ; un « mot pour mot » qui ne l'est pas | **Corrigé** : une seule forme ; H38 dit « sur le modèle de la réponse Q6 » | H38, S10 |
| 28 | Mineur | Colonne « Pèse sur » : des scénarios qui ne jouent pas la règle | **Corrigé** pour H31, H32 et H71. H72 a son scénario, le 21 ; H63 dit qu'aucun scénario ne la joue et renvoie à son essai (T11) | hypotheses.md |
| 29 | Mineur | La page d'accueil sans JavaScript : hors périmètre, et modifiée par H71 | **Corrigé** : le besoin dit que seul son message change ; scénario 19, étape 6 ; essai T16 | besoin.md, S19 |
| 30 | Mineur | Deux notes pour un identifiant ; une traduction en retard quand la mise à jour échoue | **Hypothèses** H86 et H83 ; essais T13 et R11 | H83, H86 |

### Rapport sur les décisions

| N° | Gravité | Remarque | Ce qui en a été fait | Où |
| ---: | --- | --- | --- | --- |
| 1 | Bloquant | Le chemin d'une note non publique entre dans l'historique du dépôt du site | **Corrigé**, comme la remarque 3 du premier rapport (H61) | D04, D12 |
| 2 | Bloquant | Les « autres noms » d'une note ne sont pas disponibles dans le navigateur | **Corrigé** : le registre des copies les porte, pour toutes les notes publiques (H80) | D03, D05, D06 |
| 3 | Important | Aucun état pour une note encore présente mais devenue non publique | **Corrigé** : la page applique le garde-fou et masque la note comme une note retirée (H82) ; essai R08 | D06 |
| 4 | Important | Le lecteur de notes n'a pas les protections que D12 lui prête | **Vérifié dans le code : exact.** Les deux protections sont à écrire, pour le lecteur comme pour le générateur (H81) ; essais T15 et T18 | etat-des-lieux.md, D12 |
| 5 | Important | Une liste gardée cinq minutes peut être plus vieille que la copie | **Corrigé** : la liste gardée ne sert qu'à confirmer ; dans tout autre cas, la page interroge GitHub de nouveau (H20) | D06 |
| 6 | Important | « Mêmes entrées, mêmes octets » ne tient pas pour les dates | **Corrigé** : le programme commun écrit les dates (H79) ; le programme et ses bibliothèques comptent parmi les entrées ; l'essai est rejoué sous un autre fuseau | D03, D05 |
| 7 | Important | La licence est écrite en dur | **Corrigé** : celle de la note, à défaut celle du dépôt public (H43) | D07 |
| 8 | Important | Sans JavaScript, la page s'adresse à deux services tiers | **Corrigé** : règle nouvelle, caractères et feuilles de style servis par le site (H77) ; essai T7 | D03, D12 |
| 9 | Important | Les grands dessins deviennent illisibles | **Corrigé** : chaque dessin est aussi tracé dans un fichier à lui, à ses dimensions réelles (H76) | D09 |
| 10 | Important | 41 images comptées, alors qu'aucune note n'en montre une qui existe | **Corrigé** dans l'état des lieux et les fiches ; une image absente laisse la mention « (image introuvable) » (H06) | etat-des-lieux.md, D09, D12 |
| 11 | Important | Tracer les diagrammes à l'avance est écarté sur un constat non établi | **Corrigé** : D09 dit que l'essai n'a pas été fait ; la mesure est inscrite au lot 0 | D09, lots.md |
| 12 | Important | Le fichier d'exclusions du dépôt du site n'est pas traité | **Hypothèse** H85 ; essai T8 | D12, H85 |
| 13 | Important | L'avis de traduction change-t-il dans la page ? | **Corrigé** : la copie anglaise garde l'empreinte de la note française ; la page ajoute elle-même la troisième phrase (H83) | D08 |
| 14 | Important | « Au caractère près » ne se prouve pas avec l'outillage retenu | **Corrigé** : comparaison à trois, après une mise au propre commune, avec la liste de ce qui a le droit de différer | D03, T1 |
| 15 | Mineur | Relire la note à chaque visite : écarté pour une raison que les mesures démentent | **Corrigé** : la raison est réécrite | D06 |
| 16 | Mineur | Le dépôt public est lui-même servi comme un site : ni constaté, ni examiné | **Corrigé** : constaté dans l'état des lieux, examiné comme option dans D06 | etat-des-lieux.md, D06 |
| 17 | Mineur | Servir le site tel quel est écarté pour une page que rien ne lie au site | **Retourné** : D11 propose maintenant de servir le site tel quel (H91) | D11 |
| 18 | Mineur | La mention des diagrammes n'est pas écartée des extraits ; 96 notes, pas 40 | **Corrigé** | D07, D09 |
| 19 | Mineur | Quatorze copies sans titre, sans résumé, sans lien qui y mène | **Corrigé** : le titre vient du nom du fichier ; dans une note, le dessin mène à sa copie (H76) | H02, H76 |
| 20 | Mineur | Sous-dossiers et sommaires : cas non décrits | **Corrigé** : un sommaire à chaque niveau, un fil d'Ariane (H84) ; essai T21 | D02, D10 |
| 21 | Mineur | H16 rétablit le retrait immédiat | Voir la remarque 8 du premier rapport | H16 |
| 22 | Mineur | Le jour du registre contre « ne change rien, n'enregistre rien » | **Corrigé** : le registre ne porte aucune date qui changerait d'elle-même | D04, D05 |
| 23 | Mineur | Le quatrième texte du bandeau affirme une cause qu'il n'a pas constatée | **Corrigé** : « Cette page n'a pas pu vérifier qu'elle est à jour. » | S07 |
| 24 | Mineur | Trois formes d'anciens liens sont hors de D10 | **Corrigé** ; essai T17 | D10 |
| 25 | Mineur | Règle d'adresse : « œ », page relais remplacée, adresse anglaise | **Corrigé** : les ligatures sont défaites ; H66 et H67 ; essais T20 et T25 | D02, D10 |
| 26 | Mineur | Données structurées : des propriétés sans effet documenté | **Dit tel quel** dans D07 : elles disent vrai, sans promesse d'effet. Reste à revérifier en ligne | D07 |
| 27 | Mineur | Mesures inexactes de l'état des lieux | **Corrigé** : mesures refaites | etat-des-lieux.md |
| 28 | Mineur | Libellés : écarts avec l'existant et avec la réponse Q6 | **Corrigé.** La liste des titres s'appellera « Table des matières » dans le lecteur aussi (H90) | etat-des-lieux.md, H90 |
| 29 | Mineur | La coloration du code ne fonctionne probablement pas | **Essayé : exact.** À réparer dans le programme commun (H78) ; essai T18 | etat-des-lieux.md, D03 |
| 30 | Mineur | L'argument du contenu déguisé vise la mauvaise option | **Corrigé** | D01 |

### Rapport sur la méthode

| N° | Gravité | Remarque | Ce qui en a été fait | Où |
| ---: | --- | --- | --- | --- |
| 1 | Bloquant | L'essai de la fuite ne joue pas la fuite | **Corrigé** : la note a une copie en ligne avant de cesser d'être publique ; elle porte un mot témoin que l'on cherche ensuite partout ; les deux propriétés et le cas d'une traduction sont essayés | R14, T5, T22 |
| 2 | Important | Trois essais « lancent la publication » sans coffre d'essai | **Corrigé** : une publication d'essai tient la place de la chaîne ; la vraie chaîne a son essai (T19) | recette.md |
| 3 | Important | Des essais demandent ce que le dépôt d'essai ne contient pas | **Corrigé** : le dépôt d'essai est réécrit, fichier par fichier, état par état | recette.md |
| 4 | Important | Rien ne fixe le jour d'un essai | **Corrigé** : chaque état a son jour, que la commande impose (H89) | recette.md, H89 |
| 5 | Important | La date de copie a deux lectures | Voir la remarque 1 du premier rapport | S01 |
| 6 | Important | Des lots annoncent des essais qui dépendent d'un lot postérieur | **Corrigé** ; un programme contrôle que chaque essai est dans un lot, et un seul | lots.md |
| 7 | Important | Les affirmations d'ordre contredisent le tableau des lots | **Corrigé** : mise en service au lot 8, anglais au lot 9 ; ce qui est en ligne à chaque étape est écrit | lots.md |
| 8 | Important | La contre-lecture est annoncée comme faite ; son rapport est vide | **Corrigé** : ce dossier | contre-lecture |
| 9 | Important | « Mise à jour des copies » n'a pas de sens stable | **Corrigé** | glossaire.md |
| 10 | Important | Le journal propose des solutions tout en disant le contraire | **Reconnu.** Le journal ne se réécrit pas : son entrée 7 le dit | journal.md |
| 11 | Important | L'élicitation s'arrête avant son critère ; le besoin dit plus que le journal | **Reconnu, non rattrapé.** Le besoin dit ce qui ne vient pas du journal. Une troisième série de questions reste à poser, sur les huit hypothèses à étoile | journal.md, besoin.md |
| 12 | Important | Les « trois termes vérifiés à la main » l'ont été par l'agent | **Refait**, sur des termes à pièges : deux écarts trouvés, un corrigé. Présenté pour ce que c'est. Reste à faire par le porteur du projet | controles.md |
| 13 | Important | « Une action par anomalie » est faux | **Corrigé** | controles.md |
| 14 | Important | Les scénarios d'échec sont facultatifs ; des règles d'échec n'existent qu'en hypothèses | **Corrigé** : scénarios 20, 21 et 22. H54 et H63 ont chacune un essai (T12, T11) | analyse.md, S20, S21, S22 |
| 15 | Important | Des lettres CRUD manquent ou sont fausses | Voir les remarques 24 à 26 du premier rapport. **Laissé** : le fichier où un dessin est tracé n'a pas de lettre à lui ; l'objet « Dessin » porte la donnée qui dit quand le supprimer | objets.md, controles.md |
| 16 | Important | crud.py : un contrôle qui ne refuse presque rien, et trois failles | **Corrigé** : les trois failles sont maintenant des erreurs dites. Le programme liste les citations par un mot voisin et les mentions sans lettre | crud.md |
| 17 | Important | croquis_svg.js : 55 textes ne sont comparés à rien | **Corrigé** : ils sont comparés au cadre d'ensemble, et comptés. **Laissé** : le calcul reste une estimation | controles.md |
| 18 | Important | R18 ne joue pas « la première traduction » | **Corrigé** | R18 |
| 19 | Important | R07 n'essaie que le silence de GitHub | **Corrigé** : trois faux GitHub, dont un refus et un quota épuisé | R07 |
| 20 | Important | Des règles et des étapes qu'aucun essai ne constate | **Corrigé** : R06, R08, R11, T16, T17, T18 | recette.md |
| 21 | Important | objets.md n'a pas ce que la méthode demande | **Corrigé** | objets.md |
| 22 | Important | « Deux écarts » : trois lignes, et les écarts de fond n'y sont pas | **Corrigé** : neuf lignes. Les titres des scénarios sont à l'infinitif ; l'analyse a sa section de scénarios hésitants | mise-en-place.md, analyse.md |
| 23 | Important | L'analyse cite le coffre comme source, et dit que rien ne le lit | **Corrigé** : c'est le générateur qui ne lit pas le coffre. L'agent en a lu l'outillage, pas les notes ; le journal le dit, et la consigne proposée aussi | glossaire.md, journal.md, mise-en-place.md |
| 24 | Mineur | Des « non dit » sans hypothèse | **Corrigé** : six sont des grandeurs que personne ne connaît d'avance, et sont nommées ; la fiche 16 renvoie à H87 | qqoqcp |
| 25 | Mineur | Des essais contredisent ou dépassent les scénarios | **Corrigé** avec la recette ; le scénario 17 joue le second renommage | recette.md, S17 |
| 26 | Mineur | verifier.py contrôle moins que ce que le texte annonce | **Corrigé** : tous les fichiers de `docs/`, les scénarios et les essais cités | mise-en-place.md |
| 27 | Mineur | suivi_glossaire.py se tait sur ce qu'il ignore ; la « langue en paramètre » | **En partie.** Le programme signale une entrée ou des variantes qu'il ignore. **Laissé** : ses mots-clés sont en français, et la mise en place le dit | mise-en-place.md |
| 28 | Mineur | Des chiffres qui ne tombent pas juste | **Corrigé** | H46, journal.md, controles.md |
| 29 | Mineur | Un terme en deux sens ; des mots hors glossaire | **Corrigé** | glossaire.md, S16, recette.md |
| 30 | Mineur | Scénarios 8 et 18 : une chronologie et une commande qui ne se suivent pas | **Corrigé** | S08, S18 |

### Rapport de Codex

Le rapport ne numérote pas ses remarques : elles le sont ici, dans l'ordre où il les donne. La gravité est celle qu'il indique lui-même ; un tiret quand il n'en donne pas. **Chaque remarque a été vérifiée avant d'être reprise** : sur le dépôt public, dans le code du site, dans l'outillage du coffre ou dans la documentation d'un tiers. La colonne « Ce qui en a été fait » dit ce que la vérification a donné.

| N° | Section du rapport | Gravité | Remarque | Ce qui en a été fait | Où |
| ---: | --- | --- | --- | --- | --- |
| 1 | 1.1 | Bloquant | Une copie gardée faute de pouvoir être refaite continue de montrer le texte d'une note retirée, quand elle en inclut une partie | **Exact : les règles H63 et D12 se contredisaient. Corrigé.** Le retrait passe avant la conservation : la copie est supprimée, et le compte rendu le dit. Un essai le joue avec un mot témoin dans la partie incluse ; T11 reste l'essai du cas où tout est resté public | H94, H63, D04, D12, T26, T11 |
| 2 | 1.1, 2 | — | Remplacer la partie incluse par une mention générique, sans nom : D12 réserve le nom d'une note refusée à l'écran de l'auteur, puis l'affiche dans la copie | **En partie.** La mention garde le nom tel que la note qui inclut l'a écrit : ce nom-là est déjà public, dans cette note. Rien n'y vient de l'en-tête de la note refusée, ni son titre, ni un autre nom. D12 le dit maintenant | D12, T26 |
| 3 | 1.1 | — | Quand toute la mise à jour est arrêtée, dire que le retrait n'est pas fait | **Corrigé** : le compte rendu d'un arrêt commence par « ALERTE : 1 retrait attend » | H94, T13, croquis 05 |
| 4 | 1.2 | Bloquant | Une publication lente, reprise après un envoi refusé, remet en ligne la copie d'une note qu'une publication plus récente vient de retirer | **Exact : D04 reprenait avec les notes dont la mise à jour était partie. Corrigé.** Une mise à jour note d'où elle part, redemande à GitHub avant d'envoyer, et repart de l'état du moment ; une seule à la fois sur un poste ; aucun envoi forcé. **Laissé, et dit** : entre deux postes, seule la vérification faite avant l'envoi protège | H95, D04, T27 |
| 5 | 1.2 | — | Confirmer une suppression massive par le nombre et par une empreinte de la liste | **Autrement.** La commande reste `SUPPRIMER=73` : un nombre se lit, une empreinte se recopie sans se lire. Mais la confirmation ne vaut que pour la liste annoncée, que le générateur retient : même nombre et autre liste, il s'arrête de nouveau. La proposition du rapport est rangée parmi les options écartées | H72, D05, R21 |
| 6 | 1.2 | — | Distinguer « envoyé » de « en ligne » ; pouvoir relancer une mise en ligne qui a échoué sans changer un fichier | **Corrigé.** Le compte rendu dit « envoyé » ; une commande dit si l'hébergeur a suivi. La relance se fait chez l'hébergeur, sans rien changer aux fichiers : sa documentation le prévoit (relevée le 17 décembre 2026) | H96, D04, D11, R12, R19, croquis 05, mise-en-place.md |
| 7 | 1.3 | Important | Une liste gardée, plus vieille que la copie, fait annoncer un retrait pour une note qui vient d'être publiée | **Exact : D06 concluait dès l'étape 2. Corrigé.** Hors le cas où tout est identique, la page ne conclut rien d'une liste gardée : elle en demande une fraîche avant de masquer, de déplacer ou de remplacer. Une liste incomplète vaut une absence de réponse | H20, D06, T28 |
| 8 | 1.3 | — | L'heure du bandeau doit être celle de la vérification, pas celle où la page se rouvre | **Corrigé** | H53, R05, croquis 02 |
| 9 | 1.3 | — | Ne jamais afficher, à la place d'une copie, une autre note qui a repris son chemin | **Corrigé** : un autre identifiant au même chemin est traité comme un retrait | H97, D06, T28 |
| 10 | 1.3 | — | Après un remplacement, contrôler aussi le titre, la description, les dates déclarées et le lien vers l'original | **Corrigé** : D06 dit ce que la page met à jour, lien vers l'original compris quand la note a changé de place | D06, R06, R08 |
| 11 | 2 | — | Un seul garde-fou pour le générateur, les sommaires et le lecteur : en-tête lisible, identifiant, liste dont un élément est exactement le mot attendu ; appliqué aux dessins, et avant d'écrire un nom ou un titre | **Vérifié dans le code du lecteur : exact.** Il trace un dessin sans lire son en-tête, et se contente d'un texte qui contient le mot attendu. **Corrigé** : la règle est la même partout ; le sommaire qui se corrige lit l'en-tête avant d'écrire une ligne | H98, D12, D06, croquis 04, T18, T31, T32 |
| 12 | 2 | — | Nettoyer la sortie finale, dessin seul compris ; neutraliser ce qui vient d'une note dans les attributs et dans la déclaration ; tenir à jour la bibliothèque qui simule une page | **Corrigé** ; un essai le joue avec un titre, un résumé et un autre nom piégés | D12, D03, T29, T15 |
| 13 | 2 | — | Le registre peut changer sans qu'aucune copie change : « rien n'a changé » doit se juger sur toute la sortie | **Corrigé** | D05, D04, T30 |
| 14 | 2 | — | Option : faire publier par la chaîne de publication un catalogue des notes publiques (92 ko pour 472 entrées), que la page lirait à la même publication que les notes | **Consigné, non retenu d'office.** C'est un travail dans le coffre : D06 l'examine avec la mesure du rapport, et la question est posée au porteur du projet. La page lit déjà la liste et les notes à une même publication | D06, besoin.md |
| 15 | 2 | — | L'empreinte que retient une traduction n'est pas celle que GitHub donne du fichier : la règle de D08 laissait un cas sans réponse | **Vérifié sur les dix traductions publiques : exact. Corrigé.** Le générateur refait le calcul du traducteur automatique ; la page le refait dès qu'un des deux fichiers a changé, et dit quand elle n'a pas pu. L'essai joue aussi le retour au texte d'avant | H83, D08, glossaire.md, R11 |
| 16 | 2 | — | Apparier une traduction à sa note source par l'identifiant, même quand les chemins concordent | **Corrigé** | H102, D08, T31 |
| 17 | 3 | — | Bandeau : le garder dans le fichier, au-dessus du titre, avec de vrais liens ; des textes plus courts ; le retour à la ligne sur téléphone ; l'annonce à un lecteur d'écran | **En partie.** Les trois premiers points étaient acquis. L'annonce et le téléphone sont ajoutés. **Laissé au porteur du projet** : la rédaction courte est posée à côté de la première, avec ce que chacune gagne et perd | croquis 02, D06, R05, besoin.md |
| 18 | 3 | — | L'anglais dès la première traduction, avant la mise en service ; le parcours sans JavaScript ; une page d'accueil d'essai qui porte un lien vers une note traduite | **Corrigé** : si une note du périmètre est traduite avant la fin du lot 7, l'anglais passe avant la mise en service ; un essai joue le parcours sans JavaScript ; le site d'essai a sa page d'accueil | H104, lots.md, R10, T16, recette.md |
| 19 | 3 | — | La cause de l'absence de référencement n'est pas établie : Google sait exécuter JavaScript. Ce qui se constate, c'est une page lisible sans programme, atteinte par des liens ordinaires, même quand GitHub ne répond pas | **Corrigé** : D07 dit ce qui se constate sans moteur de recherche, et ce qui ne se promet pas | D07, besoin.md |
| 20 | 3 | — | Déclarations : le même ensemble de langues sur les deux pages d'une paire ; la marque d'extrait sur un bloc que Google reconnaît, pied de page compris ; dans le plan du site, une date seulement pour un changement notable | **Vérifié dans la documentation de Google pour la date. Corrigé** : la date du plan du site est celle de la note, pas celle de la copie | H105, H101, D07, D08, T4, R04 |
| 21 | 3 | — | Constat à un et à trois mois : un relevé de départ ; des projets et une note traduite dans l'échantillon ; quatre états par adresse | **Corrigé** | H92, S20, R20 |
| 22 | 4 | — | 166 copies pour 165 adresses ; le lot 0 en attendait 167 | **Vérifié : exact. Corrigé** | lots.md, etat-des-lieux.md |
| 23 | 4 | — | Les deux notes de Kunereti : une exception déclarée plutôt qu'un renommage ; refuser un nom vide, et le nom `index` | **En partie.** Les deux refus sont ajoutés. L'exception est écrite comme seconde option : renommer une note ou déclarer une exception, c'est au porteur du projet de choisir | H11, D02, besoin.md |
| 24 | 4 | — | 57 brouillons, et non 56 ; les 88 notes non relues forment un autre ensemble ; séparer le droit de publier, le statut et la proposition aux moteurs de recherche | **Vérifié : exact. Corrigé** dans H01, qui garde son étoile : sans les brouillons, il resterait 93 notes proposées, dont 3 projets | H01, D07, besoin.md |
| 25 | 4 | — | 473 fichiers Markdown, dont 472 passent le garde-fou ; quatorze dessins sans titre, résumé, langue ni date : ne rien inventer | **Vérifié : exact. Corrigé** : une copie ne déclare que ce que sa note porte | H101, D03, D07, T4 |
| 26 | 4 | — | Liens grisés : 53, dont 43 retrouvables, et non 56 et 44 | **Vérifié en exécutant le programme du lecteur : exact.** L'écart vient de quatre exemples écrits dans du code, et d'un lien vers une image. **Corrigé** partout ; le lien vers une image a sa règle | H47, H100, etat-des-lieux.md, D03, T18 |
| 27 | 4 | — | 268 liens vers une partie de la même note restent tels quels ; des titres de partie se répètent | **Vérifié : exact.** 31 notes ont des titres répétés, toutes des cours. **Corrigé** | H99, D03, D09, T3, T18 |
| 28 | 4 | — | 972 diagrammes dans 94 notes, et non 983 dans 96 ; mesurer le temps et le poids d'un premier tracé, puis d'une mise à jour | **Vérifié : exact. Corrigé** ; la mesure du lot 0 est précisée | H04, D09, etat-des-lieux.md, lots.md |
| 29 | 4 | — | Les dates sont lues comme des objets ; la coloration du code n'est jamais appelée | **Déjà relevé** par la première contre-lecture (H78, H79) : la mesure du rapport le confirme. Rien à changer | T18 |
| 30 | 4 | — | Poids : mesurer la page finale, sans compression ; résumé et table des matières en tête | **Corrigé** pour la mesure. Le résumé et la table des matières étaient déjà en tête : D09 le dit | D09, H08 |
| 31 | 4 | — | Anciennes adresses : retenir les chemins qu'une note a portés ; chercher dans le registre avant de s'adresser à GitHub | **Corrigé** ; l'essai se joue avec un GitHub muet et la mémoire du navigateur vidée | H103, D05, D10, S03, T17 |
| 32 | 4 | — | Une note qui reprend une adresse déjà diffusée : réserver l'adresse, ou faire trancher l'auteur | **Non retenu, et dit.** H66 garde la règle simple : la nouvelle note prend l'adresse, et le compte rendu le signale. La préférence du rapport est consignée dans D10 ; H66 reste à trancher | H66, D10, T20 |
| 33 | 5 | — | Les deux CV du site sont des liens symboliques ; l'hébergeur demande une fabrique pour un dépôt qui en contient ; D11 promet trop du fichier `.nojekyll` et des consignes aux robots | **Vérifié dans le dépôt et dans la documentation de l'hébergeur : exact. Corrigé** : l'essai compare les deux CV octet pour octet, d'abord sur une copie du dépôt. Le dossier publiable que le rapport propose devient la bonne voie si cet essai échoue | D11, H91, T10, lots.md |
| 34 | 5 | — | Programme de publication du coffre : si la lecture de la branche publiée échoue, il conclut qu'il n'y avait aucune traduction, et l'envoi en force qui suit peut les perdre | **Vérifié en lisant le programme : exact.** La panne n'a pas été provoquée. Ce programme n'est pas dans ce dépôt, et rien n'a été modifié dans le coffre : **signalé au porteur du projet**, à corriger que ce projet se fasse ou non | mise-en-place.md |
| 35 | 5 | — | Programme de traduction du coffre : la commande peut se terminer en erreur après un envoi réussi | **Vérifié : exact. Corrigé** : la mise à jour des copies suit l'envoi réussi, quel que soit le résultat de la commande | H24, D04, R18, mise-en-place.md |
| 36 | 5 | — | En simulation, le traducteur automatique ne traduit rien ; `POUSSER=0` fait envoyer | **Vérifié : exact. Corrigé** : l'essai de la vraie chaîne distingue les copies comptées des traductions à venir ; seule la valeur 1 fait envoyer les copies | D04, T19, R13, mise-en-place.md |
| 37 | 5 | — | Scénario 18 : la commande citée ne désigne pas forcément « Docker ». Scénario 21 : le coffre doit connaître le nouveau dossier avant le site | **Vérifié : exact. Corrigé** : le scénario 18 désigne la note par son chemin ; le scénario 21 dit l'ordre | S18, S21, mise-en-place.md |
| 38 | 6 | — | Huit avis, un par hypothèse à étoile | **Consignés** dans le journal, entrée 8, à côté de ce que la spécification suppose. Aucun ne tient lieu de réponse : la troisième série de questions reste à poser | journal.md |
| 39 | 7 | — | Le vérificateur accepte une ligne d'essai écrite deux fois, un essai rattaché au mauvais scénario, une recette vide | **Vérifié : exact. Corrigé** : trois contrôles ajoutés ; un programme rejoue dix spécifications faussées et s'assure que chacune est refusée | controles.md, mise-en-place.md |
| 40 | 7 | — | Glossaire : trois empreintes sous un seul mot. Matrice : deux lettres à revoir, aux scénarios 7 et 11 | **Corrigé** | glossaire.md, S07, S11, controles.md |
| 41 | 7 | — | Cinq incohérences : la fiche 11 contre le scénario 11 ; la fiche 14, qui renvoyait à H64 au lieu de H81 ; « CR–D » contre CRUD ; la règle des images renvoyée à T11 ; T18, qui dépend d'un registre livré au lot 3 | **Corrigé**, les cinq. Pour T18 : un registre d'essai au lot 2 ; en ligne, retrouver une note par un autre nom attend la mise en service | qqoqcp, controles.md, T18, lots.md |

Ce que l'auteur a trouvé en reprenant, et que le rapport ne disait pas :

| Constat | Ce qui en a été fait | Où |
| --- | --- | --- |
| Dans la documentation de l'hébergeur, relue pour la remarque 33 : un envoi ne déclenche la mise en ligne que s'il vient d'un compte qui administre le dépôt ; un envoi fait par une fabrique de GitHub avec le jeton qu'on lui prête ne la déclenche pas | Consigné ; à constater à la mise en service | etat-des-lieux.md, D04, R19 |
| Le fichier des contrôles annonçait 154 mots courants : il y en avait 121 | Corrigé | controles.md |
| Le vérificateur ne lisait que les numéros d'hypothèse à deux chiffres : un renvoi à H100 ou au-delà n'était contrôlé par rien | Corrigé ; l'un des dix essais du vérificateur le rejoue | controles.md |
| L'index des fiches QQOQCP, tenu à la main, comptait mal : deux nombres faux dès le premier enregistrement (fiches 11 et 22), quatre fiches en désaccord après la reprise | Index corrigé ; `make verifier` le recompte dans les fiches, et un dixième essai du vérificateur le rejoue. Six fiches que la reprise de leur scénario avait laissées en arrière ont été alignées (03, 12, 16, 18, 19, 21), ainsi que le croquis 03 sur l'hypothèse H83 | qqoqcp/, croquis 03, controles.md |
| Le scénario 16 et le croquis du compte rendu ne montraient ni la commande qui dit si l'hébergeur a suivi, ni un arrêt pendant lequel un retrait attend | Scénarios 14 et 16 repris ; croquis 05 redessiné, avec deux exemples de plus | S14, S16, croquis 05 |

## Ce qu'il reste à faire après ces contre-lectures

| Quoi | Qui |
| --- | --- |
| Poser la troisième série de questions : les huit hypothèses à étoile, et les cinq questions que le rapport de Codex a ajoutées (questions 14 à 18 du [besoin](../elicitation/besoin.md)) | L'agent pose, le porteur du projet répond |
| Recompter trois termes à la main, relire les listes du glossaire et les deux listes « à relire » de la matrice | Le porteur du projet ([controles.md](../analyse/controles.md)) |
| Faire contre-lire ce que le rapport de Codex a fait réécrire, avec la sixième demande de la [mise en place](../mise-en-place.md) | Le porteur du projet |
| Corriger le programme de publication du coffre, qui peut perdre des traductions (remarque 34 du rapport de Codex) | Le porteur du projet |
| Revérifier en ligne ce que les rapports listent sur GitHub, Google, Bing et schema.org | Avant le lot 4 |
