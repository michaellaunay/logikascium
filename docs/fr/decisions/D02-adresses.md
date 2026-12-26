---
titre: "CF Décision D02 : où vivent les copies"
type: decision
numero: 2
statut_decision: proposee
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-25
metadata_verifiees: false
---
# D02 : où vivent les copies, et sous quelles adresses

**Statut** : proposée. **Fonde** : scénarios 1, 2, 4, 9, 17, 18, 21 ; hypothèses H03, H06, H09 ★, H10, H11, H49, H76, H84, H126, H128, H137, H142 ; réponses Q9, Q21, Q35 et Q36.

## Contexte

Une adresse donnée à un moteur de recherche se change mal : c'est la décision la plus coûteuse à défaire, et c'est pourquoi H09 est marquée d'une étoile. **Le porteur du projet a accepté cette forme le 22 décembre 2026** (réponse Q9 du [journal](../elicitation/journal.md)), à une condition : un essai doit montrer qu'une telle adresse aboutit toujours, à la copie de la note, ou, tant que la copie manque, à une page capable d'aller chercher la note. Par ailleurs le générateur de copies supprime des fichiers (copies orphelines) : il lui faut une zone du site où il soit seul à écrire.

## Décision proposée

**Tout ce que la mise à jour des copies fabrique vit sous un préfixe réservé, `/note/`. Personne d'autre n'y écrit.**

| Ce qui s'y trouve | Adresse | Exemple |
| --- | --- | --- |
| Copie froide | `/note/<langue>/<dossiers>/<nom>.html` | `/note/fr/cours/docker.html`, `/note/en/cours/docker.html` |
| Sommaire d'un dossier, à chaque niveau (H84) | `/note/<langue>/<dossiers>/` | `/note/fr/cours/`, `/note/fr/projets/kunereti/` |
| Sommaire général | `/note/<langue>/` | `/note/fr/` |
| Page relais | L'ancienne adresse de la copie | `/note/fr/cours/seo.html` |
| Images ; fichier de chaque dessin, tracé à part (H76) | `/note/fichiers/<empreinte>.<extension>` | Nommés d'après leur contenu : un fichier inchangé garde son adresse, deux notes qui montrent la même image n'en font qu'un |
| Registre des copies | `/note/registre.json` | [D05](D05-ne-reecrire-que-ce-qui-change.md) |

Un seul fichier fabriqué vit hors de ce préfixe : le plan du site, `/sitemap.xml`, qui doit être à la racine pour couvrir la page d'accueil.

**Le nom porté par l'adresse est tiré du nom du fichier de la note**, pas de son titre :

1. on enlève l'extension `.md` ;
2. on met en minuscules, on enlève les accents et on défait les ligatures : « œ » devient « oe », « æ » devient « ae », « ß » devient « ss » ;
3. on remplace `+` par « plus » et `#` par « sharp », pour que deux langages ne reçoivent pas le même nom ;
4. toute suite d'autres caractères devient un tiret ; les tirets de début et de fin sont enlevés.

Les dossiers suivent la même règle. Exemples réels :

| Fichier dans le dépôt public | Adresse |
| --- | --- |
| `cours/Les namespaces Linux.md` | `/note/fr/cours/les-namespaces-linux.html` |
| `projets/Kunereti/présentation_kunereti.md` | `/note/fr/projets/kunereti/presentation-kunereti.html` |
| `cours/_INDEX_cours.excalidraw.md` | `/note/fr/cours/index-cours-excalidraw.html` |
| `cours/C++.md` | `/note/fr/cours/cplusplus.html` |
| `projets/Kunereti/Analyse/KR Scénario 49 Suivre la mise en œuvre d'une proposition adoptée.md` | `/note/fr/projets/kunereti/analyse/kr-scenario-49-suivre-la-mise-en-oeuvre-d-une-proposition-adoptee.html` |
| `locale/en/cours/Docker.md` | `/note/en/cours/docker.html` |

Trois règles de plus :

- **même nom dans les deux langues** : la copie anglaise prend le nom de sa note source (H10). Le titre d'une traduction est retraduit par un modèle, il peut changer d'une fois sur l'autre ;
- **pas de numéro ajouté en silence, et pas d'arrêt pour deux notes de même adresse** : quand plusieurs notes donnent la même adresse, une seule la reçoit, celle dont le chemin, pris en entier, est le plus petit dans le dépôt public ; les autres n'ont pas de copie, et le compte rendu les nomme (H137, réponse Q21). La rédaction d'avant arrêtait la mise à jour (H11). Elle s'arrête encore si le nom tiré d'un fichier est vide (`!.md` ne donnerait rien), ou s'il est `index` : ce serait l'adresse du sommaire de son dossier. Aucun fichier du périmètre n'est dans ces deux cas aujourd'hui ;
- **le périmètre est un réglage** : une liste de dossiers dans un fichier du dépôt du site (H03) ;
- **la règle se lit dans les deux sens** : elle donne l'adresse d'une note, et sert aussi à retrouver la note d'une adresse. Quand aucun fichier ne répond à une adresse de cette forme, la page introuvable applique la règle aux chemins des fichiers du dépôt public, dans la publication qu'elle vient de lire, et retient celui qui donne cette adresse ([D10](D10-anciennes-adresses.md), H128). **Elle compare les mêmes fichiers que la mise à jour** : pour une adresse que donne un dossier du périmètre, ceux du périmètre seulement, qu'elle lit dans le réglage que le site sert ; un fichier rangé ailleurs, comme `Cours/Alpha.md` quand le périmètre porte `cours`, n'est pas candidat, et n'est cherché que pour une adresse qu'aucun dossier du périmètre ne donne (H142). La rédaction d'avant appliquait la règle « au chemin de chaque fichier du dépôt public », et aurait retenu une autre note que la mise à jour (douzième contre-lecture). **Un chemin remis avec son identifiant passe avant tout tri** : le lecteur de notes affiche ce fichier-là si l'identifiant est le bon. **Le registre des copies dit ce que le site porte depuis la dernière mise à jour ; cette recherche dit ce que donne la publication du moment** : entre une publication et la mise à jour qui la suit, les deux peuvent nommer deux notes pour une adresse, et c'est la copie en place, qui se vérifie elle-même, qui répond. Elle est écrite une fois, dans le programme commun ([D03](D03-un-seul-programme-de-mise-en-forme.md)). Dans ce sens-là, plusieurs notes peuvent donner la même adresse : la page les essaie dans l'ordre de leurs chemins, et retient la première que le garde-fou de publication accepte. C'est la note que la mise à jour a retenue (H137). **Elle part toujours de la note française** : pour une adresse anglaise, c'est la traduction de cette note-là qu'elle cherche, à son chemin exact sous `locale/en/`, et aucune autre (onzième contre-lecture).

## Un cas réel, que le porteur du projet a choisi de ne pas régler

La règle a été appliquée, le 16 décembre 2026, aux 166 notes et dessins à en-tête des deux dossiers, qui recevaient tous une copie ce jour-là ; le compte a été refait après l'ajout des ligatures. Elle donne 165 adresses : deux notes reçoivent la même.

| Fichier | Titre de la note | Adresse | Depuis le 23 décembre 2026 |
| --- | --- | --- | --- |
| `projets/Kunereti/Analyse/KR Analyse.md` | KR Analyse | `/note/fr/projets/kunereti/analyse/kr-analyse.html` | Reçoit l'adresse : son chemin est le plus petit |
| `projets/Kunereti/Analyse/KR _Analyse.md` | Index de l'analyse de Kunereti | La même | N'a pas de copie |

**Le cas se présente dans les deux langues** : les traductions de ces deux notes, rangées sous `locale/en/` aux mêmes chemins, recevraient toutes deux `/note/en/projets/kunereti/analyse/kr-analyse.html` (neuvième contre-lecture, recompté sur le dépôt public du 19 décembre 2026 : 165 adresses françaises pour 166 fichiers, 149 anglaises pour 150).

**Ce que le porteur du projet a répondu, le 23 décembre 2026.** L'analyse proposait de renommer la seconde note avant la mise en service ; la contre-lecture, de lui déclarer une exception. Il n'a retenu ni l'un ni l'autre : pour lui, Obsidian ne devrait pas laisser deux notes se rencontrer dans un même dossier, et l'on peut donc ne pas s'en occuper, GitHub décidant laquelle servir (réponse Q21 du [journal](../elicitation/journal.md), entrée 21). Deux choses que cette réponse suppose ne sont pas ce que l'existant montre. Le cas existe : ce sont deux noms de fichiers distincts, qu'Obsidian accepte, et c'est la règle d'adresse ci-dessus qui les rapproche (constat C41). Et GitHub ne choisit rien : à une adresse du site répond un fichier du dépôt du site, et c'est la mise à jour des copies qui l'écrit (constat C42). L'analyse garde l'intention de la réponse, qui est de ne rien arrêter et de n'en servir qu'une.

**La règle qui en découle est une proposition de l'agent** (H137 ; [besoin](../elicitation/besoin.md), question 39) :

- **l'adresse va à la note dont le chemin, dans le dépôt public, est le plus petit.** Le chemin est pris en entier, dossiers et extension compris, tel que le dépôt public le donne, et comparé octet par octet dans son codage UTF-8, avant que la règle d'adresse y touche. Seules comptent les notes que le garde-fou de publication accepte. Le choix ne dépend ni du poste, ni du jour, ni de l'ordre de traitement, ni de la langue du système : **une seule fonction le fait, dans le programme commun** ([D03](D03-un-seul-programme-de-mise-en-forme.md)). Ce n'est pas le tri des listes du lecteur de notes, qui suit l'ordre alphabétique français et placerait la note d'index la première ; ce n'est pas non plus la comparaison ordinaire de deux textes en JavaScript, qui s'écarte de l'ordre des octets pour quelques caractères rares (constat C51) ;
- **le choix se fait entre les notes françaises, et vaut pour les deux langues** : la copie anglaise prend le nom de sa note française, et l'adresse anglaise n'appartient qu'à la traduction de la note retenue. Si cette traduction manque, ou si H102 l'écarte, l'adresse anglaise n'a pas de copie, et la traduction d'une autre note ne la prend pas. La rédaction d'avant laissait la page introuvable passer à cette autre traduction (onzième contre-lecture) ;
- **l'autre note n'a pas de copie**, aussi longtemps que les deux noms restent. Elle est traitée comme toute note sans copie (H109) : les liens des autres copies mènent à elle sur GitHub, à son chemin exact, et elle n'est ni dans un sommaire tel que le site le sert, ni dans le plan du site. Avec JavaScript, le sommaire qui se corrige l'ajoute, par un lien qui porte son chemin exact et son identifiant ([croquis 04](../analyse/croquis/04-sommaire.md)) : le lecteur de notes ne la cherche pas par son nom. Quatre notes citent aujourd'hui la note d'index : leurs liens y mènent ainsi ;
- **sa traduction n'a pas de copie non plus** : une copie anglaise prend le nom de sa note française, et l'adresse anglaise est prise de même. Aucune page ne déclare aux moteurs de recherche une autre langue, ni une œuvre traduite, qui serait une autre note ;
- **le compte rendu la nomme à chaque mise à jour**, avec la note qui a reçu l'adresse ([croquis 05](../analyse/croquis/05-compte-rendu.md), ligne 12 ter) : ne pas s'en occuper n'est pas ne pas le savoir ;
- **la page introuvable suit la même règle** quand elle cherche la note d'une adresse, dans les deux langues et en partant de la note française (H128) ;
- **la note retenue est, à chaque mise à jour, le plus petit des chemins alors candidats** : ce n'est pas une place acquise. Elle change quand une note au chemin plus petit arrive ou devient publique (`Alpha!.md` passe devant `Alpha.md`), et quand la note retenue quitte le dépôt public, cesse d'être publique ou prend un nom qui donne une autre adresse ; un renommage qui lui laisse la même adresse et le plus petit chemin ne change rien. L'adresse passe alors à l'autre note à la mise à jour suivante, comme à toute note qui reprend une adresse ([D10](D10-anciennes-adresses.md), H66) ; la note qui l'avait, si elle est toujours publique, devient la note sans copie, et les copies qui la citent sont réécrites le même jour, leur lien menant à GitHub. La rédaction d'avant disait que le choix « ne change que si l'une des deux notes change de nom ou quitte le dépôt public » : c'était trop promettre (onzième contre-lecture) ;
- **deux dossiers peuvent aussi donner le même segment d'adresse** (`A` et `A_`) : leurs notes se comparent de même, par leur chemin entier, et le sommaire de cette adresse liste les copies des deux dossiers, sous le nom de celui dont le chemin est le plus petit. Aucun dossier du périmètre n'est dans ce cas le 24 décembre 2026.

**Ce que cela coûte** : une note publique du périmètre, et sa traduction, n'ont pas de page sur le site ; aucun moteur de recherche ne peut les proposer à l'adresse du site. **Ce qui reste possible, à tout moment** : renommer la seconde note dans le coffre, par exemple en `KR Index de l'analyse.md` ; Obsidian met à jour les liens des quatre notes qui la citent, la chaîne de publication range la traduction sous le nouveau nom, et la mise à jour suivante donne à chacune sa page. Rien ne l'exige plus.

Ces deux notes portaient le statut `brouillon` jusqu'à la publication du 24 décembre 2026. Tant qu'elles le portaient, l'analyse ne savait pas dire si elles auraient une copie : la question 28 du [besoin](../elicitation/besoin.md) le demandait (dixième contre-lecture : la rédaction d'avant leur donnait une copie d'office). **La réponse est venue le 24 décembre 2026** : une note de ce statut, rangée hors d'un dossier `brouillons` et présente dans le dépôt public, a sa copie (réponse Q35, H126). Elles l'auraient donc eue de toute façon. Le porteur du projet a dit, le même jour, avoir mis à jour les statuts des notes rangées hors d'un tel dossier ([journal](../elicitation/journal.md), entrée 22), et la publication du jour le montre (constat C47) : elles ne portent plus ce statut. Le cas se présente donc dès la première mise à jour, qui fait une copie de moins que de fichiers dans chaque langue, et le dit : 167 fichiers français pour 166 adresses, 151 traductions pour 150 ([état des lieux](../etat-des-lieux.md), section 15). Ce que chaque lecture donnait sur le dépôt public du 19 décembre est à la section 11 du même relevé.

## Options écartées

| Option | Pourquoi |
| --- | --- |
| `/notes/…` au pluriel | Le site a déjà une page `notes.html`. Chez l'hébergeur, `/notes` sert cette page et `/notes/` servirait le dossier : deux adresses à un caractère d'écart, qui ne mènent pas au même endroit |
| `/cours/docker.html` à la racine | Plus court. Mais plus de zone réservée : le générateur supprimerait des fichiers au milieu de ceux du site. Et pas de place pour la langue |
| `/fr/cours/…` et `/en/cours/…` | Laisse croire que tout le site existe sous `/fr/` et `/en/`, ce qui est faux : la page d'accueil change de langue sans changer d'adresse |
| Un nom tiré de l'identifiant de la note | Stable à jamais, mais illisible. Une adresse lisible aide le visiteur et le moteur de recherche ; le renommage est traité par les pages relais ([D10](D10-anciennes-adresses.md)) |
| Un nom tiré du titre | Le titre change plus souvent que le nom du fichier, et celui d'une traduction n'est pas stable |
| Garder le tiret bas dans les adresses | Plus aucune collision aujourd'hui, et chacune des deux notes aurait sa page. Mais vingt adresses porteraient des tirets bas (les quatorze croquis de Kunereti, les quatre index, « présentation_kunereti »), dont `kr-_analyse.html`. Google recommande le tiret plutôt que le tiret bas pour séparer les mots d'une adresse ([état des lieux](../etat-des-lieux.md), section 7), et une adresse se garde longtemps : vingt adresses moins bonnes, pour une note qu'un renommage d'une minute suffit à servir |
| Renommer l'une des deux notes avant la mise en service | C'était la proposition de l'analyse. **Écartée par la réponse Q21** comme préalable ; le geste reste possible à tout moment, et suffit à donner sa page à chacune |
| Une exception déclarée dans le réglage du site, qui donne à l'une des deux notes un autre nom d'adresse | C'était la proposition de la contre-lecture. **Écartée par la réponse Q21.** Elle avait deux prix : le nom du fichier ne disait plus tout de l'adresse ; et la page introuvable, qui ne lit que les chemins, ne retrouvait aucune des deux notes quand la copie manquait (neuvième contre-lecture) |
| Arrêter la mise à jour tant que deux notes donnent la même adresse | C'était la règle supposée (H11). **Écartée par la réponse Q21** : un arrêt retarde tout le reste, retraits compris, pour un cas que le porteur du projet a choisi d'ignorer. La mise à jour s'arrête encore pour un nom vide ou pour `index`, que la réponse ne concerne pas |
| Laisser l'ordre de traitement choisir la note servie | C'est ce que donnerait la réponse Q21 prise à la lettre, GitHub ne choisissant rien. La page pourrait changer de note d'une mise à jour à l'autre sans qu'aucune des deux ait changé, et le registre des copies ne saurait plus dire de quoi elle est la copie ([D05](D05-ne-reecrire-que-ce-qui-change.md)) |
| Ajouter un numéro à la seconde adresse | La seconde note aurait sa page. Mais son adresse dépendrait de la présence de la première : elle changerait le jour où celle-ci est renommée ou retirée, sans que la note ait bougé (H11) |
| Un sous-domaine réservé aux notes | Un second site à régler, et des notes séparées du site qu'elles doivent faire connaître. C'est pourtant la seule voie qui permettrait de ne garder aucun historique des copies : voir [D12](D12-ce-que-le-generateur-lit-et-ecrit.md) et H87 |

## Conséquences

- La règle suit le cours de l'auteur sur le référencement (§ 4.7) : « Une URL doit être stable, simple à comprendre et aussi durable que possible. »

- Les adresses sont longues pour les notes rangées profondément (`/note/fr/projets/kunereti/analyse/…`). C'est le prix d'une adresse qui se lit.
- Renommer un fichier change son adresse. Les liens déjà diffusés tiennent grâce aux pages relais.
- Une note publique du périmètre peut n'avoir aucune page : celle dont une autre note a reçu l'adresse (H137). Aujourd'hui, une note et sa traduction. Le compte rendu le rappelle à chaque mise à jour.
- Une adresse peut changer de note sans qu'aucune des deux soit renommée : il suffit qu'une note au chemin plus petit arrive. Un favori ouvre alors l'autre note, ce que la réponse Q25 accepte pour une adresse reprise ; un lien qu'une copie gardée porte encore vers cette adresse fait de même, et le compte rendu le signale (H139).
- **Une adresse de cette forme aboutit, que la copie existe ou non** (réponse Q9) : c'est l'essai T44 de la [recette](../recette.md). Il calcule l'adresse de chaque note publique du dépôt public d'essai, et constate qu'elle mène à la copie, qui s'affiche puis interroge GitHub, ou, quand la copie manque, au lecteur de notes, qui affiche la note. Ce second chemin demande JavaScript.
- Les quatre fichiers dont le nom commence par un tiret bas (`_INDEX_…`) reçoivent une adresse qui n'en a plus : tant qu'il transforme le site, l'hébergeur ne sert pas un fichier dont le nom commence ainsi (voir [D11](D11-servir-le-site-tel-quel.md)).
- Chaque niveau de dossier a son sommaire : une adresse dont on retire la fin mène toujours quelque part. Le sommaire d'un dossier liste toutes ses notes, sous-dossier par sous-dossier, et chaque copie porte un fil d'Ariane (H84).

## Ce qui la ferait changer

- Le porteur du projet a accepté la forme des adresses le 22 décembre 2026. Un avis contraire reste possible **avant** la mise en service ; après, chaque changement coûte une page relais par copie.
- La réponse à la question 52 du [besoin](../elicitation/besoin.md), sur l'adresse où se lit une note dont la copie manque (H128). La question 30 a reçu sa réponse le 25 décembre 2026 : une telle note s'affiche dans le lecteur de notes, comme avant les copies (réponse Q36).
- La réponse à la question 39, sur la note qui reçoit une adresse que deux notes donnent (H137) : une autre règle de choix ne change que la fonction commune qui compare les chemins, et les essais T14 et T49.
