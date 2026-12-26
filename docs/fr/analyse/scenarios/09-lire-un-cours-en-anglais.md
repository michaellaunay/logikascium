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
date_modification: 2026-12-26
metadata_verifiees: false
crud:
  Page d'accueil:
    R: [1, 2]
  Langue d'affichage:
    R: [1]
  Sommaire:
    R: [3]
  Copie froide:
    R: [4, 5, 7, 8, 9]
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
5. Elle lit le bandeau de copie : « **Copy made on 20 December 2026.** It may be out of date. The source of this note is in my GitHub repository: `https://github.com/michaellaunay/NotesPubliques/blob/master/locale/en/cours/Docker.md`. » L'adresse est un lien, qui mène à la traduction publiée.
6. Juste en dessous, elle lit l'avis de traduction : « **Machine translation, not reviewed.** The French original is the reference. »
7. Elle lit le cours. Le titre, la fiche de la note et le texte sont en anglais ; les commandes des blocs de code sont telles que l'auteur les a écrites.
8. Le lecteur de notes fait la vérification sur la traduction du dépôt public, et trouve la copie identique. Le bandeau change de texte : « **Copy made on 20 December 2026.** Checked on 22 December 2026 at 3:32 pm, it is identical to the source. The source of this note is in my GitHub repository: `https://github.com/michaellaunay/NotesPubliques/blob/master/locale/en/cours/Docker.md`, created on 27 January 2023 and updated on 31 August 2026. » L'adresse reste le lien qu'elle était ; la phrase a gagné les deux dates que la traduction porte. L'avis de traduction reste.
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
    L-->>S: Bandeau « Copy made on 20 December. Checked on 22 December at 3:32 pm, identical to the source »
    S->>H: Clique sur « French original »
    H-->>S: Copie froide française
```

Deux mentions, parce qu'il y a deux distances : celle de la copie froide à son original, et celle de la traduction à sa note source. La première peut se réduire à rien : le bandeau dit alors la copie identique à sa source, et quand la page l'a vérifié. La seconde, jamais : une traduction vérifiée identique à ce qui est sur GitHub reste une traduction automatique non relue. Le bandeau anglais ne dit pas ce qui fait foi : l'adresse qu'il écrit mène à la traduction publiée, et c'est elle qu'il appelle « the source of this note ». Son premier texte garde le ton que l'auteur a demandé le 23 décembre 2026 (réponse Q23, hypothèse H138). Les deux finissent par la phrase que l'auteur a donnée le 26, dans la traduction qu'il a acceptée le même jour (réponses Q39 et Q41, hypothèse H145). Le texte anglais d'une copie identique est une proposition de l'agent (hypothèse H146). Ce qui fait foi, c'est l'avis de traduction qui le dit, et c'est la note française. Une copie est écrite dans une seule langue, celle de son adresse : le site ne conduit jamais d'office d'une copie française à une copie anglaise, ni l'inverse ; pour changer de langue, Sarah suit un lien. Sans JavaScript, elle lirait la copie anglaise de la même façon, sous son premier bandeau ; seule la page d'accueil, qui a besoin de JavaScript, ne l'y conduirait pas (hypothèse H69).

Cas d'utilisation : « Lire en anglais ». Retour à l'analyse : [analyse.md](../analyse.md).
