---
titre: "CF Scénario 01 : Lire un cours sans JavaScript"
type: scenario
numero: 1
cas_utilisation: 1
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
  Sommaire:
    R: [1, 2]
  Copie froide:
    R: [3, 4, 5, 7, 8]
  Note publique:
    R: [9, 10]
---
# **Lire un cours sans JavaScript**
## Résumé
Inès est étudiante en informatique. Par prudence, elle a coupé JavaScript dans son navigateur. Elle ouvre le sommaire des cours, choisit « Docker », lit le cours, puis suit trois liens : vers un autre cours, vers une note hors périmètre, vers l'original. À chaque page du site, le bandeau de copie lui dit qu'elle lit une copie froide, de quand elle date, et où est la source de la note.

## Acteurs en jeu
- **Inès** : la visiteuse. Son navigateur n'exécute pas JavaScript.
- **Hébergeur** : sert les pages du site.
- **GitHub** : affiche l'original, et les notes qui n'ont pas de copie froide.

## Prérequis
- Les copies froides sont en service depuis le 1er décembre 2026 (scénario 19). La dernière mise à jour des copies, le 6 décembre, a réussi (scénario 12) : deux cours ont été ajoutés ce jour-là.
- Le cours « Docker » n'a pas changé depuis la mise en service.
- Les cours « Docker », « Les namespaces Linux » et « Git » sont dans le périmètre ; la note « Crash github et publication de clé » est une note publique hors périmètre.

## Étapes du scénario
1. Inès ouvre l'adresse `https://www.logikascium.com/note/fr/cours/`. L'hébergeur lui sert le sommaire des cours.
2. Elle lit, en tête de page : « Sommaire établi le 6 décembre 2026 à partir des notes que l'auteur publie sur GitHub. » Suit la liste des cours, chacun avec son titre et son résumé.
3. Elle clique sur « Docker ». L'hébergeur lui sert la copie froide du cours, à l'adresse `/note/fr/cours/docker.html`.
4. Elle lit le bandeau de copie, en tête de page : « **Copie du 1er décembre 2026.** Elle peut être périmée. La source de cette note est sur mon dépôt GitHub : `https://github.com/michaellaunay/NotesPubliques/blob/master/cours/Docker.md`. » L'adresse est un lien. La copie est plus ancienne que le sommaire : le cours n'ayant pas changé, elle n'a pas été refaite le 6.
5. Sous le bandeau, elle voit le titre « Docker », la fiche de la note (cours, niveau intermédiaire, Michaël Launay, modifiée le 31 août 2026, licence CC BY-SA 4.0), puis la table des matières.
6. Elle lit le cours. Les exemples de commandes sont dans des blocs de code, lisibles mais sans couleurs. Tout ce qu'elle voit vient du site : le texte, les caractères, la mise en page.
7. Dans le texte, elle clique sur le lien « Les namespaces Linux ». Elle arrive sur la copie froide de ce cours, à l'adresse `/note/fr/cours/les-namespaces-linux.html`, qui porte son propre bandeau de copie.
8. Elle revient au cours « Docker » et clique sur le lien « git ». Elle arrive sur la copie froide du cours « Git ».
9. Dans ce cours, elle clique sur le lien « Crash github et publication de clé ». Cette note publique est hors périmètre : le lien la mène sur GitHub, qui lui affiche la note.
10. Elle revient au cours « Docker » et clique, dans le bandeau de copie, sur l'adresse de la source. GitHub lui affiche la note « Docker » telle qu'elle est ce jour-là.

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant I as Inès
    participant H as Hébergeur
    participant G as GitHub
    I->>H: Ouvre le sommaire des cours
    H-->>I: Sommaire établi le 6 décembre 2026
    I->>H: Clique sur « Docker »
    H-->>I: Copie froide, bandeau de copie, texte
    I->>H: Clique sur « Les namespaces Linux »
    H-->>I: Autre copie froide, son bandeau
    I->>H: Clique sur « git »
    H-->>I: Copie froide du cours « Git »
    I->>G: Clique sur une note hors périmètre
    G-->>I: La note, affichée par GitHub
    I->>G: Clique sur l'adresse de la source, dans le bandeau
    G-->>I: La note « Docker » du jour
```

Ce scénario est le cœur du besoin : tout ce qu'Inès fait ici est impossible aujourd'hui. Sans JavaScript, la page ne peut rien vérifier ; le bandeau de copie ne dit donc que ce qui est sûr : la date de copie, et l'adresse de la source, par la phrase que l'auteur a écrite le 26 décembre 2026 (réponses Q39 et Q41, hypothèses H145 et H146). Il ne donne pas les dates de la note, que la page n'a pas pu vérifier : la fiche, juste en dessous, donne celles du jour de la copie. Le ton reste celui que l'auteur a préféré le 23 décembre 2026 (réponse Q23, hypothèse H138), mais le texte n'est plus bref : l'adresse y est écrite en entier. Sur un téléphone, le bandeau de ce cours tenait en trois lignes ; il lui en faut deux de plus, d'après un calcul qui n'est pas une mesure (hypothèse H146). Aucune étape ne dépend de GitHub avant la neuvième, ni d'aucun autre site : les copies froides, leur présentation et le sommaire viennent du site (hypothèse H77). La date du bandeau est celle du jour où cette copie a été écrite, pas celle de la dernière mise à jour du site (hypothèse H17). Dans la table des matières, chaque ligne mène à sa partie, même quand deux parties portent le même titre (hypothèse H99). Un lien qui vise une partie d'une autre note mène à cette partie ; quand la note existe sans cette partie, il mène à la note, et l'auteur en est averti (hypothèse H108).

Cas d'utilisation : « Lire une note sans JavaScript ». Retour à l'analyse : [analyse.md](../analyse.md).
