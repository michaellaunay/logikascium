---
titre: "CF Objets"
type: objets
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-26
metadata_verifiees: false
---
# Objets

Un objet est une chose que le logiciel doit créer, lire, modifier ou supprimer. Chaque objet est un terme du [glossaire](glossaire.md). Ce qu'il doit porter vient de la troisième colonne des [fiches QQOQCP](qqoqcp/README.md).

Ce fichier est lu par `make crud`, qui en tire la [matrice CRUD](crud.md) et quatre listes : les données qu'un seul scénario demande, celles qu'aucun ne demande, les objets qui ne portent qu'une donnée ou aucune, et les données rattachées à un scénario qui ne touche pas l'objet.

## Liste des objets

Dans cette liste, la phrase « Se reconnaît à » donne les mots auxquels le programme reconnaît que l'étape d'un scénario parle bien de l'objet.

- **Note publique** : ce que l'auteur publie, et que tout le reste recopie. Se reconnaît à : note, original, cours, projet, dépôt public, texte de l'original.
- **Traduction** : la note anglaise tirée d'une note française. Se reconnaît à : traduction, traduit.
- **Copie froide** : la page du site qui donne une note à lire. Se reconnaît à : copie, bandeau, fiche de la note, texte, page.
- **Sommaire** : la page qui liste les copies d'un dossier. Se reconnaît à : sommaire, ligne.
- **Registre des copies** : la mémoire de la mise à jour. Se reconnaît à : registre, entrée.
- **Page relais** : la page laissée à une ancienne adresse. Se reconnaît à : page relais, ancienne adresse.
- **Plan du site** : la liste des adresses proposées aux robots. Se reconnaît à : plan du site.
- **Consignes aux robots** : le fichier qui dit aux robots ce qu'ils peuvent visiter. Se reconnaît à : consignes.
- **Page introuvable** : la page servie quand une adresse ne mène à rien. Se reconnaît à : introuvable.
- **Compte rendu** : ce que la mise à jour dit à l'auteur. Se reconnaît à : compte rendu, alerte, arrêt.
- **Image** : un fichier d'image montré par une note. Se reconnaît à : image, photo.
- **Dessin** : un schéma Excalidraw. Se reconnaît à : dessin, croquis, carte.
- **Diagramme** : un schéma décrit par un texte. Se reconnaît à : diagramme.
- **Lien mort** : un lien vers une note qui n'est pas publique. Se reconnaît à : lien mort, grisé.
- **Périmètre** : la liste des dossiers copiés. Se reconnaît à : périmètre.
- **Langue d'affichage** : la langue dans laquelle une page se présente. Se reconnaît à : langue d'affichage, anglais.
- **Page d'accueil** : la première page du site. Se reconnaît à : page d'accueil.
- **Modèle de page** : ce qui entoure le texte d'une note dans toute copie. Se reconnaît à : modèle de page, pied de page.

## Ce que chaque objet doit porter

Pour chaque objet : qui le crée, les objets auxquels il renvoie, puis une ligne par donnée. La colonne « Scénarios » donne les numéros des scénarios qui exigent la donnée ; un tiret dit qu'aucun scénario ne la demande, et qu'elle vient d'ailleurs (une décision, une hypothèse).

### Note publique

- Créé par : l'auteur, par la publication.
- Renvoie à : Note publique, Dessin, Image, Diagramme.

Une note en cite ou en inclut d'autres ; elle montre des dessins, des images et des diagrammes.

| Donnée | Pourquoi | Scénarios |
| --- | --- | --- |
| Son chemin dans le dépôt public | Trouver son original ; savoir si elle est dans le périmètre ; retrouver la note que désigne une adresse sans copie | 08, 12, 21, 23 |
| Son identifiant | La reconnaître après un renommage ou un déplacement | 17, 21 |
| Ses autres noms | Résoudre les liens qui la visent comme Obsidian le fait | 06 |
| Ses deux propriétés de publication, dans un en-tête qui se lit ; les dossiers par lesquels passe son chemin | Appliquer le garde-fou de publication | 14, 22, 23 |
| Son titre, son résumé, sa langue, son auteur, ses dates, son type, son statut ; sa licence si elle en a une | Titre et description de la copie, fiche de la note, déclaration ; son chemin fait l'adresse que donne chaque texte du bandeau, et ses dates s'y ajoutent sur une page vérifiée (réponses Q10, Q39 et Q41) | 01, 06, 12 |
| Son texte | La copie ; ce que le lecteur de notes affiche quand la copie manque | 01, 12, 23 |
| Son empreinte | Savoir si elle a changé | 05, 06, 11, 12 |
| Des titres de parties identifiables, et leur rang quand un titre se répète (hypothèse H99) | Garder la place du visiteur lors d'un remplacement | 06 |

### Traduction

- Créé par : le traducteur automatique.
- Renvoie à : Note publique.

Sa note source.

| Donnée | Pourquoi | Scénarios |
| --- | --- | --- |
| Son chemin, le même que celui de sa note source sous le dossier des traductions | Lui donner l'adresse de la copie française, sous la racine anglaise | 18 |
| L'identifiant de sa note source | Relier les deux langues ; écarter une traduction qui ne désigne pas la note de son chemin (hypothèse H102) | 18 |
| L'empreinte de sa note source au moment où elle a été produite | Savoir si elle est en retard | 11 |
| Ses deux propriétés de publication, dans un en-tête qui se lit ; les dossiers par lesquels passe son chemin | Appliquer le garde-fou de publication | 22 |
| Sa langue, qui doit être celle de son dossier (hypothèse H102), son titre et son résumé traduits | Sommaire anglais, titre de la copie ; écarter une traduction rangée dans le dossier d'une autre langue | 09, 18 |
| La propriété `metadata_verifiees` de son en-tête (hypothèse H132) | L'avis de traduction, qui cesse de dire "not reviewed" quand elle vaut `true` ; ce qu'elle atteste d'une relecture attend la réponse à la question 34 du besoin | 09 |

### Copie froide

- Créé par : le générateur de copies.
- Renvoie à : Note publique, Traduction, Copie froide, Dessin, Image, Sommaire, Modèle de page.

Son original ; pour une copie anglaise, sa traduction ; la copie de son autre langue et celles que visent ses liens ; les sommaires de son fil d'Ariane.

| Donnée | Pourquoi | Scénarios |
| --- | --- | --- |
| Son adresse, qui est aussi son adresse de référence | Une note, une adresse | 01, 04, 20 |
| Sa langue | Racine française ou anglaise ; bandeau dans la bonne langue | 09 |
| L'adresse de son original sur GitHub | L'adresse que le bandeau écrit en entier dans chacun de ses textes, et qui est un lien (réponse Q41) ; le lien du pied de page ; la déclaration | 01, 04 |
| Sa date de copie | Le bandeau, tant que la page montre la copie ; le pied de page ; la déclaration | 01, 04, 12 |
| Le titre, la description, le fil d'Ariane, la fiche de la note, la table des matières, le texte mis en forme, où chaque titre de partie garde son repère | Ce que lisent le visiteur et le robot ; arriver à une partie par un ancien lien | 01, 03, 04 |
| Son bandeau de copie, avec un texte par cas : copie ; identique à l'original, avec le moment de la vérification (réponse Q41) ; remplacée ; non vérifiée, et un second texte quand la page sait que l'original a changé sans avoir pu afficher la nouvelle version (hypothèse H138) ; plus publiée à cette adresse. Tous donnent la source de la note, sauf le dernier (réponses Q39 et Q41) | Dire ce qu'elle est, sans jamais prétendre | 01, 05, 06, 07, 08 |
| La marque qui écarte des extraits le bandeau, la mention d'un diagramme et le pied de page | Réponse Q4 | 04 |
| La déclaration : auteur, date de modification de la note, licence, original, date de copie | Situer la page par rapport à son original | 04 |
| La liste de ses sources : pour chaque fichier public dont elle a été faite, ses rôles, son chemin le jour de la copie, son identifiant s'il a un en-tête, son empreinte et, pour une traduction, sa note française ; ce que chaque lien et chaque inclusion sont devenus, langue d'une inclusion comprise ; autour de chaque passage inclus, de chaque image et de chaque dessin, autant de fois qu'il est montré, la marque des sources dont il vient | La vérification, qui commence par ce que la page montre déjà ; retirer le seul passage, la seule image ou le seul lien dont le retrait est établi, que la copie puisse ou non être refaite (hypothèse H124) ; refaire la copie quand une traduction arrive sans qu'aucune empreinte change (hypothèse H93) | 05, 06 |
| Le chemin et l'identifiant de sa note dans le dépôt public | Constater un retrait ; reconnaître un déplacement | 08, 21 |
| L'adresse de son autre langue, si elle existe | Lien « English » ou « Français » ; déclaration réciproque | 09, 10, 18 |
| Pour une copie anglaise : l'avis de traduction ; si la traduction est en retard ; le chemin et l'identifiant de la note française, et l'empreinte que le dépôt public en donnait ce jour-là | Réponse Q6 ; savoir quand refaire le calcul du retard, sans attendre la mise à jour des copies (hypothèse H83) ; masquer la copie anglaise d'une note dont la note française n'est plus publique (hypothèse H110) | 09, 11 |
| Son poids | Signaler celles qui dépassent ce qu'un robot lit | 04, 12, 19 |

### Sommaire

- Créé par : le générateur de copies.
- Renvoie à : Copie froide, Sommaire, Note publique.

Les copies qu'il liste ; les sommaires de ses sous-dossiers et celui de l'autre langue ; la note d'index du dossier.

| Donnée | Pourquoi | Scénarios |
| --- | --- | --- |
| Son dossier, son niveau et sa langue | Un sommaire par dossier, à chaque niveau, et par langue | 01, 09 |
| Le jour où il a été établi | Dire de quand il date | 01, 08 |
| Pour chaque note : titre, résumé, adresse de la copie, chemin et empreinte de la note | Lister ; enlever la ligne d'une note retirée ; relire l'en-tête d'une note qui a changé, et enlever sa ligne si elle n'est plus publique (hypothèse H98) | 01, 08 |
| En anglais : le nombre de notes traduites et le nombre de notes du dossier | « 1 of 91 » | 09, 22 |
| Le lien vers le sommaire de l'autre langue | Passer du sommaire anglais au sommaire français | 10 |

### Registre des copies

- Créé par : le générateur de copies.
- Renvoie à : Copie froide, Note publique, Page relais.

Il doit pouvoir être lu par une page du site.

| Donnée | Pourquoi | Scénarios |
| --- | --- | --- |
| Pour chaque copie : l'identifiant de sa note, sa langue, le chemin de la note et ceux qu'elle a portés, son adresse | Reconnaître une note renommée ou déplacée, une copie orpheline ; conduire un ancien lien à la copie sans interroger GitHub (hypothèse H103) | 03, 16, 17, 21 |
| Pour chaque copie : ses anciennes adresses | Poser et entretenir les pages relais. Une adresse qu'une autre note a reprise n'y figure plus, ni le chemin qui la donnait parmi ceux que la note a portés (hypothèse H142) | 17 |
| Pour chaque copie : sa date de copie, de quoi savoir sans la refaire si elle a changé, et l'empreinte du fichier entier | Ne pas réécrire une copie identique ; dire, avant un envoi, que chaque fichier est bien celui que le dépôt public donne ce jour-là (hypothèse H106) ; pour une copie gardée, s'assurer que le fichier de la branche est le sien jusqu'à sa date (hypothèse H115) | 12, 15 |
| Pour chaque copie : la liste de ses sources, champ pour champ celle que la page porte : sa note, ce qu'elle inclut directement ou non, les images et les dessins sans en-tête qu'elle montre ou auxquels elle renvoie par un lien, la note française de chaque traduction qu'elle montre ; pour chacune, ses rôles, son chemin le jour de la copie, son identifiant s'il a un en-tête, son empreinte et, pour une traduction, sa note française | Ne pas garder, le jour où elle ne peut pas être refaite, une copie dont une source n'est plus le même fichier public (hypothèse H94) ; pour une copie gardée, c'est le registre de la branche que l'hébergeur sert qui fait foi, et le fichier gardé doit être celui que sa ligne décrit (hypothèse H115) ; dire quel fichier une copie gardée montre encore dans son ancienne version (hypothèse H118). La page porte la même liste : les deux sont comparées avant qu'une copie soit gardée, chaque inclusion que la page dit montrer est comparée à sa marque, et chaque marque rattachée à l'une de ces sources | — |
| Pour chaque copie : les fichiers de la zone qu'elle montre, ou auxquels elle mène par un lien, chacun avec ses usages, montré, désigné, ou les deux | Les garder avec une copie gardée, s'assurer qu'ils sont intacts, et ne supprimer un fichier qu'avec la dernière copie qui l'utilise (hypothèses H115 et H118) | — |
| Pour une note publique du périmètre restée sans copie : son identifiant, ses chemins, ses anciennes adresses | Remettre ses pages relais le jour où sa copie revient (hypothèse H109) | — |
| Pour chaque note publique du dépôt public, même hors périmètre : son chemin, son identifiant, ses autres noms | Résoudre les liens d'une note à jour comme le générateur les a résolus (hypothèse H80) | — |
| Ce qui existe en anglais : copies et sommaires | Les liens de la page d'accueil et de la page introuvable | 18 |
| Rien sur une note retirée | Son adresse en dirait le titre | 16 |

### Page relais

- Créé par : le générateur de copies.
- Renvoie à : Copie froide, Sommaire.

La copie, ou le sommaire, qui a changé d'adresse.

| Donnée | Pourquoi | Scénarios |
| --- | --- | --- |
| L'ancienne adresse, où elle se trouve | Y laisser quelque chose | 17, 21 |
| La nouvelle adresse, déclarée comme adresse de référence | Conduire le visiteur ; faire oublier l'ancienne au moteur de recherche | 17 |
| Le titre de la note et sa langue | « Cette note a changé d'adresse : … » | 17 |
| La note à laquelle elle appartient | La supprimer quand la note est retirée, ou quand une autre note devient titulaire de l'adresse, dans les deux langues (hypothèse H142) | 16 |

### Plan du site

- Créé par : le générateur de copies.
- Renvoie à : Copie froide, Sommaire, Page d'accueil.

| Donnée | Pourquoi | Scénarios |
| --- | --- | --- |
| Chaque adresse proposée aux robots : page d'accueil, sommaires, copies de notes ; pas les copies de dessins | Ce que le site demande de visiter | 04, 20 |
| Pour chaque copie, le jour du dernier changement de sa note et de ce qu'elle inclut, quand ce jour se vérifie ; sinon rien (hypothèse H105) | Dire au robot ce qu'il n'a pas à relire | 04 |
| Pour chaque copie, l'adresse de son autre langue | Relier les deux langues | 18 |

### Consignes aux robots

- Créé par : l'auteur, une fois, à la mise en service.
- Renvoie à : Plan du site.

| Donnée | Pourquoi | Scénarios |
| --- | --- | --- |
| Ce qui est permis aux robots | Tous sont reçus de la même façon | 04, 19 |
| L'adresse du plan du site | Qu'un robot le trouve sans qu'on le lui soumette | 04, 19 |

### Page introuvable

- Créé par : l'auteur, une fois, à la mise en service.
- Renvoie à : Sommaire, Registre des copies, Note publique, Traduction.

Avec JavaScript, elle cherche la note publique, ou la traduction, dont le chemin donne l'adresse demandée, et la confie au lecteur de notes (hypothèse H128, acceptée dans sa règle par la réponse Q36). Quand plusieurs notes donnent cette adresse, elle part dans les deux langues de la note française que la règle retient, et ne cherche que la traduction de cette note (hypothèse H137). Pour une adresse que donne un dossier du périmètre, elle ne compare que les notes du périmètre, celles que compare la mise à jour ; elle lit le périmètre dans le réglage que le site sert, et reste la page introuvable si elle ne peut pas le lire (hypothèse H142).

| Donnée | Pourquoi | Scénarios |
| --- | --- | --- |
| Un texte dans les deux langues | Elle ne sait pas quelle langue attendait le visiteur | 10 |
| La règle des adresses, la comparaison qui choisit entre plusieurs notes de même adresse, le périmètre, et le garde-fou de publication | Trouver la note que désigne une adresse sans copie, la même que le générateur de copies, parmi les mêmes candidates, et ne conduire qu'à une note publique | 10, 16, 23 |
| Les liens vers les sommaires | Repartir de quelque part | 10, 16 |

### Compte rendu

- Créé par : le générateur de copies.
- Renvoie à : Copie froide, Note publique, Registre des copies.

Il ne s'affiche qu'à l'écran de l'auteur ; le message de l'enregistrement n'en reprend que les nombres.

| Donnée | Pourquoi | Scénarios |
| --- | --- | --- |
| En tête, ce qui demande à l'auteur d'agir : note non publique trouvée dans le dépôt public (son chemin, la propriété fautive) ; retrait qui attend ; arrêt avant une suppression massive (le nombre, le total, la commande qui confirme, avec ses six caractères de contrôle, et le chemin du relevé qui nomme chaque copie) ; site qui a des copies et plus de périmètre, ou dont le réglage ne se lit pas ; copies changées depuis leur préparation, quand l'auteur demandait leur envoi ; dépôt qui a changé pendant l'envoi, ou juste après ; attente dépassée, et la commande à relancer ; note écartée ; envoi refusé, envoi qui n'est pas parti, contrôle de départ qui n'a pas pu être mis en place, envoi en suspens faute de réponse, avec la raison pour laquelle il n'a pas pu être fermé ; constat resté sans réponse, avec ce qui était parti : rien, le seul enregistrement sans changement, ou les copies ; lecture que le poste ne croit pas, avec ce qui a été lu, le dernier état qu'il tient pour acquis et, pour la branche du site, le geste qui l'admet, pour le dépôt public, la publication à faire d'abord ; traduction publiée dont les copies n'ont pas suivi, parce qu'elle n'est pas partie de ce que le poste a publié en dernier, avec la publication à faire d'abord (hypothèse H141) ; dans l'exemplaire de l'auteur, conflit resté à résoudre, ou enregistrement de l'auteur qui touche à la zone des copies | Que l'auteur ne puisse pas ne pas le voir | 13, 14, 21, 22 |
| Le nombre de copies créées, refaites, supprimées, inchangées | Ce que la mise à jour a fait | 12, 13, 15, 16, 17, 18, 19, 21, 22 |
| Les pages nouvelles, par le chemin de leur note ; à chaque mise à jour, les notes publiées avec le statut `brouillon`, par leur chemin | Dernière occasion de voir une note mise en ligne par erreur ; voir un brouillon publié sans l'avoir voulu, la chaîne de publication ne lisant pas le statut (hypothèse H140) | 12, 19 |
| La raison d'une réfection générale | Que la nouvelle date de toutes les copies ne soit pas une surprise | 15 |
| Par langue, le nombre de notes traduites et le nombre de notes ; le nombre de traductions en retard | Suivre l'avancement de l'anglais ; la fiche 11 a montré que personne ne disait le retard à l'auteur | 16, 18, 22 |
| Les copies qui ont changé d'adresse | Savoir où des pages relais ont été posées | 17, 21 |
| Les copies qui dépassent ce qu'un robot lit, avec leur poids | Décider d'alléger une note | 12, 19 |
| Les notes qui n'ont pas pu être mises en forme, et ce qu'est devenue leur copie : gardée, supprimée, non gardée et pourquoi, absente ; pour une copie gardée, les fichiers qu'elle montre ou désigne encore dans leur ancienne version ; pour une copie anglaise gardée quand la copie française est refaite, le jour dont date son avis de traduction | Les corriger ; savoir qu'une note publique est restée sans copie (hypothèse H109), ou qu'une image corrigée ne l'est pas encore sur le site (hypothèses H115 et H118) | 13 |
| Les liens qui visent une partie qui n'existe pas dans la note visée | Que l'auteur les corrige dans ses notes (hypothèse H108) | — |
| Les copies remises en état | Savoir qu'un fichier avait été retouché à la main, ou abîmé | — |
| Les liens des copies gardées qui mènent à une copie supprimée depuis : leur nombre, et les copies qui les portent ; ceux qui mènent maintenant à une autre note que celle qu'ils visaient : leur nombre et, pour chacun, la copie qui le porte, la note visée et celle qui répond | Savoir quelles pages portent un lien qui ne mène plus à rien, ou qui mène ailleurs qu'il ne l'annonce, d'ici qu'elles soient refaites (hypothèses H115 et H139) | — |
| Qu'un tour précédent ne s'est pas terminé : la commande et l'heure ; pour les copies, ce que le poste a noté de leur envoi et ce que la commande vient d'en relire ; chaque envoi au dépôt du site encore noté sur le poste, de quelque tour qu'il vienne, et ce qu'il est devenu : fait, sans suite, en suspens | Dire un retard que personne n'avait vu, au moment où il est rattrapé, sans rien affirmer d'un envoi dont la réponse manque (hypothèse H114) | — |
| Les enregistrements partis pendant la commande : leur nombre, et à part ceux qui ne changent rien | Savoir ce que l'historique du site a reçu, même quand la commande s'arrête ensuite (hypothèse H116) | — |
| Qu'un envoi au dépôt du site est resté sans réponse : la commande, l'heure, et ce que la branche en porte ; puis, quand la mise à jour le ferme, qu'elle vient d'envoyer un enregistrement sans changement | Savoir qu'un envoi peut encore aboutir, et que la mise à jour suivante commence par le fermer (hypothèse H116) | — |
| Que la mise à jour est repartie parce qu'un dépôt avait changé, avant l'envoi ou juste après | Savoir que ce qui est en ligne tient compte du dernier état du dépôt public (hypothèses H95 et H111) | — |
| Le temps passé à attendre son tour de publication | Que l'auteur ne croie pas la commande bloquée (hypothèse H107) | — |
| L'état de l'envoi : fait, échec et sa cause, en suspens, résultat inconnu quand GitHub ne répond pas, ou « rien n'a été envoyé » ; qu'il ne porte aucun changement, quand il ne sert qu'à fermer un envoi en suspens ; quand c'est l'auteur qui l'a demandé, ce qui part, compté depuis le dernier enregistrement | Savoir si le site a suivi | 12, 13, 15, 19 |
| Après un échec : ce qui est parti pendant la commande, rien, le seul enregistrement sans changement ou des copies, et la commande de reprise | Reprendre sans chercher, sans rien affirmer de ce que le site sert | 13 |

### Image

- Créé par : l'auteur ; le générateur de copies la pose sur le site.
- Renvoie à : rien.

| Donnée | Pourquoi | Scénarios |
| --- | --- | --- |
| Son adresse sur le site ; les copies qui la montrent, ou qui y renvoient par un lien | La servir sans GitHub ; savoir quand la supprimer : quand plus aucune copie ne la montre. Si son fichier quitte le dépôt public ou y change de contenu, les copies qui la montrent sont refaites ou, à défaut, supprimées ; le renommer ne retire rien, son adresse sur le site tenant à ses octets (hypothèse H136) | 12, 16 |

### Dessin

- Créé par : l'auteur ; le générateur de copies le trace.
- Renvoie à : Copie froide.

Sa propre copie, s'il porte un en-tête de note. Quand une page se refait, le lecteur de notes le trace dans la page affichée, après le remplacement, qui ne l'attend pas (réponse Q37 ; décision D06, étape 7).

| Donnée | Pourquoi | Scénarios |
| --- | --- | --- |
| Son tracé, dans un fichier à lui, écrit avec ses dimensions réelles | L'ouvrir seul, à sa taille | 02 |
| Son poids une fois tracé | Le tracer dans la page, ou n'en donner que le lien | 02, 19 |
| S'il porte un en-tête de note ; son titre ou, à défaut, le nom de son fichier | Lui donner sa copie | 02 |
| Un texte qui le décrit | Qu'il existe pour qui ne voit pas l'écran, et pour un robot | 02 |
| Les copies qui le montrent | Savoir quand supprimer son fichier, comme pour une image | — |

### Diagramme

- Créé par : l'auteur, dans le texte d'une note.
- Renvoie à : rien.

| Donnée | Pourquoi | Scénarios |
| --- | --- | --- |
| Son texte ; la mention qui le précède | Le lire sans JavaScript ; le tracer quand JavaScript fonctionne, dans la page affichée, que la copie soit restée ou que la page se soit refaite : un remplacement ne l'attend pas (réponse Q37, hypothèse H143) | 02, 06, 07, 23 |

### Lien mort

- Créé par : le générateur de copies ; la page, quand elle se remplace.
- Renvoie à : rien.

Par définition, il ne mène à rien.

| Donnée | Pourquoi | Scénarios |
| --- | --- | --- |
| Le nom de la note visée ; la mention « note non publiée » | Dire pourquoi le lien ne se suit pas | 02, 14, 16 |

### Périmètre

- Créé par : l'auteur.
- Renvoie à : rien.

| Donnée | Pourquoi | Scénarios |
| --- | --- | --- |
| La liste des dossiers copiés, dans un réglage du dépôt du site | Savoir quelles notes reçoivent une copie. Un site qui a des copies ne peut pas s'en passer : sans lui, la mise à jour s'arrête (hypothèse H117) | 12, 19, 21 |

### Langue d'affichage

- Créé par : le visiteur : son navigateur la demande, ou il suit un lien.
- Renvoie à : rien.

| Donnée | Pourquoi | Scénarios |
| --- | --- | --- |
| Français ou anglais ; d'où elle vient : ce que demande le navigateur pour la page d'accueil, l'adresse pour une copie | Écrire les libellés dans la bonne langue | 09 |

### Page d'accueil

- Créé par : l'auteur ; elle existe déjà.
- Renvoie à : Copie froide, Sommaire, Registre des copies.

| Donnée | Pourquoi | Scénarios |
| --- | --- | --- |
| Ses liens vers des notes et vers des sommaires, selon la langue d'affichage | Mener aux copies, que les moteurs de recherche découvrent par elle | 09, 10, 18, 19 |
| Le message qu'elle affiche sans JavaScript, avec les liens vers les sommaires | Seul chemin vers les copies pour qui n'exécute rien | 19 |

### Modèle de page

- Créé par : l'auteur, pendant la réalisation.
- Renvoie à : rien.

| Donnée | Pourquoi | Scénarios |
| --- | --- | --- |
| L'en-tête de page, l'emplacement du bandeau et du fil d'Ariane, le pied de page | Changer la présentation en un seul endroit | 15 |
| De quoi savoir qu'il a changé depuis la dernière mise à jour des copies | Refaire toutes les copies, et le dire | 15 |

## Ce que ce fichier ne dit pas

- **Comment les données sont rangées.** C'est l'affaire des [décisions](../decisions/README.md) : le registre des copies est un fichier, une copie froide porte ses empreintes dans sa page, etc.
- **Les objets qui n'en sont peut-être pas.** Quatre objets ne portent qu'une donnée : le diagramme, le lien mort, le périmètre, la langue d'affichage. Ce sont plutôt des propriétés d'autre chose (d'une note, d'un lien, du dépôt du site, d'une visite). Ils restent ici parce que des scénarios les nomment et que la matrice CRUD les suit ; la [matrice](crud.md) les signale.
