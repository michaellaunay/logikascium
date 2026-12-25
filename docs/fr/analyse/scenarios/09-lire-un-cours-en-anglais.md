---
titre: "CF Scénario 09 : Lire un cours en anglais"
type: scenario
numero: 9
cas_utilisation: 4
acteur_principal: "Visiteur"
nature: "nominal"
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-24
metadata_verifiees: false
crud:
  Page d'accueil:
    R: [1, 2]
  Langue d'affichage:
    R: [1]
  Sommaire:
    R: [3]
  Copie froide:
    R: [4, 5, 7, 9]
  Traduction:
    R: [8]
---
# **Lire un cours en anglais**
## Résumé
Sarah est développeuse à Dublin ; son navigateur est réglé en anglais. Depuis la page d'accueil, elle atteint le sommaire anglais des cours, puis la copie froide anglaise du cours « Docker ». Elle y lit deux mentions distinctes : le bandeau de copie, et l'avis de traduction. D'un lien, elle passe à la note française.

## Acteurs en jeu
- **Sarah** : la visiteuse.
- **Hébergeur** : sert les pages.
- **Lecteur de notes** : fait la vérification, en anglais.
- **GitHub** : dit où en est le dépôt public.

## Prérequis
- La traduction du cours « Docker » est publiée et a sa copie froide anglaise (scénario 18), datée du 20 décembre 2026.
- Nous sommes le 22 décembre 2026. Le navigateur de Sarah demande l'anglais ; JavaScript y fonctionne.

## Étapes du scénario
1. Sarah ouvre la page d'accueil du site. Sa langue d'affichage n'a jamais été choisie : la page d'accueil prend celle du navigateur, l'anglais.
2. Sur la page d'accueil, elle clique sur le lien qui mène aux cours. Dans l'affichage anglais, ce lien vise le sommaire anglais des cours.
3. L'hébergeur lui sert ce sommaire, à l'adresse `/note/en/cours/`. Elle y lit : « 1 of 91 courses is available in English. » et, en dessous, une seule ligne : « Docker », avec son résumé en anglais.
4. Elle clique sur « Docker ». L'hébergeur lui sert la copie froide anglaise, à l'adresse `/note/en/cours/docker.html`.
5. Elle lit le bandeau de copie : « **Copy made on 20 December 2026.** It may be out of date. », puis le lien « View the published translation on GitHub ».
6. Juste en dessous, elle lit l'avis de traduction : « **Machine translation, not reviewed.** The French original is the reference. »
7. Elle lit le cours. Le titre, la fiche de la note et le texte sont en anglais ; les commandes des blocs de code sont telles que l'auteur les a écrites.
8. Le lecteur de notes fait la vérification sur la traduction du dépôt public. Le bandeau change de texte : « **Copy made on 20 December 2026.** Matches the English version checked on GitHub on 22 December 2026 at 3:32 pm. » Le lien et l'avis de traduction restent.
9. Sarah clique sur « French original », dans l'avis de traduction. Elle arrive sur la copie froide française, à l'adresse `/note/fr/cours/docker.html`. En haut de cette page, un lien « English » la ramènerait à la copie anglaise.

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant S as Sarah
    participant H as Hébergeur
    participant L as Lecteur de notes
    participant G as GitHub
    S->>H: Ouvre la page d'accueil
    H-->>S: Page d'accueil, affichée en anglais
    S->>H: Clique sur le lien des cours
    H-->>S: Sommaire anglais (1 of 91)
    S->>H: Clique sur « Docker »
    H-->>S: Copie froide anglaise, bandeau, avis de traduction
    L->>G: Vérification de la traduction
    G-->>L: Empreintes identiques
    L-->>S: Bandeau « Copy made on 20 December 2026. Matches the English version »
    S->>H: Clique sur « French original »
    H-->>S: Copie froide française
```

Deux mentions, parce qu'il y a deux distances : celle de la copie froide à son original, et celle de la traduction à sa note source. La première peut se réduire à rien (« Matches the English version ») ; la seconde, jamais : une traduction vérifiée identique à ce qui est sur GitHub reste une traduction automatique non relue. Le bandeau anglais ne dit pas ce qui fait foi : son lien mène à la traduction publiée. Ses textes sont brefs, comme l'auteur l'a demandé le 23 décembre 2026 (réponse Q23) ; le premier vient de la contre-lecture, et le début du second aussi ; sa fin est une proposition de l'agent (hypothèse H138). Ce qui fait foi, c'est l'avis de traduction qui le dit, et c'est la note française. Une copie est écrite dans une seule langue, celle de son adresse : le site ne conduit jamais d'office d'une copie française à une copie anglaise, ni l'inverse ; pour changer de langue, Sarah suit un lien. Sans JavaScript, elle lirait la copie anglaise de la même façon, sous son premier bandeau ; seule la page d'accueil, qui a besoin de JavaScript, ne l'y conduirait pas (hypothèse H69).

Cas d'utilisation : « Lire en anglais ». Retour à l'analyse : [analyse.md](../analyse.md).
