---
titre: "CF Glossaire métier"
type: glossaire
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-26
metadata_verifiees: false
---
# Glossaire métier

« CF » abrège « copies froides » dans les titres des fichiers de cette analyse.

Règles de ce fichier :

- une entrée par terme, au singulier, tel qu'un visiteur ou l'auteur le dirait ;
- la définition tient en une à trois phrases et dit **ce que c'est et quelle règle s'y attache** ;
- pas de mot technique, sauf s'il se voit à l'écran ou dans une commande que l'auteur tape ;
- la dernière phrase d'une entrée peut déclarer ses `Variantes` : ce sont les autres formes sous lesquelles le terme est compté par le [tableau de suivi](suivi.md). Un programme de recherche ne connaît ni les synonymes ni les conjugaisons : on les lui donne. Il admet de lui-même un « s » ou un « x » à la fin de chaque mot ;
- dans les scénarios, on n'emploie que ces mots. Un mot nouveau entre ici, ou il est remplacé.

## Avant les définitions : trois listes

### Mots employés l'un pour l'autre

| On a lu | On dit | Pourquoi |
| --- | --- | --- |
| cache froid, cache, copie statique, page statique | **copie froide** | « Cache » est le mot du brief, entre guillemets. Il désigne déjà autre chose (voir plus bas) |
| note disponible sur GitHub, note de référence, version d'origine | **original** | Le brief oppose la copie à « la note disponible sur GitHub » |
| version à jour, note du jour, note fraîche, version live | **note à jour** | |
| rubrique, liste des notes, index d'un dossier | **sommaire** | « Index » a quatre sens : voir plus bas |
| visionneuse, viewer, page des notes | **lecteur de notes** | |
| internaute, lecteur, utilisateur | **visiteur** | « Lecteur » est pris par le lecteur de notes |
| Google, Googlebot, crawler, moteur | **robot** pour le programme qui visite, **moteur de recherche** pour le service qui répond | Le brief dit « Google » et « le référencement » ; la règle vaut pour tous |
| référencement, indexation, SEO | on dit ce qui se passe : un robot **visite** une page, un moteur de recherche la **retient**, puis la **propose** | Trois étapes différentes, que « référencement » confond |
| régénération, rafraîchissement, synchronisation | **mise à jour des copies** quand c'est l'auteur qui publie ; **remplacement** quand c'est la page qui se corrige | Ce ne sont ni le même acteur ni le même moment |
| dépublication, suppression | **retrait** | La commande de l'auteur s'appelle `depublier` ; à l'écran on lit « n'est plus publiée » |
| redirection | **page relais** | L'hébergeur ne sait pas rediriger d'une adresse à une autre : il faut une page |
| URL, permalien | **adresse** pour ce qui désigne une page ; « lien » reste le mot pour ce sur quoi l'on clique | |
| URL canonique | **adresse de référence** | |
| sitemap, robots.txt | **plan du site**, **consignes aux robots** | |
| version anglaise, note traduite, locale | **traduction** | |
| note française, note d'origine, original français | **note source** | Voir « original » ci-dessous |
| habillage, gabarit, mise en page | **modèle de page** pour ce qui entoure le texte d'une note ; « feuille de style » pour les couleurs et les caractères | Les deux ne se changent pas au même prix : voir « modèle de page » |
| index du coffre, index thématique, note `_INDEX_…` | **note d'index** | À ne pas confondre avec le sommaire |
| ancien lien, lien déjà diffusé | **ancien lien** : un lien d'avant ce projet, vers le lecteur de notes | À ne pas confondre avec une ancienne adresse, qui est celle d'une copie |
| mon dépôt GitHub, notre dépôt NotesPubliques, le dépôt des notes publiques | **dépôt public** | Ce sont les mots du porteur du projet, dans ses réponses. **Exception gardée et signalée** : la phrase du bandeau dit « mon dépôt GitHub », parce qu'il l'a écrite ainsi (réponses Q39 et Q41) |

### Mots qui ont deux sens

| Mot | Les deux sens | Ce qui est décidé |
| --- | --- | --- |
| cache | La copie préparée à l'avance ; ce que le navigateur garde en mémoire ; la réserve où le traducteur automatique range son travail | Le mot est abandonné. On dit « copie froide » |
| original | La note sur GitHub, par opposition à sa copie ; la note française, par opposition à sa traduction | « Original » garde le premier sens. Le second s'appelle « note source ». **Exception gardée et signalée** : le texte anglais de l'avis de traduction dit « French original », parce que c'est la réponse Q6 mot pour mot. Pour que les deux sens ne se lisent pas à deux lignes d'écart, le bandeau d'une copie anglaise évite le mot : il parle de « the source of this note » |
| lecteur | La personne qui lit ; le programme qui affiche une note ; la page `notes.html` | « Lecteur de notes » désigne le programme. Sa page s'appelle « la page du lecteur de notes ». La personne est un « visiteur » |
| publication | L'opération que lance l'auteur ; une propriété de l'en-tête d'une note | Le mot garde le premier sens. Pour le second, on parle du « garde-fou de publication » |
| index | La liste des notes d'un dossier ; ce qu'un moteur de recherche enregistre ; le fichier `index.html` ; les notes `_INDEX_…` du coffre | On dit « sommaire » pour la liste et « note d'index » pour les notes du coffre. On évite le mot ailleurs |
| source | Le fichier de la note sur GitHub, dans le bandeau d'une copie ; la note française dont une traduction est tirée | « Note source » garde le second sens. Le premier se dit « original » partout ailleurs. **Exception gardée et signalée** : chaque texte du bandeau qui montre une note finit par une phrase qui commence par « La source de cette note », parce que ce sont les mots du porteur du projet, donnés le 22 décembre 2026, repris le 26, et voulus dans chaque texte le même jour (réponses Q10, Q39 et Q41). Les textes 2 et 4 bis emploient le même mot plus largement, pour tout ce dont la page est faite ([croquis 02](croquis/02-bandeau.md)). Sur une copie anglaise, ce mot désigne donc le fichier de la traduction, et l'avis de traduction, juste dessous, désigne la note française |
| mise à jour | L'opération qui met le site en accord avec le dépôt public ; la dernière modification d'une note, dans le bandeau d'une page vérifiée | « Mise à jour des copies » garde le premier sens. D'une note, on dit qu'elle est « modifiée », comme dans sa fiche. **Exception gardée et signalée** : le texte du bandeau, après une vérification réussie, dit « mise à jour le », parce que c'est la réponse Q10 mot pour mot, et que la réponse Q39 garde ces mots |
| à jour | Une copie identique à son original ; le texte relu sur GitHub pendant la visite ; une traduction qui suit sa note source | « À jour » se dit d'une copie. « Note à jour » nomme le texte relu, que la page affiche à la place de la copie. D'une traduction, on dit qu'elle est « en retard » ou non. **À l'écran, le bandeau ne l'emploie plus** : depuis le 26 décembre 2026, celui d'une copie identique à son original la dit « identique à la source », et non plus à jour ni conforme (réponses Q40 et Q41, hypothèses H131 et H146). La mention de date d'un sommaire l'écrit encore ([croquis 04](croquis/04-sommaire.md)). L'analyse garde « à jour » pour en parler |
| copie | La copie froide ; l'exemplaire d'un dépôt sur un poste | « Copie » désigne toujours la copie froide. D'un dépôt, on dit un « exemplaire » |
| source | Le texte Markdown d'une note ; la note française d'une traduction | « Note source » désigne la seconde. Pour le premier sens, on dit « le texte de la note » |
| sommaire | La liste des copies froides d'un dossier ; le plan des titres à l'intérieur d'une note | « Sommaire » désigne la liste d'un dossier. Pour une note, on dit « table des matières » |
| dessin | Un schéma fait avec Excalidraw ; ce que le navigateur trace à partir du texte d'un diagramme | « Dessin » désigne le schéma Excalidraw. D'un diagramme, on dit « son tracé » |
| ancienne adresse | L'adresse qu'avait une copie avant un renommage ; l'adresse d'un lien d'avant ce projet ; l'adresse d'une copie supprimée | Le mot garde le premier sens. Le deuxième est un « ancien lien ». Pour le troisième, on dit « l'adresse qu'avait la copie » |
| brouillon | Une note dont l'en-tête déclare le statut `brouillon` ; un fichier rangé sous un dossier `brouillons`, que la chaîne de publication n'envoie jamais ; un fichier de travail que l'auteur garde dans son exemplaire du dépôt du site, et que Git ne suit pas | Le mot garde le premier sens, depuis la réponse du 24 décembre 2026. Pour le deuxième, on dit « ce qui est rangé sous un dossier `brouillons` » : rien n'en est publié, quel que soit son statut. Pour le troisième, on dit « fichier de travail ». **Exceptions gardées et signalées** : du 22 au 24 décembre 2026, l'analyse a reconnu un brouillon à son dossier, et les passages datés de ces jours-là emploient le mot au deuxième sens : les entrées 18 à 22 du [journal](../elicitation/journal.md), les sections datées de l'[analyse](analyse.md), des [contrôles](controles.md) et de la [contre-lecture](../contre-lecture/README.md), et les rapports de Codex du neuvième au onzième ; le huitième rapport de Codex l'emploie au troisième sens, comme le compte rendu qui en est fait et l'entrée 15 du journal, qui ne se réécrit pas |
| question | Ce que l'analyse demande au porteur du projet, sous un numéro, dans le [besoin](../elicitation/besoin.md) ; ce qu'une page ou une commande demande à GitHub pour savoir où en est un dépôt, ou pour en lire la liste des fichiers | Le mot garde les deux sens, et ce qui l'entoure les sépare : le premier va avec un numéro ou avec le porteur du projet (« la question 35 »), le second nomme GitHub (« une question de plus à GitHub »). GitHub n'en accepte que soixante par heure d'un même poste ([état des lieux](../etat-des-lieux.md)) |

### Mots qui manquaient

Le brief n'avait pas de mot pour ces choses ; il a fallu les nommer pour écrire les scénarios : **date de copie**, **bandeau de copie**, **vérification**, **remplacement**, **copie orpheline**, **registre des copies**, **ancienne adresse**, **page relais**, **traduction en retard**, **avis de traduction**, **compte rendu**, **périmètre**, **modèle de page**, **note d'index**.

## Les notes

- **Note** : Texte que l'auteur écrit en Markdown, précédé d'un en-tête qui porte ses propriétés : titre, résumé, langue, dates, identifiant. C'est l'unité de tout le projet : une note, une copie froide, une adresse.

- **En-tête** : Première partie d'une note, où sont écrites ses propriétés : titre, résumé, langue, identifiant, propriétés de publication. Un fichier sans en-tête, comme une image, n'est pas une note : le garde-fou de publication ne peut pas s'y appliquer.

- **Cours** : Note du dossier `cours` : un support d'enseignement, que l'auteur tient à jour.

- **Projet** : Note du dossier `projets` : la présentation, l'analyse ou les scénarios d'un projet de l'auteur. Beaucoup portaient le statut `brouillon` jusqu'à la publication du 24 décembre 2026, et plus aucune ne le porte. Ce statut ne les aurait pas privées de copie froide : un brouillon que l'auteur a voulu publier a la sienne.

- **Note d'index** : Note que le coffre fabrique pour un dossier (`_INDEX_cours`, `_INDEX_projets`) : elle range les notes du dossier par thèmes. C'est une note comme les autres : elle a sa copie froide. Le sommaire, lui, est fabriqué par le générateur de copies. Variantes : notes d'index.

- **Coffre** : L'ensemble privé des notes de l'auteur, avec les programmes qui les publient et les traduisent. Le générateur de copies ne le lit jamais : il ne connaît que ce que la publication a rendu public.

- **Note publique** : Note que l'auteur a décidé de montrer. Elle satisfait le garde-fou de publication et se trouve dans le dépôt public. Variantes : publique.

- **Garde-fou de publication** : Règle qui dit qu'une note n'est publique que si son en-tête se lit, porte un identifiant et `confidentialite: publique`, si sa propriété `publication` est une liste dont un élément est exactement `notes-publiques`, et si son chemin ne passe par aucun dossier `brouillons`. Elle s'applique note par note, et à un dessin qui porte un en-tête comme à une note, à chaque endroit où l'un ou l'autre est donné à lire. Variantes : garde-fou.

- **Brouillon** : Note dont l'en-tête déclare le statut `brouillon`. Rangé sous un dossier nommé `brouillons`, un brouillon n'est jamais publié : la chaîne de publication n'envoie rien de ce qui s'y trouve, note, dessin ou image, et le garde-fou de publication le refuse, quel que soit son statut. Rangé ailleurs, il n'est publié que si l'auteur le veut : il a alors sa copie froide comme une autre note, la fiche de la note y dit son statut, et le compte rendu de chaque mise à jour le nomme. C'est la réponse du porteur du projet, le 24 décembre 2026 ; du 22 au 24, l'analyse reconnaissait un brouillon à son dossier. Variantes : brouillons.

- **Dépôt public** : Le dépôt `NotesPubliques`, sur GitHub, où la publication range les notes publiques et leurs traductions. Il est reconstruit en entier à chaque publication.

- **Original** : La note publique telle qu'elle est dans le dépôt public au moment où on la regarde. C'est lui qui fait foi : une copie froide n'est jamais qu'un état passé de son original. Il est dit plus récent que sa copie quand son empreinte n'est plus celle que la copie a retenue : c'est le sens de git, que demande la réponse Q37, et non une date (hypothèse H144). Variantes : originaux.

- **Note à jour** : Le texte d'une note tel que la page vient de le relire sur GitHub. La page l'affiche à la place du texte de la copie froide quand la vérification a montré que l'original a changé. Variantes : note du jour.

- **Identifiant** : Propriété `uid` de l'en-tête d'une note. Il ne change jamais, même si la note est renommée ou déplacée : c'est par lui qu'on reconnaît une note d'une publication à l'autre.

- **Empreinte** : Suite de caractères calculée à partir du contenu d'un fichier. Deux fichiers de même contenu ont la même empreinte ; elle sert à savoir, sans tout relire, si quelque chose a changé. Il y en a trois, qui ne se comparent pas entre elles : celle que GitHub donne d'un fichier du dépôt public, et que la vérification compare ; celle que le traducteur automatique calcule sur une note source, et que la traduction retient ; celle que le générateur de copies calcule sur une copie sans sa date, pour ne pas la réécrire.

- **Fiche de la note** : Encadré placé sous le titre d'une note affichée. Il reprend son résumé et les propriétés de son en-tête : type, statut, niveau, langue, dates, thèmes, auteur, licence. Variantes : fiche.

- **Table des matières** : Liste des titres d'une note, placée avant son texte, qui permet d'aller droit à une partie.

- **Image** : Fichier d'image qu'une note montre. Il est posé sur le site avec la copie froide de cette note, et en disparaît avec la dernière copie qui le montre.

- **Dessin** : Schéma fait avec Excalidraw. Il est tracé à l'avance : dans la copie froide qui le montre, et dans un fichier à lui, où on le voit seul et à sa taille. Trop lourd pour une page, il n'y laisse que son lien. Un dessin qui porte un en-tête de note a aussi sa propre copie froide.

- **Diagramme** : Schéma décrit par un texte. Son tracé est fait par le navigateur et demande JavaScript ; sans JavaScript, on lit son texte, précédé d'une mention qui le dit. Écrit dans un langage que le lecteur de notes ne sait pas tracer, il reste un texte, avec ou sans JavaScript.

- **Lien** : Dans une copie froide, un lien vers une note mène à la copie froide de cette note quand elle en a une. Sinon il mène à la note sur GitHub ou, avec JavaScript, au lecteur de notes. S'il vise une note qui n'est pas publique, c'est un lien mort.

- **Lien mort** : Lien d'une note vers une note qui n'est pas publique, ou vers un fichier qui manque. Il est affiché en grisé, avec la mention « note non publiée » ; on ne peut pas le suivre. Variantes : liens morts.

## Les copies

- **Périmètre** : Liste des dossiers du dépôt public dont les notes reçoivent une copie froide : aujourd'hui `cours` et `projets`, sous-dossiers compris. L'auteur la fixe par un réglage du dépôt du site. Un site qui a des copies froides doit en avoir un : si le réglage a disparu, la mise à jour des copies s'arrête. Une note publique hors périmètre ne se lit que dans le lecteur de notes ou sur GitHub.

- **Copie froide** : Page du site, fabriquée à l'avance, qui donne à lire une note du périmètre telle qu'elle était à sa date de copie. Elle se lit sans JavaScript, porte un bandeau de copie, et a une adresse et une seule. Variantes : copie.

- **Date de copie** : Jour de la mise à jour des copies qui a écrit cette copie froide pour la dernière fois. Une copie retrouvée inchangée garde sa date. Variantes : dates de copie, copie du.

- **Bandeau de copie** : Mention placée en tête d'une copie froide : elle dit que la page est une copie, donne la date de copie et l'adresse de l'original, qui est un lien. Elle ne disparaît jamais ; son texte change selon ce que la vérification a montré. Quand la copie est identique à l'original, elle le dit, et donne le jour et l'heure de la vérification. Quand la note a été remplacée, elle ne parle plus de copie : elle dit seulement où est l'original et de quand date la note. Variantes : bandeau.

- **Vérification** : Ce que fait la page, quand JavaScript fonctionne, pour savoir si elle est identique à l'original : elle compare les empreintes qu'elle a retenues (sa note, ce qu'elle inclut, ses dessins) à celles du dépôt public, et regarde si les notes que visent ses liens y sont toujours. Hors le cas où tout est identique, elle ne conclut rien d'une liste qu'elle a gardée : elle en demande une fraîche. Variantes : vérifie, vérifier, vérifié, vérifiée.

- **Remplacement** : Quand la vérification montre que l'original a changé, la page met la note à jour à la place du texte de la copie, sans changer d'adresse. Elle ne le fait qu'une fois prêts le texte de la note à jour, ses passages inclus et ses formules : jusque-là, la copie reste à l'écran (réponses Q36 et Q37). Les dessins, le code en couleurs et les diagrammes viennent ensuite, dans la page affichée. Variantes : remplace, remplacé, remplacée.

- **Copie orpheline** : Copie froide dont l'original n'est plus une note publique du périmètre : il a été retiré, il est sorti du périmètre, ou le garde-fou de publication le refuse. La mise à jour des copies la supprime. Variantes : orpheline.

- **Sommaire** : Page du site qui liste les copies froides d'un dossier, avec leur titre et leur résumé. Il y en a un par dossier, à chaque niveau, et par langue, plus un sommaire général par langue.

- **Modèle de page** : Ce qui entoure le texte d'une note dans toute copie froide : l'en-tête de la page, l'emplacement du bandeau de copie, le pied de page. Le changer refait toutes les copies et leur donne la date du jour. Les couleurs et les caractères n'en font pas partie : ils sont dans une feuille de style, que l'on change sans refaire une copie.

- **Registre des copies** : Fichier du site où la mise à jour des copies note, pour chaque copie froide, l'identifiant de sa note, son chemin et ceux qu'elle a portés, son adresse, ses anciennes adresses, sa date de copie et ses empreintes. Variantes : registre.

## Les adresses

- **Adresse** : Ce que l'on tape ou que l'on partage pour atteindre une page du site. Une copie froide a une adresse et une seule, qui ne change que si l'auteur renomme ou déplace la note.

- **Adresse de référence** : Adresse qu'une page déclare aux moteurs de recherche comme étant la sienne, pour qu'ils n'en retiennent qu'une. Celle d'une copie froide est sa propre adresse. Variantes : adresses de référence.

- **Ancienne adresse** : Adresse qu'avait une copie froide avant que sa note soit renommée ou déplacée dans le périmètre. Une page relais y reste, tant qu'aucune autre note ne prend cette adresse. L'adresse qu'avait la copie d'une note retirée n'en est pas une : elle ne mène plus à rien. Variantes : anciennes adresses.

- **Page relais** : Page laissée à une ancienne adresse. Elle ne contient qu'un lien vers la nouvelle adresse, et y conduit d'office. Variantes : pages relais.

- **Page introuvable** : Page que le site montre quand une adresse ne mène à rien, par exemple celle qu'avait la copie d'une note retirée. Elle donne les liens vers les sommaires. Quand JavaScript fonctionne et que l'adresse est celle qu'aurait la copie d'une note publique, elle conduit au lecteur de notes, qui affiche cette note. Variantes : introuvable.

- **Déclaration** : Ce qu'une page dit d'elle-même aux moteurs de recherche, en plus de son texte : son titre, sa description, sa langue, son adresse de référence, son autre langue, son auteur, sa licence, son original, sa date de copie. Variantes : déclare, déclarer, déclaré.

- **Plan du site** : Liste des adresses que le site demande aux robots de visiter, avec, pour chaque copie, le jour du dernier changement de sa note.

- **Consignes aux robots** : Fichier du site qui dit aux robots ce qu'ils peuvent visiter et où se trouve le plan du site.

- **HTTPS** : Façon chiffrée de demander une page. Quand l'hébergeur l'impose, toute adresse du site demandée sans chiffrement est renvoyée à son adresse chiffrée : une page n'a plus alors qu'une adresse.

## Les langues

- **Langue d'affichage** : Langue dans laquelle une page se présente : français ou anglais. La page d'accueil suit la langue que demande le navigateur. Une copie froide a la langue de son adresse et n'en change jamais d'office : pour changer, le visiteur suit un lien. Variantes : affichage anglais, affichage en anglais.

- **Traduction** : Note en anglais que le traducteur automatique a produite à partir d'une note française, et que la publication range dans le dépôt public. Son auteur peut la relire et la corriger ; elle redevient non relue chaque fois que le traducteur automatique la refait. Variantes : traduite, traduit.

- **Note source** : La note française dont une traduction est tirée. C'est elle qui fait foi. Variantes : notes sources, note française.

- **Avis de traduction** : Mention placée sous le bandeau d'une copie froide anglaise. Elle dit que la traduction est automatique, et qu'elle n'a pas été relue tant que son en-tête ne déclare pas le contraire ; que la note française fait référence ; et elle donne le lien vers la copie française. Quand la traduction est en retard, elle le dit aussi. Variantes : avis.

- **Traduction en retard** : Traduction dont la note source a changé depuis qu'elle a été produite. On le sait parce que la traduction retient l'empreinte de sa note source. Variantes : traductions en retard, en retard sur sa note source.

- **Autre langue** : La copie froide anglaise d'une copie française, ou l'inverse. Quand les deux existent, chacune porte un lien vers l'autre et la déclare aux moteurs de recherche.

## Les opérations

- **Publication** : Opération par laquelle l'auteur envoie ses notes publiques au dépôt public, avec la commande `make publier POUSSER=1`. Sans `POUSSER`, elle prépare tout et n'envoie rien. Variantes : publie, publier, publiée, publié.

- **Mise à jour des copies** : Opération qui met le site en accord avec le dépôt public : elle crée les copies froides qui manquent, refait celles qui ont changé, supprime les copies orphelines, refait les sommaires, le plan du site et le registre des copies. La publication la lance quand elle a fini ; l'auteur peut aussi la lancer seule (`make copies`). Elle n'envoie son résultat au dépôt du site que si on le lui demande, et jamais sans l'avoir refait, dans la même commande, à partir du dépôt public tel que GitHub le donne à cet instant. Après l'envoi, elle redemande à GitHub où en est le dépôt public, et repart s'il a changé. Variantes : mise à jour.

- **Mise en service** : Le jour où le site sert pour la première fois des copies froides. Elle se fait une fois, à la main ; à partir d'elle, chaque publication met les copies à jour. La chaîne de publication est reliée au site avant elle : tant que le site n'a pas de périmètre, elle n'y écrit rien.

- **Compte rendu** : Ce que le générateur de copies écrit à l'écran de l'auteur quand la mise à jour des copies se termine : d'abord ce qui demande d'agir, puis combien de copies créées, refaites, supprimées, inchangées, les pages nouvelles, et si l'envoi a réussi. Variantes : comptes rendus.

- **Retrait** : Décision de l'auteur de ne plus montrer une note. Elle quitte le dépôt public à la publication suivante, et sa copie froide est supprimée par la mise à jour des copies qui suit. Ranger une note sous un dossier `brouillons` la retire de même. Variantes : retire, retiré, retirée.

- **Envoi** : Transmission à GitHub de ce qui vient d'être préparé : le dépôt public, puis le dépôt du site. GitHub peut le refuser ; le compte rendu dit s'il a réussi. Un envoi dont la réponse ne revient pas est en suspens : il peut encore aboutir tant que la branche que l'hébergeur sert est dans l'état dont il partait. Seule une relecture de cette branche dit s'il est fait ou sans suite : la mise à jour des copies lancée depuis le coffre commence par là, et fait avancer la branche s'il le faut. Rien ne part par-dessus un envoi en suspens. Les copies froides ne partent que par la mise à jour des copies : l'auteur ne les envoie pas lui-même. Variantes : envoie, envoyer, envoyé.

- **Enregistrement** : Inscription d'un état du dépôt du site dans son historique, avec un message. La mise à jour des copies en fait un par passe qui change quelque chose : un seul le plus souvent, trois au plus quand elle doit repartir. Son message ne donne que des nombres, parce que l'historique est public. Elle n'en fait aucun quand rien ne change, sauf l'enregistrement sans changement, qui ferme un envoi resté sans réponse : il reprend, fichier pour fichier, l'état de la branche, et le compte rendu le compte à part. Variantes : enregistre, enregistrer, enregistré.

- **Tour de publication** : Sur un poste, tout ce qui va du début d'une publication au compte rendu de la mise à jour des copies qu'elle lance. Les tours passent un par un : une commande qui en trouve un en cours attend le sien, et le dit. Une mise à jour des copies lancée seule prend un tour elle aussi, qu'elle envoie ou non. Un tour ne vaut que sur son poste : deux postes ne s'attendent pas. Un tour qui ne se termine pas laisse sur le poste de quoi le dire à la commande suivante : le nom de la commande qui le tenait, et l'heure où elle l'a pris. Chaque envoi au dépôt du site est noté sur le poste avant de partir, et sa note y reste tant qu'il n'est pas fermé ; les envois des notes ne le sont pas. Depuis le 24 décembre 2026, la chaîne de publication tient ce tour pour ses propres commandes. Variantes : tours de publication.

- **Dépôt du site** : Le dépôt d'où l'hébergeur sert le site. Il est public, et son historique aussi. Les copies froides y sont rangées dans une zone que seul le générateur de copies écrit.

## Les acteurs

- **Auteur** : Michaël Launay. Il écrit les notes, décide de ce qui est public, et lance la publication.

- **Visiteur** : Personne qui lit une page du site, avec ou sans JavaScript. Variantes : visiteuse.

- **Robot** : Programme qui visite les pages du site pour le compte d'un moteur de recherche. On ne suppose pas qu'il exécute JavaScript ; s'il le fait, il voit ce que voit un visiteur.

- **Moteur de recherche** : Service qui retient des pages visitées par ses robots et les propose en réponse à une recherche. Il décide seul de ce qu'il retient. Variantes : moteur.

- **Lecteur de notes** : Programme du site qui lit une note publique sur GitHub pendant la visite et la met en forme. Il a sa page (`notes.html`), qui affiche n'importe quelle note publique et demande JavaScript. C'est lui aussi qui, dans une copie froide, fait la vérification et le remplacement.

- **Générateur de copies** : Programme qui fabrique les copies froides à partir du dépôt public. Il ne lit jamais le coffre. Variantes : générateur.

- **Chaîne de publication** : Les programmes du coffre qui exécutent la publication et lancent le traducteur automatique. Elle existe déjà ; ce projet lui ajoute une étape. Depuis le 22 décembre 2026, elle n'envoie rien de ce qui est rangé sous un dossier `brouillons` ; depuis le 24, deux de ses commandes ne se croisent plus sur un même poste : la seconde attend son tour de publication.

- **Traducteur automatique** : Programme du coffre qui produit les traductions à l'aide d'un modèle de langage. Il existe déjà.

- **GitHub** : Service qui héberge le dépôt public et répond aux pages qui lui demandent une note. Il peut ne pas répondre, ou refuser de répondre à un poste qui l'a trop interrogé.

- **Site** : Le site `www.logikascium.com`. Il est fait de pages écrites à la main, du lecteur de notes et, avec ce projet, des copies froides.

- **Page d'accueil** : Première page du site (`index.html`). Elle existe en français et en anglais, et porte des liens vers des notes et vers des sommaires.

- **JavaScript** : Langage des programmes qu'une page fait exécuter par le navigateur. Un visiteur peut le couper ; on ne suppose pas qu'un robot l'exécute. Tout ce qui est décrit « sans JavaScript » doit marcher dans ce cas.

- **Hébergeur** : Service qui sert le site au public. Il sert des fichiers ; il n'exécute aucun programme, et ne sait pas rediriger d'une adresse à une autre. Seule exception : il peut imposer HTTPS.
