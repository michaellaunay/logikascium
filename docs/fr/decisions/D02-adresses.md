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
date_modification: 2026-12-23
metadata_verifiees: false
---
# D02 : où vivent les copies, et sous quelles adresses

**Statut** : proposée. **Fonde** : scénarios 1, 2, 4, 9, 17, 18, 21 ; hypothèses H03, H06, H09 ★, H10, H11, H49, H76, H84, H126, H128 ; réponse Q9.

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
- **pas de numéro ajouté en silence** : si deux notes devaient recevoir la même adresse, la mise à jour s'arrête avant d'avoir rien écrit et nomme les deux (H11). Elle s'arrête de même si le nom tiré d'un fichier est vide (`!.md` ne donnerait rien), ou s'il est `index` : ce serait l'adresse du sommaire de son dossier. Aucun fichier du périmètre n'est dans ce cas aujourd'hui ;
- **le périmètre est un réglage** : une liste de dossiers dans un fichier du dépôt du site (H03) ;
- **la règle se lit dans les deux sens** : elle donne l'adresse d'une note, et sert aussi à retrouver la note d'une adresse. Quand aucun fichier ne répond à une adresse de cette forme, la page introuvable applique la règle au chemin de chaque fichier du dépôt public, et retient celui qui donne cette adresse ([D10](D10-anciennes-adresses.md), H128). Elle est écrite une fois, dans le programme commun ([D03](D03-un-seul-programme-de-mise-en-forme.md)). Dans ce sens-là, deux fichiers peuvent donner la même adresse : la page n'en choisit aucun.

## Un cas réel à régler avant la mise en service

La règle a été appliquée, le 16 décembre 2026, aux 166 notes et dessins à en-tête des deux dossiers, qui recevaient tous une copie ce jour-là ; le compte a été refait après l'ajout des ligatures. Elle donne 165 adresses : deux notes reçoivent la même.

| Fichier | Titre de la note | Adresse |
| --- | --- | --- |
| `projets/Kunereti/Analyse/KR Analyse.md` | KR Analyse | `/note/fr/projets/kunereti/analyse/kr-analyse.html` |
| `projets/Kunereti/Analyse/KR _Analyse.md` | Index de l'analyse de Kunereti | La même |

**Proposition** : renommer la seconde dans le coffre avant la mise en service, par exemple en `KR Index de l'analyse.md`. Quatre notes la citent ; Obsidian met leurs liens à jour. Sans ce renommage, la première mise à jour s'arrête et nomme les deux notes : c'est le comportement voulu (H11), et le [scénario 19](../analyse/scenarios/19-mettre-en-service.md) en fait un prérequis. **Le cas se présente dans les deux langues** : les traductions de ces deux notes, rangées sous `locale/en/` aux mêmes chemins, recevraient toutes deux `/note/en/projets/kunereti/analyse/kr-analyse.html` (neuvième contre-lecture, recompté sur le dépôt public du 19 décembre 2026 : 165 adresses françaises pour 166 fichiers, 149 anglaises pour 150). Le renommage règle les deux : la chaîne de publication range la traduction sous le nom de sa note.

Ces deux notes portent le statut `brouillon`. **Elles ne sont candidates à une copie que si la réponse à la question 28 du [besoin](../elicitation/besoin.md) les admet** (dixième contre-lecture : la rédaction d'avant leur donnait une copie d'office). Si c'est à son dossier qu'un brouillon se reconnaît, comme l'analyse le lit (H126), les 166 fichiers des deux dossiers reçoivent 165 adresses ([état des lieux](../etat-des-lieux.md), section 11) : le cas se présente dès la première mise à jour, et se règle dans les deux langues avant le premier envoi, faute de quoi la mise à jour s'arrête (H11). Si c'est à son statut, aucune des deux n'a de copie : les 109 fichiers français qui restent, 93 notes et 16 dessins, reçoivent 109 adresses, les 93 traductions autant, et le cas ne se présente que le jour où l'une des deux change de statut.

**Autre proposition, celle de la contre-lecture** : une exception déclarée. Le fichier de réglage du site donne, pour l'identifiant de la seconde note, le nom que porte son adresse, par exemple `kr-index-analyse` ; sa traduction en hérite. Rien n'est renommé dans le coffre, et les liens déjà diffusés vers cette note par le lecteur tiennent. Le prix : le nom du fichier ne dit plus tout de l'adresse, et le réglage porte une ligne à ne pas oublier. Toute autre collision arrête la mise à jour, comme aujourd'hui. **Un second prix, vu à la neuvième contre-lecture** : que la copie manque pour l'une, pour l'autre ou pour les deux, la page introuvable ne retrouve pas la note. Elle cherche le fichier dont le chemin donne l'adresse demandée : les deux chemins donnent la même, et aucun ne donne le nom de l'exception ; elle reste donc la page introuvable, dans les deux langues (H128). Lui apprendre l'exception demanderait qu'elle lise le réglage, puis l'en-tête de chaque fichier candidat, pour un cas que le renommage supprime. **L'analyse préfère donc le renommage. À trancher par le propriétaire du site, avec H11**, et après la question 28 du [besoin](../elicitation/besoin.md) : ces deux notes portent le statut `brouillon`, et n'ont pas de copie si c'est lui qui fait un brouillon.

La troisième voie est de garder le tiret bas dans les adresses : voir les options écartées.

## Options écartées

| Option | Pourquoi |
| --- | --- |
| `/notes/…` au pluriel | Le site a déjà une page `notes.html`. Chez l'hébergeur, `/notes` sert cette page et `/notes/` servirait le dossier : deux adresses à un caractère d'écart, qui ne mènent pas au même endroit |
| `/cours/docker.html` à la racine | Plus court. Mais plus de zone réservée : le générateur supprimerait des fichiers au milieu de ceux du site. Et pas de place pour la langue |
| `/fr/cours/…` et `/en/cours/…` | Laisse croire que tout le site existe sous `/fr/` et `/en/`, ce qui est faux : la page d'accueil change de langue sans changer d'adresse |
| Un nom tiré de l'identifiant de la note | Stable à jamais, mais illisible. Une adresse lisible aide le visiteur et le moteur de recherche ; le renommage est traité par les pages relais ([D10](D10-anciennes-adresses.md)) |
| Un nom tiré du titre | Le titre change plus souvent que le nom du fichier, et celui d'une traduction n'est pas stable |
| Garder le tiret bas dans les adresses | Plus aucune collision aujourd'hui, et rien à renommer. Mais vingt adresses porteraient des tirets bas (les quatorze croquis de Kunereti, les quatre index, « présentation_kunereti »), dont `kr-_analyse.html`. Google recommande le tiret plutôt que le tiret bas pour séparer les mots d'une adresse ([état des lieux](../etat-des-lieux.md), section 7), et une adresse se garde longtemps : mieux vaut un renommage d'une minute |
| Un sous-domaine réservé aux notes | Un second site à régler, et des notes séparées du site qu'elles doivent faire connaître. C'est pourtant la seule voie qui permettrait de ne garder aucun historique des copies : voir [D12](D12-ce-que-le-generateur-lit-et-ecrit.md) et H87 |

## Conséquences

- La règle suit le cours de l'auteur sur le référencement (§ 4.7) : « Une URL doit être stable, simple à comprendre et aussi durable que possible. »

- Les adresses sont longues pour les notes rangées profondément (`/note/fr/projets/kunereti/analyse/…`). C'est le prix d'une adresse qui se lit.
- Renommer un fichier change son adresse. Les liens déjà diffusés tiennent grâce aux pages relais.
- **Une adresse de cette forme aboutit, que la copie existe ou non** (réponse Q9) : c'est l'essai T44 de la [recette](../recette.md). Il calcule l'adresse de chaque note publique du dépôt public d'essai, et constate qu'elle mène à la copie, qui s'affiche puis interroge GitHub, ou, quand la copie manque, au lecteur de notes, qui affiche la note. Ce second chemin demande JavaScript.
- Les quatre fichiers dont le nom commence par un tiret bas (`_INDEX_…`) reçoivent une adresse qui n'en a plus : tant qu'il transforme le site, l'hébergeur ne sert pas un fichier dont le nom commence ainsi (voir [D11](D11-servir-le-site-tel-quel.md)).
- Chaque niveau de dossier a son sommaire : une adresse dont on retire la fin mène toujours quelque part. Le sommaire d'un dossier liste toutes ses notes, sous-dossier par sous-dossier, et chaque copie porte un fil d'Ariane (H84).

## Ce qui la ferait changer

- Le porteur du projet a accepté la forme des adresses le 22 décembre 2026. Un avis contraire reste possible **avant** la mise en service ; après, chaque changement coûte une page relais par copie.
- La réponse à la question 30 du [besoin](../elicitation/besoin.md), sur ce que fait une adresse dont la copie manque (H128).
