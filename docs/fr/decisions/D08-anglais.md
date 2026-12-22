---
titre: "CF Décision D08 : l'anglais"
type: decision
numero: 8
statut_decision: proposee
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-22
metadata_verifiees: false
---
# D08 : l'anglais

**Statut** : proposée. **Fonde** : scénarios 8, 9, 10, 11, 16, 18, 22 ; hypothèses H33 à H38, H35 ★, H56 à H59, H67, H68, H69, H83, H88, H93, H102, H104, H109, H110, H115, H121, H124 ; réponses Q5 et Q6.

## Contexte

Les traductions sont en cours. Elles sont produites par un modèle de langage, rangées dans le dépôt public sous `locale/en/`, au même chemin et sous le même nom de fichier que leur note source, et ne se corrigent pas à la main (constats C5 et C6). Le 6 décembre 2026, aucune note du périmètre n'est traduite (constat C7). C'est encore vrai le 17 : les dix traductions publiques sont toutes dans un autre dossier. **Si rien ne change d'ici là, le site n'aura aucune page anglaise au premier jour.** Mais la chaîne de publication peut en produire une à tout moment : l'ordre des lots en tient compte (H104).

## Décision proposée

**Une traduction publiée donne une copie anglaise ; pas de traduction, pas de page anglaise. Les deux langues se désignent l'une l'autre, et l'anglais dit toujours ce qu'il vaut.**

| Règle | Détail |
| --- | --- |
| Ce qui existe en anglais | Une copie par traduction publiée, à la même adresse que la copie française sous `/note/en/`. Un sommaire par dossier qui a au moins une traduction. Un sommaire général dès qu'il y a une traduction (H33) |
| Le garde-fou de publication | Appliqué à la traduction **et** à sa note source. Une traduction dont la note source n'est pas publique est une fuite : alerte ([D12](D12-ce-que-le-generateur-lit-et-ecrit.md)). Une traduction dont l'en-tête ne se lit pas est écartée, et le compte rendu la nomme (scénario 22). La note source est celle du même chemin : elle doit porter l'identifiant que la traduction désigne comme celui de sa source. Sinon la traduction est écartée de la même façon (H102). Il en va de même d'une traduction qui ne déclare pas la langue de son dossier, `en` sous `locale/en/` : les dix traductions publiques la déclarent toutes |
| Avis de traduction | "**Machine translation, not reviewed.** The French original is the reference." Les mots "French original" mènent à la copie française (H38, sur le modèle de la réponse Q6). Tant que la note française, publique, n'a pas de copie, ils mènent à elle sur GitHub (H109) |
| Traduction en retard | L'en-tête d'une traduction retient l'empreinte de la note française dont elle a été tirée, calculée par le traducteur automatique. Le générateur refait ce calcul sur la note française du jour. Si les deux diffèrent, l'avis reçoit une troisième phrase : "The French note has changed since this translation was made." (H36). Le compte rendu compte ces traductions (H61). La copie garde le résultat, avec les empreintes que GitHub donne ce jour-là de la traduction et de la note française. Avec JavaScript, la page refait le calcul dès que l'une des deux a changé : elle ajoute la phrase, ou la retire, sans attendre la mise à jour des copies (H83) |
| Note française retirée, vue du navigateur | Avec JavaScript, une copie anglaise vérifie aussi sa note française. Si elle n'est plus dans une liste fraîche des fichiers du dépôt public, n'est plus déclarée publique, ou porte un autre identifiant que celui que la traduction désigne, la copie anglaise est masquée comme la copie d'une note retirée, sans attendre la mise à jour des copies (H110, [croquis 02](../analyse/croquis/02-bandeau.md), texte 5). Il en va de même quand la traduction ne déclare plus la langue de son dossier : la page applique les conditions de H102, toutes. Un sommaire anglais enlève de même la ligne d'une traduction dont la note française ne passe plus le garde-fou, ou qui ne remplit plus ces conditions |
| Liens d'une copie anglaise | Vers une note traduite : sa copie anglaise. Vers une note non traduite : sa copie française, avec la mention "(in French)" (réponse Q5). Vers une note hors périmètre : GitHub, avec la même mention si elle n'y est qu'en français (H58) |
| D'une langue à l'autre | Chaque copie porte un lien vers son autre langue quand elle existe, et la déclare aux moteurs de recherche. La déclaration est complète et réciproque : les deux copies d'une paire portent les trois mêmes lignes, une par langue et une qui désigne la copie française par défaut (H34). Une copie sans autre langue n'en déclare aucune : pas d'adresse anglaise qui n'existe pas. Il en va de même, le temps que la copie française revienne, d'une copie anglaise dont la note française est publique mais n'a pas de copie : ni lien, ni déclaration vers la copie française, qui n'existe pas ; le lien de l'avis vers la note française sur GitHub, lui, reste, comme la réponse Q6 le demande (H109). **Une copie gardée faute de pouvoir être refaite suit la même règle** : elle n'est gardée que si ce qu'elle déclare de son autre langue est encore vrai. Une copie française dont la traduction vient d'être retirée, et qui ne se met pas en forme, n'est donc pas gardée : elle annoncerait une page anglaise qui n'existe plus (H115). **Les deux langues d'une note se décident ensemble** (H121). Si les deux mises en forme échouent et que les deux copies se désignent, les deux sont gardées. Si une traduction arrive sans pouvoir être mise en forme, la copie française, qui ne désignait aucune copie anglaise, est gardée seule. Si l'une des deux ne peut plus être gardée, l'autre, qui la désigne, ne l'est pas non plus, et le compte rendu dit pour chacune ce qui a manqué. Une copie dont le lien et les déclarations ne désignent pas la même copie n'est jamais gardée : elle ne dit pas une seule chose de son autre langue. Une paire dont la note a été renommée ne l'est pas davantage, ses deux copies ayant quitté leur adresse. Quand la copie anglaise est gardée et la copie française refaite, il dit que l'avis de traduction de la copie anglaise est celui du jour où elle a été faite (scénario 11) |
| Pas de changement d'office | Une copie ne renvoie jamais un visiteur vers une autre langue d'après son navigateur ; sa langue est celle de son adresse (H37, H57). La page d'accueil, elle, suit déjà la langue que demande le navigateur : ce projet n'y change rien |
| En changeant de langue | On arrive en haut de l'autre copie : une traduction ne garde pas les titres de parties (H59) |
| Copie française sans traduction | Elle ne porte aucune mention en anglais (H88) : le visiteur anglophone a été prévenu par le lien qui l'y a conduit |
| Adresse anglaise après un renommage | Elle suit celle de la copie française. L'ancienne adresse anglaise conduit à la nouvelle si la traduction existe encore, sinon à la nouvelle adresse française (H67) |
| Fiche de la note | Libellés en anglais ; valeurs telles que la traduction les porte (H56) |
| Ce qu'une traduction inclut | Un dessin : tel quel, avec ses textes français. Une note, selon trois cas (H93). Publique et sans traduction : son texte français. Traduite, et sa traduction remplit les conditions de H102 : cette traduction. Traduite par un fichier que H102 écarte, ou sa note française n'est plus publique : elle est traitée comme une note qui n'est pas publique, son texte n'est montré dans aucune langue, et une copie anglaise qui l'incluait n'est pas gardée le jour où elle ne peut pas être refaite (H94). Le choix se refait à chaque mise à jour, et, avec JavaScript, à chaque vérification : une traduction qui arrive remplace le texte français sans attendre la mise à jour des copies, et un retrait établi est appliqué même si la note ne se lit plus ou ne se met plus en forme (H124). **Le choix se refait aussi avant de garder une copie** : une copie anglaise qui montre le texte français d'une note, pour laquelle arrive une traduction que H102 écarte, n'est pas gardée, bien que tous les fichiers dont elle a été faite soient encore publics (H94) ; dans le navigateur, ce passage français est retiré dès que l'en-tête de la traduction arrivée est lu. La version d'avant la huitième contre-lecture ne regardait que les fichiers dont la copie avait été faite, et la traduction arrivée n'en est pas un. Aucune note du périmètre n'en inclut une autre aujourd'hui |
| Sommaire anglais | Ne liste que les notes traduites. Dit combien : "1 of 91 courses is available in English." Renvoie au sommaire français : "See all courses, in French" |
| Lecteur de notes | Apprend à lire `locale/en/` et à écrire ses libellés en anglais (H35 ★) |
| Pages écrites à la main | Page d'accueil, page introuvable, lecteur de notes : elles lisent le registre des copies pour savoir ce qui existe en anglais ; sans JavaScript, leur texte anglais renvoie au français et le dit (H68, H69) |

Les textes exacts sont aux [croquis 03](../analyse/croquis/03-copie-anglaise.md) et [04](../analyse/croquis/04-sommaire.md).

## Options écartées

| Option | Pourquoi |
| --- | --- |
| Donner à chaque note française une page anglaise, vide ou renvoyant au français | Écarté par la réponse Q5. Des pages anglaises sans texte anglais nuiraient aux vraies |
| Traduire les libellés mais afficher le texte français sous une adresse anglaise | Un moteur de recherche y lirait une page anglaise écrite en français |
| Tirer le nom de l'adresse anglaise du titre traduit | Le titre est retraduit à chaque fois : l'adresse changerait avec lui (H10) |
| Laisser le lecteur de notes en français sur les copies anglaises | Après une vérification, le bandeau d'une page anglaise passerait au français ; après un remplacement, la page afficherait la note française. H35 ★ existe pour cela |
| Changer de langue d'office selon le navigateur | Un robot ne lirait jamais que l'une des deux langues |

## Conséquences

- **Deux mentions sur une copie anglaise**, l'une sous l'autre. Leurs textes ont été écrits pour ne pas se contredire : le bandeau anglais ne dit ni « original » ni « reference », deux mots que prend l'avis de traduction.
- Le lecteur de notes devient bilingue : c'est un travail que le brief ne demande pas en toutes lettres (H35 ★).
- Tant qu'il y a plus de français que d'anglais, une copie anglaise contient des liens vers le français. C'est assumé par le brief, et chaque lien le dit.
- L'avis de traduction est écrit par la mise à jour des copies, et corrigé par la page quand JavaScript fonctionne (H83). Tant que ni la traduction ni la note française n'ont changé, la page s'en tient à ce que dit la copie : aucune question de plus à GitHub. Dès que l'une des deux a changé, elle lit dans l'en-tête de la traduction du jour l'empreinte de la note dont elle a été tirée, lit la note française dans la même publication et refait le calcul du traducteur automatique : une lecture de plus, qui n'est pas une question comptée. Si elle n'y parvient pas, elle ne remplace rien : la copie reste entière, avis compris, et le bandeau ne dit pas « à jour » : il dit que la vérification n'a pas abouti.
- **La première version s'en tenait à l'empreinte que GitHub donne d'un fichier.** Elle ne savait pas voir qu'une note française revenue à son texte d'avant n'est plus en avance sur sa traduction : l'avis de retard, une fois posé, ne serait jamais reparti (contre-lecture du 17 décembre 2026).
- **Ce calcul est une dépendance envers le coffre** : le générateur et la page doivent calculer l'empreinte d'une note source exactement comme le traducteur automatique. Sa définition a été relevée le 17 décembre 2026 dans l'outillage du coffre (`scripts/osia/traduction.py`) : les 32 premiers caractères, en hexadécimal, de l'empreinte SHA-256 du fichier français entier, en-tête compris, lu en UTF-8, fins de ligne ramenées à une seule forme. Elle se vérifie sur les dix traductions publiques. Ce n'est pas l'empreinte que GitHub donne du même fichier. Si le coffre change ce calcul, toutes les copies anglaises se diront en retard : la recette le teste, et le lot 9 le revérifie ([mise en place](../mise-en-place.md)).
- **Pas de copie anglaise en ligne sans ce qui la vérifie** (H104). Le constat se fait le jour de la mise en service, sur ce que la première mise à jour trouve dans le dépôt public. Si une note du périmètre est traduite ce jour-là, le lot 9 entier est livré avant le lot 8. S'il ne l'est pas, la mise en service se fait en français seulement : le générateur ne lit pas encore `locale/en/`, et le compte rendu dit combien de traductions attendent. La version du 17 décembre arrêtait le constat à la fin du lot 7 et laissait le lecteur bilingue « suivre » : une copie anglaise aurait pu être en ligne sans vérification ni remplacement. Voir les [lots](../lots.md).
- Une traduction dont la note source disparaît est supprimée par la chaîne de publication (constat C6) : sa copie devient orpheline et disparaît à son tour (scénario 16).

## Ce qui la ferait changer

- La réponse à H35 ★. Sans lecteur bilingue, une copie anglaise ne ferait ni vérification ni remplacement : elle resterait une copie datée, avec JavaScript comme sans. H104 et H110 seraient à relire : il n'y aurait plus rien à attendre avant de mettre une copie anglaise en ligne, ni rien pour la masquer avant la mise à jour suivante.
- L'arrivée de traductions relues : l'avis de traduction devrait distinguer les deux cas, ce que l'en-tête des traductions permet déjà.
- Un traducteur automatique qui rangerait une traduction ailleurs qu'au chemin de sa note source : H102 tomberait, et l'adresse anglaise ne pourrait plus suivre l'adresse française (H10).
