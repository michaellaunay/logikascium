---
titre: "CF Scénario 14 : Refuser une note qui n'est pas publique"
type: scenario
numero: 14
cas_utilisation: 5
acteur_principal: "Générateur de copies"
nature: "garde-fou"
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-22
metadata_verifiees: false
crud:
  Note publique:
    R: [2]
  Copie froide:
    D: [4]
    U: [5]
  Lien mort:
    C: [5]
  Sommaire:
    U: [4]
  Plan du site:
    U: [4]
  Registre des copies:
    U: [4]
  Compte rendu:
    C: [6]
    R: [8]
---
# **Refuser une note qui n'est pas publique**
## Résumé
C'est ce qui ne doit jamais arriver : une note qui ne satisfait pas le garde-fou de publication se trouve dans le dépôt public. La chaîne de publication a ses propres contrôles ; ce scénario décrit ce que fait le générateur de copies s'ils ont laissé passer. Il n'en fait pas de copie froide, supprime celle qui existait, continue avec les autres notes, et alerte.

## Acteurs en jeu
- **Générateur de copies** : l'acteur principal.
- **Chaîne de publication** : a lancé la mise à jour des copies.
- **Michaël** : l'auteur ; lit le compte rendu.

## Prérequis
- Michaël a fait passer la note « Kunereti : budget prévisionnel », du dossier `projets/Kunereti/`, de `confidentialite: publique` à `confidentialite: interne`.
- À la suite d'une erreur de réglage, la chaîne de publication l'a quand même laissée dans le dépôt public.
- Le site porte une copie froide de cette note, faite quand elle était publique.

## Étapes du scénario
1. La chaîne de publication lance la mise à jour des copies.
2. Le générateur de copies lit l'en-tête de la note et lui applique le garde-fou de publication : la note n'est pas publique.
3. Il ne fabrique pas de copie froide pour cette note.
4. Il traite la copie froide qui existait comme une copie orpheline : il la supprime, enlève sa ligne du sommaire, son adresse du plan du site et son entrée du registre des copies.
5. Il continue avec les autres notes. Il refait les copies froides qui citaient la note : le lien y devient un lien mort. Aucune copie froide n'incluait la note : sinon elle aurait été refaite sans la partie incluse, ou supprimée si elle n'avait pas pu être refaite (hypothèse H94).
6. Il place l'alerte en tête du compte rendu : « **ALERTE : 1 note non publique dans le dépôt public.** projets/Kunereti/Kunereti Budget prévisionnel.md porte `confidentialite: interne`. Aucune copie n'en est faite ; celle qui existait est supprimée. **La note est encore lisible sur GitHub, et son ancienne copie dans l'historique du dépôt du site.** » Ces lignes ne s'affichent qu'à l'écran de Michaël.
7. Il envoie le reste au dépôt du site, sous un message qui dit seulement « 1 alerte » : ce message est public, et le nom de la note n'a pas à y figurer. Le compte rendu se termine par : « Envoi au dépôt du site : fait. Pour savoir si l'hébergeur a suivi : `make copies EN_LIGNE=1` ». Puis le générateur de copies termine en erreur, pour que la commande ne passe pas pour réussie.
8. Michaël lit le compte rendu, corrige le réglage et publie de nouveau.

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant C as Chaîne de publication
    participant Gen as Générateur de copies
    participant M as Michaël
    C->>Gen: Lance la mise à jour des copies
    Gen->>Gen: Garde-fou de publication, la note n'est pas publique
    Gen->>Gen: Pas de copie, copie existante supprimée
    Gen->>Gen: Continue avec les autres notes
    Gen-->>M: Compte rendu, ALERTE en tête
    Gen-->>C: Termine en erreur
    M->>C: Corrige et publie de nouveau
```

Le générateur de copies ne peut pas ôter la note de GitHub : il ne peut que refuser de la répéter, et le dire fort. Ce second contrôle ne protège que d'une panne de la chaîne de publication. Il ne protège pas l'auteur de lui-même : une note déclarée publique par erreur passe les deux contrôles, puisqu'ils lisent la même déclaration. Contre cette erreur-là, il n'y a que le compte rendu, qui nomme chaque page nouvelle (scénario 12). Tel qu'il est écrit, le lecteur de notes applique un garde-fou plus lâche : il affiche une note dont l'en-tête manque ou ne se lit pas. Il est durci : le garde-fou de publication est le même pour le générateur de copies, pour le lecteur de notes et pour un sommaire qui se corrige (hypothèses H81 et H98). Avant même la mise à jour des copies, un visiteur dont le navigateur exécute JavaScript ne lit plus la copie : la page relit la note, constate qu'elle n'est plus publique, et masque son texte comme au scénario 8 (hypothèse H82). La même règle vaut pour une traduction : si sa note source n'est pas publique, elle n'a pas de copie. Elle vaut aussi pour ce qui est rangé sous un dossier `brouillons`, depuis la réponse du 22 décembre 2026 : le garde-fou de publication le refuse, l'alerte nomme alors ce dossier, et la chaîne de publication n'en envoie plus. Un brouillon rangé ailleurs, que l'auteur a voulu publier, n'est pas refusé : il a sa copie froide, et la fiche de la note y dit son statut (réponse Q35 ; hypothèses H98, H126, H127 et H140). Et si, ce jour-là, la copie d'une note qui incluait la note refusée ne peut pas être refaite, elle est supprimée elle aussi, plutôt que gardée avec le texte retiré ; tant qu'elle manque, les liens des autres copies mènent à sa note sur GitHub (hypothèses H94 et H109).

Cas d'utilisation : « Mettre à jour les copies ». Retour à l'analyse : [analyse.md](../analyse.md).
