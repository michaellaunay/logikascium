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
date_modification: 2026-12-16
metadata_verifiees: false
---
# D07 : ce que la copie dit aux moteurs de recherche

**Statut** : proposée. **Fonde** : scénarios 4, 16, 17, 19, 20 ; hypothèses H01 ★, H08, H18, H30, H34, H39 à H43, H52, H71, H74, H92 ; réponse Q4.

## Contexte

Le brief veut deux choses qui peuvent sembler s'opposer : que la note soit proposée par les moteurs de recherche, et qu'il soit « très clair », pour eux aussi, que la page est une copie. La réponse Q4 a tranché l'endroit : la mention se lit **dans la page**, et le titre comme l'extrait montrés dans les résultats restent ceux de la note.

Aujourd'hui le site n'a ni plan, ni consignes aux robots, ni adresse de référence, et répond en HTTP comme en HTTPS (constat C11).

## Décision proposée

**La copie se déclare comme la page de la note sur ce site, et dit en clair d'où elle vient. Elle ne se désigne pas elle-même comme un double à écarter.**

Ce que chaque copie déclare :

| Ce qui est déclaré | Valeur | Moyen |
| --- | --- | --- |
| Titre | Le titre de la note, suivi du nom du site, comme le fait le lecteur de notes | Balise `title` |
| Description | Le résumé de la note | Balise `meta` « description » |
| Langue | Celle de la copie | Attribut `lang` |
| Adresse de référence | **Sa propre adresse**, en HTTPS | Lien `rel="canonical"` |
| Autre langue | L'adresse de la copie dans l'autre langue, quand elle existe ; la copie française est désignée par défaut (H34) | Liens `hreflang`, réciproques ([D08](D08-anglais.md)) |
| Nature, auteur, dates, licence | Article ; Michaël Launay ; dates de création et de modification de la note ; la licence que porte la note, à défaut celle du dépôt public (H43) | Données structurées schema.org |
| **D'où elle vient** | L'adresse de l'original sur GitHub | Le lien du bandeau, que le moteur lit comme tout le texte ; propriété `isBasedOn` des données structurées |
| **De quand elle date** | La date de copie | Le texte du bandeau ; propriété `sdDatePublished`, qui date la déclaration elle-même, écrite le même jour que la copie |
| Pour une copie anglaise | Qu'elle est la traduction de la copie française | Propriété `translationOfWork` |

Ce qui entoure les copies :

| Élément | Contenu |
| --- | --- |
| Bandeau de copie, avis de traduction, mention d'un diagramme, pied de page | Marqués `data-nosnippet` : un moteur les lit, mais n'en fait pas l'extrait de ses résultats (H18). Google et Bing documentent ce marquage ; Google ne le reconnaît que sur trois sortes de blocs (`div`, `span`, `section`), ce qui fixe la façon de les écrire |
| Plan du site, `/sitemap.xml` | La page d'accueil, les sommaires et une adresse par copie de note, avec la date de copie pour date de dernier changement et l'adresse de l'autre langue. Ni les pages relais, ni les copies de dessins (H52) |
| Consignes aux robots, `/robots.txt` | Rien d'interdit, à aucun robot (H40) ; l'adresse du plan du site |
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

## Conséquences

- **Un moteur peut préférer la page de GitHub** : c'est le scénario 20. Le même texte existe aux deux endroits, et l'adresse de référence n'est qu'un signal : le cours de l'auteur le rappelle (§ 6.6). Le plan du site, les liens de la page d'accueil et les liens entre copies poussent tous dans le même sens ; rien ne le garantit. La copie ne s'aide pas : elle dit elle-même que l'original fait foi, parce que le brief veut qu'elle se présente comme une copie.
- **Ce que les données structurées valent.** `isBasedOn`, `sdDatePublished` et `translationOfWork` sont définies par schema.org ; aucun moteur ne documente ce qu'il en fait. Elles disent vrai, sans promesse d'effet. Ce qui compte pour le brief est ce qui se lit dans la page.
- **Le constat se fait à la main**, sur dix cours choisis à l'avance, un mois puis trois mois après la mise en service (H92).
- **Une copie dépasse 2 Mo** : celle du cours sur OSIA, environ 2,3 Mo. Google ne lit que les 2 premiers Mo d'une page : la fin de ce cours ne sera pas lue. La copie est publiée entière quand même, et le compte rendu la nomme à chaque mise à jour (H08). La découper est une décision d'auteur.
- **Les brouillons sont proposés comme le reste** (H01 ★) : 56 des 59 notes de `projets/`.
- Les libellés de la page d'accueil sont posés par JavaScript : un robot qui n'exécute rien y voit des liens sans texte. Les rendre lisibles sans JavaScript n'est pas demandé : de la page d'accueil, ce projet ne retouche que les adresses de ses liens vers les notes et son message sans JavaScript. Le plan du site y supplée.
- Les règles des moteurs de recherche changent sans préavis. Celles qui sont citées ici ont été vérifiées le 16 décembre 2026 ([état des lieux](../etat-des-lieux.md), section 7) : à revérifier au moment de réaliser.

## Ce qui la ferait changer

- La réponse à H01 ★ : si les brouillons ne doivent pas être proposés, ils reçoivent `noindex` et sortent du plan du site, ou ne sont pas copiés du tout.
- La réponse à H40 : si les robots des assistants ne sont pas les bienvenus, les consignes aux robots les nomment.
- Quelques semaines d'observation : si les moteurs retiennent GitHub plutôt que le site, il n'y a pas de réglage de plus à tourner dans le logiciel. Hors du projet, l'auteur peut encore : faire pointer vers le site les liens qu'il maîtrise (son profil, la présentation du dépôt public, ses autres sites) ; donner l'adresse du site comme site web du dépôt public ; attendre, car un moteur revoit ses choix. Il ne peut pas interdire à un moteur de retenir une page de GitHub.
