---
titre: "CF Scénario 16 : Retirer une note du domaine public"
type: scenario
numero: 16
cas_utilisation: 6
acteur_principal: "Auteur"
nature: "nominal"
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-23
metadata_verifiees: false
crud:
  Note publique:
    D: [2]
  Traduction:
    D: [2]
  Registre des copies:
    R: [3]
    U: [4]
  Copie froide:
    D: [4]
    U: [5]
  Lien mort:
    C: [5]
  Image:
    D: [4]
  Sommaire:
    U: [4]
    D: [4]
  Page relais:
    D: [4]
  Plan du site:
    U: [4]
  Compte rendu:
    C: [6]
    R: [6]
  Page introuvable:
    R: [7, 8]
---
# **Retirer une note du domaine public**
## Résumé
Le stage est pourvu : Michaël retire la note « Lulilo : sujet de stage ». Elle quitte le dépôt public à la publication. La mise à jour des copies qui suit supprime sa copie froide et celle de sa traduction, leurs lignes dans les sommaires et dans le plan du site. L'adresse répond désormais « introuvable ». Le texte, lui, reste dans l'historique du dépôt du site : c'est accepté.

## Acteurs en jeu
- **Michaël** : l'auteur.
- **Chaîne de publication** : reconstruit le dépôt public sans la note.
- **Générateur de copies** : supprime les copies orphelines.
- **Hébergeur** : sert la page introuvable.
- **Robot** : constate que la page n'existe plus.

## Prérequis
- Nous sommes le 18 janvier 2027. La note « Lulilo : sujet de stage » est publique ; elle a une traduction, une copie froide française et une copie froide anglaise.
- Elle montre une photo du prototype, qu'aucune autre note n'utilise.
- La note « Lulilo : note de présentation » la cite.
- C'est le seul projet qui ait une traduction : le sommaire anglais des projets ne liste qu'elle.
- Elle a été renommée une fois : une page relais conduit de son ancienne adresse à l'actuelle.

## Étapes du scénario
1. Michaël retire la note avec la commande `depublier` de son coffre, refait ses notes d'index et enregistre son travail.
2. Il tape `make publier POUSSER=1`. La chaîne de publication reconstruit le dépôt public sans la note. Elle supprime aussi sa traduction, puisque sa note source a disparu. Le tout est envoyé à GitHub.
3. La mise à jour des copies commence. Le générateur de copies trouve dans le registre des copies deux copies froides dont l'original n'existe plus : ce sont des copies orphelines.
4. Il les supprime toutes les deux. Il enlève leurs lignes des sommaires français et anglais, leurs adresses du plan du site et leurs entrées du registre des copies. Il supprime du site l'image que seule cette note montrait, la page relais qui menait à la note, et le sommaire anglais des projets, qui n'a plus rien à lister.
5. Il refait la copie froide de la note « Lulilo : note de présentation » : le lien vers la note retirée y devient un lien mort.
6. Il envoie le tout au dépôt du site et écrit le compte rendu, que Michaël lit : « Copies froides : 0 créée, 1 refaite, 2 supprimées, 165 inchangées. Anglais : 1 des 91 cours, 0 des 58 projets. […] Envoi au dépôt du site : fait. Pour savoir si l'hébergeur a suivi : `make copies EN_LIGNE=1` ». Quelques minutes plus tard, Michaël tape cette commande : elle lui répond que le site sert ce que la mise à jour a envoyé, et que les adresses retirées ne répondent plus.
7. Un visiteur ouvre l'adresse qu'avait la copie, `/note/fr/projets/lulilo/lulilo-sujet-de-stage.html`. L'hébergeur lui sert la page introuvable, qui donne les liens vers les sommaires. Si JavaScript fonctionne sur son poste, la page cherche d'abord la note dans le dépôt public : elle n'y est plus, et la page garde son texte, sans nommer la note.
8. Le robot d'un moteur de recherche revient sur cette adresse et reçoit la même réponse, « introuvable ». Le moteur de recherche cesse de proposer la page, dans un délai qui lui appartient.

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant M as Michaël
    participant C as Chaîne de publication
    participant Gen as Générateur de copies
    participant G as GitHub
    participant H as Hébergeur
    M->>C: depublier, puis make publier POUSSER=1
    C->>G: Dépôt public sans la note ni sa traduction
    C->>Gen: Lance la mise à jour des copies
    Gen->>Gen: Deux copies orphelines
    Gen->>Gen: Supprime copies, lignes, adresses, entrées
    Gen->>G: Envoie au dépôt du site
    Gen-->>M: Compte rendu, 2 supprimées
    Note over H: L'adresse de la copie supprimée répond « introuvable »
```

C'est la réponse Q2 : la copie froide disparaît à la mise à jour, et ici la mise à jour suit la publication dans la même commande. Le retrait ne laisse pas de page d'excuse à l'adresse de la copie supprimée : un moteur de recherche doit comprendre que la page n'existe plus. La recherche que fait la page introuvable n'y change rien : l'hébergeur a déjà répondu « introuvable », et une note retirée ou devenue privée n'est ni affichée ni nommée (hypothèse H128). Le registre des copies ne garde rien de la note retirée, pas même son adresse, qui en dit le titre. Le texte de la copie reste lisible dans l'historique du dépôt du site : la réponse Q2 l'accepte. Le compte rendu dit que les copies sont envoyées, pas que le site a suivi : c'est l'hébergeur qui met le site en ligne, et c'est la commande de l'étape 6 qui le constate (hypothèse H96). Pour une note sensible, l'auteur a répondu le 22 décembre 2026 que la chaîne de publication s'en charge : elle n'envoie au dépôt public que les notes publiques. La chaîne n'efface rien de l'historique du dépôt du site, et ce scénario non plus : ce qu'il faudrait pour en ôter le texte d'une copie est dit ailleurs, et demandé à l'auteur (hypothèses H87 et H134). Dans le dépôt public, la note retirée n'est plus dans la dernière version ; ce que son historique en garde dépend de la chaîne, et ce scénario n'en dit rien.

Cas d'utilisation : « Retirer ou renommer une note ». Retour à l'analyse : [analyse.md](../analyse.md).
