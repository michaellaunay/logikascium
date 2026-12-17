---
titre: "CF Scénario 22 : Écarter une traduction dont l'en-tête ne se lit pas"
type: scenario
numero: 22
cas_utilisation: 7
acteur_principal: "Générateur de copies"
nature: "panne"
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-17
metadata_verifiees: false
crud:
  Traduction:
    C: [2]
    R: [3]
  Note publique:
    R: [3]
  Copie froide:
    C: [5]
    U: [5]
  Sommaire:
    U: [5]
    R: [7]
  Plan du site:
    U: [5]
  Registre des copies:
    U: [5]
  Compte rendu:
    C: [6]
    R: [6]
---
# **Écarter une traduction dont l'en-tête ne se lit pas**
## Résumé
Michaël fait traduire dix cours d'un coup. Le traducteur automatique en livre dix, mais l'une des traductions a un en-tête abîmé : le générateur de copies ne peut pas y lire si elle est publique. Dans le doute, il n'en fait pas de copie froide, traite les neuf autres, et le dit. Le cours reste lisible en français, et les liens qui y mènent continuent de prévenir.

## Acteurs en jeu
- **Générateur de copies** : l'acteur principal.
- **Traducteur automatique** : livre les traductions.
- **Michaël** : l'auteur ; lance la commande et lit le compte rendu.
- **Chaîne de publication** : envoie les traductions au dépôt public.
- **Sarah** : une visiteuse.

## Prérequis
- Nous sommes le 3 février 2027. Le site porte 166 copies froides ; un seul cours a une traduction, « Docker ».
- Depuis la veille, le périmètre est fait des dossiers `cours` et `chantiers` (scénario 21).
- Dans la traduction du cours « Git », le traducteur automatique a écrit un titre que l'en-tête ne supporte pas : l'en-tête ne se lit plus.

## Étapes du scénario
1. Michaël tape `make traduire=anglais DOSSIER=cours LIMITE=10 POUSSER=1` dans son coffre.
2. Le traducteur automatique livre dix traductions. La chaîne de publication les envoie au dépôt public, puis lance la mise à jour des copies.
3. Le générateur de copies applique le garde-fou de publication à chaque traduction et à sa note source. Pour la traduction du cours « Git », il ne parvient pas à lire l'en-tête : il ne peut pas savoir si elle est publique.
4. Il ne fabrique pas de copie froide pour cette traduction. La copie froide française du cours « Git » reste telle qu'elle est, sans lien « English ».
5. Il crée les neuf autres copies froides anglaises, refait les neuf copies françaises qui reçoivent un lien « English », le sommaire anglais des cours, le plan du site et le registre des copies.
6. Il envoie le tout au dépôt du site et écrit le compte rendu, que Michaël lit : « **1 note écartée : son en-tête ne se lit pas.** locale/en/cours/git.md. Aucune copie n'en est faite. Copies froides : 9 créées, 9 refaites, 0 supprimée, 157 inchangées. […] Anglais : 10 des 91 cours, 0 des 58 chantiers. […] Envoi au dépôt du site : fait. » La commande se termine en erreur.
7. Sarah ouvre le sommaire anglais des cours. Elle y lit « 10 of 91 courses are available in English. » ; « Git » n'y figure pas. Dans la copie froide anglaise du cours « Docker », le lien vers ce cours porte toujours la mention « (in French) ».
8. Le lendemain, Michaël fait refaire cette traduction. Cette fois l'en-tête se lit : la mise à jour des copies crée la copie froide anglaise du cours « Git ».

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant M as Michaël
    participant T as Traducteur automatique
    participant C as Chaîne de publication
    participant Gen as Générateur de copies
    participant S as Sarah
    M->>T: make traduire=anglais DOSSIER=cours LIMITE=10 POUSSER=1
    T->>C: Dix traductions
    C->>Gen: Lance la mise à jour des copies
    Gen->>Gen: Garde-fou de publication, un en-tête ne se lit pas
    Gen->>Gen: Neuf copies anglaises créées, une traduction écartée
    Gen-->>M: Compte rendu, 1 note écartée, erreur
    S->>Gen: Ouvre le sommaire anglais des cours
    Note over S: Dix cours en anglais, « Git » n'y est pas
```

Une traduction est écrite par un modèle : c'est le seul texte du dépôt public que personne n'a relu. Le générateur de copies ne répare rien et ne devine rien. Un en-tête qui ne se lit pas ne prouve pas que la note est privée ; il empêche seulement de prouver qu'elle est publique, et cela suffit pour ne pas la copier (hypothèse H81). La même règle écarte une traduction dont la note source n'est plus publique (scénario 14), et une traduction qui ne désigne pas la note française de son chemin (hypothèse H102). Le sommaire anglais ne montre le cours « Git » à aucun visiteur, que son navigateur exécute JavaScript ou non : un sommaire qui se corrige applique le même garde-fou de publication avant d'écrire une ligne (hypothèse H98). Le nom du fichier écarté ne s'affiche qu'à l'écran de l'auteur : le message de l'enregistrement, public, dit seulement « 1 note écartée ».

Cas d'utilisation : « Publier une traduction ». Retour à l'analyse : [analyse.md](../analyse.md).
