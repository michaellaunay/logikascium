---
titre: "Copies froides des notes : besoin"
type: besoin
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-22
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

1. **Les brouillons.** 57 notes ont le statut « brouillon » : 56 des 59 notes de `projets/`, et un cours. Ce sont deux questions, qui se tranchent l'une sans l'autre : leur donner une copie, que l'on lit sans JavaScript ; les proposer aux moteurs de recherche. Une copie peut exister et demander aux moteurs de ne pas la retenir. L'analyse suppose les deux. Que voulez-vous pour chacune ? (H01, [D07](../decisions/D07-moteurs-de-recherche.md))
2. **Les diagrammes sans JavaScript.** Près d'un millier de diagrammes ne se dessinent que dans le navigateur. Sans JavaScript, accepte-t-on de les lire sous forme de texte ? (H04)
3. **La forme des adresses.** Une adresse donnée à un moteur de recherche se change mal. Celle qui est proposée vous convient-elle ? (H09)
4. **Le bandeau après le remplacement.** Quand la page affiche la note du jour, elle n'est plus une copie. Que doit dire le bandeau ? (H15)
5. **Une note retirée ou renommée, vue avec JavaScript.** Quand l'original a quitté sa place, la page masque le texte de la copie : c'est donner raison à la réponse Q3 contre la réponse Q2, au prix de masquer aussi une note seulement renommée. Est-ce le bon côté ? (H16)
6. **Écrire sur le site sans relecture.** La réponse Q1 demande que les copies se refassent quand vous publiez. Elle ne dit pas où elles sont écrites. L'analyse suppose que la mise à jour écrit directement sur la branche que l'hébergeur sert : sans cela, le site ne suivrait pas sans un geste de plus. C'est un écart à votre méthode, qui interdit d'écrire sur la branche principale sans relecture. L'acceptez-vous pour les copies ? Sinon, elles attendraient votre relecture sur une autre branche. (H26)
7. **Le lecteur de notes.** Un lien déjà diffusé vers le lecteur doit-il conduire d'office à la nouvelle adresse de la note ? (H28)
8. **L'anglais dans le lecteur.** Pour qu'une copie anglaise se remplace par la traduction du jour, le lecteur doit savoir lire les traductions et parler anglais. Ce travail est-il bien dans le périmètre ? (H35)
9. **Une note sensible retirée.** La réponse Q2 accepte que le texte d'une copie retirée reste dans l'historique du site. Faut-il prévoir, pour le jour où ce ne serait pas acceptable, une façon de l'en effacer ? (H87)
10. **Les robots des assistants.** Les robots qui lisent le site pour alimenter des assistants doivent-ils être reçus comme ceux des moteurs de recherche ? (H40)
11. **Le plus long des cours.** Une copie dépasse ce qu'un robot lit d'une page. Faut-il découper ce cours, ou accepter que sa fin ne soit pas lue ? (H08)
12. **Les corrections du lecteur de notes.** L'analyse propose neuf corrections qui changent ce que le lecteur affiche aujourd'hui, pour toutes les notes : liens retrouvés, dates en clair, code en couleurs, note sans en-tête refusée, dessins nettoyés, table des matières renommée, garde-fou étendu aux dessins, liens vers une partie de la même note, lien vers une image. Aucune n'est dans le brief. Les voulez-vous ? (H47, H78, H79, H81, H90, H98, H99, H100)
13. **L'outil de l'hébergeur.** Le site peut demander à être servi tel quel, sans l'outil qui transforme aujourd'hui ses fichiers. Une page que rien ne lie au site disparaîtrait. Le voulez-vous ? (H91)
14. **Le retrait d'abord.** Une copie qui montre le texte d'une note retirée, et que la mise à jour ne parvient pas à refaire, est supprimée au lieu d'être gardée. Elle manque alors jusqu'à la mise à jour suivante. D'accord ? (H94)
15. **Les deux notes qui recevraient la même adresse.** Renommer l'une d'elles dans le coffre, ou déclarer une exception dans le réglage du site ? (H11)
16. **L'anglais avant la mise en service.** Aucune copie anglaise n'est mise en ligne sans tout ce qui la vérifie : c'est le dernier lot. Si une note du périmètre est traduite avant la mise en service, l'analyse propose de livrer ce lot avant elle ; s'il n'est pas prêt ce jour-là, le site ouvre en français seulement, et la traduction attend sa copie. Préférez-vous retarder la mise en service jusqu'à ce que l'anglais soit prêt ? (H104)
17. **Le texte du bandeau.** La contre-lecture en propose une rédaction plus courte : laquelle retenir ? ([croquis 02](../analyse/croquis/02-bandeau.md))
18. **La liste publiée par la chaîne.** La contre-lecture recommande que la chaîne de publication publie elle-même la liste des notes publiques : la page reconnaîtrait une note renommée au lieu de la masquer. C'est un travail dans le coffre. Le voulez-vous ? Tant que cette liste n'existe pas, une limite demeure : un lien écrit par un autre nom d'une note peut mener, jusqu'à la mise à jour suivante, là où il menait la veille. La contre-lecture de la reprise propose que la page se dise alors « non vérifiée » ; l'analyse ne le retient pas, pour ne pas faire douter d'un cours entier à cause d'un lien. À vous de dire si cette limite pèse assez. (H16, H80, [D06](../decisions/D06-verification-et-remplacement.md))
19. **Une adresse reprise par une autre note.** Après un renommage, l'ancienne adresse garde une page relais. Si une autre note prend un jour cette adresse, sa copie remplace la page relais, et le compte rendu le signale : un favori ancien ouvre alors une autre note que celle qu'il visait. La contre-lecture préférerait que l'adresse reste réservée à la note qui l'a portée. Acceptez-vous ce risque ? (H66, [D10](../decisions/D10-anciennes-adresses.md))
20. **Le nom d'une note non publiée.** Quand une note publique inclut une note qui ne l'est pas, sa copie écrit « (note non publiée : nom) », avec le nom que la note publique emploie dans son propre texte, et rien de la note refusée. Ce nom est déjà public : il se lit dans l'original, sur GitHub. Faut-il le taire quand même ? (H98, [D12](../decisions/D12-ce-que-le-generateur-lit-et-ecrit.md))
21. **Chacun son tour, dans le coffre.** Pour qu'aucune page déjà dépassée ne parte vers le site, `make publier` et `make traduire` doivent attendre leur tour avant de construire ce qu'elles envoient. C'est une modification dans le coffre. La voulez-vous ? Sans elle, la mise à jour des copies attend quand même le sien, puis repose la question à GitHub après son envoi : sur un poste, et tant que les commandes vont à leur terme, le site finit par suivre, mais un envoi peut porter, le temps d'une mise à jour, des pages que le dépôt public ne donne déjà plus. (H107, H111, [D04](../decisions/D04-mise-a-jour-a-la-publication.md))
22. **Ne plus envoyer les copies soi-même.** Les deux fois où vous préparez les copies pour les regarder, à la mise en service et quand vous retouchez le modèle de page, c'est la commande qui les enregistre et les envoie, après les avoir refaites : `make copies POUSSER=1`. Si quelque chose a changé depuis votre relecture, elle s'arrête et vous relisez. Acceptez-vous de ne plus envoyer ce dossier avec vos propres outils ? C'est une consigne : rien ne vous en empêche. (H106)
23. **Les deux CV.** Dans le dépôt du site, `CV.pdf` et `CV_en.pdf` sont des liens vers d'autres fichiers. L'hébergeur ne garantit pas de les servir encore quand le site lui demandera de ne plus rien transformer. Les remplacez-vous par de vrais fichiers, sous les mêmes noms, avant ce jour ? (H91, [D11](../decisions/D11-servir-le-site-tel-quel.md))
24. **Un poste, ou plusieurs.** Publiez-vous vos notes depuis plusieurs postes ? L'analyse suppose un seul. Le tour de publication ne vaut que sur son poste : entre deux postes, une mise à jour préparée avant un retrait peut partir après lui. Elle repose alors la question à GitHub et refait ce qu'il faut ; le texte retiré a pu rester en ligne le temps d'une mise à jour, et plus longtemps si la commande est interrompue, ou si ce qu'il faut refaire supprime plus du quart des copies : elle attend alors votre confirmation. Si vous publiez de plusieurs postes, il faut un verrou commun à ces postes, que ce projet ne construit pas. Depuis la huitième contre-lecture, il y a une conséquence de plus : chaque poste ne croit, du dépôt public, que ce qu'il y a publié lui-même. Après une publication faite d'un autre poste, les commandes des copies de celui-ci s'arrêtent, jusqu'à ce qu'il ait publié à son tour (H125). (H111, H112, [D04](../decisions/D04-mise-a-jour-a-la-publication.md))
25. **Corriger une image, est-ce la retirer ?** Quand une note ne se met plus en forme, sa copie d'avant est gardée, le temps que vous corrigiez la note. Elle montre alors ses images et ses dessins tels qu'ils étaient. Si vous avez remplacé entre-temps une image par une autre, sous le même nom, l'ancienne reste donc en ligne dans cette copie, et le compte rendu vous le dit. L'analyse suppose que c'est une correction, comme celle d'une phrase : elle arrive avec la copie suivante. Si vous remplacez parfois une image pour en ôter quelque chose, il faut l'autre règle : une copie qui montre un fichier changé n'est pas gardée, et la note reste sans copie jusqu'à ce qu'elle se mette en forme. Laquelle voulez-vous ? Dans les deux cas, supprimer l'image ou la renommer fait disparaître la copie. Trois précisions, venues de la cinquième contre-lecture. La règle vaut de même pour une image que la copie ne montre pas, et à laquelle elle mène seulement par un lien. Quand deux copies montrent la même image, l'une gardée, l'autre refaite, les deux versions sont sur le site, chacune à son adresse. Et si vous rangez la même image, octet pour octet, sous un autre nom, d'où une autre note la montre, le fichier garde son adresse sur le site : pour l'en ôter, il faut qu'aucune note publique ne le montre plus. (H118, [D05](../decisions/D05-ne-reecrire-que-ce-qui-change.md))
26. **Un envoi des notes resté sans réponse.** Quand GitHub ne répond pas à l'envoi de vos notes, cet envoi n'est ni fait ni refusé : il peut aboutir plus tard, et remettre en ligne une note que vous veniez de retirer, ou retirer après coup celle que la mise à jour vient de copier. Ce projet ne peut que le voir : tant que rien ne prouve que l'envoi est fait ou sans suite, la mise à jour des copies ne change rien aux copies, vous dit que la publication est à reprendre, et se termine en erreur. Le fermer demande quatre choses dans le coffre : que la chaîne de publication note chaque envoi avant qu'il parte, puis sa réponse ; qu'elle relise le dépôt public avant de conclure ; que chaque publication se termine par un enregistrement fait à l'instant, marqué d'un jeton tiré au hasard, même quand rien n'a changé dans vos notes, de sorte que la branche publique ne revienne jamais à un enregistrement qu'elle a déjà porté ; et que l'envoi en force de vos notes ne parte que si la branche publique est encore dans l'état que la chaîne a lu avant de construire. Les voulez-vous, toutes les quatre ? Sans les deux premières, un tel envoi n'est pas noté : s'il aboutit plus tard, rien ne le dit avant la commande suivante, qui lit alors un dépôt public que ce poste n'a pas publié en dernier, s'arrête, et vous demande de republier. Sans la troisième, il peut aboutir après avoir été dit sans suite : la sixième contre-lecture l'a montré. Sans la quatrième, un envoi retardé remplace, en aboutissant, une publication plus récente, jeton ou non : la septième l'a montré, et l'a rejoué. L'avis du contre-lecteur est de répondre oui, pour un seul poste, les quatre ensemble ; c'est un avis, et la réponse est la vôtre. Ce que ce projet fait de son côté, sans rien vous demander : le poste retient ce qu'il a publié en dernier, et ne refait aucune copie d'après un autre état du dépôt public (H125). La rédaction d'avant la huitième contre-lecture posait la question après les trois premières choses, et ajoutait la quatrième ensuite : le contre-lecteur a demandé qu'elles soient réunies avant. (H114, H120, H123, H125, [mise en place](../mise-en-place.md))
27. **Fusionner, ou replacer vos enregistrements.** Quand votre envoi des copies n'a pas abouti, votre exemplaire du dépôt du site est à mettre à jour avant de recommencer. L'analyse propose de fusionner ce que la branche porte : rien n'est rejoué, rien n'est mis de côté, et le geste est le même dans tous les cas. Quand vous n'avez aucun enregistrement que la branche ne porte pas, ce n'est qu'une avance. Sinon, Git fait un enregistrement de fusion : l'historique de votre site, qui n'en compte aucun aujourd'hui, ne serait plus en ligne droite. L'autre geste, replacer vos enregistrements après ce que la branche porte, garde la ligne droite. C'est celui que l'analyse proposait jusqu'à la huitième contre-lecture, qui a montré qu'il pouvait effacer un fichier que Git ne suit pas. Corrigé comme elle le propose, il vous arrête parfois pour un fichier que Git n'aurait pas touché, demande un second geste quand l'un de vos enregistrements est une fusion, fait mettre de côté puis rendre votre travail en cours, et, après un arrêt sur un conflit, peut encore perdre un fichier si vous reprenez comme Git le propose (rejoué). Préférez-vous replacer vos enregistrements, pour garder la ligne droite ? (H122, [mise en place](../mise-en-place.md))
