---
titre: "Lecteur de notes — Matrice CRUD objets × scénarios"
type: controle
genere: true
langue: fr
metadata_verifiees: false
---
# Matrice CRUD objets × scénarios

> [!CAUTION]
> **Fichier généré : ne pas le modifier à la main.** Il est refait par `make crud` (dossier `docs/fr/lecteur/`),
> à partir de `objets.md` et du champ `crud` de l'en-tête de chaque scénario. Pour le changer, on corrige
> un scénario ou la liste des objets, puis on le régénère. Ce qui en a été tiré est consigné dans [controles.md](controles.md).

6 objets, 6 scénarios. C = créé, R = lu, U = modifié, D = supprimé.

## Matrice

| Objet | 01 | 02 | 03 | 04 | 05 | 06 | Bilan |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Index | CR | R | R | R | RU | · | CRU– |
| Note | R | R | R | R | R | · | –R–– |
| Dessin | · | · | R | R | · | · | –R–– |
| Page | CRU | CRU | CU | CRU | CU | CR | CRU– |
| Liste | CRU | CR | · | C | C | · | CRU– |
| Inclusion | · | CR | · | · | · | · | CR–– |

## Objets jamais créés

- Note
- Dessin

## Objets jamais lus

Aucun.

## Objets jamais modifiés

- Note
- Dessin
- Inclusion

## Objets jamais supprimés

- Index
- Note
- Dessin
- Page
- Liste
- Inclusion

## Scénarios qui ne touchent aucun objet

Aucun.

## Étapes citées qui ne nomment pas l'objet

Aucune.

## Erreurs

Aucune.

## À relire par un humain

Le programme compare des mots, pas des actions. Les deux listes qui suivent ne sont pas des fautes :
elles disent où une relecture est utile.

## Étapes citées qui ne nomment l'objet que par un mot voisin

Aucune.

## Étapes qui nomment un objet sans qu'aucune lettre les cite

- Scénario 01, Note : étape(s) 1, 2
- Scénario 02, Note : étape(s) 1
- Scénario 03, Note : étape(s) 1
- Scénario 04, Note : étape(s) 1, 6
- Scénario 05, Note : étape(s) 1, 2, 4, 6
- Scénario 06, Note : étape(s) 1, 2

## Ce que portent les objets

Tiré des fiches de [objets.md](objets.md). Ces listes non plus ne sont pas des fautes : une donnée
qu'un seul scénario demande est peut-être de trop, ou ce scénario est peut-être le seul à dire une règle.

| Objet | Créé par | Renvoie à | Données |
| --- | --- | --- | ---: |
| Index | le lecteur de notes à partir des chemins donnés par GitHub | Note, Dessin | 2 |
| Note | l'auteur, avant la consultation | Note, Dessin | 4 |
| Dessin | l'auteur avec Excalidraw | Note | 2 |
| Page | le navigateur à l'ouverture du document fourni par l'hébergeur | Liste, Note, Dessin, Inclusion | 6 |
| Liste | le lecteur de notes pour les rubriques demandées | Index, Note, Dessin | 2 |
| Inclusion | le lecteur de notes à la lecture du chapitre | Note | 2 |

## Données demandées par un seul scénario

- Dessin : « Cible portée par une forme » (scénario 03)
- Page : « Échelle et position du dessin » (scénario 03)
- Page : « Avertissement ou erreur, avec la suite possible » (scénario 05)
- Liste : « Effectif de la rubrique, saisie du filtre et lignes visibles » (scénario 01)
- Inclusion : « Chemin de la note source et titre éventuel de la partie » (scénario 02)
- Inclusion : « Emplacement et texte mis en forme » (scénario 02)

## Données qu'aucun scénario ne demande

Aucune.

## Objets qui ne portent qu'une donnée, ou aucune

Aucun.

## Données rattachées à un scénario qui ne touche pas l'objet

Aucune.
