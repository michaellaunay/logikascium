---
titre: "CF Scénario 17 : Renommer une note déjà copiée"
type: scenario
numero: 17
cas_utilisation: 6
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
  Note publique:
    U: [1, 2]
  Registre des copies:
    R: [3]
    U: [4]
  Copie froide:
    U: [4, 5, 9]
  Page relais:
    C: [4, 9]
    U: [9]
    R: [7, 8]
  Sommaire:
    U: [5]
  Plan du site:
    U: [5]
  Compte rendu:
    C: [6]
    R: [6]
---
# **Renommer une note déjà copiée**
## Résumé
Michaël renomme le cours « SEO » en « Référencement naturel ». L'adresse d'une copie froide vient du nom du fichier : elle change donc. Mais l'ancienne adresse a été partagée, mise en marque-page, retenue par des moteurs de recherche. Une page relais y reste, qui conduit à la nouvelle. La note est reconnue par son identifiant, qui n'a pas changé.

## Acteurs en jeu
- **Michaël** : l'auteur.
- **Chaîne de publication** : publie la note sous son nouveau nom.
- **Générateur de copies** : déplace la copie froide et pose la page relais.
- **Karim** : un visiteur, avec un marque-page.
- **Robot** : relit l'ancienne adresse.

## Prérequis
- Nous sommes le 25 janvier 2027. Le cours « SEO » a une copie froide à l'adresse `/note/fr/cours/seo.html`.
- Cinq autres cours le citent, ainsi que la note d'index des cours et la carte des cours.

## Étapes du scénario
1. Dans son coffre, Michaël renomme le fichier `SEO.md` en `Référencement naturel.md`. Les liens des autres notes suivent.
2. Il tape `make publier POUSSER=1`. La note est publiée sous son nouveau nom, avec le même identifiant.
3. La mise à jour des copies commence. Le générateur de copies cherche l'identifiant de la note dans le registre des copies : il y est, à l'adresse `/note/fr/cours/seo.html`.
4. Il écrit la copie froide à sa nouvelle adresse, `/note/fr/cours/referencement-naturel.html`. À l'ancienne adresse, il crée une page relais. Dans le registre des copies, il note la nouvelle adresse et range l'autre parmi les anciennes adresses.
5. Il refait les sept copies froides qui citent la note, le sommaire des cours et le plan du site : tous visent la nouvelle adresse. L'ancienne adresse ne figure plus dans le plan du site.
6. Il envoie le tout au dépôt du site et écrit le compte rendu, que Michaël lit : « Copies froides : 0 créée, 8 refaites, 0 supprimée, 158 inchangées. […] 1 copie a changé d'adresse : cours/seo → cours/referencement-naturel (page relais posée). […] Envoi au dépôt du site : fait. »
7. Karim ouvre son marque-page, `/note/fr/cours/seo.html`. La page relais s'affiche : « Cette note a changé d'adresse : **Référencement naturel**. » Elle le conduit d'office à la nouvelle adresse, que JavaScript fonctionne ou non.
8. Le robot d'un moteur de recherche relit l'ancienne adresse. La page relais déclare la nouvelle adresse comme adresse de référence : le moteur de recherche oublie l'ancienne au profit de la nouvelle.
9. En juin, Michaël renomme encore la note, en « SEO et référencement ». La mise à jour des copies écrit la copie froide à sa troisième adresse, crée une page relais à la deuxième, et corrige la première page relais : les deux anciennes adresses conduisent droit à la troisième, sans passer l'une par l'autre.

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant M as Michaël
    participant C as Chaîne de publication
    participant Gen as Générateur de copies
    participant H as Hébergeur
    participant K as Karim
    M->>C: Renomme la note, puis make publier POUSSER=1
    C->>Gen: Lance la mise à jour des copies
    Gen->>Gen: Même identifiant, nouvelle adresse
    Gen->>Gen: Copie déplacée, page relais, registre
    Gen-->>M: Compte rendu, 1 copie a changé d'adresse
    K->>H: Ouvre l'ancienne adresse
    H-->>K: Page relais
    K->>H: Conduit à la nouvelle adresse
    H-->>K: Copie froide « Référencement naturel »
```

Le site ne sait pas rediriger : la page relais en tient lieu. Le lecteur de notes pose déjà la règle qu'un déplacement ne doit pas casser les liens diffusés. La même mécanique vaut pour une note déplacée d'un dossier du périmètre à un autre. Une note qui quitte le périmètre sans quitter le dépôt public est traitée comme une note retirée du site, sans page relais (hypothèse H75). Une page relais ne disparaît que dans deux cas : sa note est retirée (scénario 16), ou une autre note vient à prendre son adresse.

Cas d'utilisation : « Retirer ou renommer une note ». Retour à l'analyse : [analyse.md](../analyse.md).
