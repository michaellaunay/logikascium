---
titre: "CF Contre-lecture"
type: contre-lecture
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-16
metadata_verifiees: false
---
# Contre-lecture

La méthode veut un auteur et un contre-lecteur hostile, en lecture seule, qui rend une liste et ne corrige rien. Le 16 décembre 2026, trois contre-lecteurs ont lu chacun une partie de la spécification, sans se concerter et sans avoir assisté à la conversation. Ils ont rendu **90 remarques : 4 bloquantes, 47 importantes, 39 mineures**.

| Rapport | Ce qui a été lu |
| --- | --- |
| [L'analyse](rapport-analyse.md) | Brief, élicitation, glossaire, scénarios, fiches, objets, tableaux |
| [Les décisions](rapport-decisions.md) | Les douze fiches, l'état des lieux, les croquis, confrontés au code du site et au dépôt public |
| [La méthode](rapport-methode.md) | Les neuf notes de méthode, la recette, les lots, la mise en place, les quatre programmes |

Chaque rapport donne la demande faite à son contre-lecteur, puis son texte tel qu'il a été rendu.

## Limites

- **Les trois contre-lecteurs sont de la même famille de modèle que l'auteur.** La méthode recommande un autre modèle : cette lecture-là reste à faire. Les demandes sont prêtes dans la [mise en place](../mise-en-place.md).
- **Ce qui a été réécrit après les rapports n'a pas été contre-lu** : les vingt-deux scénarios, la recette, les lots, la fiche D11, vingt et une hypothèses. Seuls l'auteur et les programmes de contrôle les ont relus.
- Chaque contre-lecteur devait s'en tenir à trente remarques : il peut en rester.
- Aucun n'a rien vérifié en ligne : chaque rapport liste ce qui reste à revérifier.

## Ce qui a été fait de chaque remarque

Aucune remarque n'a été écartée. Vingt hypothèses en sont nées (H73 à H92), une vingt et unième en réécrivant la recette (H93), et deux hypothèses ont reçu une étoile (H16, H26). Dix remarques restent ouvertes en tout ou en partie : elles portent les mots « laissé », « en partie », « reconnu », « dit tel quel » ou « refait ».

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

## Ce qu'il reste à faire après cette contre-lecture

| Quoi | Qui |
| --- | --- |
| Poser la troisième série de questions, sur les huit hypothèses à étoile | L'agent pose, le porteur du projet répond |
| Recompter trois termes à la main, relire les listes du glossaire et les deux listes « à relire » de la matrice | Le porteur du projet ([controles.md](../analyse/controles.md)) |
| Faire contre-lire par un autre modèle, en commençant par ce qui a été réécrit | Le porteur du projet |
| Revérifier en ligne ce que les rapports listent sur GitHub, Google, Bing et schema.org | Avant le lot 4 |
