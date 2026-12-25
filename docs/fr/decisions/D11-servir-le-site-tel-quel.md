---
titre: "CF Décision D11 : demander à l'hébergeur de servir le site tel quel"
type: decision
numero: 11
statut_decision: proposee
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-24
metadata_verifiees: false
---
# D11 : demander à l'hébergeur de servir le site tel quel

**Statut** : proposée. **Fonde** : scénarios 12, 19 ; hypothèses H45, H46, H85, H91, H96 ; réponses Q19 et Q29.

## Contexte

L'hébergeur ne sert pas le dépôt tel quel : il le fait d'abord passer par un outil de construction, Jekyll ([état des lieux](../etat-des-lieux.md), section 1). Trois de ses règles comptent ici :

1. un fichier Markdown du dépôt devient une page du site. Constat du 16 décembre 2026 : `principal.md` est servi tel quel, et aussi sous la forme d'une page, `/principal.html`, que rien ne lie au site. Constat du 24 décembre 2026 : chacun des 122 fichiers Markdown du dossier `docs/` est servi sous la forme d'une page, à son adresse en `.html`, et ne l'est pas tel quel ; ils portent tous un en-tête (constat C48). Le `README.md` de la racine, qui n'en porte pas, fait exception : l'outil ne le transforme pas. La rédaction d'avant le disait de tous les fichiers de ce nom ; celui de `docs/fr/`, qui porte un en-tête, est une page ;
2. un fichier ou un dossier dont le nom commence par un tiret bas ou un point n'est pas servi ;
3. dans une page qu'il fabrique, c'est-à-dire un fichier Markdown ou un fichier HTML qui porte un en-tête, certaines suites de caractères (deux accolades ouvrantes, une accolade suivie d'un signe pour cent) sont prises pour des instructions. Une instruction mal formée fait échouer la construction, donc la mise en ligne de **tout** le site.

Douze cours contiennent de telles suites de caractères, dans des exemples de code.

Le site, lui, n'emploie aucune fonction de cet outil : ses quatre pages sont écrites à la main, sans en-tête, et le dépôt n'a ni réglage ni modèle pour lui. Le dépôt public a déjà demandé à l'hébergeur de le servir tel quel ; sa présentation dit pourquoi : l'outil et des notes techniques sont « structurellement incompatibles ».

## Décision proposée

**Poser à la racine du dépôt du site le fichier vide `.nojekyll` : l'hébergeur sert alors chaque fichier tel qu'il est (H91).**

**Le porteur du projet l'a accepté le 23 décembre 2026** (réponse Q19 du [journal](../elicitation/journal.md), entrée 21). Le même jour, il a refusé de remplacer les deux CV du site, qui sont des liens (réponse Q29). Les deux réponses tiennent ensemble si ces liens sont encore servis une fois le fichier posé : c'est l'essai du lot 0 qui le dit, sur une copie du dépôt, avant que rien ne change sur le site.

La première version de cette fiche proposait l'inverse : garder l'outil, et fabriquer des fichiers faits pour le traverser. Elle écartait `.nojekyll` pour ne pas perdre `/principal.html`. La contre-lecture a jugé la raison faible : cette page n'est liée à rien, et son texte reste servi.

| Ce qui change | Détail |
| --- | --- |
| Plus de règle 3 | Aucun fichier n'est plus interprété. Les douze cours passent sans risque, cette spécification aussi. Une mise en ligne n'échoue plus parce qu'un texte ressemble à une instruction |
| Plus de règle 2 | Un fichier dont le nom commence par un tiret bas est servi. Les adresses des copies n'en portent pas quand même ([D02](D02-adresses.md)) |
| Plus de règle 1 | `/principal.html` disparaît, et avec elle les pages que l'outil faisait des fichiers Markdown de `docs/` : 122 le 24 décembre 2026 (constat C48). `principal.md` reste servi tel quel, et la première visionneuse du site (`view_markdown.html`), qui le lit, continue de marcher. Les fichiers de `docs/` deviennent lisibles tels quels, à leur adresse en `.md`, où un navigateur montre leur texte brut ; la spécification se lit mise en forme sur GitHub (H45 ; [besoin](../elicitation/besoin.md), question 42) |
| La mise en ligne | L'hébergeur recopie, il ne construit plus : c'est plus rapide. Elle peut encore échouer loin des yeux de l'auteur, pour une limite de taille ou de durée, ou une panne chez l'hébergeur : `make copies EN_LIGNE=1` dit s'il a suivi (H96). Quand il n'a pas suivi, l'auteur relance chez lui la mise en ligne, sans rien changer aux fichiers ([mise en place](../mise-en-place.md)). La première version de cette fiche promettait trop sur ce point |
| Deux fichiers à surveiller | `CV.pdf` et `CV_en.pdf` ne sont pas des fichiers : dans le dépôt, ce sont des liens vers les CV datés du 17 novembre 2026 (constat du 17 décembre 2026). Ils sont servis aujourd'hui, en entier (constat C46, refait le 23 décembre 2026). La documentation de l'hébergeur dit pourtant qu'un dépôt qui contient de tels liens doit être publié par une fabrique, et non depuis une branche : rien ne garantit qu'ils le seront encore quand l'outil ne passera plus. **Le porteur du projet garde ces deux liens** (réponse Q29) : le mécanisme marche, et il ne voit pas de raison d'en changer. La recommandation de les remplacer par de vrais fichiers, que cette fiche portait, est retirée. Ce qui n'est pas su, c'est ce qu'ils deviennent sans l'outil : l'essai du lot 0 le dit |
| Le générateur et ses essais | Rangés dans un dossier à eux. Ils sont servis comme le reste : ce sont les fichiers publics d'un dépôt public. Ses dépendances ne sont pas enregistrées (H85) |

**À constater au lot 0** ([recette](../recette.md), essai T10). Avant la pose du fichier, les adresses servies aujourd'hui sont relevées, et rangées en trois familles : les fichiers du dépôt, servis tels quels ; les deux CV, qui sont des liens ; et les pages que l'outil fabrique, `/principal.html` et celles de `docs/`. Après la pose : chaque adresse de la première famille répond comme avant, octet pour octet ; les deux CV sont servis, octet pour octet, comme les fichiers que leurs liens désignent ; les pages de la troisième ne répondent plus, et c'est voulu (H45) ; une page qui contient les suites de caractères de la règle 3 est servie intacte. La rédaction d'avant attendait que seule `/principal.html` cesse de répondre : un relevé complet l'aurait fait échouer sans que rien soit cassé (onzième contre-lecture). L'essai se fait d'abord sur une copie du dépôt, servie à une autre adresse, puis sur le site réel : poser le fichier, c'est déjà changer la mise en ligne du site. **Trois précautions pour que la copie d'essai prouve quelque chose.** Elle est publiée comme le site, depuis la même branche et le même dossier, mais **sans le fichier `CNAME`** : il porte le nom du site, et l'hébergeur n'admet un nom que pour un seul dépôt (constat C49). Elle porte un fichier témoin, propre à la version essayée, et l'adresse finale de chaque demande est relevée : une demande renvoyée vers le site réel, ou une version plus ancienne encore servie, ne prouve rien. Et les deux CV sont essayés deux fois : tels quels, puis après avoir changé, sur la copie d'essai, les deux fichiers que les liens désignent, sans toucher aux liens ; une réponse restée celle de la veille passerait le premier essai sans que rien de neuf soit servi. **Si la copie d'essai ne sert plus les deux CV tels quels, le fichier n'est pas posé sur le site réel.** Le porteur du projet choisit alors : garder l'outil, avec ses quatre règles (section suivante) ; ou publier par une fabrique, qui suit les liens en assemblant ce qu'elle sert (options écartées). Dans les deux cas, ses deux liens restent ce qu'ils sont. **Sur le site réel**, le retour est préparé avant la pose : retirer le fichier remet l'outil en marche à l'envoi suivant. Le constat y est refait après la pose, et plus de dix minutes après : l'hébergeur demande aux navigateurs de garder ses réponses ce temps-là (constat C48).

## L'autre voie : garder l'outil

Si le propriétaire du site tient à `/principal.html`, ou préfère ne pas toucher au réglage, tout reste possible. Il faut alors respecter quatre règles pour toujours :

| Règle | Raison |
| --- | --- |
| Les copies, les sommaires et les pages relais sont des fichiers HTML **sans en-tête** | L'outil recopie tel quel un fichier sans en-tête : les douze cours passent |
| Aucun fichier ni dossier fabriqué ne commence par un tiret bas ou un point | Il ne serait pas servi |
| Le générateur, ses bibliothèques et ses essais vivent dans un dossier dont le nom commence par un tiret bas | L'outil les ignore sans réglage |
| Les fichiers de `docs/` sont écrits sans les suites de caractères de la règle 3, ou `docs/` est exclu par un réglage de l'outil | Sinon la spécification peut faire échouer la mise en ligne du site |

Son prix : une règle d'un tiers à tenir, et une construction qui peut échouer sans que le terminal de l'auteur le dise.

## Options écartées

| Option | Pourquoi |
| --- | --- |
| Faire fabriquer les copies par l'outil de l'hébergeur | Il n'accepte pas de programme ajouté, et ne connaît ni les liens entre notes ni les dessins ([D03](D03-un-seul-programme-de-mise-en-forme.md)) |
| Servir un dossier publiable, assemblé par une fabrique chez l'hébergeur (proposé par la contre-lecture) | On y mettrait ce qui doit être servi et rien d'autre : ni le générateur, ni ses essais, ni `docs/` ; les deux CV y seraient de vrais fichiers, la fabrique suivant les liens quand elle assemble le dossier : le dépôt garderait les siens. C'est la voie que l'hébergeur indique pour un dépôt qui contient des liens. Mais elle change la façon dont tout le site est mis en ligne, et ajoute une étape entre l'envoi et le site. La consigne de relance changerait aussi : relancer une exécution d'une telle fabrique rejoue l'enregistrement qui l'avait déclenchée, et non le plus récent (documentation de GitHub, relevée le 18 décembre 2026) ; après un retrait, il faudrait en déclencher une nouvelle. **Elle devient la bonne si l'essai du lot 0 montre que les deux CV ne passent pas**, ou si le propriétaire ne veut servir ni le générateur ni la spécification |
| Convertir `principal.md` en page à la main avant de poser le fichier | Cinq minutes, si la page compte encore. **À décider par le propriétaire du site** |

## Cette spécification, en attendant

Tant que le fichier n'est pas posé, l'outil fait des pages des fichiers de `docs/` : ceux de la branche servie le sont déjà (constat C48), et les suivants le seront dès qu'ils y seront enregistrés et envoyés. Ils ont donc été écrits sans les suites de caractères de la règle 3, et un contrôle le vérifie ([mise en place](../mise-en-place.md)). Le dépôt est public : le texte de la spécification l'est de toute façon. Le montrer ou non sous le nom du site est une décision de son propriétaire.

## Conséquences

- Le dépôt du site grossit de 12 Mo environ pour les copies, puis de ce que chaque publication change. Il reçoit aujourd'hui une seule image, de 61 ko : celle qu'un cours vise par un lien (H06, H100). L'hébergeur admet 1 Go.
- Le compte rendu dit « envoi fait », pas « site en ligne » : la mise en ligne reste l'affaire de l'hébergeur, quelques minutes plus tard. La recette de mise en service comprend donc la lecture d'une copie sur le site réel, et `make copies EN_LIGNE=1` compare ce que le site sert à ce qui a été envoyé (H96).
- Quatre fichiers du dépôt sont les restes de la première visionneuse du site : `view_markdown.html`, `md_to_html.js`, `template.html` et `principal.md`. Rien n'y mène. Les garder ou les retirer est hors du projet.
- Rien n'est interdit aux robots (H40). Si le propriétaire ne veut pas que la spécification ou le générateur soient proposés par un moteur de recherche, une ligne dans les consignes aux robots leur demande de ne pas les lire. Elle ne garantit pas qu'une adresse déjà connue quitte les résultats, et les fichiers restent servis à qui en connaît l'adresse : pour qu'ils ne le soient pas, il faut le dossier publiable des options écartées.

## Ce qui la ferait changer

- Une page du site qui dépendrait de l'outil sans qu'on l'ait vu : le lot 0 le dira.
- La décision du propriétaire sur `/principal.html` et sur la publication de `docs/` : la première est prise (réponse Q19), la seconde est à la question 42 du [besoin](../elicitation/besoin.md).
- Les deux CV qui ne seraient plus servis une fois le fichier posé. Les deux liens restent ce qu'ils sont (réponse Q29) : ce serait alors garder l'outil, ou passer au dossier publiable.
