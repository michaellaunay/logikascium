---
titre: "CF Décision D06 : vérification et remplacement"
type: decision
numero: 6
statut_decision: proposee
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-21
metadata_verifiees: false
---
# D06 : la vérification et le remplacement, dans le navigateur

**Statut** : proposée. **Fonde** : scénarios 5, 6, 7, 8, 9, 11, 21 ; hypothèses H15 ★, H16 ★, H19, H20, H32, H53, H54, H55, H80, H82, H83, H97, H98, H99, H110, H115, H124 ; réponses Q2 et Q3.

## Contexte

Réponse Q3 : quand le navigateur le permet, le visiteur lit d'office la note du jour. La page doit donc savoir si sa copie est encore identique à l'original, sans relire tout ce dont elle dépend.

Le lecteur de notes demande déjà à GitHub, à chaque visite, où en est le dépôt public et la liste de ses fichiers avec leur empreinte (constat C9). GitHub n'accepte que 60 questions par heure d'un même poste, ou d'un même réseau quand plusieurs postes sortent par la même adresse.

## Décision proposée

**La copie froide retient les empreintes de tout ce dont elle dépend. Le lecteur de notes les compare à la liste des fichiers du dépôt public : une ou deux questions à GitHub suffisent pour toutes les copies lues pendant cinq minutes.**

Ce que la copie retient, écrit dans la page par le générateur :

- le chemin de sa note dans le dépôt public, son identifiant et son empreinte ;
- le chemin et l'empreinte de chaque note, dessin ou image qu'elle inclut, directement ou à travers une autre inclusion, et l'identifiant de ceux qui ont un en-tête (H124) ;
- sur une copie anglaise, le chemin, l'identifiant et l'empreinte de la note française (H83, H110), et de même pour la note française de chaque traduction qu'elle inclut, directement ou à travers une autre (H93, H124) ;
- pour chacun de ses liens, la note vers laquelle il a été résolu, ou le fait qu'il est mort ;
- le chemin et l'empreinte de chaque fichier auquel elle ne fait que renvoyer par un lien (H100), marqué comme tel : le générateur en a besoin, la page ne le compare pas ;
- autour de chaque passage inclus, une marque qui dit de quels fichiers il vient : la note ou le dessin inclus, et sa note française quand c'est une traduction (H124).

**Cette liste est, terme pour terme, celle que le registre des copies garde pour la copie** ([D05](D05-ne-reecrire-que-ce-qui-change.md)) : le générateur écrit les deux du même geste, et les compare avant de garder une copie qu'il ne peut pas refaire (H115). La version d'avant la sixième contre-lecture ne mettait pas dans la page l'identifiant de ce qu'une copie inclut, ni la note française d'une traduction incluse : la page n'avait donc pas de quoi voir le retrait de cette note française, et le générateur n'avait rien à quoi comparer une ligne de registre incomplète. Dès qu'une empreinte diffère, la page refait tout à partir de ce que le dépôt public contient ce jour-là, garde-fou compris.

Ce que fait le lecteur de notes à l'ouverture d'une copie :

| Étape | Action | Si cela échoue |
| --- | --- | --- |
| 1 | Reprend la liste des fichiers gardée par le navigateur, si elle a moins de cinq minutes (H20). Sinon demande à GitHub où en est le dépôt public, et ne redemande la liste que s'il a changé | Huit secondes sans réponse, ou un refus : état « non vérifiée », et pas de nouvel essai tant que la page reste ouverte (H55). Un refus n'est jamais lu comme un retrait. Une liste que GitHub dit incomplète vaut une absence de réponse |
| 2 | Cherche le chemin de la note dans la liste | Absent d'une liste gardée : étape 4 bis d'abord. Absent d'une liste fraîche : cherche la note par son nom de fichier, comme le lecteur le fait déjà pour un ancien lien. Trouvée avec le même identifiant, elle a été déplacée : la page continue à l'étape 5. Sinon : état « plus publiée à cette adresse », le texte est masqué (H16) |
| 3 | Compare les empreintes retenues à celles de la liste, et refait la résolution des liens | |
| 4 | Tout est identique : état « identique », rien n'est retouché | |
| 4 bis | Quelque chose diffère **ou manque**, et la liste venait de la mémoire du navigateur : la page redemande à GitHub où en est le dépôt public, même si sa question précédente a moins de cinq minutes, et reprend à l'étape 2 avec une liste fraîche. C'est la seule exception au délai de cinq minutes. **Une liste gardée ne sert qu'à confirmer** (H20) : ni masquage, ni déplacement, ni remplacement sans liste fraîche | Sans cela, une liste vieille de quatre minutes pourrait être plus ancienne que la copie : la page remplacerait un texte récent par un texte plus ancien, ou masquerait une copie créée entre-temps. La première version de ce tableau concluait au retrait dès l'étape 2 |
| 5 | Quelque chose diffère : lit la note sur GitHub, dans la publication dont vient la liste ; applique le garde-fou de publication, à elle et à ce qu'elle inclut ; la met en forme avec le programme commun ([D03](D03-un-seul-programme-de-mise-en-forme.md)), puis remplace d'un coup le titre, la fiche, la table des matières et le texte, ainsi que le titre de l'onglet, la licence et l'auteur du pied de page, et ce que la page déclare aux moteurs de recherche : description, dates, licence, auteur, adresse de l'original. Si la note a changé de place, le lien vers l'original mène à sa nouvelle place | La note n'est plus déclarée publique : état « plus publiée à cette adresse », comme pour un retrait (H82). Le fichier porte un autre identifiant que celui que la copie a retenu : c'est une autre note, et le même état (H97). La note ne se met pas en forme : la copie reste, état « non vérifiée » (H54), sans les passages inclus dont le retrait est établi (H124) |
| 6 | Remet la page sur la partie que le visiteur lisait, repérée par son titre et par son rang parmi les parties de même titre (H99) | La partie a disparu : la page reste à la même hauteur |
| 7 | Dans tous les cas : met le code en couleurs, trace les diagrammes | Ces bibliothèques sont servies par le site ([D03](D03-un-seul-programme-de-mise-en-forme.md)) : elles ne dépendent ni de GitHub ni d'un autre service |

Les cinq textes du bandeau sont au [croquis 02](../analyse/croquis/02-bandeau.md). Un sommaire suit la même règle ([croquis 04](../analyse/croquis/04-sommaire.md)).

Règles :

- le bandeau ne dit « à jour » qu'après une vérification réussie, dont il donne le jour et l'heure (H53) : ceux du moment où GitHub a répondu, pas ceux de l'ouverture de la page ; il ne disparaît jamais, et continue de donner la date de copie (H15) ;
- le bandeau d'une vérification impossible ne dit pas pourquoi : la page ne sait pas distinguer une panne de GitHub, un refus ou une coupure du réseau ;
- l'adresse de la page ne change pas ;
- une fois la note du jour affichée, la page ne propose pas de revenir à la copie (H19) ;
- sur une copie anglaise, l'original est la traduction rangée dans le dépôt public. La copie retient aussi l'empreinte que GitHub donnait de la note française le jour de la copie. Tant que ni l'empreinte de la traduction ni celle de la note française n'ont changé, la page s'en tient à ce que dit la copie. Dès que l'une a changé, la page lit l'en-tête de la traduction du jour et la note française, refait le calcul du traducteur automatique, et ajoute ou retire la phrase qui dit le retard, sans attendre la mise à jour des copies (H83, [D08](D08-anglais.md)). Si elle ne parvient pas à lire l'une ou l'autre, elle ne remplace rien : la copie reste entière, avis compris, et le bandeau dit que la vérification n'a pas abouti. La version du 17 décembre ne regardait ici que la note française, alors que D08 regardait les deux : une traduction refaite seule gardait sa phrase de retard ;
- une copie anglaise vérifie aussi que sa note française est toujours là : absente d'une liste fraîche, plus déclarée publique, ou d'un autre identifiant que celui que la traduction désigne, et la copie anglaise est masquée comme la copie d'une note retirée (H110). La même lecture sert aux deux règles : la page lit la note française une fois, dès que l'empreinte de la traduction ou la sienne a changé, et ne la lit pas tant qu'aucune des deux n'a changé. La version du 18 décembre ne la laissait relire que si sa propre empreinte avait changé : une traduction refaite seule n'aurait pas eu de quoi refaire le calcul du retard (troisième contre-lecture). **Un retrait établi l'emporte sur une lecture qui échoue** : dès que l'une des deux notes manque dans une liste fraîche, ou ne passe plus le garde-fou, la copie est masquée, même si l'autre fichier ne se lit pas ; c'est seulement quand rien n'établit un retrait qu'une lecture manquée fait dire « non vérifiée » (quatrième contre-lecture) ;
- **ce qu'une copie inclut est vérifié comme elle**, dans les deux langues (H124). Dès qu'une liste fraîche ou le garde-fou établit qu'une note ou un dessin à en-tête inclus n'est plus public, que la note française d'une traduction incluse ne l'est plus, ou que cette traduction ne remplit plus les conditions de H102, la page ne se dit pas identique : elle refait la note (étape 5), ce qui met à la place du passage le message d'une note non publiée. **Le retrait établi l'emporte ici aussi sur une lecture qui échoue** : si la note ne se met pas en forme, la page retire elle-même le passage marqué, avec tout ce qu'il inclut à son tour, et met ce message à sa place ; le reste de la copie demeure, et le bandeau dit « non vérifiée ». Elle ne masque pas toute la copie : la note qui inclut est toujours publique. Rien de tout cela ne se fait d'après une liste gardée (étape 4 bis) ;
- le changement de texte du bandeau est annoncé à un lecteur d'écran, sans déplacer ce que le visiteur est en train de lire ;
- un sommaire qui se corrige n'ajoute une note qu'après avoir lu son en-tête et appliqué le garde-fou de publication (H98). Il retient l'empreinte de chaque note qu'il liste : quand elle a changé, il relit l'en-tête de cette note, enlève sa ligne si elle ne passe plus le garde-fou, et reprend son titre et son résumé sinon. Une ligne dont la note n'est plus dans une liste fraîche est enlevée sans rien lire. **Sur un sommaire anglais, chaque ligne retient deux empreintes**, celle de la traduction et celle de sa note française : dès que l'une a changé, il relit les deux en-têtes, et enlève la ligne si l'une des deux notes ne passe plus le garde-fou, ou si la note française ne porte plus l'identifiant que la traduction désigne (H110). Une ligne dont la note française n'est plus dans une liste fraîche est enlevée de même, sans rien lire. Au-delà de vingt fichiers à lire, il n'en lit aucun, ne corrige que les lignes à enlever, et se dit « non vérifié » : sur un sommaire anglais, dix lignes à relire font vingt fichiers, et la onzième fait passer la borne ;
- pour résoudre les liens d'une note à jour, la page lit dans le registre des copies les autres noms des notes publiques (H80).

## Options écartées

| Option | Pourquoi |
| --- | --- |
| Relire le fichier de la note à chaque visite, sans passer par les questions comptées, et comparer les textes | Plus de limite à 60. GitHub ressert ce fichier cinq minutes sans le relire (mesuré le 16 décembre 2026) : le retard serait de cinq minutes au plus, ce qui se supporte. Les vrais défauts sont ailleurs : la page téléchargerait la note entière à chaque visite, même inchangée, et ne verrait pas qu'une note incluse, un dessin ou la cible d'un lien a changé, sauf à relire aussi ces fichiers |
| Lire les notes sur le site que l'hébergeur sert déjà à partir du dépôt public | Constat du 16 décembre 2026 : le dépôt public est lui-même servi comme un site, fichier par fichier, sans questions comptées. Mêmes défauts que la ligne précédente, avec dix minutes de retard possible au lieu de cinq |
| Remplacer toujours, sans comparer | Chaque visite remettrait en forme une note identique : la page sauterait pour rien, et les notes les plus longues gèleraient le navigateur une seconde |
| Comparer une date | Le dépôt public est reconstruit à chaque publication : ses dates ne disent rien du contenu |
| Faire publier par la chaîne de publication, dans le dépôt public, la liste des notes avec leur empreinte, leur identifiant et leurs autres noms | La page la lirait comme un fichier ordinaire : plus de limite à 60, une seule lecture, et de quoi reconnaître une note renommée par son identifiant. Mais c'est une modification de plus dans le coffre, et le lecteur d'aujourd'hui s'en passe. **C'est la première évolution à faire si l'usage en classe compte** : voir les conséquences. La contre-lecture du 17 décembre 2026 la recommande et l'a mesurée : pour les 472 notes et traductions publiques, cette liste pèserait 92 ko environ, 32 ko une fois compressée. Elle lèverait aussi le prix de H16 : une note renommée serait reconnue par son identifiant, et non masquée. Et les deux limites de H80 : une note créée, ou un autre nom passé d'une note à une autre, depuis la dernière mise à jour des copies |
| Tant que cette liste n'existe pas, dire « non vérifiée » la copie dont un lien passe par un autre nom que la page ne peut pas confirmer (proposé par la contre-lecture de la reprise) | Plus prudent pour ce lien. Mais le bandeau ferait douter de tout un cours pour un lien dont la cible est, presque toujours, la bonne ; trente des quarante-trois liens concernés mènent d'un cours à lui-même. La limite ne dure que jusqu'à la mise à jour suivante. Au porteur du projet de dire si elle pèse assez ([besoin](../elicitation/besoin.md), question 18) |

## Conséquences

- Derrière une adresse partagée par beaucoup de postes (une entreprise, une université), les 60 questions peuvent être épuisées par d'autres : le visiteur lit alors la copie, sous un bandeau qui le dit. Rien ne casse.
- **Une salle de cours est ce cas-là.** Trente postes qui ouvrent le même cours derrière une seule connexion posent chacun deux questions : les soixante sont dépensées à la première page. Pendant l'heure qui suit, tous lisent la copie sous le bandeau « non vérifiée ». Le texte est le bon tant que la dernière mise à jour des copies a réussi ; c'est le bandeau qui inquiète pour rien. Aujourd'hui, dans la même salle, le lecteur de notes n'affiche plus rien du tout.
- Pendant une ou deux secondes, le visiteur lit la copie. Si la note a changé, le texte change sous ses yeux : la page garde sa place.
- Le navigateur du visiteur s'adresse à GitHub à chaque copie lue, comme il le fait déjà dans le lecteur de notes. GitHub voit donc passer ces visites.
- Entre le retrait d'une note et la mise à jour des copies, un visiteur avec JavaScript ne lit plus la note ; un visiteur sans JavaScript, ou un robot, la lit encore : c'est le délai accepté par la réponse Q2. **Les réponses Q2 et Q3 tirent ici en sens contraire**, et H16 ★ propose un partage ; son prix est qu'une note seulement renommée est masquée elle aussi jusqu'à la mise à jour des copies.
- Une note déplacée sans changer de nom n'est pas masquée : la page la retrouve (scénario 21).
- **Pendant cinq minutes au plus, un navigateur qui tient déjà une liste peut dire identique la copie d'une note qui vient d'être retirée** : la liste gardée la confirme encore, et une liste gardée qui confirme suffit (H20). C'est le prix du délai ; au-delà, la page redemande, à l'ouverture suivante : la vérification se fait quand la page s'ouvre, et une page restée ouverte ne se vérifie pas de nouveau d'elle-même. La recette le constate au lieu de le taire.

## Ce qui la ferait changer

- La réponse à H15 ★ : si le bandeau doit disparaître une fois la note à jour affichée, deux de ses cinq textes tombent.
- Des bandeaux « non vérifiée » trop fréquents, ou un usage en classe : voir la dernière option écartée.
- Le rejet de H16 ★ : la page garderait le texte de la copie affiché, sous un bandeau qui dit que l'original a quitté cette adresse.
