---
titre: "CF Scénario 18 : Livrer la traduction d'un cours"
type: scenario
numero: 18
cas_utilisation: 7
acteur_principal: "Traducteur automatique"
nature: "acteur automatique"
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-17
metadata_verifiees: false
crud:
  Note publique:
    R: [2, 4]
  Traduction:
    C: [2]
    R: [4]
  Copie froide:
    C: [5]
    U: [6]
  Sommaire:
    C: [7]
  Plan du site:
    U: [7]
  Registre des copies:
    U: [7]
    R: [10]
  Compte rendu:
    C: [9]
    R: [9]
  Page d'accueil:
    R: [10]
---
# **Livrer la traduction d'un cours**
## Résumé
Michaël fait traduire ses cours en anglais. Le traducteur automatique livre la traduction du cours « Docker » dans le dépôt public. La mise à jour des copies qui suit crée la copie froide anglaise, relie les deux langues dans les deux sens, et ouvre le premier sommaire anglais. C'est la première page anglaise du périmètre.

## Acteurs en jeu
- **Traducteur automatique** : l'acteur principal.
- **Michaël** : l'auteur ; lance la commande.
- **Chaîne de publication** : envoie la traduction au dépôt public.
- **Générateur de copies** : crée la copie froide anglaise.
- **Sarah** : une visiteuse ; ouvre la page d'accueil, à la fin.

## Prérequis
- Nous sommes le 20 décembre 2026. Aucune note du périmètre n'a de traduction : le site n'a aucune copie froide anglaise.
- Le cours « Docker » est une note publique.
- Pour ce premier essai, Michaël ne fait traduire qu'une note : le cours « Docker ».

## Étapes du scénario
1. Michaël tape `make traduire=anglais DOSSIER=cours/Docker.md POUSSER=1` dans son coffre.
2. Le traducteur automatique traduit ce cours. Il range la traduction sous le même chemin et le même nom de fichier que la note source, dans le dossier des traductions anglaises. L'en-tête de la traduction porte son propre identifiant, la langue anglaise, l'identifiant et l'empreinte de sa note source, et dit qu'elle n'est pas relue.
3. La chaîne de publication envoie la traduction au dépôt public. L'envoi fait, elle lance la mise à jour des copies.
4. Le générateur de copies trouve une traduction qui n'a pas de copie froide. Il applique le garde-fou de publication à la traduction et à sa note source, qui est la note française du même chemin : elle porte bien l'identifiant que la traduction désigne.
5. Il crée la copie froide anglaise, à l'adresse `/note/en/cours/docker.html` : même nom que la copie française, sous la racine anglaise. Elle porte le bandeau de copie en anglais et l'avis de traduction.
6. Il refait la copie froide française du cours « Docker » : elle reçoit un lien « English ». Chacune des deux copies déclare l'autre langue aux moteurs de recherche.
7. Il crée le sommaire anglais des cours et le sommaire général anglais, ajoute les adresses anglaises au plan du site, et met à jour le registre des copies.
8. Dans la copie anglaise, il fait porter la mention « (in French) » aux liens qui mènent à des cours sans traduction ; ces liens visent les copies françaises.
9. Il envoie le tout au dépôt du site et écrit le compte rendu, que Michaël lit : « Copies froides : 1 créée, 1 refaite, 0 supprimée, 165 inchangées. Anglais : 1 des 91 cours, 0 des 59 projets. […] Envoi au dépôt du site : fait. »
10. Sarah ouvre la page d'accueil, affichée en anglais. La page lit le registre des copies : son lien vers les cours conduit désormais Sarah au sommaire anglais.

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant M as Michaël
    participant T as Traducteur automatique
    participant C as Chaîne de publication
    participant Gen as Générateur de copies
    participant G as GitHub
    M->>T: make traduire=anglais DOSSIER=cours/Docker.md POUSSER=1
    T->>T: Traduit « Docker », retient l'empreinte de la note source
    T->>C: Remet la traduction
    C->>G: Envoie au dépôt public
    C->>Gen: Lance la mise à jour des copies
    Gen->>Gen: Garde-fou sur la traduction et sa note source
    Gen->>Gen: Copie anglaise, lien « English », sommaire anglais
    Gen->>G: Envoie au dépôt du site
    Gen-->>M: Compte rendu, anglais 1 des 91 cours
```

L'adresse anglaise reprend le nom français du fichier : le titre d'une traduction est retraduit par un modèle et peut changer d'une fois sur l'autre, le nom du fichier non (hypothèse H10). Les deux copies se déclarent l'une l'autre : un moteur de recherche qui ne lit qu'un sens de la déclaration n'en tient pas compte. Si la commande de traduction n'enchaînait pas sur la mise à jour des copies (hypothèse H24), la copie anglaise n'apparaîtrait qu'à la publication suivante. Une traduction qui désignerait une autre note que la note française de son chemin n'aurait pas de copie froide : le générateur de copies l'écarterait (hypothèse H102).

Cas d'utilisation : « Publier une traduction ». Retour à l'analyse : [analyse.md](../analyse.md).
