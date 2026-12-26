---
titre: "CF Décision D07 : ce que la copie dit aux moteurs de recherche"
type: decision
numero: 7
statut_decision: proposee
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-26
metadata_verifiees: false
---
# D07 : ce que la copie dit aux moteurs de recherche

**Statut** : proposée. **Fonde** : scénarios 4, 16, 17, 19, 20 ; hypothèses H01 ★, H08, H18, H30, H34, H39 à H43, H52, H71, H74, H92, H101, H105, H109, H115, H121, H126, H145, H146 ; réponses Q4, Q7, Q16, Q17, Q35, Q39 et Q41.

## Contexte

Le brief veut deux choses qui peuvent sembler s'opposer : que la note soit proposée par les moteurs de recherche, et qu'il soit « très clair », pour eux aussi, que la page est une copie. La réponse Q4 a tranché l'endroit : la mention se lit **dans la page**, et le titre comme l'extrait montrés dans les résultats restent ceux de la note.

Aujourd'hui le site n'a ni plan, ni consignes aux robots, ni adresse de référence, et répond en HTTP comme en HTTPS (constat C11).

## Décision proposée

**La copie se déclare comme la page de la note sur ce site, et dit en clair d'où elle vient. Elle ne se désigne pas elle-même comme un double à écarter.**

Ce que chaque copie déclare :

| Ce qui est déclaré | Valeur | Moyen |
| --- | --- | --- |
| Titre | Le titre de la note, suivi du nom du site, comme le fait le lecteur de notes | Balise `title` |
| Description | Le résumé de la note. Une note sans résumé n'a pas de description : rien n'est inventé (H101) | Balise `meta` « description » |
| Langue | Celle de la copie | Attribut `lang` |
| Adresse de référence | **Sa propre adresse**, en HTTPS | Lien `rel="canonical"` |
| Autre langue | Quand la copie existe dans les deux langues : sa propre adresse, celle de l'autre langue, et la copie française désignée par défaut (H34). Les deux copies de la paire portent les trois mêmes lignes. Sinon, rien : aucune adresse anglaise qui n'existe pas. Une copie gardée faute de pouvoir être refaite ne l'est que si ces lignes sont encore vraies : si une copie est apparue dans l'autre langue, ou en a disparu, la note reste sans copie plutôt que de déclarer ce qui n'est plus. C'est l'existence d'une copie qui compte, pas l'arrivée d'une traduction dans le dépôt public : une traduction arrivée sans pouvoir être mise en forme ne change rien à ce que la copie française déclare. Les deux langues d'une note se décident ensemble (H115, H121) | Liens `hreflang` ([D08](D08-anglais.md)) |
| Nature, auteur, dates, licence | Article ; Michaël Launay ; dates de création et de modification de la note, quand elle les porte (H101) ; pour une note qui inclut d'autres notes ou des dessins, la date de modification déclarée est celle que donne le plan du site, absente quand il n'en donne pas (H105) ; la licence que porte la note, à défaut celle du dépôt public (H43) | Données structurées schema.org |
| **D'où elle vient** | L'adresse de l'original sur GitHub | **La phrase du bandeau, qui l'écrit en toutes lettres dans le fichier même de la copie**, dans les mots que le porteur du projet a donnés (réponses Q39 et Q41) : l'adresse y est le lien, et tout programme la lit sans rien exécuter (H145, H146) ; le lien du pied de page ; propriété `isBasedOn` des données structurées |
| **De quand elle date** | La date de copie | Le texte du bandeau ; propriété `sdDatePublished`, qui date la déclaration elle-même, écrite le même jour que la copie |
| Pour une copie anglaise | Qu'elle est la traduction de la copie française ; tant que cette copie manque, de la note française sur GitHub (H109) | Propriété `translationOfWork` |

Ce qui entoure les copies :

| Élément | Contenu |
| --- | --- |
| Bandeau de copie, avis de traduction, mention d'un diagramme, pied de page | Marqués `data-nosnippet` : un moteur les lit, mais n'en fait pas l'extrait de ses résultats (H18). Google et Bing documentent ce marquage ; Google ne le reconnaît que sur trois sortes de blocs (`div`, `span`, `section`), ce qui fixe la façon de les écrire : le pied de page est une balise d'une autre sorte, et la marque y est portée par un bloc placé à l'intérieur. La page de Google qui décrit ce marquage ne parle que de l'extrait : elle ne dit pas que le texte marqué cesse d'être lu, ni que ses liens cessent d'être suivis ([état des lieux](../etat-des-lieux.md), section 21). La phrase qui donne la source de la note est donc tenue pour lue, sans servir d'extrait (H146) |
| Plan du site, `/sitemap.xml` | La page d'accueil, les sommaires et une adresse par copie de note, avec l'adresse de l'autre langue. Pour date de dernier changement, une copie y porte **la date de modification de sa note**, celle que la page déclare aussi (H105). Si la note inclut d'autres notes ou des dessins, c'est la plus récente de leurs dates et de la sienne ; si l'un d'eux n'a pas de date, la copie n'en porte pas : aujourd'hui, c'est le cas de la seule note qui inclue quelque chose, avec les quatorze croquis de Kunereti. La page d'accueil et les sommaires n'en portent pas. Ni les pages relais, ni les copies de dessins (H52) |
| Consignes aux robots, `/robots.txt` | Rien d'interdit, à aucun robot (H40) ; l'adresse du plan du site. La réponse Q16 s'en remet à GitHub, qui ne règle rien sur le site : la règle est gardée, et la question 41 du [besoin](../elicitation/besoin.md) la soumet |
| Page d'accueil | Ses liens vers des notes ou des dossiers du périmètre visent les copies et les sommaires (H30). Son message sans JavaScript donne les liens vers les sommaires (H71) |
| HTTPS | Imposé chez l'hébergeur, à la main (H41) |
| Déclaration du site | Faite par l'auteur dans les outils de Google et de Bing, à la main (H42) |

## Options écartées

| Option | Pourquoi |
| --- | --- |
| Donner pour adresse de référence l'adresse de l'original sur GitHub | Ce serait demander au moteur de retenir la page de GitHub **à la place** de celle du site : l'inverse du but. La copie dit d'où elle vient par `isBasedOn` et par son bandeau, pas en s'effaçant |
| Interdire aux moteurs de retenir les copies (`noindex`) | Même raison |
| Laisser le bandeau servir d'extrait | Tous les résultats du site commenceraient par « Copie du… » : contraire à la réponse Q4 |
| Mettre la mention de copie dans le titre de la page | Idem |
| Un plan du site par langue | Inutile à cette taille : un fichier suffit jusqu'à 50 000 adresses |
| Donner la date de copie pour date de dernier changement, dans le plan du site | C'était la première version de cette fiche. La date de copie change aussi quand le modèle de page ou le programme change ([D05](D05-ne-reecrire-que-ce-qui-change.md)) : ce jour-là, le plan aurait dit que toutes les pages ont changé. Google ne tient compte de cette date que si elle se vérifie dans la page, et demande qu'elle soit celle d'un changement notable |

## Conséquences

- **Un moteur peut préférer la page de GitHub** : c'est le scénario 20. Le même texte existe aux deux endroits, et l'adresse de référence n'est qu'un signal : le cours de l'auteur le rappelle (§ 6.6). Le plan du site, les liens de la page d'accueil et les liens entre copies poussent tous dans le même sens ; rien ne le garantit. La copie ne s'aide pas : elle dit elle-même qu'elle est une copie, peut-être périmée, et mène à l'original, parce que le brief veut qu'elle se présente ainsi. Depuis la réponse Q23, son bandeau ne dit plus que l'original fait foi (H138). Depuis la réponse Q41, il écrit dans chaque copie l'adresse de l'original, qui en est le lien : c'est ce que le porteur du projet veut qu'un moteur comprenne, et c'est aussi, dans chaque page, un lien de plus vers la page de GitHub qui porte le même texte.
- **Ce que la réponse Q39 vise, et ce qu'un moteur en lit.** Le porteur du projet veut que le lecteur et l'indexation de Google comprennent le lien entre la page et son dépôt public. **Depuis la réponse Q41, la phrase qui le dit en toutes lettres est dans le fichier de chaque copie** : tout programme la lit, sans rien exécuter, avec le lien du pied de page et `isBasedOn`. Elle n'y a pas les deux dates de la note, que la page n'ajoute qu'après une vérification réussie (H146) : dans le bandeau, seul les lit un programme qui exécute JavaScript et à qui GitHub répond ; la fiche de la note et les données structurées les donnent à tous. Rien n'interdit à un robot d'interroger GitHub : ni `api.github.com` ni `raw.githubusercontent.com` ne publient de consignes aux robots, et celles de `github.com` laissent suivre le lien vers la note ([état des lieux](../etat-des-lieux.md), section 20). Ce qu'il en obtient n'est pas mesuré : GitHub ne répond qu'à soixante questions par heure d'une même adresse, et l'on ne sait pas ce qu'il répond à celles d'un robot (H74, lot 0).
- **Ce que Google dit d'un lien, et ce que la phrase lui donne.** Sa documentation demande qu'un lien soit une balise `a` qui porte une adresse : celui de la phrase en est une. Elle demande un texte de lien qui décrive, reste court et se rapporte aux deux pages ; elle écrit que les mots placés avant et après un lien comptent, et conseille de lire le texte du lien seul pour voir s'il se comprend. Elle donne deux mauvais exemples, un texte trop vague et un texte trop long, une phrase entière ; elle ne dit rien d'un lien dont le texte est une adresse ([état des lieux](../etat-des-lieux.md), section 21). La phrase fournit les mots d'avant, « La source de cette note est sur mon dépôt GitHub ». Le texte du lien est l'adresse, comme elle se lit : une centaine de caractères, où se lisent le compte, le dépôt, le dossier et le nom de la note. Le pied de page garde un lien de trois mots vers la même adresse. Ce que Google en retient n'est pas documenté, et ne se constate qu'après la mise en service (scénario 20).
- **Ce que les données structurées valent.** `isBasedOn`, `sdDatePublished` et `translationOfWork` sont définies par schema.org ; aucun moteur ne documente ce qu'il en fait. Elles disent vrai, sans promesse d'effet. Ce qui compte pour le brief est ce qui se lit dans la page.
- **Ce que le projet livre se constate sans moteur de recherche** : une page qui répond, qui se lit sans rien exécuter, que l'on atteint par des liens qui portent un texte, même quand GitHub ne répond pas. Ce qu'un moteur en fait ne se promet pas. Google sait exécuter JavaScript : la raison pour laquelle il ne propose pas les notes aujourd'hui n'est pas établie (H74, mesure du lot 0).
- **Le constat se fait à la main**, sur dix notes choisies à l'avance : sept cours et trois notes de projets, plus une note traduite dès qu'il en existe une. Un premier relevé est fait juste avant la mise en service, puis un mois et trois mois après (H92). Pour chaque adresse, il dit si le moteur la connaît, s'il l'a visitée, s'il l'a retenue, et quelle adresse il a choisie pour référence.
- **Une copie dépasse 2 Mo** : celle du cours sur OSIA, environ 2,3 Mo. Le robot de Google, quand il explore pour son moteur de recherche, ne lit que les 2 premiers Mo d'un fichier (constat C50) : la fin de ce cours ne sera pas lue par lui. Rien n'est su des autres robots. La copie est publiée entière quand même, et le compte rendu la nomme à chaque mise à jour (H08). La découper était une décision d'auteur : il a choisi de ne pas le faire, le 23 décembre 2026 (réponse Q17).
- **Ce qui est rangé sous un dossier `brouillons` n'est pas proposé, parce qu'il n'a pas de copie** (réponse Q7 du 22 décembre 2026, à H01 ★) : rien n'en est publié, et le garde-fou de publication le refuse ([D12](D12-ce-que-le-generateur-lit-et-ecrit.md)). Aucune marque n'est donc prévue pour demander à un moteur d'écarter une page. **Un brouillon rangé ailleurs, que l'auteur a voulu publier, est proposé comme le reste** : c'est son statut qui en fait un brouillon, il a sa copie, et la fiche de cette copie le dit (réponse Q35 du 24 décembre 2026 ; H126, H140). Le plan du site le porte, et rien dans la page ne demande à un moteur de l'écarter. Une marque plus visible dans la page est possible : c'est la question 48 du [besoin](../elicitation/besoin.md). **Ce que ce choix laisse passer** (douzième contre-lecture) : la chaîne de publication ne lit pas le statut, et une note déjà publique qui repasse à `brouillon` reste proposée sans nouveau geste de l'auteur. Depuis le 25 décembre 2026, le compte rendu de chaque mise à jour nomme les notes publiées qui portent ce statut, pour qu'il le voie ; ce qui vaut autorisation de publier un brouillon est à la question 29, dont la réponse est due avant que la première de ces notes soit proposée. Le 19 décembre 2026, ces notes étaient 57, soit 56 des 59 notes de `projets/` et un cours, avec autant de traductions ; depuis la publication du 24, plus aucune note ne porte ce statut (constats C47 et C57). Les 88 notes dont l'en-tête n'a pas été relu sont un autre ensemble ; les 56 notes de Kunereti en font partie ([état des lieux](../etat-des-lieux.md), sections 9 et 11).
- Les libellés de la page d'accueil sont posés par JavaScript : un robot qui n'exécute rien y voit des liens sans texte. Les rendre lisibles sans JavaScript n'est pas demandé : de la page d'accueil, ce projet ne retouche que les adresses de ses liens vers les notes et son message sans JavaScript. Le plan du site y supplée.
- Les règles des moteurs de recherche changent sans préavis. Celles qui sont citées ici ont été vérifiées le 16 décembre 2026 ([état des lieux](../etat-des-lieux.md), section 7) : à revérifier au moment de réaliser.

## Ce qui la ferait changer

- Vouloir qu'un brouillon publié soit écarté des résultats, ou marqué autrement que par sa fiche ([besoin](../elicitation/besoin.md), question 48). La question 28, qui verrouillait la mise en service, a reçu sa réponse le 24 décembre 2026 : c'est le statut qui fait un brouillon, et celui que l'auteur publie hors d'un dossier `brouillons` a sa copie, proposée comme les autres (réponse Q35). La contre-lecture proposait de copier ces notes en demandant aux moteurs de les écarter (`noindex`), avec des exceptions nommées pour celles qui présentent Kunereti. Ce n'est pas retenu : cette marque ne rend rien privé, la page resterait servie, et le porteur du projet ne veut pas qu'un brouillon soit caché (réponse Q7).
- La réponse à la question 41 du [besoin](../elicitation/besoin.md) : si les robots des assistants ne sont pas les bienvenus, les consignes aux robots les nomment. La réponse Q16 comptait sur GitHub pour cela ; il n'y règle rien (constat C40).
- Quelques semaines d'observation : si les moteurs retiennent GitHub plutôt que le site, il n'y a pas de réglage de plus à tourner dans le logiciel. Hors du projet, l'auteur peut encore : faire pointer vers le site les liens qu'il maîtrise (son profil, la présentation du dépôt public, ses autres sites) ; donner l'adresse du site comme site web du dépôt public ; attendre, car un moteur revoit ses choix. Il ne peut pas interdire à un moteur de retenir une page de GitHub.
