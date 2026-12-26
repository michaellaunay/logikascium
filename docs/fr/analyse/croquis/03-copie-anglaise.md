---
titre: "CF Croquis 03 : copie froide anglaise"
type: croquis
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-26
metadata_verifiees: false
---
# Croquis 03 : une copie froide anglaise

![Croquis de la copie froide anglaise du cours « Docker »](03-copie-anglaise.svg)

Source du dessin : [03-copie-anglaise.excalidraw.md](03-copie-anglaise.excalidraw.md). L'image est refaite par `make croquis`.

## Ce que montre l'écran

La copie froide anglaise du cours « Docker », à l'adresse `/note/en/cours/docker.html`, telle que Sarah la lit à son arrivée (scénario 9). Elle n'existe que parce que la note a une traduction (réponse Q5).

Elle porte deux mentions, l'une sous l'autre, qui ne disent pas la même chose :

- le **bandeau de copie** dit que la page est une copie, de quand, et où est sa source ;
- l'**avis de traduction** dit que le texte est une traduction automatique, et où est la note qui fait foi ; il dira aussi que son auteur l'a relue, une fois confirmé par quoi une relecture s'atteste (réponses Q6 et Q12, hypothèse H132).

## Zones

| N° | Zone | Texte exact | Ce qui se passe |
| --- | --- | --- | --- |
| 1 | En-tête du site | "Home", "Services", "Notes", "Contact". À droite, « Français » | « Français » mène à la copie froide française de la même note. "Notes" mène au sommaire général anglais, `/note/en/` |
| 2 | Bandeau de copie | "**Copy made on 20 December 2026.** It may be out of date. The source of this note is in my GitHub repository: `https://github.com/michaellaunay/NotesPubliques/blob/master/locale/en/cours/Docker.md`." | L'adresse est un lien, qui mène à la traduction, dans le dépôt public : c'est elle que le bandeau appelle sa source. Le début est celui de la rédaction courte, retenue le 23 décembre 2026 (réponse Q23, hypothèse H138) ; la phrase traduit celle que le porteur du projet a donnée le 26, et il a accepté cette traduction le même jour (réponses Q39 et Q41, hypothèse H145). Avec JavaScript, le texte change comme au [croquis 02](02-bandeau.md) |
| 3 | Avis de traduction | "**Machine translation, not reviewed.** The French original is the reference." | Les mots "French original" mènent à la copie froide française (scénario 9, étape 9). L'avis reste quand le bandeau change. Quand l'en-tête de la traduction déclare `metadata_verifiees: true`, les premiers mots deviennent "**Machine translation.**", sans "not reviewed" ; ils ne deviennent "**Machine translation, reviewed by the author.**" qu'une fois confirmé que c'est ainsi que l'auteur atteste une relecture (réponse Q12, hypothèse H132, question 34 du [besoin](../../elicitation/besoin.md)). Une traduction qui déclare `true` et qui inclut une traduction qui ne le déclare pas s'en tient à "**Machine translation.**", que la convention soit confirmée ou non (dixième contre-lecture). Aucune des 160 traductions publiques ne le déclare le 19 décembre 2026 |
| 4 | Avis de traduction, quand la traduction est en retard | "**Machine translation, not reviewed.** The French original is the reference. The French note has changed since this translation was made." | La troisième phrase est écrite par la mise à jour des copies, qui compare l'empreinte que la traduction a retenue à celle de sa note source (scénario 11). Avec JavaScript, la page ne s'en tient à ce que dit la copie que si ni la traduction ni la note française n'ont changé depuis. Dès que l'une a changé, elle lit l'en-tête de la traduction du jour et la note française, refait le calcul du traducteur automatique, et ajoute la phrase ou la retire : une mise à jour qui a échoué ne laisse pas une traduction en retard se dire à jour, et une traduction refaite ne garde pas sa phrase de retard (hypothèse H83). La phrase disparaît quand la traduction est refaite : avec JavaScript, dès que la nouvelle traduction est publiée ; sans JavaScript, à la mise à jour des copies qui suit |
| 5 | Fiche de la note | Le résumé traduit, puis "Type", "Status", "Level", "Language", "Created", "Modified", les thèmes, "Author:", "Licence:" | Les libellés sont en anglais. Les valeurs sont celles que porte la traduction : « cours », « actif », « intermediaire » restent en français, parce que le traducteur automatique ne traduit que le titre et le résumé (hypothèse H56). Les dates sont écrites en clair, à l'anglaise (hypothèse H79) |
| 6 | Lien vers une note sans traduction | « Les namespaces Linux », suivi de "(in French)" | Le lien mène à la copie froide française (scénario 10). Son texte est celui que porte la traduction. La page française ainsi atteinte ne porte aucune mention en anglais : le visiteur a été prévenu avant de cliquer (hypothèse H88) |
| 7 | Pied de page | "Copy made on 20 December 2026 · Note on GitHub · Courses index · Licence CC BY-SA 4.0" | "Courses index" mène au sommaire anglais des cours. Avec JavaScript, après un remplacement, "Copy made on 20 December 2026" en est retiré, comme en français (hypothèse H130) ; sur une copie trouvée identique, il y reste, comme dans le bandeau (hypothèse H146) |

Le fil d'Ariane, "Notes > Courses > Docker", suit la règle du [croquis 01](01-copie-froide.md) : chaque niveau mène au sommaire anglais de ce niveau.

## Les autres libellés, en anglais

| En français | En anglais |
| --- | --- |
| « Table des matières » | "Contents" (hypothèse H90) |
| « **Diagramme** : son tracé demande JavaScript. En voici le texte. » | "**Diagram**: drawing it requires JavaScript. Here is its text." |
| « (dessin, 4,1 Mo) » | "(drawing, 4.1 MB)" |
| Info-bulle « note non publiée » | "unpublished note" |
| « (image introuvable) », « (dessin introuvable : nom) », « Dessin illisible : », « (note non publiée : nom) » | "(image not found)", "(drawing not found: name)", "Unreadable drawing:", "(unpublished note: name)" |
| « Vérifiée le », « Support », « Source : » | "Checked", "Medium", "Source:" |

## Ce qui n'existe pas en anglais

- Une note sans traduction n'a pas de copie anglaise, et sa copie française ne porte pas de lien « English » (scénario 10, étape 2).
- Une traduction dont l'en-tête ne se lit pas n'a pas de copie non plus : dans le doute, elle est écartée (scénario 22). Il en va de même d'une traduction qui ne désigne pas la note française de son chemin, ou qui ne déclare pas la langue de son dossier (hypothèse H102).
- Une copie anglaise ne survit pas à sa note française : avec JavaScript, elle est masquée dès que la note française n'est plus publique, sous le texte 5 du [croquis 02](02-bandeau.md) ; sans JavaScript, elle disparaît à la mise à jour des copies qui suit (hypothèse H110). Un retrait établi l'emporte sur une lecture qui échoue : la copie est masquée même si l'autre fichier de la paire ne se lit pas.
- Une adresse anglaise tapée à la main pour une note sans traduction mène à la page introuvable ([croquis 06](06-pages-de-secours.md)).
- La page ne retient pas la langue du visiteur : sur une copie, la langue est celle de l'adresse (hypothèse H57).

## Scénarios

9 (étapes 4 à 9), 10 (étapes 1 et 2), 11 (toutes), 18 (étapes 5, 6 et 8), 22 (étape 7).
