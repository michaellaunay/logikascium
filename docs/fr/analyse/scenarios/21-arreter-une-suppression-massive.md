---
titre: "CF Scénario 21 : Arrêter une mise à jour qui supprimerait trop de copies"
type: scenario
numero: 21
cas_utilisation: 6
acteur_principal: "Générateur de copies"
nature: "panne"
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-19
metadata_verifiees: false
crud:
  Note publique:
    U: [1, 2]
    R: [6]
  Périmètre:
    R: [3]
    U: [7]
  Registre des copies:
    R: [4, 8]
    U: [8]
  Compte rendu:
    C: [5, 9]
    R: [5, 9]
  Copie froide:
    R: [6]
    U: [8]
  Page relais:
    C: [8]
  Sommaire:
    U: [8]
  Plan du site:
    U: [8]
---
# **Arrêter une mise à jour qui supprimerait trop de copies**
## Résumé
Michaël range son coffre : le dossier `projets` devient `chantiers`. Il publie. Pour le générateur de copies, qui cherche encore un dossier `projets`, toutes les notes de ce dossier ont disparu : près de la moitié des copies froides seraient à supprimer. Il s'arrête avant d'avoir rien écrit, et dit pourquoi. Michaël corrige le périmètre ; les copies changent alors d'adresse au lieu de disparaître.

## Acteurs en jeu
- **Générateur de copies** : l'acteur principal.
- **Michaël** : l'auteur.
- **Chaîne de publication** : publie, puis lance la mise à jour des copies.
- **Hébergeur** : continue de servir le site tel qu'il était.

## Prérequis
- Nous sommes le 2 février 2027. Le site porte 166 copies froides, dont 73 viennent du dossier `projets` : 58 notes et 15 dessins.
- Le périmètre est `cours` et `projets`.
- Dans cet exemple, aucun cours ne cite une note de projet.

## Étapes du scénario
1. Dans son coffre, Michaël renomme le dossier `projets` en `chantiers`. Il met ce nom à la place de l'ancien dans la liste des dossiers que la chaîne de publication publie, puis tape `make publier POUSSER=1`.
2. La chaîne de publication construit le dépôt public et l'envoie à GitHub : les 58 notes y sont maintenant sous `chantiers`, avec les mêmes identifiants.
3. Elle lance la mise à jour des copies. Le générateur de copies lit le périmètre, `cours` et `projets`, et ne trouve plus de dossier `projets` dans le dépôt public.
4. Il compare ce qu'il trouve au registre des copies : 73 copies froides sur 166 n'ont plus d'original dans le périmètre. C'est plus du quart : il s'arrête avant d'avoir rien écrit.
5. Il écrit le compte rendu, que Michaël lit : « Publication des notes : faite. **ARRÊT : 73 copies sur 166 seraient supprimées**, plus du quart. Rien n'a été écrit ni envoyé. Le dossier `projets` du périmètre ne contient plus aucune note. Si c'est voulu : `make copies POUSSER=1 SUPPRIMER=73/4f9c2a`. Sinon, corrigez le périmètre. » Le compte rendu signale ensuite un fichier, sur le poste de Michaël, où les 73 copies froides sont nommées une à une. La commande se termine en erreur.
6. Le site n'a pas changé : l'hébergeur sert toujours les 73 copies froides. Un visiteur sans JavaScript les lit comme la veille. Pour un visiteur dont le navigateur exécute JavaScript, la page ne trouve plus l'original à sa place : elle le cherche par son nom, le trouve sous `chantiers`, reconnaît son identifiant et l'affiche comme une note à jour.
7. Michaël comprend que le périmètre n'a pas suivi. Dans le dépôt du site, il le corrige : `cours` et `chantiers`. Il envoie cette correction, puis tape `make copies POUSSER=1` dans son coffre.
8. Le générateur de copies cherche dans le registre des copies les identifiants des notes qu'il trouve sous `chantiers` : aucune n'est nouvelle, toutes ont changé d'adresse. Il écrit les 73 copies froides à leur nouvelle adresse, crée une page relais à chacune des anciennes, refait les sommaires en laissant une page relais à l'adresse de l'ancien, refait le plan du site et le registre des copies, puis envoie le tout au dépôt du site.
9. Il écrit le compte rendu, que Michaël lit : « Copies froides : 0 créée, 73 refaites, 0 supprimée, 93 inchangées. […] 73 copies ont changé d'adresse (pages relais posées). […] Envoi au dépôt du site : fait. »

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant M as Michaël
    participant C as Chaîne de publication
    participant Gen as Générateur de copies
    participant H as Hébergeur
    M->>C: Renomme le dossier, puis make publier POUSSER=1
    C->>Gen: Lance la mise à jour des copies
    Gen->>Gen: 73 copies sur 166 sans original dans le périmètre
    Gen-->>M: Compte rendu, ARRÊT, rien n'est écrit
    Note over H: Le site reste tel qu'il était
    M->>M: Corrige le périmètre
    M->>Gen: make copies POUSSER=1
    Gen->>Gen: 73 copies changent d'adresse, 73 pages relais
    Gen->>H: Envoie le tout
    Gen-->>M: Compte rendu, 0 supprimée
```

Une suppression en masse est plus souvent une erreur qu'une volonté : un dossier renommé, un périmètre mal écrit, un dépôt public construit à moitié. Le générateur de copies ne sait pas faire la différence ; il sait seulement compter, et s'arrêter quand le compte est invraisemblable (hypothèse H72). Si la suppression est voulue, l'auteur la confirme en répétant le nombre qu'il a lu, et les six caractères qui le suivent : on ne confirme pas ce qu'on n'a pas regardé, et le compte rendu dit où lire la liste. Ces caractères sont tirés de la liste annoncée et de l'état du site : si l'un ou l'autre a changé entre-temps, ils ne sont plus les bons, et le générateur de copies s'arrête de nouveau. L'étape 6 montre que l'arrêt ne coûte rien aux visiteurs : en attendant, chacun lit encore. Il en irait autrement de notes renommées une à une, que la page ne saurait pas retrouver (scénario 8, hypothèse H16).

Cas d'utilisation : « Retirer ou renommer une note ». Retour à l'analyse : [analyse.md](../analyse.md).
