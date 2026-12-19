---
titre: "CF Scénario 12 : Publier des notes et mettre à jour leurs copies"
type: scenario
numero: 12
cas_utilisation: 5
acteur_principal: "Auteur"
nature: "nominal"
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-19
metadata_verifiees: false
crud:
  Note publique:
    C: [2]
    U: [2]
    R: [4, 5]
  Périmètre:
    R: [4]
  Registre des copies:
    R: [5]
    U: [7]
  Copie froide:
    C: [6]
    U: [6]
    R: [5, 8]
  Image:
    C: [7]
  Sommaire:
    U: [7]
  Plan du site:
    U: [7]
  Compte rendu:
    C: [10]
    R: [10]
---
# **Publier des notes et mettre à jour leurs copies**
## Résumé
Michaël a écrit deux nouveaux cours et corrigé cinq notes. Il publie, d'une seule commande, comme il l'a toujours fait. Après l'envoi des notes au dépôt public, la chaîne de publication lance la mise à jour des copies : le générateur de copies crée ce qui manque, refait ce qui a changé, ne touche pas au reste, et envoie le tout au dépôt du site. Michaël n'a qu'à lire le compte rendu.

## Acteurs en jeu
- **Michaël** : l'auteur.
- **Chaîne de publication** : construit et envoie le dépôt public, puis passe la main.
- **Générateur de copies** : fait la mise à jour des copies.
- **GitHub** : reçoit le dépôt public et le dépôt du site.
- **Hébergeur** : met le site en ligne.

## Prérequis
- Nous sommes le 6 décembre 2026. Depuis la publication précédente, Michaël a ajouté deux cours et corrigé cinq notes du périmètre.
- Le site porte 164 copies froides, toutes datées du 1er décembre, jour de la mise en service (scénario 19).
- La chaîne de publication sait où se trouve le dépôt du site (scénario 19, étape 8).
- Les cours et les projets ne sont pas encore ouverts à la traduction : cette publication ne traduit rien dans le périmètre.

## Étapes du scénario
1. Michaël tape `make publier POUSSER=1` dans son coffre.
2. La chaîne de publication fait ses contrôles, construit le dépôt public et l'envoie à GitHub, comme elle l'a toujours fait. Les deux nouveaux cours et les cinq corrections sont publiés.
3. Elle lance la mise à jour des copies. Le générateur de copies se procure un exemplaire à jour du dépôt du site, réservé à cet usage.
4. Il lit le périmètre, `cours` et `projets`, puis parcourt le dépôt public que la chaîne vient de construire. À chaque note, il applique le garde-fou de publication.
5. Il met chaque note en forme et la compare, grâce au registre des copies, à la copie froide qui existe : 2 copies manquent, 5 ont changé, 159 sont identiques.
6. Il écrit les 7 copies, avec pour date de copie le 6 décembre 2026. Il ne touche pas aux 159 autres : elles gardent leur date, le 1er décembre.
7. Il pose sur le site les images des deux nouveaux cours, refait le sommaire des cours et le plan du site, et met à jour le registre des copies.
8. Il contrôle son travail : chaque copie froide porte son bandeau de copie et son adresse de référence, et aucun lien d'une copie ne mène à une page qui n'existe pas.
9. Il enregistre le tout dans le dépôt du site, sous un message qui ne donne que des nombres. Il s'assure auprès de GitHub que ni le dépôt public ni le dépôt du site n'ont changé pendant son travail, puis envoie à GitHub. L'envoi fait, il redemande à GitHub où en est le dépôt public : il n'a pas changé depuis l'étape 2. L'hébergeur met le site en ligne dans les minutes qui suivent.
10. Le générateur de copies écrit le compte rendu, que Michaël lit : « Copies froides : 2 créées, 5 refaites, 0 supprimée, 159 inchangées. Pages nouvelles : cours/Podman.md, cours/Buildah.md. Anglais : aucune traduction dans le périmètre. 1 copie dépasse 2 Mo : cours/Obsidian OSIA… Envoi au dépôt du site : fait. »

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant M as Michaël
    participant C as Chaîne de publication
    participant Gen as Générateur de copies
    participant G as GitHub
    participant H as Hébergeur
    M->>C: make publier POUSSER=1
    C->>G: Envoie le dépôt public
    C->>Gen: Lance la mise à jour des copies
    Gen->>G: Prend un exemplaire du dépôt du site
    Gen->>Gen: Garde-fou, mise en forme, comparaison
    Gen->>Gen: 2 créées, 5 refaites, 159 inchangées
    Gen->>Gen: Sommaires, plan du site, registre, contrôle
    Gen->>G: Envoie au dépôt du site
    G->>H: Le site est mis en ligne
    Gen-->>M: Compte rendu
```

C'est la réponse Q1 : la mise à jour se fait avec `make publier`, sans autre geste. Le compte rendu nomme chaque page nouvelle : c'est le dernier moment où l'auteur peut voir qu'une note qu'il croyait privée vient d'être mise en ligne (hypothèse H73). L'ordre compte : les notes d'abord, les copies ensuite, pour qu'une copie froide n'existe jamais avant son original. Lancée sans `POUSSER`, la commande fait les étapes 3 à 8 dans un dossier provisoire et le compte rendu se termine par « Rien n'a été envoyé » : c'est la simulation que la chaîne de publication offre déjà. Une copie retrouvée identique n'est pas réécrite : c'est ce qui rend lisible, dans le dépôt du site, ce que chaque publication a changé.

Cas d'utilisation : « Mettre à jour les copies ». Retour à l'analyse : [analyse.md](../analyse.md).
