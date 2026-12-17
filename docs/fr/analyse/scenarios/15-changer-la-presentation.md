---
titre: "CF Scénario 15 : Changer la présentation des copies"
type: scenario
numero: 15
cas_utilisation: 5
acteur_principal: "Auteur"
nature: "nominal"
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-16
metadata_verifiees: false
crud:
  Modèle de page:
    U: [1]
    R: [3]
  Note publique:
    R: [3]
  Copie froide:
    U: [3]
    R: [6]
  Sommaire:
    U: [3]
  Plan du site:
    U: [3]
  Registre des copies:
    U: [3]
  Compte rendu:
    C: [4, 9]
    R: [4, 9]
---
# **Changer la présentation des copies**
## Résumé
Les copies froides ne changent pas seulement quand les notes changent : le modèle de page aussi évolue. Michaël en modifie le pied de page et refait toutes les copies, depuis son dossier de travail du site, sans rien publier. Relancée aussitôt, la même commande ne change plus un seul fichier.

## Acteurs en jeu
- **Michaël** : l'auteur.
- **Générateur de copies** : refait les copies.
- **GitHub** : donne le dépôt public ; reçoit le dépôt du site.
- **Hébergeur** : met le site en ligne.

## Prérequis
- Nous sommes le 12 janvier 2027. Le site porte 168 copies froides, 166 françaises et 2 anglaises, toutes identiques à leur original.
- Michaël travaille dans son exemplaire du dépôt du site.

## Étapes du scénario
1. Michaël reformule le pied de page des copies, dans le modèle de page du site.
2. Il tape `make copies` dans son exemplaire du dépôt du site.
3. Le générateur de copies constate que le modèle de page a changé. Il lit le dépôt public tel qu'il est sur GitHub à cet instant, et refait toutes les copies froides dans le dossier de travail, avec les sommaires, le plan du site et le registre des copies. Chaque copie reçoit pour date de copie le 12 janvier 2027.
4. Le générateur de copies écrit le compte rendu, que Michaël lit : « Copies froides : 0 créée, 168 refaites, 0 supprimée, 0 inchangée. Le modèle de page a changé : toutes les copies sont refaites. […] Rien n'a été envoyé. »
5. Il regarde ce qui a changé : dans chaque copie, le pied de page et la date de copie, rien d'autre.
6. Il ouvre deux copies froides dans son navigateur, d'abord sans JavaScript, puis avec.
7. Il enregistre le tout et l'envoie lui-même à GitHub. L'hébergeur met le site en ligne.
8. Il tape de nouveau `make copies`.
9. Le générateur de copies écrit le compte rendu, que Michaël lit : « Copies froides : 0 créée, 0 refaite, 0 supprimée, 168 inchangées. […] Rien n'a été envoyé. »

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant M as Michaël
    participant Gen as Générateur de copies
    participant G as GitHub
    participant H as Hébergeur
    M->>M: Reformule le pied de page des copies
    M->>Gen: make copies
    Gen->>G: Lit le dépôt public du moment
    Gen->>Gen: Refait les 168 copies
    Gen-->>M: Compte rendu, 168 refaites, rien d'envoyé
    M->>G: Enregistre et envoie le dépôt du site
    G->>H: Le site est mis en ligne
    M->>Gen: make copies
    Gen-->>M: Compte rendu, 168 inchangées
```

Les étapes 8 et 9 sont le vrai sujet : à entrées égales, le générateur de copies produit les mêmes fichiers, à l'octet près. C'est ce qui permet de ne pas réécrire une copie inchangée (scénario 12), donc de lui garder sa date de copie. Ici, Michaël envoie lui-même : il vient de modifier le site à la main et veut relire avant de mettre en ligne. Toutes les copies portent maintenant la date du 12 janvier, et c'est exact : elles ont été refaites ce jour-là à partir du dépôt public de ce jour-là. Une retouche du modèle de page redate donc toutes les copies ; le compte rendu le dit, pour que ce ne soit pas une surprise à la publication suivante. Changer une couleur ou un caractère ne refait rien : ils sont dans une feuille de style, pas dans le modèle de page (hypothèse H65).

Cas d'utilisation : « Mettre à jour les copies ». Retour à l'analyse : [analyse.md](../analyse.md).
