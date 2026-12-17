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
date_modification: 2026-12-16
metadata_verifiees: false
---
# D08 : l'anglais

**Statut** : proposée. **Fonde** : scénarios 9, 10, 11, 16, 18, 22 ; hypothèses H33 à H38, H35 ★, H56 à H59, H67, H68, H69, H83, H88, H93 ; réponses Q5 et Q6.

## Contexte

Les traductions sont en cours. Elles sont produites par un modèle de langage, rangées dans le dépôt public sous `locale/en/`, au même chemin et sous le même nom de fichier que leur note source, et ne se corrigent pas à la main (constats C5 et C6). Le 6 décembre 2026, aucune note du périmètre n'est traduite (constat C7) : **au premier jour, le site n'aura aucune page anglaise.**

## Décision proposée

**Une traduction publiée donne une copie anglaise ; pas de traduction, pas de page anglaise. Les deux langues se désignent l'une l'autre, et l'anglais dit toujours ce qu'il vaut.**

| Règle | Détail |
| --- | --- |
| Ce qui existe en anglais | Une copie par traduction publiée, à la même adresse que la copie française sous `/note/en/`. Un sommaire par dossier qui a au moins une traduction. Un sommaire général dès qu'il y a une traduction (H33) |
| Le garde-fou de publication | Appliqué à la traduction **et** à sa note source. Une traduction dont la note source n'est pas publique est une fuite : alerte ([D12](D12-ce-que-le-generateur-lit-et-ecrit.md)). Une traduction dont l'en-tête ne se lit pas est écartée, et le compte rendu la nomme (scénario 22) |
| Avis de traduction | "**Machine translation, not reviewed.** The French original is the reference." Les mots "French original" mènent à la copie française (H38, sur le modèle de la réponse Q6) |
| Traduction en retard | Le générateur compare l'empreinte que la traduction a retenue à celle de sa note source. Si elles diffèrent, l'avis reçoit une troisième phrase : "The French note has changed since this translation was made." (H36). Le compte rendu compte ces traductions (H61). Avec JavaScript, la page fait elle-même la comparaison et ajoute la phrase sans attendre la mise à jour des copies (H83) |
| Liens d'une copie anglaise | Vers une note traduite : sa copie anglaise. Vers une note non traduite : sa copie française, avec la mention "(in French)" (réponse Q5). Vers une note hors périmètre : GitHub, avec la même mention si elle n'y est qu'en français (H58) |
| D'une langue à l'autre | Chaque copie porte un lien vers son autre langue quand elle existe, et la déclare aux moteurs de recherche. La déclaration est réciproque ; la copie française est désignée par défaut (H34) |
| Pas de changement d'office | Une copie ne renvoie jamais un visiteur vers une autre langue d'après son navigateur ; sa langue est celle de son adresse (H37, H57). La page d'accueil, elle, suit déjà la langue que demande le navigateur : ce projet n'y change rien |
| En changeant de langue | On arrive en haut de l'autre copie : une traduction ne garde pas les titres de parties (H59) |
| Copie française sans traduction | Elle ne porte aucune mention en anglais (H88) : le visiteur anglophone a été prévenu par le lien qui l'y a conduit |
| Adresse anglaise après un renommage | Elle suit celle de la copie française. L'ancienne adresse anglaise conduit à la nouvelle si la traduction existe encore, sinon à la nouvelle adresse française (H67) |
| Fiche de la note | Libellés en anglais ; valeurs telles que la traduction les porte (H56) |
| Ce qu'une traduction inclut | Un dessin : tel quel, avec ses textes français. Une note : sa traduction si elle en a une, sinon son texte français (H93). Aucune note du périmètre n'en inclut une autre aujourd'hui |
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
- L'avis de traduction est écrit par la mise à jour des copies, et complété par la page quand JavaScript fonctionne (H83). Tant que la traduction n'a pas changé, la page compare l'empreinte de la note française que la copie a retenue à celle du dépôt public : aucune question de plus à GitHub. Après un remplacement, elle lit dans l'en-tête de la traduction du jour l'empreinte de la note dont elle a été tirée, lit la note française et refait le calcul du traducteur automatique : une lecture de plus.
- **Ce calcul est une dépendance envers le coffre** : le générateur et la page doivent calculer l'empreinte d'une note source exactement comme le traducteur automatique. Sa définition est à reprendre du coffre au lot 9 ([mise en place](../mise-en-place.md)).
- Une traduction dont la note source disparaît est supprimée par la chaîne de publication (constat C6) : sa copie devient orpheline et disparaît à son tour (scénario 16).

## Ce qui la ferait changer

- La réponse à H35 ★. Sans lecteur bilingue, une copie anglaise ne ferait ni vérification ni remplacement : elle resterait une copie datée, avec JavaScript comme sans.
- L'arrivée de traductions relues : l'avis de traduction devrait distinguer les deux cas, ce que l'en-tête des traductions permet déjà.
