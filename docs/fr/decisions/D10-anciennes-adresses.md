---
titre: "CF Décision D10 : les anciennes adresses"
type: decision
numero: 10
statut_decision: proposee
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-23
metadata_verifiees: false
---
# D10 : les anciennes adresses continuent de mener quelque part

**Statut** : proposée. **Fonde** : scénarios 3, 8, 10, 14, 16, 17, 21 ; hypothèses H12, H13, H28 ★, H29, H51, H66, H67, H69, H71, H75, H84, H86, H103, H109, H115, H128, H137 ; réponses Q9, Q13, Q21 et Q25.

## Contexte

Des liens vers les notes circulent déjà, sous la forme `notes.html?note=cours/Docker.md` ; le lecteur de notes s'interdit de les casser (constat C13). Demain, une note renommée changera d'adresse, et une note retirée n'en aura plus.

L'hébergeur ne sait pas rediriger d'une adresse à une autre : il sert des fichiers (constat C12). Tout doit donc se faire avec des pages.

**Le 22 décembre 2026, le porteur du projet a tranché H28** (réponse Q13 du [journal](../elicitation/journal.md)) : un ancien lien vers le lecteur conduit d'office à la copie, à une condition, que la copie s'affiche puis aille chercher la note sur GitHub. **L'analyse ne remplit pas cette condition à la lettre** : la page vérifie auprès de GitHub, ne télécharge le texte que s'il a changé, et ne demande rien pendant cinq minutes (H129, H20). L'accord vaut sous cette réserve jusqu'à la réponse à la question 35 du [besoin](../elicitation/besoin.md). Le même jour, sa réponse Q9 a ajouté un cas que cette fiche ne prévoyait pas : l'adresse d'une note qui n'a pas encore sa copie doit, elle aussi, savoir aller chercher la note (H128).

## Décision proposée

| Cas | Ce qui se passe | Scénario |
| --- | --- | --- |
| Ancien lien vers le lecteur, note du périmètre, avec JavaScript | Le lecteur comprend la demande sous ses deux écritures (`?note=` et `?file=`). Il la cherche **d'abord dans le registre des copies**, que le site sert : par son chemin, par les chemins que la note a portés, puis par son nom de fichier, comme le fait aujourd'hui son repli quand un dossier a été déplacé (H103). **Si plusieurs notes portent ce nom, il n'en choisit aucune** : il les propose toutes, et ne conduit nulle part d'office. Sinon il conduit d'office à la copie, en gardant la partie visée (`#partie`) (H28 ★). Il n'interroge GitHub que s'il n'a rien trouvé : un ancien lien arrive à sa copie même quand GitHub ne répond pas | 3 |
| Lien nu vers le lecteur, sans note ni dossier | Rien ne change : le lecteur affiche sa liste. La page d'accueil en porte deux | |
| Ancien lien vers le lecteur, dossier du périmètre | Le lecteur conduit d'office au sommaire (H51) | |
| Ancien lien vers le lecteur, sans JavaScript | La page ne sait pas quelle note était demandée. Elle le dit et donne les liens vers les sommaires (H29) | 3 |
| Ancien lien vers le lecteur, note hors périmètre | Rien ne change : le lecteur affiche la note | |
| Note renommée, ou déplacée à l'intérieur du périmètre | Une **page relais** est laissée à l'ancienne adresse. Elle conduit d'office à la nouvelle, avec ou sans JavaScript, et déclare la nouvelle adresse comme adresse de référence (H12). La note est reconnue par son identifiant | 17 |
| Plusieurs renommages | Chaque ancienne adresse conduit directement à l'adresse du jour ; une page relais est gardée sans limite de durée, sauf si une autre note prend un jour son adresse : la copie de cette note la remplace, et le compte rendu le signale (H66). Entre la publication de cette autre note et la mise à jour des copies, la page relais conduit encore à la note renommée : elle ne vérifie rien. **Accepté le 23 décembre 2026** (réponse Q25) : une adresse n'est pas réservée à la note qui l'a portée, et un favori ancien peut ouvrir une autre note | 17 |
| Dossier renommé | Chaque copie du dossier change d'adresse et laisse une page relais ; l'ancien sommaire aussi (H84). Si le périmètre n'a pas suivi, la mise à jour s'arrête avant d'avoir rien écrit (H72) | 21 |
| Note déplacée hors du périmètre | Elle est traitée comme une note retirée du site : sa copie est supprimée, sans page relais. Les copies qui la citaient sont refaites : leur lien mène à la note sur GitHub (H75) | |
| Copie anglaise d'une note renommée | Son adresse suit celle de la copie française. L'ancienne adresse anglaise conduit à la nouvelle si la traduction existe encore, sinon à la nouvelle adresse française (H67) | |
| Note publique du périmètre restée sans copie | Tant que sa copie manque, parce qu'elle n'a pas pu être mise en forme ou qu'elle a été supprimée (H94), ses pages relais sont enlevées : elles ne mèneraient à rien. Elles reviennent avec la copie, le registre ayant gardé ses anciennes adresses. Un ancien lien vers le lecteur affiche la note dans le lecteur, comme pour une note hors périmètre (H109). C'est aussi le sort d'une note renommée qui ne se met pas en forme : sa copie d'avant n'est pas gardée à l'ancienne adresse, qu'une autre note peut avoir reprise, ni déplacée à la nouvelle, où elle déclarerait l'ancienne (H115) | 14 |
| Deux notes pour un même identifiant | La mise à jour s'arrête et les nomme : elle ne peut plus dire laquelle a été renommée (H86) | |
| Note retirée | L'adresse qu'avait sa copie répond « introuvable ». L'hébergeur sert la **page introuvable** du site, qui donne les liens vers les sommaires et ne cite pas la note (H13). Ses pages relais disparaissent avec elle | 16 |
| Adresse qui n'a jamais existé | La même page introuvable | 10 |
| Adresse de la forme de celle d'une copie, pour une note publique qui n'a pas, ou pas encore, de copie | L'hébergeur sert la page introuvable, avec la réponse « introuvable ». **Avec JavaScript, elle cherche la note** : elle demande à GitHub la liste des fichiers du dépôt public, y trouve le fichier dont le chemin donne cette adresse par la règle de [D02](D02-adresses.md), lit son en-tête et lui applique le garde-fou de publication. Si la note passe, elle conduit au lecteur de notes, qui lit le Markdown sur GitHub et l'affiche, en gardant la partie visée. **Elle lui remet ce qu'elle a vérifié** : le chemin exact, la langue, l'identifiant, le nom de la publication, et le fait que la copie manque. **Il le vérifie de nouveau, sur la publication du moment** : il demande à GitHub où en est le dépôt public, garde la liste remise si c'est la même publication et prend celle du moment sinon ; pas de repli par nom, le même identifiant, la langue, le garde-fou, les conditions de H102 pour une traduction, et pas de retour à l'adresse de la copie. GitHub muet, il n'affiche rien. Sinon, et sans JavaScript, elle reste la page introuvable, sans rien nommer (H128, réponse Q9). Un dessin à en-tête, qui a sa copie comme une note, suit la même règle : le lecteur le trace. Une adresse anglaise n'est cherchée qu'une fois le lot 9 livré (H104) | 10, 16 |
| Adresse à laquelle répond encore la copie d'une note retirée, quand une autre note publique vient de prendre son chemin | L'hébergeur sert l'ancienne copie, pas la page introuvable. Avec JavaScript, la page la masque : le fichier trouvé à ce chemin porte un autre identifiant (H97). Elle ne conduit pas à la nouvelle note, qui reçoit sa copie à la mise à jour suivante ; le lien du bandeau mène au sommaire, qui se corrige et la liste. **C'est la limite de la promesse de la réponse Q9** : une adresse aboutit quand elle est déjà celle de la note | 8 |
| Adresse que deux fichiers donnent | La page introuvable essaie ces fichiers dans l'ordre de leurs chemins, et retient le premier que le garde-fou de publication accepte : c'est la note que la mise à jour a retenue pour cette adresse (H137, réponse Q21). C'est le cas des deux notes de Kunereti, dans les deux langues. L'autre note n'a sur le site ni copie ni adresse : elle se lit sur GitHub, où mènent les liens qui la visent ([D02](D02-adresses.md)). La rédaction d'avant laissait la page introuvable sans choisir, et prévoyait une exception déclarée, que le porteur du projet n'a pas retenue | |

Les textes exacts sont au [croquis 06](../analyse/croquis/06-pages-de-secours.md).

Une page relais est une page HTML d'une ligne : un rafraîchissement immédiat vers la nouvelle adresse, l'adresse de référence, et un lien visible pour le cas où le navigateur ne suivrait pas.

## Options écartées

| Option | Pourquoi |
| --- | --- |
| Garder le lecteur comme seconde adresse des notes du périmètre | Deux adresses pour une note : un moteur de recherche doit choisir, et le cours de l'auteur le déconseille (§ 6.6) |
| Supprimer l'ancienne adresse d'une note renommée, sans page relais | Les liens et les marque-pages casseraient, et le moteur de recherche repartirait de zéro pour cette note |
| Une page d'excuse à l'adresse d'une note retirée | Elle répondrait normalement : le moteur de recherche la garderait, avec le titre d'une note que l'auteur a voulu retirer |
| Une vraie redirection | L'hébergeur n'en fait pas d'une adresse à une autre. La seule qu'il sache faire est celle qui impose HTTPS |
| Une page relais vers le lecteur de notes ou vers GitHub, pour une note sortie du périmètre | Vers le lecteur, elle conduirait à une page qui n'affiche rien sans JavaScript. Vers GitHub, elle ferait quitter le site sans le dire. Le cas est rare : il est traité comme un retrait (H75) |
| Garder les pages relais un an seulement | Un lien dans un message de forum vit plus longtemps, et une page relais ne coûte rien |
| Réserver pour toujours une adresse à la note qui l'a portée, ou faire trancher l'auteur quand une autre note la reprend (proposé par la contre-lecture) | Un lien diffusé ne mènerait jamais à une autre note que celle qu'il visait. Mais la nouvelle note devrait porter une autre adresse que celle de son nom, ou attendre un arbitrage. H66 garde la règle simple, et le compte rendu nomme chaque page relais remplacée pour que l'auteur le voie. **Écarté par la réponse Q25**, le 23 décembre 2026 : le porteur du projet accepte qu'une autre note reprenne l'adresse |
| Entre plusieurs notes de même nom de fichier, prendre la première de la liste, comme le lecteur le fait aujourd'hui (`js/notes-viewer.js`, fonction `resoudre`) | Un ancien lien conduirait d'office à une autre note que celle qu'il visait, sans que rien le dise. Les deux dossiers n'ont pas deux notes de même nom aujourd'hui : la règle ne coûte rien, et vaut pour le jour où il y en aura (contre-lecture de la reprise) |
| Afficher la note dans la page introuvable, sans changer d'adresse, quand la copie manque | L'adresse demandée resterait à l'écran. Mais il faudrait une troisième page qui sache afficher une note, avec sa fiche, sa table des matières et ses liens ; le lecteur de notes le fait déjà, et un sommaire qui se corrige y conduit déjà pour une note sans copie ([croquis 04](../analyse/croquis/04-sommaire.md)). **À confirmer par le porteur du projet** (H128 ; [besoin](../elicitation/besoin.md), question 30) |
| Laisser une adresse sans copie à la page introuvable, comme avant la réponse Q9 | Écarté par cette réponse : une adresse de la forme retenue doit aboutir, que la copie existe ou non |
| Interroger GitHub avant de chercher dans le registre, comme le lecteur le fait aujourd'hui | C'était la première version de cette fiche. Un ancien lien ne serait arrivé nulle part quand GitHub ne répond pas, ou refuse de répondre à une salle de cours qui l'a trop interrogé |

## Conséquences

- Google dit traiter un rafraîchissement immédiat comme une redirection permanente, tout en préférant celle que ferait le serveur ([état des lieux](../etat-des-lieux.md), section 7). L'ancienne adresse peut donc mettre plus de temps à s'effacer.
- Le registre des copies doit pouvoir être lu par une page : c'est un fichier du site ([D05](D05-ne-reecrire-que-ce-qui-change.md)). Il garde, pour chaque copie, les chemins que sa note a portés depuis la mise en service (H103) ; un renommage fait avant n'y est pas.
- Le lecteur de notes et le générateur calculent une adresse avec la même règle ([D02](D02-adresses.md)) : elle est écrite une fois, dans le programme commun ([D03](D03-un-seul-programme-de-mise-en-forme.md)).
- Une note renommée puis retirée ne laisse rien : ni copie, ni page relais.
- La page introuvable sert pour tout le site, pas seulement pour les notes. Elle ne cherche une note que pour une adresse de la forme de celle d'une copie, `/note/`, une langue, des dossiers et un nom en `.html` : pour toute autre adresse, et pour celle d'un sommaire, elle ne demande rien à GitHub.
- **Une adresse de la forme retenue aboutit quand JavaScript fonctionne** (réponse Q9) : à la copie, ou, tant qu'elle manque, à la note dans le lecteur de notes. L'essai T44 de la [recette](../recette.md) le constate pour chaque note publique du dépôt public d'essai, et l'essai T45 essaie seule la décision d'adresse, sans navigateur, sur des adresses écrites à l'avance. **Deux limites** sont dans le tableau : l'adresse où répond encore une autre copie, et l'adresse anglaise avant le lot 9. L'adresse que deux fichiers donnent en était une troisième : depuis la réponse Q21, elle aboutit à la note retenue (H137). Sans JavaScript, une adresse sans copie reste sans texte : rien, sur ce site, ne peut aller chercher une note sans programme.
- La page introuvable et le lecteur de notes ne se renvoient pas le visiteur. Le lecteur ne conduit à une copie que si le registre la connaît ; quand il vient de la page introuvable, il affiche la note lui-même, même si le registre annonce une copie que l'hébergeur ne sert pas encore. La page introuvable prend la place de sa propre entrée dans l'historique du navigateur : le bouton de retour ramène d'où le visiteur venait, pas à la recherche. Ce que la page a remis au lecteur vaut pour la publication qu'elle nomme : tant que le dépôt public y est, l'adresse du lecteur, rechargée, gardée en favori ou retrouvée par le bouton de retour, fait afficher la note par le lecteur, qui la vérifie de nouveau. Quand il a changé de publication, le lecteur ne rend la main au registre que pour l'identifiant remis : il conduit à sa copie si le registre le connaît, et affiche sinon la note lui-même, sans jamais suivre un nom. La rédaction d'avant en faisait alors une demande ordinaire : un registre en retard pouvait la conduire, par le nom, à la copie d'une autre note (dixième contre-lecture).
- Le trajet entier se compte en deux sortes de demandes, que la recette compte à part. Des questions que GitHub compte : deux au plus pour la page introuvable, comme une vérification, puis une pour le lecteur, qui demande où en est le dépôt public, et une de plus s'il a changé de publication : trois sur le trajet quand rien ne bouge. Cette question du lecteur est posée à chaque ouverture d'une telle adresse, même si la précédente a moins de cinq minutes : c'est la seconde exception au délai de H20, soumise à la question 30 du [besoin](../elicitation/besoin.md). Des lectures de fichiers, qu'il ne compte pas : l'en-tête par la page, le texte par le lecteur, et le double pour une traduction, dont la note française est lue aussi. La recherche n'a lieu que pour une adresse sans fichier : un robot qui exécute JavaScript et suit des adresses fausses en pose autant ; la réponse reste « introuvable », et aucune de ces adresses n'est dans le plan du site.

## Ce qui la ferait changer

- La réponse à H28 ★ est venue le 22 décembre 2026 : un ancien lien conduit d'office à la copie, sous la réserve que la question 35 du [besoin](../elicitation/besoin.md) expose. Dans l'autre sens, la page du lecteur aurait déclaré l'adresse de la copie comme adresse de référence, sans déplacer le visiteur.
- La réponse à la question 30 du [besoin](../elicitation/besoin.md) : si la note doit s'afficher à l'adresse demandée, la page introuvable apprend à afficher une note ; si la règle doit s'en tenir au périmètre, elle doit pouvoir le lire.
- Un changement d'hébergeur : de vraies redirections remplaceraient les pages relais.
