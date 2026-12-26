---
titre: "CF Matrice CRUD objets × scénarios"
type: controle
genere: true
langue: fr
---
# Matrice CRUD objets × scénarios

> [!CAUTION]
> **Fichier généré : ne pas le modifier à la main.** Il est refait par `make crud` (dossier `docs/`),
> à partir de `objets.md` et du champ `crud` de l'en-tête de chaque scénario. Pour le changer, on corrige
> un scénario ou la liste des objets, puis on le régénère. Ce qui en a été tiré est consigné dans [controles.md](controles.md).

18 objets, 23 scénarios. C = créé, R = lu, U = modifié, D = supprimé.

## Matrice

| Objet | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | Bilan |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Note publique | R | · | · | · | R | R | · | R | · | · | R | CRU | U | R | R | D | U | R | R | · | RU | R | R | CRUD |
| Traduction | · | · | · | · | · | · | · | · | R | · | RU | · | · | · | · | D | · | CR | · | · | · | CR | · | CRUD |
| Copie froide | R | R | R | R | R | R | R | R | R | R | RU | CRU | RU | UD | RU | UD | U | CU | CR | R | RU | CU | R | CRUD |
| Sommaire | R | · | R | · | · | · | · | R | R | R | · | U | · | U | U | UD | U | C | CR | · | U | RU | · | CRUD |
| Registre des copies | · | · | R | · | · | · | · | · | · | · | · | RU | RU | U | RU | RU | RU | RU | CR | · | RU | U | · | CRU– |
| Page relais | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | D | CRU | · | · | · | C | · | · | CRUD |
| Plan du site | · | · | · | R | · | · | · | · | · | · | · | U | U | U | U | U | U | U | C | R | U | U | · | CRU– |
| Consignes aux robots | · | · | · | R | · | · | · | · | · | · | · | · | · | · | · | · | · | · | C | · | · | · | · | CR–– |
| Page introuvable | · | · | · | · | · | · | · | · | · | R | · | · | · | · | · | R | · | · | C | · | · | · | R | CR–– |
| Compte rendu | · | · | · | · | · | · | · | · | · | · | · | CR | CR | CR | CR | CR | CR | CR | CR | · | CR | CR | · | CR–– |
| Image | · | · | · | · | · | · | · | · | · | · | · | C | · | · | · | D | · | · | · | · | · | · | · | C––D |
| Dessin | · | R | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | R | · | · | · | · | –R–– |
| Diagramme | · | R | · | · | · | R | R | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | R | –R–– |
| Lien mort | · | R | · | · | · | · | · | · | · | · | · | · | · | C | · | C | · | · | · | · | · | · | · | CR–– |
| Périmètre | · | · | · | · | · | · | · | · | · | · | · | R | · | · | · | · | · | · | C | · | RU | · | · | CRU– |
| Langue d'affichage | · | · | · | · | · | · | · | · | R | · | · | · | · | · | · | · | · | · | · | · | · | · | · | –R–– |
| Page d'accueil | · | · | · | · | · | · | · | · | R | R | · | · | · | · | · | · | · | R | U | · | · | · | · | –RU– |
| Modèle de page | · | · | · | · | · | · | · | · | · | · | · | · | · | · | RU | · | · | · | · | · | · | · | · | –RU– |

## Objets jamais créés

- Dessin
- Diagramme
- Langue d'affichage
- Page d'accueil
- Modèle de page

## Objets jamais lus

- Image

## Objets jamais modifiés

- Consignes aux robots
- Page introuvable
- Compte rendu
- Image
- Dessin
- Diagramme
- Lien mort
- Langue d'affichage

## Objets jamais supprimés

- Registre des copies
- Plan du site
- Consignes aux robots
- Page introuvable
- Compte rendu
- Dessin
- Diagramme
- Lien mort
- Périmètre
- Langue d'affichage
- Page d'accueil
- Modèle de page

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

- Scénario 01, étape 5 : Copie froide (R)
- Scénario 01, étape 10 : Note publique (R)
- Scénario 02, étape 3 : Copie froide (R)
- Scénario 04, étape 4 : Copie froide (R)
- Scénario 05, étape 3 : Note publique (R)
- Scénario 05, étape 4 : Note publique (R)
- Scénario 06, étape 3 : Note publique (R)
- Scénario 06, étape 4 : Note publique (R)
- Scénario 08, étape 3 : Note publique (R)
- Scénario 09, étape 7 : Copie froide (R)
- Scénario 11, étape 7 : Note publique (R)
- Scénario 12, étape 2 : Note publique (C)
- Scénario 12, étape 2 : Note publique (U)
- Scénario 12, étape 4 : Note publique (R)
- Scénario 12, étape 5 : Note publique (R)
- Scénario 13, étape 2 : Note publique (U)
- Scénario 15, étape 3 : Note publique (R)
- Scénario 15, étape 8 : Note publique (R)
- Scénario 16, étape 2 : Note publique (D)
- Scénario 17, étape 1 : Note publique (U)
- Scénario 17, étape 2 : Note publique (U)
- Scénario 18, étape 2 : Note publique (R)
- Scénario 18, étape 4 : Note publique (R)
- Scénario 19, étape 3 : Note publique (R)
- Scénario 19, étape 9 : Note publique (R)
- Scénario 20, étape 4 : Copie froide (R)
- Scénario 21, étape 1 : Note publique (U)
- Scénario 21, étape 2 : Note publique (U)
- Scénario 21, étape 6 : Note publique (R)

## Étapes qui nomment un objet sans qu'aucune lettre les cite

- Scénario 01, Copie froide : étape(s) 10
- Scénario 01, Sommaire : étape(s) 4
- Scénario 01, Périmètre : étape(s) 9
- Scénario 02, Copie froide : étape(s) 5
- Scénario 02, Dessin : étape(s) 4
- Scénario 03, Copie froide : étape(s) 6
- Scénario 03, Sommaire : étape(s) 3
- Scénario 04, Copie froide : étape(s) 2, 9
- Scénario 04, Sommaire : étape(s) 2
- Scénario 04, Plan du site : étape(s) 1
- Scénario 04, Dessin : étape(s) 2
- Scénario 04, Page d'accueil : étape(s) 2
- Scénario 05, Copie froide : étape(s) 5
- Scénario 06, Copie froide : étape(s) 5, 6
- Scénario 08, Sommaire : étape(s) 4
- Scénario 09, Traduction : étape(s) 5, 6, 9
- Scénario 09, Sommaire : étape(s) 2
- Scénario 09, Langue d'affichage : étape(s) 2
- Scénario 10, Traduction : étape(s) 5, 6
- Scénario 10, Copie froide : étape(s) 5, 6
- Scénario 10, Sommaire : étape(s) 6
- Scénario 11, Traduction : étape(s) 8
- Scénario 12, Traduction : étape(s) 10
- Scénario 12, Copie froide : étape(s) 3, 7, 10
- Scénario 12, Périmètre : étape(s) 10
- Scénario 13, Copie froide : étape(s) 5, 6, 7, 9
- Scénario 14, Note publique : étape(s) 6
- Scénario 14, Copie froide : étape(s) 1, 2, 3, 6, 7
- Scénario 14, Compte rendu : étape(s) 7
- Scénario 15, Copie froide : étape(s) 1, 2, 4, 5, 7, 9
- Scénario 15, Modèle de page : étape(s) 4, 7
- Scénario 16, Copie froide : étape(s) 3, 6, 7
- Scénario 16, Sommaire : étape(s) 7
- Scénario 17, Copie froide : étape(s) 3, 6
- Scénario 17, Page relais : étape(s) 6
- Scénario 18, Traduction : étape(s) 3, 5, 8
- Scénario 18, Copie froide : étape(s) 3, 4, 7, 8, 9, 10
- Scénario 18, Sommaire : étape(s) 10
- Scénario 19, Traduction : étape(s) 4
- Scénario 19, Copie froide : étape(s) 2, 4, 6, 8, 12, 13
- Scénario 19, Sommaire : étape(s) 6
- Scénario 19, Registre des copies : étape(s) 4
- Scénario 19, Périmètre : étape(s) 4, 6, 8
- Scénario 20, Copie froide : étape(s) 3
- Scénario 21, Copie froide : étape(s) 3, 4, 5, 7, 9
- Scénario 21, Page relais : étape(s) 9
- Scénario 21, Périmètre : étape(s) 4, 5
- Scénario 22, Traduction : étape(s) 4, 8
- Scénario 22, Copie froide : étape(s) 2, 3, 4, 6, 7, 8
- Scénario 23, Copie froide : étape(s) 3, 7

## Ce que portent les objets

Tiré des fiches de [objets.md](objets.md). Ces listes non plus ne sont pas des fautes : une donnée
qu'un seul scénario demande est peut-être de trop, ou ce scénario est peut-être le seul à dire une règle.

| Objet | Créé par | Renvoie à | Données |
| --- | --- | --- | ---: |
| Note publique | l'auteur, par la publication | Note publique, Dessin, Image, Diagramme | 8 |
| Traduction | le traducteur automatique | Note publique | 6 |
| Copie froide | le générateur de copies | Note publique, Traduction, Copie froide, Dessin, Image, Sommaire, Modèle de page | 13 |
| Sommaire | le générateur de copies | Copie froide, Sommaire, Note publique | 5 |
| Registre des copies | le générateur de copies | Copie froide, Note publique, Page relais | 9 |
| Page relais | le générateur de copies | Copie froide, Sommaire | 4 |
| Plan du site | le générateur de copies | Copie froide, Sommaire, Page d'accueil | 3 |
| Consignes aux robots | l'auteur, une fois, à la mise en service | Plan du site | 2 |
| Page introuvable | l'auteur, une fois, à la mise en service | Sommaire, Registre des copies, Note publique, Traduction | 3 |
| Compte rendu | le générateur de copies | Copie froide, Note publique, Registre des copies | 18 |
| Image | l'auteur ; le générateur de copies la pose sur le site | rien | 1 |
| Dessin | l'auteur ; le générateur de copies le trace | Copie froide | 5 |
| Diagramme | l'auteur, dans le texte d'une note | rien | 1 |
| Lien mort | le générateur de copies ; la page, quand elle se remplace | rien | 1 |
| Périmètre | l'auteur | rien | 1 |
| Langue d'affichage | le visiteur : son navigateur la demande, ou il suit un lien | rien | 1 |
| Page d'accueil | l'auteur ; elle existe déjà | Copie froide, Sommaire, Registre des copies | 2 |
| Modèle de page | l'auteur, pendant la réalisation | rien | 2 |

## Données demandées par un seul scénario

- Note publique : « Ses autres noms » (scénario 06)
- Note publique : « Des titres de parties identifiables, et leur rang quand un titre se répète (hypothèse H99) » (scénario 06)
- Traduction : « Son chemin, le même que celui de sa note source sous le dossier des traductions » (scénario 18)
- Traduction : « L'identifiant de sa note source » (scénario 18)
- Traduction : « L'empreinte de sa note source au moment où elle a été produite » (scénario 11)
- Traduction : « Ses deux propriétés de publication, dans un en-tête qui se lit ; les dossiers par lesqu… » (scénario 22)
- Traduction : « La propriété `metadata_verifiees` de son en-tête (hypothèse H132) » (scénario 09)
- Copie froide : « Sa langue » (scénario 09)
- Copie froide : « La marque qui écarte des extraits le bandeau, la mention d'un diagramme et le pied de page » (scénario 04)
- Copie froide : « La déclaration : auteur, date de modification de la note, licence, original, date de copie » (scénario 04)
- Sommaire : « Le lien vers le sommaire de l'autre langue » (scénario 10)
- Registre des copies : « Pour chaque copie : ses anciennes adresses » (scénario 17)
- Registre des copies : « Ce qui existe en anglais : copies et sommaires » (scénario 18)
- Registre des copies : « Rien sur une note retirée » (scénario 16)
- Page relais : « La nouvelle adresse, déclarée comme adresse de référence » (scénario 17)
- Page relais : « Le titre de la note et sa langue » (scénario 17)
- Page relais : « La note à laquelle elle appartient » (scénario 16)
- Plan du site : « Pour chaque copie, le jour du dernier changement de sa note et de ce qu'elle inclut, qu… » (scénario 04)
- Plan du site : « Pour chaque copie, l'adresse de son autre langue » (scénario 18)
- Page introuvable : « Un texte dans les deux langues » (scénario 10)
- Compte rendu : « La raison d'une réfection générale » (scénario 15)
- Compte rendu : « Les notes qui n'ont pas pu être mises en forme, et ce qu'est devenue leur copie : gardé… » (scénario 13)
- Compte rendu : « Après un échec : ce qui est parti pendant la commande, rien, le seul enregistrement san… » (scénario 13)
- Dessin : « Son tracé, dans un fichier à lui, écrit avec ses dimensions réelles » (scénario 02)
- Dessin : « S'il porte un en-tête de note ; son titre ou, à défaut, le nom de son fichier » (scénario 02)
- Dessin : « Un texte qui le décrit » (scénario 02)
- Langue d'affichage : « Français ou anglais ; d'où elle vient : ce que demande le navigateur pour la page d'acc… » (scénario 09)
- Page d'accueil : « Le message qu'elle affiche sans JavaScript, avec les liens vers les sommaires » (scénario 19)
- Modèle de page : « L'en-tête de page, l'emplacement du bandeau et du fil d'Ariane, le pied de page » (scénario 15)
- Modèle de page : « De quoi savoir qu'il a changé depuis la dernière mise à jour des copies » (scénario 15)

## Données qu'aucun scénario ne demande

- Registre des copies : « Pour chaque copie : la liste de ses sources, champ pour champ celle que la page porte :… »
- Registre des copies : « Pour chaque copie : les fichiers de la zone qu'elle montre, ou auxquels elle mène par u… »
- Registre des copies : « Pour une note publique du périmètre restée sans copie : son identifiant, ses chemins, s… »
- Registre des copies : « Pour chaque note publique du dépôt public, même hors périmètre : son chemin, son identi… »
- Compte rendu : « Les liens qui visent une partie qui n'existe pas dans la note visée »
- Compte rendu : « Les copies remises en état »
- Compte rendu : « Les liens des copies gardées qui mènent à une copie supprimée depuis : leur nombre, et… »
- Compte rendu : « Qu'un tour précédent ne s'est pas terminé : la commande et l'heure ; pour les copies, c… »
- Compte rendu : « Les enregistrements partis pendant la commande : leur nombre, et à part ceux qui ne cha… »
- Compte rendu : « Qu'un envoi au dépôt du site est resté sans réponse : la commande, l'heure, et ce que l… »
- Compte rendu : « Que la mise à jour est repartie parce qu'un dépôt avait changé, avant l'envoi ou juste… »
- Compte rendu : « Le temps passé à attendre son tour de publication »
- Dessin : « Les copies qui le montrent »

## Objets qui ne portent qu'une donnée, ou aucune

- Image : 1 donnée
- Diagramme : 1 donnée
- Lien mort : 1 donnée
- Périmètre : 1 donnée
- Langue d'affichage : 1 donnée

## Données rattachées à un scénario qui ne touche pas l'objet

Aucune.
