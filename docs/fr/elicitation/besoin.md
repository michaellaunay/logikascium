---
titre: "Copies froides des notes : besoin"
type: besoin
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-17
metadata_verifiees: false
---
# Besoin

Ce fichier reformule le [brief](../brief.md) à partir du [journal](journal.md). Chaque ligne du besoin renvoie à l'entrée qui la fonde (Q = question posée, C = constat lu dans l'existant). Aucune solution n'y est décrite.

Deux parties vont plus loin que le journal, et le disent : les critères de réussite, qui sont une proposition de l'agent, et les questions ouvertes, que l'élicitation n'a pas posées. La contre-lecture l'a relevé : la première version de ce fichier prétendait ne rien contenir d'autre que le journal.

## Le besoin en dix lignes

1. Michaël publie ses notes ; sur son site, elles ne se lisent aujourd'hui que si le navigateur du visiteur exécute JavaScript, et les moteurs de recherche ne les proposent pas (brief, C9, C10, C11).
2. Pour les notes de ses cours et de ses projets, il veut qu'une page du site donne le texte de la note à lire à n'importe quel visiteur, et à n'importe quel robot de moteur de recherche (brief).
3. Cette page est une copie faite à l'avance : elle peut être en retard sur la note que l'auteur tient à jour sur GitHub (brief).
4. Elle doit donc dire ce qu'elle est, à la personne qui la lit comme au moteur qui l'enregistre : une copie, sa date, et l'endroit où se trouve l'original (brief, Q4).
5. Dans les résultats d'un moteur de recherche, le titre et l'extrait restent ceux de la note : la mention de copie se lit dans la page, pas dans les résultats (Q4).
6. Quand son navigateur le permet, le visiteur lit d'office la note du jour, à la même adresse, sans rien avoir à demander (Q3).
7. Les copies se refont quand l'auteur publie, sans geste supplémentaire de sa part (Q1).
8. Une note retirée du domaine public perd sa copie à la mise à jour suivante ; que son texte reste dans l'historique du site est accepté (Q2).
9. Une note traduite en anglais a aussi sa copie anglaise, reliée à l'affichage anglais du site. L'anglais ne montre que ce qui est traduit ; un lien vers une note qui ne l'est pas mène à la note française, et le dit (brief, Q5).
10. Une traduction dit qu'elle est automatique et non relue, et renvoie à la note française, qui fait foi (C6, Q6).

## Acteurs

| Acteur | Nature | Ce qu'il attend |
| --- | --- | --- |
| Auteur | Humain (Michaël) | Que ses cours et ses projets soient trouvés et lus, sans tâche de plus quand il publie, et sans qu'une copie passe pour l'original |
| Visiteur sans JavaScript | Humain | Lire la note, passer d'une note à l'autre, savoir que c'est une copie et de quand elle date |
| Visiteur avec JavaScript | Humain | Lire la note du jour, sans avoir à se demander si la page est à jour |
| Visiteur anglophone | Humain | Lire en anglais ce qui est traduit, savoir ce que vaut la traduction, retrouver la note française |
| Robot d'un moteur de recherche | Automatique | Un texte lisible sans exécuter de programme, une seule adresse par note, de quoi situer la page par rapport à son original et à sa version dans l'autre langue |
| Chaîne de publication | Automatique (existante) | Elle continue de construire le dépôt public. Une chose change pour elle : la mise à jour des copies vient après, dans la même commande (Q1) |
| Traducteur automatique | Automatique (existant) | Rien de neuf pour lui : il continue de produire les traductions dans le dépôt public |
| GitHub | Service extérieur | Rien : il sert l'original, et il peut ne pas répondre |
| Hébergeur du site | Service extérieur | Rien : il sert des fichiers, sans programme et sans redirection (C12) |

## À quoi l'on saura que c'est réussi

Le brief ne le dit pas, et la question n'a pas été posée. Les critères ci-dessous sont une proposition (hypothèse H44).

- Les 150 notes des deux dossiers se lisent en entier dans un navigateur où JavaScript est coupé.
- Chacune a une adresse, et une seule, que le site présente aux moteurs de recherche.
- Sur chaque copie, sans JavaScript, on lit que c'est une copie, de quelle date, et où est l'original.
- Après `make publier POUSSER=1`, aucune copie n'est en retard sur le dépôt public, et l'auteur n'a rien eu à faire d'autre.
- Une note retirée n'a plus de copie sur le site après la mise à jour suivante.
- Une note traduite a sa copie anglaise ; une note non traduite n'en a pas.
- Un mois puis trois mois après la mise en service, un moteur de recherche propose l'adresse du site pour le titre de notes choisies d'avance (hypothèse H92).

Le dernier critère ne dépend pas que du site : un moteur de recherche décide seul de ce qu'il retient. On peut le rendre possible, pas le garantir.

## Hors périmètre, et pourquoi

| Ce qui est laissé de côté | Pourquoi |
| --- | --- |
| Les notes des autres dossiers publics (`informatique`, `Idées et concepts`, `meetup`, `réflexions`, `sciences`, `Livres de cours`…) | Le brief ne nomme que `cours` et `projets`. Ces notes restent lisibles dans le lecteur de notes, comme aujourd'hui |
| Rendre la page d'accueil lisible sans JavaScript | Le brief parle des notes. La page d'accueil a pourtant le même défaut : ses textes sont posés par un programme. L'analyse n'y touche que pour ses liens vers les notes et pour le message qu'elle affiche sans JavaScript (hypothèses H30 et H71) |
| La relecture ou la correction des traductions | Elles sont automatiques et ne se corrigent pas à la main (C6). On dit ce qu'elles sont, on ne les améliore pas ici |
| Le coffre privé | Rien de ce projet ne lit autre chose que ce qui est déjà public |
| Un moteur de recherche propre au site, des statistiques de visite | Pas demandés |
| Un changement d'hébergeur | Pas demandé. Les limites de l'hébergeur actuel sont prises comme des contraintes (C12) |
| Effacer une note retirée de l'historique du site | Écarté par la réponse Q2 |

## Questions ouvertes

Elles sont classées de la plus structurante à la moins structurante. Chacune a une réponse par défaut dans [hypotheses.md](hypotheses.md) : l'analyse a donc pu continuer, mais ces réponses ne sont pas les vôtres. Les huit premières sont celles que le fichier des hypothèses marque d'une étoile : tant qu'elles ne sont pas tranchées, une partie de l'analyse peut tomber.

1. **Les brouillons.** 57 notes ont le statut « brouillon » : 56 des 59 notes de `projets/`, et un cours. Les copier, c'est aussi les proposer aux moteurs de recherche. Est-ce voulu ? (H01)
2. **Les diagrammes sans JavaScript.** Près d'un millier de diagrammes ne se dessinent que dans le navigateur. Sans JavaScript, accepte-t-on de les lire sous forme de texte ? (H04)
3. **La forme des adresses.** Une adresse donnée à un moteur de recherche se change mal. Celle qui est proposée vous convient-elle ? (H09)
4. **Le bandeau après le remplacement.** Quand la page affiche la note du jour, elle n'est plus une copie. Que doit dire le bandeau ? (H15)
5. **Une note retirée ou renommée, vue avec JavaScript.** Quand l'original a quitté sa place, la page masque le texte de la copie : c'est donner raison à la réponse Q3 contre la réponse Q2, au prix de masquer aussi une note seulement renommée. Est-ce le bon côté ? (H16)
6. **Écrire sur le site sans relecture.** La mise à jour des copies écrit directement sur la branche que l'hébergeur sert. C'est ce que demande la réponse Q1, et c'est un écart à votre méthode, qui interdit d'écrire sur la branche principale sans relecture. L'acceptez-vous pour les copies ? (H26)
7. **Le lecteur de notes.** Un lien déjà diffusé vers le lecteur doit-il conduire d'office à la nouvelle adresse de la note ? (H28)
8. **L'anglais dans le lecteur.** Pour qu'une copie anglaise se remplace par la traduction du jour, le lecteur doit savoir lire les traductions et parler anglais. Ce travail est-il bien dans le périmètre ? (H35)
9. **Une note sensible retirée.** La réponse Q2 accepte que le texte d'une copie retirée reste dans l'historique du site. Faut-il prévoir, pour le jour où ce ne serait pas acceptable, une façon de l'en effacer ? (H87)
10. **Les robots des assistants.** Les robots qui lisent le site pour alimenter des assistants doivent-ils être reçus comme ceux des moteurs de recherche ? (H40)
11. **Le plus long des cours.** Une copie dépasse ce qu'un robot lit d'une page. Faut-il découper ce cours, ou accepter que sa fin ne soit pas lue ? (H08)
12. **Les corrections du lecteur de notes.** L'analyse propose neuf corrections qui changent ce que le lecteur affiche aujourd'hui, pour toutes les notes : liens retrouvés, dates en clair, code en couleurs, note sans en-tête refusée, dessins nettoyés, table des matières renommée, garde-fou étendu aux dessins, liens vers une partie de la même note, lien vers une image. Aucune n'est dans le brief. Les voulez-vous ? (H47, H78, H79, H81, H90, H98, H99, H100)
13. **L'outil de l'hébergeur.** Le site peut demander à être servi tel quel, sans l'outil qui transforme aujourd'hui ses fichiers. Une page que rien ne lie au site disparaîtrait. Le voulez-vous ? (H91)
14. **Le retrait d'abord.** Une copie qui montre le texte d'une note retirée, et que la mise à jour ne parvient pas à refaire, est supprimée au lieu d'être gardée. Elle manque alors jusqu'à la mise à jour suivante. D'accord ? (H94)
15. **Les deux notes qui recevraient la même adresse.** Renommer l'une d'elles dans le coffre, ou déclarer une exception dans le réglage du site ? (H11)
16. **L'anglais avant la mise en service.** Si une note du périmètre est traduite avant que le site soit prêt, l'anglais doit-il être en ligne dès le premier jour ? (H104)
17. **Le texte du bandeau.** La contre-lecture en propose une rédaction plus courte : laquelle retenir ? ([croquis 02](../analyse/croquis/02-bandeau.md))
18. **La liste publiée par la chaîne.** La contre-lecture recommande que la chaîne de publication publie elle-même la liste des notes publiques : la page reconnaîtrait une note renommée au lieu de la masquer. C'est un travail dans le coffre. Le voulez-vous ? (H16, [D06](../decisions/D06-verification-et-remplacement.md))
