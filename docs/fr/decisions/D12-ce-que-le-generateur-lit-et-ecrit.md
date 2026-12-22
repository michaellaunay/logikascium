---
titre: "CF Décision D12 : ce que le générateur a le droit de lire et d'écrire"
type: decision
numero: 12
statut_decision: proposee
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-22
metadata_verifiees: false
---
# D12 : ce que le générateur a le droit de lire et d'écrire

**Statut** : proposée. **Fonde** : scénarios 12, 14, 16, 18, 21, 22 ; hypothèses H27, H60, H61, H64, H72, H73, H77, H81, H82, H85, H87, H94, H98, H100, H106, H109, H115, H118, H121, H126, H127, H128, H134 ; réponses Q2, Q7, Q9 et Q15.

## Contexte

Le générateur de copies recopie des notes sur un site public et y supprime des fichiers. Deux erreurs seraient graves : publier ce qui ne devait pas l'être, et effacer ce qu'il ne fallait pas. Le coffre contient des notes privées ; le dépôt public n'en contient pas, sauf erreur.

## Décision proposée

**Le générateur ne lit que le dépôt public, n'écrit que dans sa zone, et ne fait confiance ni à l'un ni à l'autre.**

Ce qu'il lit :

| Règle | Détail |
| --- | --- |
| Le dépôt public, et lui seul | Tel que la publication vient de le construire, ou tel qu'il est sur GitHub. **Jamais le coffre** (H27) |
| Le garde-fou de publication, une seconde fois | Chaque note doit porter un identifiant, `confidentialite: publique` et une propriété `publication` qui soit une liste dont un élément est exactement `notes-publiques` ; et son chemin ne doit passer par aucun dossier nommé `brouillons`, à quelque profondeur que ce soit et sans tenir compte des majuscules (H98 ; réponse Q7 du 22 décembre 2026). C'est à son dossier qu'un brouillon se reconnaît, comme le fait la chaîne de publication depuis ce jour-là : le statut qu'une note déclare n'entre pas dans le garde-fou (H126). Un identifiant est un texte d'une seule ligne, sans espace, de 1 à 64 caractères : une liste, un nombre ou une valeur vide n'en sont pas un. Une note dont l'en-tête manque ou ne se lit pas est écartée, et le compte rendu la nomme (H81). Un dessin qui porte un en-tête suit la même règle, qu'il soit montré seul ou inclus. Le lecteur de notes applique un garde-fou voisin (constat C3), mais il affiche aujourd'hui une note sans en-tête, trace un dessin sans lire le sien, et se contente d'un texte qui contient les mots attendus : il est durci de la même façon. La page introuvable applique le même garde-fou avant de conduire au lecteur de notes une adresse dont la copie manque : aucun nom de fichier non vérifié ne s'écrit dans une adresse (H128) |
| Ce que ce contrôle ne voit pas | Une note déclarée publique par erreur. Il lit la même déclaration que la chaîne de publication : il protège d'une panne de la chaîne, pas d'une erreur de l'auteur. Contre elle, il n'y a que le compte rendu, qui nomme chaque page nouvelle (H73) |
| Une note non publique trouvée dans le dépôt public | Pas de copie ; la copie qui existait est supprimée ; **alerte** en tête du compte rendu, qui rappelle que la note est encore lisible sur GitHub, et son ancienne copie dans l'historique du dépôt du site ; fin de commande en erreur (scénario 14). Le nom de la note ne s'affiche qu'à l'écran de l'auteur : le message de l'enregistrement, public, dit seulement « 1 alerte » (H61). La note n'entre ni dans un sommaire, ni dans le registre des copies, ni dans le plan du site |
| Une traduction | Le garde-fou s'applique à elle et à sa note source. Une traduction dont la note source n'est pas publique donne la même alerte |
| Une note incluse dans une autre | Le garde-fou s'applique à elle aussi. Si elle n'est pas publique, la copie affiche « (note non publiée : nom) », jamais son texte. Le nom est celui que la note qui l'inclut écrit elle-même, dans son propre texte, qui est public : rien n'est lu dans la note refusée, ni titre, ni autre nom, ni date. Des inclusions qui se renvoient l'une à l'autre ne font pas tourner la mise en forme sans fin : elle s'arrête à la première répétition et au quatrième niveau d'inclusion, comme le lecteur de notes le fait déjà, et écrit à cette place le même message que lui. Au registre des copies, chaque source ne figure qu'une fois |
| Une copie que l'on ne peut pas refaire | Elle n'est gardée que si chaque fichier dont elle a été faite est encore, dans le dépôt public, le même fichier public : sa note, ce qu'elle inclut, ce que ses inclusions incluent, chaque image et chaque dessin sans en-tête qu'elle montre ou auquel elle renvoie par un lien, et la note française de chaque traduction qu'elle montre, la sienne comme celle d'une note incluse, même à travers une autre inclusion. Le registre des copies en garde la liste ([D05](D05-ne-reecrire-que-ce-qui-change.md)). Une note ou un dessin à en-tête se reconnaît à son identifiant : une autre note, même publique, venue prendre le même chemin ne compte pas. Un fichier sans en-tête doit se trouver encore au même chemin. Le choix de la langue de chaque note incluse dans une copie anglaise est refait : si une traduction est arrivée que H102 écarte, la note incluse est traitée comme une note qui n'est pas publique (H93). Sinon la copie est supprimée : le retrait passe avant la conservation (H94). La copie gardée est le fichier que porte la branche que l'hébergeur sert, repris tel quel, jamais un fichier resté dans le dossier de travail : qu'il ait déjà été servi ou non, il a déjà été envoyé. Il doit être celui que sa ligne de registre décrit, date de copie comprise, à l'adresse que le plan donne à sa note ; chaque inclusion qu'il dit montrer doit avoir sa marque, une pour une ; les fichiers de la zone qu'il montre ou désigne doivent être sur la branche, intacts ; et il ne doit rien déclarer de son autre langue qui ne soit plus vrai, les deux langues d'une note étant décidées ensemble (H121). Elle n'est pas retouchée : l'un de ses liens peut mener à une copie supprimée depuis, donc à la page introuvable, et le compte rendu compte ces liens (H115). Une image ou un dessin sans en-tête, remplacé au même chemin, reste dans la copie gardée tel qu'il était : le compte rendu le nomme, et le supprimer ou le renommer fait supprimer la copie, qu'elle le montre ou qu'elle y renvoie seulement (H118) |
| Une note publique restée sans copie | Jusqu'à la mise à jour suivante, elle est traitée comme une note hors périmètre : les liens des autres copies mènent à elle sur GitHub, elle n'est ni dans un sommaire ni dans le plan du site, et ses pages relais sont enlevées. Le compte rendu la nomme (H109) |
| Un fichier qui ne peut pas porter d'en-tête : image, dessin brut | Posé sur le site seulement si une note publique du périmètre le montre, ou y renvoie par un lien (H64, H100). Dans un cas comme dans l'autre, il compte parmi les sources de la copie, et le registre le retient (H94). Un dessin rangé dans un fichier Markdown peut porter un en-tête : sans en-tête lisible, il est refusé comme une note, même quand une note publique l'inclut (H81) |
| Un dessin | Nettoyé avant d'être tracé dans une page, **et avant d'être écrit dans un fichier à lui** (H76) : ouvert seul, ce fichier est exécuté par le navigateur comme une page du site. Rien de ce qu'un dessin contient ne doit pouvoir agir. Le traceur actuel écrit telles quelles des valeurs du dessin dans la page, et le lecteur de notes pose le résultat sans le nettoyer (H81) |
| Le HTML écrit dans une note | Nettoyé comme le fait le lecteur de notes, avec les mêmes réglages : une copie est servie sous le nom du site. Après le nettoyage, rien de ce qui vient d'une note n'est remis dans la page sans être neutralisé |
| Ce qui vient d'une note et s'écrit ailleurs que dans le texte | Son titre, son résumé, ses autres noms entrent dans des attributs, dans l'en-tête de la page, dans ce qui est déclaré aux moteurs de recherche, dans le registre. Ils y sont écrits comme du texte, neutralisés pour cet endroit-là : une balise dans un titre ne doit pas pouvoir en sortir |

Ce qu'il écrit :

| Règle | Détail |
| --- | --- |
| Une zone réservée | Le dossier `/note/` et le fichier `/sitemap.xml` ([D02](D02-adresses.md)). Rien d'autre |
| Des suppressions bornées | Seulement dans `/note/`. Pas plus du quart des copies en une fois sans confirmation, quelle que soit la raison de chaque suppression : le compte se fait sur le plan complet de la mise à jour, avant qu'elle ait rien écrit (H72, [D05](D05-ne-reecrire-que-ce-qui-change.md), scénario 21) |
| Un envoi refait | Rien de ce qu'il a fabriqué ne part vers le site sans avoir été refait, dans la même commande, à partir du dépôt public tel que GitHub le donne à cet instant. Cela vaut aussi quand c'est l'auteur qui envoie ce qu'il a préparé (H106, [D04](D04-mise-a-jour-a-la-publication.md)). Seule exception : une copie qui ne peut pas être refaite, et que porte déjà la branche que l'hébergeur sert (H115) |
| Sans égard pour les règles d'exclusion du dépôt | Le fichier d'exclusions du dépôt du site est un modèle fait pour un autre langage : il écarte, à n'importe quelle profondeur, les dossiers nommés `build`, `dist`, `lib`, `var`, `env` ou `target`. Le générateur ajoute ses fichiers quand même, puis vérifie que chacun est enregistré : une copie écrite et jamais mise en ligne serait une panne muette (H85). Ses propres dépendances, elles, sont exclues |
| Un enregistrement signé comme tel | Au nom de l'auteur, avec un message qui dit qu'il est fabriqué ([D04](D04-mise-a-jour-a-la-publication.md)) |

Ce dont il n'a pas besoin :

- aucun secret : le dépôt public se lit sans compte, et l'envoi au dépôt du site emploie les accès que l'auteur a déjà ;
- aucun modèle de langage, aucun service extérieur pendant la fabrication (H60) ;
- aucun mouchard dans les copies : rien n'y est ajouté qui suive le visiteur.

## Options écartées

| Option | Pourquoi |
| --- | --- |
| Lire le coffre, plus riche que le dépôt public | Le contrôle de publication serait à refaire entièrement, et une erreur ferait fuir une note privée. Le dépôt public a déjà passé ce contrôle une fois |
| Faire confiance au dépôt public sans revérifier | Le second contrôle ne coûte rien et protège d'une panne de la chaîne de publication. Il n'est pas indépendant du premier : tous deux lisent la même déclaration |
| Servir les copies depuis un dépôt à part, reconstruit sans historique à chaque mise à jour, comme l'est le dépôt public | C'est la seule voie où le texte d'une note retirée ne reste nulle part. Mais elle met les copies sous un autre nom de site (un sous-domaine), change toutes les adresses ([D02](D02-adresses.md)) et sépare les notes du site qu'elles doivent faire connaître. La réponse Q2 accepte l'historique, et la réponse Q15 n'y revient pas, selon la lecture de l'agent (H134). C'est l'option à reprendre si le porteur du projet attend qu'il ne reste rien du texte d'une copie supprimée (question 36 du [besoin](../elicitation/besoin.md)) |
| Copier quand même une note douteuse, en la signalant | Le doute doit profiter au secret |
| Effacer aussi la note du dépôt public | Ce n'est pas le rôle du générateur : il n'écrit pas dans le dépôt public. Il alerte |

## Conséquences

- **Le texte d'une copie retirée reste dans l'historique du dépôt du site.** C'est accepté par la réponse Q2. Interrogé le 22 décembre 2026 sur une façon de l'en effacer, le porteur du projet a répondu que la chaîne de publication s'en charge, puisqu'elle ne copie que les notes publiques (réponse Q15) : aucune commande n'est prévue pour cela (H87). Ce que la chaîne efface à chaque publication, c'est l'historique du dépôt public. Celui du site garderait le texte d'une note publiée par erreur, puis retirée : l'analyse suppose que c'est accepté, et le demande (H134 ; question 36 du [besoin](../elicitation/besoin.md)). Le compte rendu le rappelle dans l'alerte du scénario 14, pas à chaque retrait.
- Une copie retirée peut aussi rester un temps chez les moteurs de recherche et dans les archives du web : cela ne dépend pas du site.
- Sans JavaScript, le navigateur du visiteur ne s'adresse qu'au site. **C'est une règle nouvelle** (H77) : la page du lecteur de notes demande aujourd'hui ses caractères et deux feuilles de style à deux services tiers, avant d'exécuter le moindre programme. Avec JavaScript, il s'adresse à GitHub, comme aujourd'hui, et à lui seul si les bibliothèques sont servies par le site ([D03](D03-un-seul-programme-de-mise-en-forme.md)).
- Une alerte n'empêche pas l'envoi du reste : les autres copies ne sont pas retenues par l'erreur d'une note.
- **Un brouillon est refusé comme une note qui n'est pas déclarée publique** : pas de copie, celle qui existait supprimée, la même alerte, qui nomme le dossier `brouillons` où il est rangé, et une commande qui se termine en erreur. Le 22 décembre 2026, aucun fichier du dépôt public n'est dans ce cas, et la chaîne de publication, renforcée ce jour-là, n'en envoie plus ([état des lieux](../etat-des-lieux.md), section 11) : ce refus est un second contrôle, comme le reste du garde-fou (H126, H127). Le statut qu'une note déclare n'y entre pas : les 57 notes des deux dossiers dont le statut est `brouillon` ont leur copie.
- Sous Node, le nettoyage demande une bibliothèque qui imite un navigateur. Elle est à tenir à jour comme les autres ([D03](D03-un-seul-programme-de-mise-en-forme.md)).

## Ce qui la ferait changer

- Une réponse à la question 36 du besoin : si le texte d'une copie supprimée ne doit pas rester dans l'historique du site, une commande de plus n'y suffit pas. Il faut servir les copies depuis un dépôt sans historique, ce qui change leurs adresses, ou réécrire la branche servie à chaque retrait, ce qui défait la règle des envois (H134).
- La réponse à la question 28 du besoin : si c'est le statut d'une note qui doit en faire un brouillon, et non son dossier, la condition entre dans le garde-fou, au même endroit, après être entrée dans la chaîne de publication (H126).
- Un périmètre élargi à des dossiers où des notes incluent des notes d'autres dossiers : la règle sur les notes incluses s'applique telle quelle, mais le nombre de dépendances à suivre augmente.
