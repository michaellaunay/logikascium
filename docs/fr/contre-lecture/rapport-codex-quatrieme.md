---
titre: "CF Quatrième contre-lecture de Codex"
type: contre-lecture
statut: brouillon
auteurs:
  - "Codex (agent contre-lecteur)"
langue: fr
date_creation: 2026-12-19
date_modification: 2026-12-19
metadata_verifiees: false
---
# Quatrième contre-lecture des copies froides

**Les deux cas prioritaires du troisième rapport sont corrigés dans les conditions des essais T27 et T35.** J'ai retrouvé indépendamment les 28 nombres de D04. Je garderais le tour complet, le branchement avant la mise en service et le constat après envoi. Je corrigerais en priorité **la conclusion tirée d'un envoi sans réponse** et **le succès annoncé quand le périmètre a disparu d'un site déjà ouvert**. Un seul poste suffit dans les deux cas.

Cette liste répond à la [huitième demande](../mise-en-place.md). Elle porte sur la reprise du 19 décembre comparée à `2986744`, le [troisième rapport](rapport-codex-troisieme.md) et son [tableau de suivi](README.md#troisième-rapport-de-codex). Les numéros H, S et T ou R renvoient aux [hypothèses](../elicitation/hypotheses.md), aux [scénarios](../analyse/analyse.md) et à la [recette](../recette.md). Les [réponses Q1 à Q6](../elicitation/journal.md) sont inchangées. Le nombre de postes reste à confirmer par le porteur du projet, [question 24](../elicitation/besoin.md).

## 1. Deux cas à traiter avant de valider le retrait

### 1.1. L'ancien envoi peut aboutir après le retrait, sur un seul poste

**[D04, étapes 7 à 8 et ligne 73](../decisions/D04-mise-a-jour-a-la-publication.md), H95, H111, H114, R13 et T27.** D04 conclut à l'échec quand la réponse de l'envoi s'est perdue et qu'une relecture de la branche donne sa valeur précédente. Cette lecture indique ce qui est visible à cet instant. Elle ne permet pas de savoir si le serveur a fini de traiter la demande.

| Ordre | Ce que fait le poste | Ce qui se passe sur le dépôt du site |
| --- | --- | --- |
| 1 | Le site est en A. L'auteur publie J, qui ajoute Lambda. Le générateur prépare sa copie et l'envoie. | Le serveur reçoit la demande fondée sur A. L'écriture est en attente. |
| 2 | La réponse manque. Le générateur relit A, signale un échec selon D04 et rend le tour. | La demande initiale peut encore aboutir. |
| 3 | L'auteur retire Lambda et publie J2. Le site attendu est identique à A. La seconde commande ne trouve rien à envoyer, confirme J2 à l'étape 7 bis et réussit. | La branche est toujours en A. La deuxième commande ne l'a pas fait avancer. |
| 4 | Aucun tour n'est en cours. | Le serveur termine l'écriture du premier envoi. La branche porte J. L'hébergeur peut servir Lambda pour la première fois. |

Le premier échec a été annoncé. **L'information qui manque est que le retrait ultérieur, annoncé comme traité, vient d'être défait.** La première commande n'est plus là pour refaire le constat. La seconde s'est terminée normalement. Le verrou du poste a bien sérialisé les commandes.

**Vérification locale.** Avec Git 2.53.0, dans un dépôt nu temporaire sans distant, j'ai donné à `refs/essai/site` la valeur A. Une première opération `git update-ref --stdin` a reçu `start`, `update refs/essai/site J A` puis `prepare`, A et J représentant deux objets de test. Après la réponse positive à `prepare`, deux lectures distinctes ont encore donné A. Après `commit` dans la même opération, la lecture donnait J. La [documentation de la transaction Git](https://git-scm.com/docs/git-update-ref) distingue la préparation de l'écriture et sa validation. [Git décrit aussi une réponse distante manquante](https://git-scm.com/docs/git-push). Cet essai reproduit l'ordre des lectures et de l'écriture. La perte de réponse et les deux commandes de publication sont simulées. Je n'ai pas observé cet incident chez GitHub.

**Essai à ajouter à R13 et T27.** Retarder l'écriture de la référence sur le faux dépôt, laisser la lecture de contrôle réussir, effectuer J2, puis libérer l'ancienne écriture. Attendre la fin du traitement côté serveur avant de vérifier l'absence du témoin, la branche, le registre, le plan et la page sans JavaScript. Le cas actuel de R13 accepte l'envoi **avant** la relecture.

**Règle proposée.** Garder le résultat « inconnu » tant qu'une écriture tardive reste possible. Conserver la base et l'enregistrement proposé. Avant d'annoncer le rattrapage, vérifier que l'ancienne demande a abouti, qu'elle a été définitivement refusée ou qu'elle ne peut plus avancer la branche. Une possibilité, si la branche est toujours sur la base et le contenu déjà correct, est de faire exceptionnellement un enregistrement de même contenu depuis cette base et de l'envoyer sans forcer. Si l'autre écriture l'emporte ou si le résultat reste inconnu, relire et reprendre, ou signaler l'incertitude. Cette exception à [D05](../decisions/D05-ne-reecrire-que-ce-qui-change.md) serait limitée aux envois encore incertains.

### 1.2. Un ancien site sans réglage ressemble à un site qui n'a jamais ouvert

**H113, D04 étape 3, [S19, étapes 8 et 9](../analyse/scenarios/19-mettre-en-service.md), T35.** Le contrôle avant le premier envoi est bien placé. Il reste à distinguer deux états de départ.

1. Partir de J déjà publié et servi, Lambda comprise. Dans le seul dépôt du site d'essai, faire disparaître `copies/reglages.json` en conservant `note/registre.json` et les pages.
2. Publier J2. L'étape 3 sort en réussite dès qu'elle ne trouve plus le périmètre. Elle n'atteint ni la lecture du registre, ni l'alerte de retrait, ni le calcul des suppressions.
3. Le compte rendu annonce l'absence de périmètre. Il ne signale pas que Lambda est encore lisible alors que sa source a été retirée. Les publications suivantes peuvent répéter ce résultat indéfiniment. C'est contraire à Q1.

**Essai et règle proposés.** Réserver la réussite sans action à une première installation identifiable, sans copies ni registre antérieurs. Si une zone publiée existe, signaler un défaut de configuration et un retrait potentiellement en attente, sans effacer les pages en bloc. Distinguer réglage absent, lecture impossible, fichier invalide et liste vide. Tester aussi le retour du réglage suivi de la reprise. Dans T35, expliciter l'enregistrement du périmètre par l'auteur avant qu'il demande l'envoi, comme en S19 étape 9. D04 le refuse s'il est encore modifié localement.

## 2. Ce que la trace peut prouver

H114, D04 lignes 36, 47, 73 à 86 et 151, [croquis 05, exemples H et L](../analyse/croquis/05-compte-rendu.md), T27, T35 et R16.

| Arrêt simulé | Ce que sait le poste | Ce qui manque |
| --- | --- | --- |
| Avant l'envoi des notes, ou après leur acceptation mais avant l'écriture du fait qu'elles sont parties | Dans les deux cas, le nom de la commande et son heure | Le texte « Rien n'avait été envoyé » peut être faux. |
| Après l'envoi des notes, avant celui du site, ou après l'acceptation du site et avant l'étape 8 | Dans les deux cas, les notes sont parties | Le texte « les copies n'avaient pas suivi » peut être faux. L'interruption après l'envoi de J dans T27 en donne un exemple. |
| Après un envoi du site dont la réponse est positive, mais sans réponse de GitHub à l'étape 7 bis | La branche a accepté l'envoi. La révision courante des notes reste inconnue. | H95 et R13 traitent la réponse à l'envoi. La conduite à tenir en cas d'échec de la question suivante manque. |
| Après une interruption suivie de `make copies` sans envoi ou d'une simulation | La nouvelle commande a pu produire localement les bons fichiers. | Rien ne dit comment conserver le premier travail inachevé quand la nouvelle commande remplace puis efface la trace. |

**Proposition.** Écrire avant chaque envoi le dépôt concerné, la base et la révision visée. Distinguer « à envoyer », « envoi en cours », « accepté » et « vérifié ». Au démarrage, relire les références avant toute affirmation sur un envoi en cours. Si l'état reste inconnu, garder l'avertissement et terminer la vérification en erreur. Une simulation ou une préparation locale ne doit ni effacer une reprise en attente ni avancer le repère du dernier envoi vérifié. Tester la mort du programme de part et d'autre de chaque écriture de trace.

**Pour `EN_LIGNE=1`.** R16 couvre désormais l'adresse créée puis supprimée, la perte du repère et les réponses HTTP partielles. Mais dans le cas 1.1, le poste a constaté J2 avec la branche A, puis la branche peut passer à J sans nouveau changement des notes. Vérifier que le dernier envoi examiné est bien celui associé à J2 dans le repère local, y compris si J2 n'a demandé aucun envoi. Relire aussi la branche du site en fin de constat. Si elle a changé, ne pas déplacer le repère. Dans le croquis 05, la réponse « Notes à confirmer » peut encore donner le code 0 quand le constat HTTP réussit. La soumission du plan en S19 demande les deux confirmations. Tester le code de sortie et le refus de soumettre dans ce cas.

## 3. Ce que peut laisser une copie gardée

**Je retiens l'objection de Claude à la suppression de proche en proche.** Dans le cinquième cas de T26, Iota ne porte aucun texte d'Alpha. Supprimer Iota pour un simple lien mort pourrait faire dépasser le seuil et empêcher le retrait effectif d'Alpha. Je garderais Iota et le signalement. Les cas suivants engagent d'autres données que ce lien.

| Cas à ajouter à T11, T26 ou T36 | Conséquence des règles actuelles | Règle à préciser |
| --- | --- | --- |
| Remplacer une image ou un petit dessin brut par un autre fichier au **même chemin**, puis faire échouer le rendu de la note qui le montre | H94 reconnaît un fichier sans en-tête à son chemin. H115 reprend le HTML ancien. Un dessin intégré peut donc encore montrer l'ancien texte. Pour une image, [D02 ligne 32](../decisions/D02-adresses.md) nomme le fichier selon son contenu. L'ancien HTML en réclame toujours l'ancienne version. La conserver expose les anciens octets, la supprimer casse l'image. | Conserver dans le registre l'identité de la version des pièces sans en-tête, y compris celles seulement liées. En cas de changement, rendre la page de nouveau ou la déclarer impossible à garder. Rechercher un mot témoin dans le HTML et dans le fichier servi séparément. Prévoir explicitement si la correction d'une pièce doit retirer son ancienne version. Q2 ne tranche que le retrait d'une note. |
| Partir de B, renommer Delta en Quatrième comme en B5, donner immédiatement le nom Delta à une autre note publique et faire échouer le rendu de Quatrième | Les deux notes courantes ont des adresses distinctes. H94 reconnaît l'ancienne Delta par son identifiant. D05 ligne 32 reprend son ancien fichier et son ancienne ligne de registre. Cette adresse est aussi celle de la nouvelle Delta. Même sans réattribution, déplacer les octets inchangés laisserait l'ancienne adresse de référence. | Contrôler les adresses du **plan final**, copies gardées et relais compris. Si l'adresse ou l'identité n'est plus compatible avec la conservation, appliquer H109 et signaler la copie absente. Ne jamais servir l'ancien texte sous la nouvelle identité. |
| Depuis F, retirer la seule traduction de Zêta et faire échouer le rendu du français, toujours public | H115 conserve le français. Sa mention « English » et ses déclarations de langue désignent encore la traduction supprimée, contrairement à H88 et [D07 ligne 36](../decisions/D07-moteurs-de-recherche.md). La situation inverse existe si une copie anglaise gardée perd la cible française de son avis. | Décider si l'exception s'étend aux déclarations aux moteurs. Je réserverais la conservation aux pages dont les déclarations restent valides. Distinguer dans [D08](../decisions/D08-anglais.md) et T36 le lien vers le fichier français sur GitHub, qui reste obligatoire, des liens vers la copie locale absente. Préciser aussi la valeur de `translationOfWork` dans ce cas. |

Autre distinction utile pour H115 et [D12 ligne 36](../decisions/D12-ce-que-le-generateur-lit-et-ecrit.md). Un fichier peut déjà être dans la branche et n'avoir encore jamais été servi. T35 fige précisément l'hébergeur dans cet état. La règle applicable est de reprendre le fichier de la branche et le registre de la même révision. Dire qu'il était « déjà en ligne » demande un constat supplémentaire.

## 4. Vérification du modèle et de ses limites

Avant de lire le [programme des ordres de passage](../../scripts/ordres_de_passage.py), j'ai reconstruit les transitions à partir de D04. Mon calcul regroupe les suites ayant le même état intermédiaire et conserve leur multiplicité. L'annexe permet de le rejouer. J'ai ensuite comparé les hypothèses du programme aux miennes.

| Règle | Site initial | Ordres | Retards muets | Avec envoi périmé | Avec abandon annoncé |
| --- | --- | ---: | ---: | ---: | ---: |
| Renoncement immédiat | A ou D | 11 | 3 | 3 | 0 |
| Attente après publication | A ou D | 5 | 0 | 1 | 0 |
| Tour complet | A ou D | 1 | 0 | 0 | 0 |
| Deux postes sans constat | A | 99 | 0 | 15 | 18 |
| Deux postes sans constat | D | 94 | 3 | 18 | 0 |
| Deux postes avec constat | A | 2 128 | 0 | 1 260 | 0 |
| Deux postes avec constat | D | 1 967 | 0 | 1 288 | 0 |

**Les 28 valeurs concordent.** J'ai aussi joué un départ B, le site ayant déjà le contenu de la première publication. À deux postes avec constat, les 1 582 ordres finissent correctement et aucun envoi périmé n'est nécessaire. Ces nombres comptent des ordres possibles et ne mesurent aucune fréquence.

**Troisième poste.** J'impose l'ordre B, C puis D pour les trois publications des notes. Chaque commande prend la source courante au début de la fabrication, dispose de deux reprises et effectue son constat. Les envois sont instantanés, les fabrications réussissent, aucune suppression ne franchit le seuil. J'ai distingué les retards annoncés des retards silencieux.

| Départ | Ordres | Avec au moins un abandon signalé | Retards finaux, signalés ou non |
| --- | ---: | ---: | ---: |
| A | 2 034 902 284 | 56 783 883 | 0 |
| D | 2 015 811 340 | 56 925 831 | 0 |

Une commande peut donc renoncer alors qu'une autre a déjà rattrapé le site. Le croquis 05 tranche trop vite en affirmant le retard après le troisième changement. Signaler l'abandon et demander un constat de l'état final. D04 étape 2 donne à la commande le dépôt qu'elle vient de construire. En faisant démarrer chaque fabrication avec cette publication précise, au lieu de prendre la plus récente, le nombre d'ordres change mais le résultat sur les retards reste le même dans les deux départs.

**Pourquoi le constat fonctionne dans ce modèle.** Si le dernier envoi est déjà périmé quand il part, le contrôle suivant le voit. Si le retrait survient plus tard, sa propre mise à jour doit encore se terminer. Ces deux arguments supposent que le serveur a fini d'écrire lors du constat, que le constat obtient une réponse et que les reprises peuvent corriger le site. Le [programme, lignes 97 à 107](../../scripts/ordres_de_passage.py) traite l'envoi en un seul pas et le constat comme une lecture toujours disponible.

**Un arrêt prévu par la spécification suffit à prolonger le retard.** Rejouer le quatrième cas de T27 avec cinq notes nouvelles au lieu de la seule Lambda. A compte 14 copies. Le premier poste envoie tardivement 19 copies. Le second avait déjà retiré les cinq notes sans avoir eu à modifier le site. La reprise du premier doit donc supprimer 5 copies sur 19, soit plus du quart. H72 impose l'arrêt. Le retrait est en attente d'une confirmation. Ce cas est signalé, mais les copies peuvent rester en ligne au-delà de la durée d'une mise à jour. Conserver le seuil et indiquer dans le compte rendu que le premier envoi est parti, puis que la **reprise** s'est arrêtée. Un simple « Rien n'a été envoyé » serait faux à l'échelle de la commande. Préciser cette limite dans H111, D04 et la question 24.

## 5. Suivi des seize remarques

Les numéros reprennent le [tableau de Claude](README.md#troisième-rapport-de-codex). Les cas couverts le sont dans les textes de la proposition. Les programmes du site qui devront passer les essais restent à réaliser.

| N° | Vérification et suite proposée |
| ---: | --- |
| 1 | **Cas de Lambda couvert.** H95, H111, H112, D04, S12, S15 et T27 prévoient le constat même sans envoi et le retour à J2. L'envoi de l'auteur s'arrête avec une alerte si les notes ont bougé. Voir les limites des sections 1 et 4. |
| 2 | **Cas initial couvert.** H113, S19, T35, R19 et [lots](../lots.md) placent bien le branchement avant l'envoi. Le réglage manquant après ouverture reste à traiter. |
| 3 | **Couvert.** Les reprises repassent par le contrôle et le maximum porte sur l'ensemble des causes. Les [contrôles](../analyse/controles.md) précisent les limites du calcul. |
| 4 | **Couvert.** H107, D04, croquis 05 K et T27 distinguent les deux expirations et la bonne commande à relancer. |
| 5 | **Partiel.** H114, T27, T35 et R13 signalent l'interruption et les réponses perdues. Ajouter la validation tardive, la panne au constat et les interruptions de la section 2. |
| 6 | **Couvert pour le cas demandé.** D04 prend le tour, compare l'enregistrement au plan et T33 rejoue l'écriture concurrente. Préserver aussi le travail déjà préparé dans l'index de l'auteur lors d'un refus. |
| 7 | **Cas initial couvert.** H63, H115, D05, D12 et T11 écartent la retouche locale et la copie jamais envoyée. Vérifier la concordance du fichier et de sa ligne de registre avant conservation. |
| 8 | **Choix défendable.** H115, T3 et T26 prévoient l'exception et l'inclusion circulaire. Le croquis 05 ligne 5 compte les copies touchées, H115 compte les liens. Essayer deux liens absents dans la même copie. Voir aussi la section 3. |
| 9 | **Cas initial couvert.** H38, H109, D08 et T36 gardent le lien vers la note française originale, conformément à Q6. Préciser le cas d'une ancienne copie bilingue gardée. |
| 10 | **Cas initial couvert.** H72, D05, S21, T34 et R21 lient la confirmation à la liste et à la base. Essayer aussi une liste identique après un changement de la seule branche du site. La dernière phrase de R21 indique encore que « le bon nombre » est accepté. Préciser qu’il faut la commande complète. Faire présenter la liste que l'auteur confirme, au moins par un relevé local accessible depuis le compte rendu. |
| 11 | **Couvert pour G3.** H83, H110, [D06, lignes 58 et 59](../decisions/D06-verification-et-remplacement.md) et R11 s'accordent sur la lecture unique et sur l'échec de lecture du français. En cas de retrait déjà établi, faire primer le masquage si la lecture de l'autre fichier échoue. |
| 12 | **Cas initial couvert.** H20, H110, D06, croquis 04 et T22 vérifient les deux fichiers. T32 joue la borne en français. Ajouter dix puis onze paires à relire en anglais. Dans T28, préciser si le visiteur rouvre la page après cinq minutes. D06 décrit la vérification à l'ouverture. |
| 13 | **Couvert.** H106, D04, S12 et T33 distinguent la reprise automatique de la protection du dossier de l'auteur. Vérifier aussi l'arrêt après un envoi accepté quand le constat décèle un changement. |
| 14 | **Couvert pour les cas demandés.** H96 et R16 contrôlent les adresses intermédiaires, le repère perdu et les écarts de contenu. |
| 15 | **Partiel.** La ligne « Notes » et les deux révisions sont présentes. Lier les deux repères et distinguer un constat incomplet d'une réussite, section 2. |
| 16 | **Les cinq cas précédents sont corrigés.** Les 34 épreuves prévues passent. Les limites restantes sont décrites ci-dessous. |

Les renvois complémentaires du suivi sont présents. T33 et T36 distinguent la première traduction avec et sans le lot 9, T36 reprend l'exception d'adresse de T14, D03 et D09 décrivent le repli de H108, R19 distingue les types de pages et R04 joue l'inclusion datée puis refusée. Les questions 21 et 24 isolent le choix du poste et du verrou. Les opérations du coffre, les CV, le chronométrage et les listes à relire restent à part. La réponse Q1 demande l'enchaînement. H112 reste une hypothèse.

## 6. Contrôles éprouvés

Sur une copie isolée de `docs/` et `js/`, `make -C docs controle` réussit et les fichiers régénérés sont identiques. Je retrouve 115 hypothèses, dont 5 nouvelles et 13 reprises, et 58 essais, dont 2 nouveaux et 23 lignes reprises. Les 34 épreuves prévues par [le programme de vérification des contrôles](../../scripts/eprouver_verifier.py) obtiennent bien les refus attendus.

J'ai lancé le contrôle complet sur huit copies supplémentaires avec une seule modification par copie. Le lot 7 qui cite un essai T100 absent est refusé. Les **sept autres modifications** passent. Les deux premières méritent la priorité, car elles font disparaître la structure d'un tableau entier.

| Modification reproductible | Effet observé et proposition |
| --- | --- |
| 1 et 2. Réduire à deux colonnes la ligne de séparation sous les titres, dans le tableau de D04 puis, séparément, dans celui des essais T | Avec `markdown-it` configuré pour les tableaux, chacun des deux documents passe de six tableaux à cinq. [`ordres_de_passage.py`](../../scripts/ordres_de_passage.py) saute la ligne de séparation, [`verifier.py`](../../scripts/verifier.py) ne compare pas sa largeur à celle des titres. Comparer les trois largeurs, titres, séparateur et corps. |
| 3 et 4. Dans l'en-tête YAML, donner à D04 le numéro 5, puis dans un autre essai à S19 le numéro 18 | Les noms de fichiers restent justes. Vérifier aussi leur concordance avec le champ `numero`. |
| 5. Recopier la ligne T35 avec le numéro en gras, `**T35**` | Le rendu présente deux fois T35. Le programme ignore la seconde ligne. Contrôler chaque ligne du tableau attendu et refuser un identifiant illisible. |
| 6. Vider la cellule de description du lot 7 en gardant ses essais | Le lot a toujours sa démonstration. Contrôler séparément que la description du lot est renseignée. |
| 7. Remplacer le contenu de la deuxième cellule de T35 par un commentaire HTML contenant « à compléter » | Le texte est invisible au lecteur. Vérifier le texte rendu de la cellule sur les cas où le contenu visible est obligatoire. |

**Périmètre de la vérification.** Les décomptes viennent d'un modèle et les essais Git d'un dépôt temporaire. Aucun incident réel n'a été provoqué ou observé. Les 58 essais fonctionnels restent à exécuter lors de la réalisation. Je n'ai lu ni le coffre ni ses scripts pendant ce tour. Je n'ai lancé aucune publication, traduction ou mise en ligne. Seul ce rapport est ajouté au projet.

## Annexe. Reproduire les décomptes

Ce programme Python autonome utilise uniquement la bibliothèque standard. Il additionne les chemins qui aboutissent à chaque situation finale. Les quatre premiers nombres correspondent aux colonnes de D04. Le cinquième compte les retards finaux accompagnés d'un abandon signalé. La règle `libre` simule des postes distincts. Dans le cas à trois postes, C désigne la publication intermédiaire. Dans le champ de phase, C désigne le constat après envoi.

```python
from collections import Counter
from functools import lru_cache

def compter(depart, regle, constat, maximum, n=2):
    # Une commande porte sa phase, le contenu voulu, sa base et le nombre de reprises.
    # P publie, M prend la base, V vérifie, E envoie, C constate, F termine.
    fin = ("-", None, None, 0)
    @lru_cache(None)
    def suite(notes, site, revision, commandes):
        if all(c == fin for c in commandes):
            return Counter({(notes != site, False, False): 1})
        resultat = Counter()
        for i, (phase, voulu, base, essais) in enumerate(commandes):
            if phase == "-":
                continue
            pris = regle != "libre" and any(
                j != i and c[0] in "VECF" for j, c in enumerate(commandes))
            p, s, r = notes, site, revision
            erreur = perime = False
            action = fin
            if phase == "P":
                if n == 3 and i == 2 and commandes[1][0] == "P":
                    continue  # ordre imposé des publications B, C, D
                if pris and regle == "tour":
                    continue
                p = "D" if i == n - 1 else "C"
                action = ("M", None, None, 0)
            elif phase == "M":
                if not pris:
                    action = ("V", p, r, 0)
                elif regle != "abandon":
                    continue
            elif ((phase in "VE" and base != r) or
                  (phase in "VC" and voulu != p)):
                if essais < maximum:
                    action = ("V", p, r, essais + 1)
                else:
                    erreur = True
            elif phase == "V":
                action = ("E", voulu, base, essais)
            elif phase == "E":
                if s != voulu:
                    s, r, perime = voulu, r + 1, voulu != p
                action = ("C" if constat else "F", voulu, base, essais)
            elif phase == "C":
                action = ("F", voulu, base, essais)
            etat = commandes[:i] + (action,) + commandes[i+1:]
            for (retard, e, v), k in suite(p, s, r, etat).items():
                resultat[retard, erreur or e, perime or v] += k
        assert resultat
        return resultat
    debut = (("V", "B", 0, 0),) + (("P", None, None, 0),) * (n - 1)
    z = suite("B", depart, 0, debut)
    return (sum(z.values()), sum(k for (d,e,v), k in z.items() if d and not e),
            sum(k for (d,e,v), k in z.items() if v),
            sum(k for (d,e,v), k in z.items() if e),
            sum(k for (d,e,v), k in z.items() if d and e))

for regle, constat, maximum in (("abandon", False, 1), ("attente", True, 2),
                               ("tour", True, 2), ("libre", False, 1),
                               ("libre", True, 2)):
    for x in "AD":
        print(regle, constat, x, compter(x, regle, constat, maximum))
print("Deux postes, B", compter("B", "libre", True, 2))
for x in "AD":
    print("Trois postes", x, compter(x, "libre", True, 2, n=3))
```
