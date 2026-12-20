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
date_modification: 2026-12-20
metadata_verifiees: false
crud:
  Modèle de page:
    U: [1]
    R: [3]
  Note publique:
    R: [3, 8]
  Copie froide:
    U: [3]
    R: [6, 8]
  Sommaire:
    U: [3]
  Plan du site:
    U: [3]
  Registre des copies:
    U: [3]
    R: [8]
  Compte rendu:
    C: [4, 9]
    R: [4, 9]
---
# **Changer la présentation des copies**
## Résumé
Les copies froides ne changent pas seulement quand les notes changent : le modèle de page aussi évolue. Michaël en modifie le pied de page et refait toutes les copies, depuis son dossier de travail du site, sans rien publier. Quand il demande l'envoi, la commande refait tout une seconde fois : pas un fichier ne change, et c'est à cette condition qu'elle envoie.

## Acteurs en jeu
- **Michaël** : l'auteur.
- **Générateur de copies** : refait les copies, les enregistre et les envoie.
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
7. Il enregistre sa retouche du modèle de page, puis tape `make copies POUSSER=1`.
8. Le générateur de copies refait la mise à jour, à partir du dépôt public tel que GitHub le donne à cet instant. Rien n'a changé depuis l'étape 3 : chaque fichier est bien celui que le registre des copies décrit, et aucun n'est réécrit. Il enregistre alors les 168 copies froides et envoie le tout à GitHub. L'envoi fait, il redemande à GitHub où en est le dépôt public : il n'a pas changé. L'hébergeur met le site en ligne.
9. Le générateur de copies écrit le compte rendu, que Michaël lit : « Copies froides : 0 créée, 0 refaite, 0 supprimée, 168 inchangées. […] Envoi au dépôt du site : fait (0 créée, 168 refaites, 0 supprimée depuis le dernier enregistrement). »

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
    M->>M: Relit, puis enregistre sa retouche du modèle de page
    M->>Gen: make copies POUSSER=1
    Gen->>G: Lit le dépôt public du moment
    Gen->>Gen: Refait tout, rien n'a changé
    Gen->>G: Enregistre et envoie le dépôt du site
    G->>H: Le site est mis en ligne
    Gen-->>M: Compte rendu, 168 inchangées, envoi fait
```

Les étapes 8 et 9 sont le vrai sujet : à entrées égales, le générateur de copies produit les mêmes fichiers, à l'octet près. C'est ce qui permet de ne pas réécrire une copie inchangée (scénario 12), donc de lui garder sa date de copie. C'est aussi ce qui permet d'envoyer sans risque. Michaël vient de modifier le site à la main et veut relire avant de mettre en ligne ; mais il n'enregistre ni n'envoie lui-même les copies qu'il a relues. La commande les refait d'abord, à partir du dépôt public du moment, et n'envoie que si rien n'a changé (hypothèse H106). Si une note avait été retirée entre l'étape 3 et l'étape 7, la commande aurait supprimé sa copie et se serait arrêtée sans rien envoyer, pour que Michaël relise. Si l'envoi de l'étape 8 n'avait pas abouti, parce que le dépôt du site avait changé ou que GitHub n'avait pas répondu, elle aurait retiré l'enregistrement qu'elle venait de faire, sans toucher au reste de l'exemplaire : un envoi resté sans réponse se ferme depuis le coffre, par la reprise ; puis Michaël remet son exemplaire à jour, et reprend à l'étape 2 (hypothèses H106 et H116 ; les gestes sont dans la [mise en place](../../mise-en-place.md)). Toutes les copies portent maintenant la date du 12 janvier, et c'est exact : elles ont été refaites ce jour-là à partir du dépôt public de ce jour-là. Une retouche du modèle de page redate donc toutes les copies ; le compte rendu le dit, pour que ce ne soit pas une surprise à la publication suivante. Changer une couleur ou un caractère ne refait rien : ils sont dans une feuille de style, pas dans le modèle de page (hypothèse H65).

Cas d'utilisation : « Mettre à jour les copies ». Retour à l'analyse : [analyse.md](../analyse.md).
