---
titre: "CF Scénario 20 : Constater quelle adresse un moteur de recherche a retenue"
type: scenario
numero: 20
cas_utilisation: 2
acteur_principal: "Auteur"
nature: "contestation"
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-23
metadata_verifiees: false
crud:
  Plan du site:
    R: [1, 5]
  Copie froide:
    R: [2, 4, 5]
---
# **Constater quelle adresse un moteur de recherche a retenue**
## Résumé
Un mois après la mise en service, Michaël veut savoir si le premier enjeu du brief est tenu : ses notes sont-elles proposées par un moteur de recherche, et à quelle adresse ? Il interroge l'outil que le moteur fournit aux propriétaires de sites. Pour le cours « SEO », le moteur a retenu l'adresse du site. Pour le cours « Docker », il a retenu celle de la note sur GitHub. Le site a dit ce qu'il avait à dire ; le moteur ne l'a pas suivi. Rien dans le logiciel ne peut l'y obliger.

## Acteurs en jeu
- **Michaël** : l'auteur, propriétaire du site.
- **Moteur de recherche** : a retenu des pages ; répond par l'outil qu'il fournit aux propriétaires de sites.
- **Hébergeur** : sert les copies froides.

## Prérequis
- Nous sommes le 4 janvier 2027, un mois après la mise en service (scénario 19). Michaël a soumis le site et son plan au moteur de recherche. Avant la mise en service, il avait noté ce que le moteur savait de dix notes choisies d'avance : sept cours et trois notes de projets.
- Le robot du moteur a visité les copies froides (scénario 4).
- Chaque note du périmètre se lit aussi sur GitHub, à l'adresse de son original.

## Étapes du scénario
1. Michaël ouvre l'outil du moteur de recherche et y demande ce qu'il a fait du plan du site. L'outil répond que le plan a été lu, et donne le nombre d'adresses que le moteur y a trouvées.
2. Il demande ce que le moteur sait de l'adresse `/note/fr/cours/seo.html`, celle de la copie froide du cours « SEO ». L'outil répond que la page est retenue, et que l'adresse de référence choisie par le moteur est celle que la page déclare.
3. Il cherche le titre du cours dans le moteur de recherche. Le moteur propose l'adresse du site, sous le titre « SEO », avec un extrait tiré du résumé. Le texte du bandeau de copie n'est pas dans l'extrait.
4. Il demande ce que le moteur sait de l'adresse `/note/fr/cours/docker.html`. L'outil répond que la page est connue mais écartée comme un double : pour adresse de référence, le moteur a choisi celle de la note sur GitHub.
5. Michaël vérifie ce que le site dit de cette page. La copie froide déclare bien sa propre adresse comme adresse de référence, et elle figure dans le plan du site.
6. Il note le constat à côté de son relevé de départ : la date, l'adresse, ce que le moteur en sait, l'adresse retenue. Il ne change rien au site, et regardera de nouveau deux mois plus tard.

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant M as Michaël
    participant Mot as Moteur de recherche
    participant H as Hébergeur
    M->>Mot: Qu'as-tu fait du plan du site ?
    Mot-->>M: Plan lu, nombre d'adresses trouvées
    M->>Mot: Que sais-tu de la copie du cours « SEO » ?
    Mot-->>M: Retenue, à l'adresse que la page déclare
    M->>Mot: Que sais-tu de la copie du cours « Docker » ?
    Mot-->>M: Écartée comme double, adresse retenue : GitHub
    M->>H: Relit la copie et le plan du site
    H-->>M: La copie déclare sa propre adresse
    Note over M: Il note le constat et ne change rien
```

C'est le critère de réussite du besoin, et le seul qu'aucun programme ne peut vérifier : il se constate, à la main, des semaines après. Une adresse de référence est une demande, pas un ordre ; un moteur de recherche qui trouve deux fois le même texte choisit seul lequel il propose. La copie froide ne lui facilite pas la tâche : elle dit elle-même qu'elle est une copie, peut-être périmée, et mène à l'original, parce que le brief exige qu'elle se présente ainsi. Ce scénario en est le prix possible. Ce que l'auteur pourrait faire de plus sort de cette spécification, et la [décision D07](../../decisions/D07-moteurs-de-recherche.md) le liste.

Cas d'utilisation : « Faire retenir une note par un moteur de recherche ». Retour à l'analyse : [analyse.md](../analyse.md).
