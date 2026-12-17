---
titre: "CF Recette"
type: recette
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-17
metadata_verifiees: false
---
# Recette

Chaque scénario de l'[analyse](analyse/analyse.md) devient un essai. Un essai dit ce qu'il faut préparer, le geste, ce que l'on doit constater, et qui le constate : un programme, ou une personne devant un navigateur.

Rien n'est réalisé : cette recette n'a jamais été jouée. Elle sert à savoir, lot par lot, si ce qui a été réalisé est bien ce qui a été décrit ([lots](lots.md)).

Elle a été réécrite après la [contre-lecture](contre-lecture/README.md), qui a montré que sa première version laissait passer des programmes faux : l'essai de la fuite ne jouait pas la fuite, rien ne fixait le jour des essais, et trois essais « lançaient la publication » sans dire sur quoi.

## Ce qu'il faut fabriquer avant le premier essai

Les essais ne se jouent pas sur les vraies notes : il faut pouvoir en modifier, en retirer, en rendre une privée. Quatre choses sont à fabriquer. Elles font partie du lot 0.

| Chose | Ce que c'est | Pourquoi |
| --- | --- | --- |
| Le **dépôt public d'essai** | Un petit dépôt de notes, rangé comme le vrai, que l'on met dans l'un des états décrits plus bas | Jouer une modification, un retrait, une fuite |
| Le **dépôt du site d'essai** | Une copie du dépôt du site, avec un dépôt distant local qui tient lieu de GitHub et que l'on peut fermer en écriture | Jouer un envoi, un envoi refusé |
| Le **faux GitHub** | Un petit serveur local qui répond aux trois questions que le lecteur de notes pose à GitHub : la dernière publication, la liste des fichiers, le texte d'un fichier. On peut le rendre muet, lent ou hostile | Jouer la vérification, le remplacement, la panne. Le lecteur de notes lit l'adresse du dépôt public dans un réglage : les essais le font viser ce serveur |
| La **publication d'essai** | Un programme qui met le dépôt public d'essai dans un état donné, puis lance la mise à jour des copies exactement comme la chaîne de publication le fera : même commande, mêmes options | La chaîne de publication part du coffre, et il n'y a pas de coffre d'essai. Ce programme tient sa place dans les essais R12, R13, R14, R16, R18, R21 et R22 |

Ce que la publication d'essai ne prouve pas : que la vraie chaîne enchaîne bien sur la mise à jour des copies. Cela se constate une fois sur le coffre réel, sans envoi (essai T19), puis pour de bon à la mise en service (essai R19).

### Les fichiers du dépôt public d'essai

Chaque fichier y est là pour une raison. L'état A est l'état de départ : il ne contient **aucune traduction**.

| Fichier | Ce qu'il permet d'essayer |
| --- | --- |
| `cours/Alpha.md` | Une note ordinaire, en deux parties : titres, bloc de code, une image qui existe, une image dont le fichier manque. Elle cite « Bêta et C++ » ; elle cite gamma sous les noms « Gamma » et « Troisième lettre » ; elle cite « Epsilon », note publique hors périmètre ; elle cite « Fantôme », qui n'existe pas |
| `cours/Bêta et C++.md` | Un nom avec accents, espaces et `+` ; une formule ; un encadré. Elle cite « Thêta » |
| `cours/gamma.md`, dont l'en-tête donne un autre nom, « Troisième lettre » | Une note retrouvée sans tenir compte des majuscules, et par son autre nom (H47) |
| `cours/Delta.md` | Inclut la deuxième partie d'Alpha, le petit dessin et un diagramme ; cite le gros dessin |
| `cours/dessins/Petit.excalidraw.md` | Un dessin dont l'en-tête, réduit aux propriétés de publication, n'a pas de titre. Il contient un élément piégé, qui agirait sur la page s'il n'était pas nettoyé (H81) |
| `cours/_INDEX_cours.md` et `cours/_INDEX_cours.excalidraw.md` | Des noms qui commencent par un tiret bas ; une note d'index ; un dessin qui porte un en-tête complet et un titre |
| `cours/Gros dessin.excalidraw` | Un dessin sans en-tête, de plus de 300 ko une fois tracé |
| `cours/Lourde.md` | Une note de plus de 2 Mo une fois mise en forme (H08) |
| `cours/Accolades.md` | Dans un bloc de code, les suites de caractères que l'outil de l'hébergeur prenait pour des instructions ([D11](decisions/D11-servir-le-site-tel-quel.md)) |
| `cours/Thêta.md` | Son texte contient un mot que rien d'autre ne contient : le **canari**. Elle a une copie dès l'état A |
| `cours/Œuvre.md` | Une ligature dans le nom (H10) |
| `cours/build/Kappa.md` | Un dossier dont le nom est écarté par le fichier d'exclusions du dépôt du site (H85) |
| `projets/P/Zêta.md` | Une note d'un sous-dossier, qui cite « Êta ». C'est elle qui recevra la première traduction |
| `projets/P/Êta.md` | Une note sans traduction jusqu'à l'état H. Celle qui arrive alors a un en-tête qui ne se lit pas |
| `divers/Epsilon.md` | Une note publique hors périmètre |

L'état A donne quatorze copies : dix notes et deux dessins à en-tête sous `cours`, deux notes sous `projets`. Le gros dessin n'a pas de copie : il est tracé dans un fichier à lui.

### Les états, et leur jour

**Chaque état a son jour, imposé à la commande** (`JOUR=`, hypothèse H89). Sans cela, deux mises à jour jouées le même après-midi porteraient la même date, et la règle « une copie garde le jour où elle a été écrite » ne pourrait pas être constatée.

| État | Jour imposé | Ce qui change |
| --- | --- | --- |
| A | 1er décembre 2026 | L'état de départ |
| B | 6 décembre 2026 | Depuis A : la deuxième partie d'Alpha est modifiée ; `cours/Iota.md` apparaît |
| C | 8 décembre 2026 | Depuis B : « Bêta et C++ » est retirée ; gamma est déplacée dans `cours/lettres/`, sous le même nom et le même identifiant |
| D | 10 décembre 2026 | Depuis B : l'en-tête de Thêta porte `confidentialite: interne`. Variante D2 : il garde `confidentialite: publique` mais `publication` ne contient plus `notes-publiques` |
| E | 12 décembre 2026 | Depuis B : `gamma.md` est renommée `Troisième.md`, avec le même identifiant ; les liens d'Alpha suivent, comme Obsidian les fait suivre. E2, le 13, depuis E : renommée encore, `Lettre G.md`. E3, le 14, depuis E : la note est retirée |
| F | 20 décembre 2026 | Depuis B : la première traduction apparaît, `locale/en/projets/P/Zêta.md`, à jour |
| G | 5 janvier 2027 | Depuis F : le texte français de Zêta est modifié ; sa traduction ne l'est pas |
| H | 3 février 2027 | Depuis F : deux traductions de plus. Celle de Delta se lit ; l'en-tête de celle d'« Êta » ne se lit pas |
| I | 2 février 2027 | Depuis B : le dossier `cours` est renommé `lecons`, sans que le périmètre suive |
| K | 15 décembre 2026 | Depuis B : une copie de `Alpha.md` est ajoutée sous `cours/Alpha copie.md`, avec le même identifiant. K2 : à la place, `cours/Alpha_.md`, avec un autre identifiant |

## Essais transverses

Un essai transverse constate une règle qui ne tient pas dans un seul scénario. La colonne « Quand » dit s'il se joue une fois ou après chaque mise à jour des copies.

| N° | Ce que l'on constate | Quand | Qui | Vient de |
| --- | --- | --- | --- | --- |
| T1 | **La mise en forme n'a pas changé en sortant du lecteur de notes.** Pour les 473 notes et traductions du dépôt public réel, trois résultats sont comparés après une même mise au propre : le lecteur d'avant dans un vrai navigateur, le lecteur remanié dans le même navigateur, le programme commun sous Node. Aucune différence, hors la liste fixée d'avance de ce qui a le droit de différer | Une fois, à la fin du lot 1 | Programme | [D03](decisions/D03-un-seul-programme-de-mise-en-forme.md) |
| T2 | **Mêmes entrées, mêmes octets.** État A, jour A. Relancée avec le même jour, puis avec le jour suivant, puis sous un autre fuseau horaire et une autre langue de poste, la mise à jour répond « 14 inchangées » et ne modifie aucun fichier, registre compris. Aucune copie n'a pris le nouveau jour | Après chaque retouche du générateur | Programme | [D05](decisions/D05-ne-reecrire-que-ce-qui-change.md), H89 |
| T3 | Aucun lien d'une copie, d'un sommaire ou d'une page relais ne mène à une page absente du site | Après chaque mise à jour | Programme | Scénario 12, étape 8 |
| T4 | Chaque copie porte un bandeau de copie avec son jour, un titre, une description, sa langue, et pour adresse de référence sa propre adresse en HTTPS. Le bandeau, la mention de diagramme et le pied de page portent la marque d'extrait | Après chaque mise à jour | Programme | [D07](decisions/D07-moteurs-de-recherche.md) |
| T5 | Chaque copie vient d'une note qui passe le garde-fou de publication. Copies de l'état B, dépôt public à l'état D, mise à jour sans envoi : la copie de Thêta est supprimée, et **le canari n'apparaît plus dans aucun fichier du dossier de travail** | Après chaque mise à jour | Programme | [D12](decisions/D12-ce-que-le-generateur-lit-et-ecrit.md) |
| T6 | Aucun dessin de plus de 300 ko n'est écrit dans une copie : le gros dessin est un lien, et un fichier à lui. Le compte rendu nomme `cours/Lourde.md`, et elle seule, parmi les copies de plus de 2 Mo | Après chaque mise à jour | Programme | H05, H08 |
| T7 | Le lecteur de notes et le générateur chargent les mêmes fichiers de bibliothèques, rangés dans le dépôt du site. **Lue sans rien exécuter, une copie ne désigne aucun fichier d'un autre service** : ni caractères, ni feuille de style, ni image, ni programme | Après chaque mise à jour | Programme | [D03](decisions/D03-un-seul-programme-de-mise-en-forme.md), H77 |
| T8 | Après une mise à jour, les seuls fichiers changés dans le dépôt du site sont sous `note/`, plus le plan du site. **Chaque fichier écrit est enregistré**, y compris la copie de `cours/build/Kappa.md`, que le fichier d'exclusions aurait écartée | Après chaque mise à jour avec envoi | Programme | [D12](decisions/D12-ce-que-le-generateur-lit-et-ecrit.md), H85 |
| T9 | Sur le dépôt public réel, la mise à jour des deux dossiers prend moins d'une minute, hors envoi | Une fois, au lot 3 | Programme | H60 |
| T10 | **Le site est servi tel quel.** Avant de poser `.nojekyll`, on relève la réponse de chaque adresse du site. Après : toutes répondent comme avant, sauf `/principal.html`, qui ne répond plus. Une page d'essai qui contient les suites de caractères de « Accolades » est servie intacte, puis retirée | Une fois, au lot 0, sur le site réel | Personne | [D11](decisions/D11-servir-le-site-tel-quel.md), H91 |
| T11 | **Une note qui ne se met pas en forme n'arrête pas les autres.** On fait échouer la mise en forme de Delta, à l'état B. Les autres copies sont traitées ; la copie de Delta reste celle de l'état A, avec son jour ; le compte rendu la nomme en tête ; la commande se termine en erreur | Une fois, au lot 3 | Programme | H63 |
| T12 | **Une note à jour qui ne se met pas en forme ne casse pas la page.** Dépôt à l'état B, copies de l'état A, avec JavaScript, la mise en forme de la note à jour étant mise en échec : le texte reste celui de la copie et le bandeau passe au texte 4. Second cas, sans échec : la partie que le visiteur lisait a disparu de la note à jour ; la page reste à la même hauteur | Une fois, au lot 5 | Personne | H54 |
| T13 | **Deux notes pour un identifiant.** État K : la mise à jour s'arrête avant d'avoir rien écrit, nomme les deux notes et se termine en erreur | Une fois, au lot 3 | Programme | H86 |
| T14 | **Deux notes pour une adresse.** État K2 : la mise à jour s'arrête de même, et nomme les deux notes et l'adresse | Une fois, au lot 3 | Programme | H11 |
| T15 | **Sans en-tête lisible, pas de copie.** On retire l'en-tête de Œuvre : aucune copie n'en est faite, le compte rendu la nomme, la commande se termine en erreur. L'élément piégé du petit dessin n'est ni dans sa copie, ni dans la copie de Delta | Une fois, au lot 3 | Programme | H81 |
| T16 | **La page d'accueil.** Ses neuf liens vers des notes du périmètre visent les copies ; ses deux liens vers `cours` et `projets` visent les sommaires ; ses quatre liens vers d'autres dossiers et ses deux liens nus n'ont pas changé. Sans JavaScript, son message donne les deux liens vers les sommaires. Affichée en anglais, tant qu'aucune note n'est traduite : chaque lien vers une note porte « (in French) » et vise la copie française | Une fois, au lot 4 | Personne | H30, H51, H69, H71 |
| T17 | **Le lecteur de notes n'a rien perdu.** Il affiche encore « Epsilon », note hors périmètre. Pour Alpha, il conduit à la copie depuis `?note=`, depuis `?file=`, depuis un chemin faux mais un nom de fichier juste, et il garde la partie visée par `#partie` | Une fois, au lot 6 | Personne | H28 |
| T18 | **Les corrections du lecteur, une par une**, sur le dépôt public réel. Liens : la liste des 44 liens grisés à tort, avant et après ; les 12 liens vers une note absente restent grisés. Dates : la même écriture sous deux fuseaux. Code : un bloc en couleurs. Table des matières : son nouveau titre. Garde-fou : une note d'essai sans en-tête n'est plus affichée. Dessins : l'élément piégé du petit dessin n'est pas dans la page. Chaque correction donne la liste de ce qu'elle change dans les 473 notes | Une fois par correction, au lot 2 | Programme, personne | H47, H78, H79, H81, H90 |
| T19 | **La vraie chaîne enchaîne.** Sur le coffre réel, `make publier` sans `POUSSER` : la chaîne construit le dépôt public dans son dossier provisoire, lance la mise à jour des copies, et le compte rendu se termine par « Rien n'a été envoyé ». Ni le dépôt public ni le dépôt du site n'ont changé sur GitHub | Une fois, au lot 7 | Personne | [D04](decisions/D04-mise-a-jour-a-la-publication.md) |
| T20 | **Deux règles des anciennes adresses.** Depuis B, gamma est déplacée dans `divers/` : sa copie est supprimée, sans page relais, et les copies qui la citaient mènent à GitHub. Depuis E, une note nouvelle prend le nom `gamma.md` : sa copie remplace la page relais | Une fois, au lot 6 | Programme | H66, H75 |
| T21 | **Un sommaire à chaque niveau.** `/note/fr/`, `/note/fr/cours/`, `/note/fr/cours/dessins/`, `/note/fr/projets/` et `/note/fr/projets/p/` répondent. Le sommaire des projets liste Zêta et Êta sous le titre de leur sous-dossier, qui est un lien. Le fil d'Ariane de Zêta a quatre niveaux, dont trois sont des liens | Après chaque mise à jour | Programme | H84 |
| T22 | **Retirer une note traduite.** Depuis F, Zêta est retirée : ses deux copies disparaissent, et avec elles les sommaires anglais, qui n'ont plus rien à lister. Le plan du site et le registre ne gardent rien d'elle. Second cas : Zêta reste, mais sa note française cesse d'être publique. Les deux copies sont supprimées de même, et le compte rendu donne l'alerte | Une fois, au lot 9 | Programme | Scénarios 14 et 16, H33 |
| T23 | Les essais joués par une personne sont rejoués une fois sur un téléphone : tout se range en une colonne, le bandeau reste en tête | Une fois, au lot 8 | Personne | H48 |
| T24 | **La page d'accueil suit l'arrivée d'une traduction.** À l'état F, sans avoir touché à la page : affichée en anglais, son lien vers Zêta vise la copie anglaise et a perdu sa mention ; son lien vers les projets vise le sommaire anglais | Une fois, au lot 9 | Personne | H68 |
| T25 | **L'ancienne adresse d'une copie anglaise.** Depuis F, Zêta est renommée sans que sa traduction suive : l'ancienne adresse anglaise conduit à la nouvelle adresse française. Quand la traduction a suivi : à la nouvelle adresse anglaise | Une fois, au lot 9 | Programme | H67 |

## Un essai par scénario

« Sans JS » veut dire : un navigateur où JavaScript est coupé. « Avec JS » : un navigateur ordinaire, dont le lecteur de notes vise le faux GitHub. « Texte 1 » à « texte 5 » sont les cinq états du bandeau, numérotés comme au [croquis 02](analyse/croquis/02-bandeau.md).

| N° | Scénario | Préparer | Faire | Constater | Qui |
| --- | --- | --- | --- | --- | --- |
| R01 | 1 | État A, copies faites | Sans JS : ouvrir le sommaire des cours, puis Alpha ; suivre le lien vers « Bêta et C++ », les deux liens vers gamma, le lien vers « Epsilon », le lien du bandeau | Le sommaire dit son jour. La copie montre le bandeau du [croquis 01](analyse/croquis/01-copie-froide.md) avec le jour A, le fil d'Ariane, le titre, la fiche avec l'auteur, la licence et des dates en clair, la table des matières sous ce nom, le texte, l'image. L'image vient du site ; celle qui manque est remplacée par son texte et « (image introuvable) ». Le code est lisible, sans couleurs. Les liens vers « Bêta et C++ » et vers gamma mènent à leurs copies ; « Epsilon » et le lien du bandeau mènent à GitHub. Le navigateur n'a rien demandé à un autre service que le site | Personne |
| R02 | 2 | État A | Sans JS : ouvrir Delta ; cliquer sur le petit dessin, puis sur le dessin de sa copie ; revenir, suivre le lien du gros dessin ; ouvrir Alpha ; ouvrir la carte des cours | Le petit dessin est tracé dans la page, à sa largeur, avec un texte de remplacement. Il mène à sa copie, dont le titre est le nom du fichier ; là, il mène au dessin seul, à sa taille. Le diagramme est en texte, sous sa mention. Le gros dessin est un lien suivi de son poids, et s'ouvre seul. Dans Alpha, « Fantôme » est en grisé, avec « note non publiée », et ne se clique pas. La carte a sa copie, avec son bandeau et son titre | Personne, programme |
| R03 | 3 | État A | Ouvrir `notes.html?note=cours/Alpha.md` sans JS, puis avec JS. Avec JS : `notes.html?dossier=cours` | Sans JS : le message du [croquis 06](analyse/croquis/06-pages-de-secours.md), dans les deux langues, avec ses deux liens. Avec JS : la barre d'adresse montre l'adresse de la copie, puis celle du sommaire | Personne |
| R04 | 4 | État A | Lire les fichiers comme un robot, sans rien exécuter | Les consignes aux robots n'interdisent rien et donnent le plan du site. Le plan liste la page d'accueil, les sommaires et les copies de notes, chacune avec son jour ; ni page relais, ni copie de dessin. La copie déclare titre, description, langue, adresse de référence, auteur, licence, original et jour de copie ; elle ne déclare pas d'autre langue. Le bandeau porte la marque d'extrait. Tout le texte de la note est dans le fichier | Programme |
| R05 | 5 | État A | Avec JS : ouvrir Alpha, attendre, puis ouvrir Delta moins de cinq minutes après | Le bandeau passe au texte 2 : il garde le jour A et donne le jour et l'heure de la vérification. Le texte n'est pas retouché. Le code est en couleurs. Pour la seconde page, le faux GitHub n'a reçu aucune question | Personne |
| R06 | 6 | Dépôt public à l'état B, copies de l'état A | Avec JS : ouvrir Alpha, aller à sa deuxième partie. Puis ouvrir Delta | Alpha : le texte devient celui de l'état B, le bandeau passe au texte 3 et rappelle le jour A, la fiche donne la nouvelle date de modification, la page est restée sur la deuxième partie, l'adresse n'a pas changé. Delta, qui n'a pas changé mais inclut Alpha : elle est remplacée elle aussi | Personne |
| R07 | 7 | État A. Trois fois, avec un faux GitHub différent : il ne répond pas ; il répond par un refus ; il répond que le poste a épuisé son quota | Avec JS : ouvrir Alpha, puis Delta | Dans les trois cas : le bandeau passe au texte 4, au bout de huit secondes dans le premier ; **le texte n'est jamais masqué** ; le code est en couleurs, le diagramme tracé ; la seconde page ne pose aucune question avant cinq minutes | Personne |
| R08 | 8 | Dépôt public à l'état C, copies de l'état B. Puis dépôt public à l'état D, copies de l'état B | Avec JS puis sans JS : ouvrir la copie de « Bêta et C++ », celle de gamma, puis, à l'état D, celle de Thêta | « Bêta et C++ », avec JS : le titre, la fiche, la table des matières et le texte sont masqués ; le bandeau passe au texte 5 ; le lien mène au sommaire, où sa ligne est enlevée. Gamma, déplacée : la page la retrouve par son nom, reconnaît son identifiant et l'affiche sous le texte 3. Thêta, encore présente mais plus publique : masquée comme une note retirée. Sans JS : les trois copies se lisent encore | Personne |
| R09 | 9 | État F | Navigateur en anglais, avec JS : page d'accueil, sommaire anglais des projets, Zêta, « French original » | Le sommaire anglais dit combien de notes sont traduites. La copie porte le bandeau anglais avec le jour F, puis l'avis de traduction. Les libellés de la fiche sont en anglais, ses dates aussi. Après vérification, le bandeau passe au texte 2 anglais ; l'avis reste. "French original" mène à la copie française, qui porte un lien « English ». Chacune des deux copies déclare l'autre | Personne, programme |
| R10 | 10 | État F | Dans la copie anglaise de Zêta, suivre le lien vers « Êta » ; ouvrir le sommaire anglais et son lien vers le sommaire français ; taper l'adresse anglaise de « Êta » | Le lien porte "(in French)" et mène à la copie française de « Êta », qui n'a ni lien « English » ni mention en anglais. Le sommaire anglais ne liste que Zêta. L'adresse anglaise de « Êta » donne la page introuvable, dans les deux langues | Personne |
| R11 | 11 | État F en ligne, où l'avis de traduction a deux phrases | Passer le dépôt public à l'état G. Avec JS, ouvrir la copie anglaise de Zêta **avant** toute mise à jour. Puis lancer la mise à jour, jour G. Puis refaire la traduction et relancer | Avant la mise à jour : la page ajoute d'elle-même la troisième phrase de l'avis, et son bandeau dit la copie à jour. Après : la copie anglaise est refaite avec la troisième phrase, et le compte rendu compte une traduction en retard. Après la nouvelle traduction : la phrase a disparu et le compte rendu n'en compte plus | Personne, programme |
| R12 | 12 | État A en ligne, jour A | Lancer la publication d'essai vers l'état B, jour B, avec envoi | Trois copies sont écrites, au jour B : Alpha, Iota, et Delta parce qu'elle inclut Alpha. **Les douze autres n'ont pas bougé et gardent le jour A.** Le compte rendu a la forme du [croquis 05](analyse/croquis/05-compte-rendu.md) et nomme la page nouvelle, `cours/Iota.md`. Un seul enregistrement dans le dépôt du site d'essai ; son message ne contient que des nombres. Le dossier de travail de l'auteur n'a pas bougé | Programme |
| R13 | 13 | État A en ligne ; dépôt du site d'essai fermé en écriture | Lancer la publication d'essai vers l'état B, avec envoi. Puis rouvrir l'accès et lancer la reprise, `make copies POUSSER=1`, au jour suivant | La commande se termine en erreur. Le dépôt public d'essai est à l'état B. Le compte rendu commence par « Publication des notes : faite. », puis donne le bloc d'échec et la commande de reprise. Le site d'essai n'a pas changé. La reprise écrit les trois copies, à son propre jour, les envoie, et ne publie rien | Programme, personne |
| R14 | 14 | État B en ligne : **Thêta a une copie**. Puis, de même, la variante D2 | Lancer la publication d'essai vers l'état D, avec envoi | L'alerte est en tête du compte rendu, avec le chemin et la propriété fautive. **La copie de Thêta est supprimée** ; sa ligne a quitté le sommaire, le plan du site et le registre. La copie de « Bêta et C++ », qui la citait, est refaite avec un lien mort. Le canari n'est dans aucun fichier du dossier de travail (T5). Les autres copies sont envoyées, sous un message qui dit « 1 alerte » et ne nomme rien. La commande se termine en erreur. Variante D2 : même constat | Programme |
| R15 | 15 | État B, copies faites au jour B | Changer le pied de page du modèle de page ; `make copies` au jour suivant, deux fois. Puis changer une couleur ; `make copies` | Première fois : toutes les copies sont refaites, au jour de l'essai, et le compte rendu dit pourquoi ; seuls le pied de page et le jour ont changé. Rien n'est enregistré ni envoyé. Seconde fois : toutes inchangées. Après la couleur : aucune copie refaite | Programme |
| R16 | 16 | État E en ligne : gamma a déjà été renommée une fois, et son ancienne adresse porte une page relais | Lancer la publication d'essai vers l'état E3, avec envoi | La copie de la note est supprimée, et avec elle la page relais qui y menait. Le registre ne garde rien d'elle. Alpha, qui la citait, est refaite avec deux liens morts. La dernière adresse de la copie donne la page introuvable, avec la réponse « introuvable » ; son adresse d'avant le renommage aussi | Programme |
| R17 | 17 | Copies de l'état B | Mettre le dépôt public d'essai à l'état E et lancer `make copies`, jour E ; ouvrir l'ancienne adresse de gamma sans JS. Puis de même à l'état E2 | La copie est à sa nouvelle adresse. L'ancienne porte une page relais qui y conduit sans JS et la déclare comme adresse de référence. Alpha, qui citait la note, vise la nouvelle adresse. Le plan du site ne connaît que la nouvelle. Le compte rendu donne le changement d'adresse. Après E2 : les deux anciennes adresses mènent directement à la troisième | Programme, personne |
| R18 | 18 | État B en ligne : **aucune traduction**, donc aucune page sous `/note/en/` | Lancer la publication d'essai vers l'état F, avec envoi | La copie anglaise de Zêta est créée ; la copie française est refaite avec son lien « English » ; le sommaire général anglais, celui des projets et celui du sous-dossier sont créés ; le plan du site a les deux adresses ; le compte rendu nomme la page nouvelle et donne la part de l'anglais. Dans la copie anglaise, le lien vers « Êta » porte "(in French)" | Programme, personne |
| R19 | 19 | Le dépôt public réel ; le site réel, servi tel quel depuis le lot 0 | La mise en service : `make copies`, relecture, envoi, HTTPS, soumission, réglage de la chaîne | Le compte rendu annonce une copie par note et par dessin à en-tête, et dit que la liste des pages nouvelles est dans le registre. Rien n'est envoyé avant la relecture. Une copie se lit sur le site réel, sans JS. Un ancien lien vers le lecteur de notes conduit à la copie. Une adresse en HTTP est renvoyée en HTTPS. Le plan du site est accepté par les outils des moteurs de recherche. À la publication suivante, la chaîne enchaîne sur la mise à jour des copies | Personne |
| R20 | 20 | Dix cours choisis **avant** de regarder, et notés ; le site en service depuis un mois | Dans l'outil d'un moteur de recherche : le plan du site, puis chacune des dix adresses. Recommencer à trois mois | Ce n'est pas un essai qui réussit ou échoue : c'est un constat, daté et gardé. Pour chaque adresse : retenue ou non, et quelle adresse le moteur a choisie pour référence. Le texte du bandeau n'est dans aucun extrait | Personne |
| R21 | 21 | État B en ligne | Lancer la publication d'essai vers l'état I, avec envoi. Ouvrir une copie de cours avec JS. Relancer avec `SUPPRIMER=` suivi d'un nombre faux. Puis corriger le périmètre et relancer | La mise à jour s'arrête : le compte rendu dit combien de copies seraient supprimées, sur combien, et donne la commande qui confirme. **Rien n'est écrit ni envoyé** ; la commande se termine en erreur. Avec JS, la copie se lit encore, sous le texte 3. Le nombre faux est refusé. Après correction du périmètre : aucune copie supprimée, chaque copie est à sa nouvelle adresse, chaque ancienne adresse porte une page relais, l'ancien sommaire aussi. Sur une copie du dépôt d'essai, le bon nombre est accepté, et les copies sont supprimées | Programme, personne |
| R22 | 22 | État F en ligne | Lancer la publication d'essai vers l'état H, avec envoi | La traduction d'« Êta » est écartée : aucune copie anglaise d'« Êta », et sa copie française n'a pas de lien « English ». La copie anglaise de Delta est créée ; la partie d'Alpha qu'elle inclut y est en français, puisque Alpha n'a pas de traduction (H93). Le compte rendu commence par la note écartée, qu'il nomme. Le message de l'enregistrement dit « 1 note écartée » et ne nomme rien. La commande se termine en erreur. Dans la copie anglaise de Zêta, le lien vers « Êta » porte toujours "(in French)" | Programme |

## Les critères de réussite, et les essais qui les portent

Les critères sont ceux du [besoin](elicitation/besoin.md) (hypothèse H44).

| Critère | Essais |
| --- | --- |
| Les notes des deux dossiers se lisent en entier sans JavaScript | R01, R02, T3, T7 |
| Chacune a une adresse, et une seule | R03, R04, T4, R17, T17 |
| Sur chaque copie, sans JavaScript, on lit que c'est une copie, de quel jour, et où est l'original | R01, T4, R12 |
| Après `make publier POUSSER=1`, aucune copie n'est en retard, et l'auteur n'a rien eu à faire d'autre | R12, T19, R19 |
| Une note retirée n'a plus de copie après la mise à jour suivante | R16, T22, R14 |
| Une note traduite a sa copie anglaise ; une note non traduite n'en a pas | R09, R10, R18, R22 |
| Un mois puis trois mois après la mise en service, un moteur de recherche propose l'adresse du site pour le titre de cours choisis d'avance | R20 : un constat, pas un essai |

## Ce que la recette ne prouve pas

- **Ce que feront les moteurs de recherche.** On vérifie ce que le site leur dit, pas ce qu'ils en retiennent. Le scénario 20 montre qu'un moteur peut préférer l'adresse de GitHub.
- **Le quota de GitHub chez les visiteurs.** L'essai R07 montre que la page se tient quand GitHub ne répond pas ; il ne dit pas à quelle fréquence cela arrivera. Une salle de cours derrière une même adresse partage soixante questions par heure ([D06](decisions/D06-verification-et-remplacement.md)).
- **Que le faux GitHub ressemble au vrai.** Il répond comme GitHub répondait le 16 décembre 2026. La vérification est donc rejouée une fois contre le vrai, à la mise en service.
- **Que la vraie chaîne se comporte comme la publication d'essai** dans les pannes : l'envoi refusé et l'alerte ne sont joués que sur les dépôts d'essai.
- **Les textes.** Qu'un libellé s'affiche ne dit pas qu'il est bien choisi : c'est une relecture, pas un essai.
- **Ce qui reste dans l'historique.** Après l'essai R14, le canari n'est plus dans le dossier de travail ; il est toujours dans l'historique du dépôt du site d'essai. C'est accepté par la réponse Q2 (hypothèse H87).
