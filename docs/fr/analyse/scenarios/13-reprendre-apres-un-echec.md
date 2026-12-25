---
titre: "CF Scénario 13 : Reprendre une mise à jour des copies qui a échoué"
type: scenario
numero: 13
cas_utilisation: 5
acteur_principal: "Auteur"
nature: "panne"
statut: brouillon
auteurs:
  - "Claude (agent)"
langue: fr
date_creation: 2026-12-16
date_modification: 2026-12-22
metadata_verifiees: false
crud:
  Note publique:
    U: [2]
  Copie froide:
    U: [8]
    R: [3]
  Registre des copies:
    R: [3]
    U: [8]
  Plan du site:
    U: [8]
  Compte rendu:
    C: [5, 9]
    R: [5, 9]
---
# **Reprendre une mise à jour des copies qui a échoué**
## Résumé
Michaël corrige le cours « Docker » et publie. Les notes partent bien, mais l'envoi des copies au dépôt du site échoue. La commande ne revient pas en arrière : la publication reste acquise. Elle dit sans détour que le site n'a pas suivi, de quand datent ses copies, et comment reprendre. Le lendemain, Michaël relance la mise à jour des copies seule.

## Acteurs en jeu
- **Michaël** : l'auteur.
- **Chaîne de publication** : publie, puis lance la mise à jour des copies.
- **Générateur de copies** : prépare les copies, n'arrive pas à les envoyer.
- **GitHub** : reçoit le dépôt public, refuse l'envoi au dépôt du site.

## Prérequis
- Nous sommes le 14 décembre 2026. La dernière mise à jour des copies date du 6 décembre (scénario 12).
- Michaël a corrigé le cours « Docker ».
- Sur son poste, l'accès en écriture au dépôt du site ne fonctionne plus (clé expirée).

## Étapes du scénario
1. Michaël tape `make publier POUSSER=1`.
2. La chaîne de publication construit le dépôt public et l'envoie à GitHub. La correction du cours « Docker » est publiée.
3. Elle lance la mise à jour des copies. Le générateur de copies lit le registre des copies et prépare son travail : 1 copie à refaire, 165 inchangées.
4. Il tente d'envoyer le résultat au dépôt du site. GitHub refuse : l'accès n'est pas autorisé.
5. La commande s'arrête en erreur, sans rien défaire. Le générateur de copies écrit le compte rendu, que Michaël lit : « Publication des notes : faite. **ENVOI AU DÉPÔT DU SITE : ÉCHEC** (accès refusé). Cette commande n'a rien envoyé au dépôt du site. Pour reprendre : `make copies POUSSER=1`. Copies froides : 0 créée, 1 refaite, 0 supprimée, 165 inchangées. […] »
6. Jusqu'à la reprise, un visiteur dont le navigateur exécute JavaScript lit quand même la note à jour (scénario 6). Un visiteur sans JavaScript, ou un robot, lit la copie froide d'avant la correction, sous un bandeau de copie qui dit sa date.
7. Le 15 décembre, Michaël renouvelle sa clé et tape `make copies POUSSER=1`. Cette commande ne publie rien : elle ne fait que la mise à jour des copies, à partir du dépôt public tel qu'il est sur GitHub.
8. Le générateur de copies refait la copie froide du cours « Docker », avec pour date de copie le 15 décembre 2026. Il met à jour le registre des copies et le plan du site, puis envoie le tout au dépôt du site.
9. Le générateur de copies écrit le compte rendu, que Michaël lit : « Copies froides : 0 créée, 1 refaite, 0 supprimée, 165 inchangées. […] Envoi au dépôt du site : fait. »

## Diagramme de séquence Mermaid
```mermaid
sequenceDiagram
    participant M as Michaël
    participant C as Chaîne de publication
    participant Gen as Générateur de copies
    participant G as GitHub
    M->>C: make publier POUSSER=1
    C->>G: Envoie le dépôt public
    C->>Gen: Lance la mise à jour des copies
    Gen->>G: Tente l'envoi au dépôt du site
    G-->>Gen: Accès refusé
    Gen-->>M: Compte rendu, ÉCHEC, comment reprendre
    Note over M: Le lendemain, la clé est renouvelée
    M->>Gen: make copies POUSSER=1
    Gen->>G: Envoie au dépôt du site
    Gen-->>M: Compte rendu, fait
```

La chaîne de publication traite déjà ainsi une traduction qui échoue : ce qui est fait reste fait, et le défaut est dit. Annuler une publication parce que le site n'a pas suivi ferait plus de mal que le retard. Ce retard, justement, est ce que le brief appelle « une copie non forcément à jour » : le bandeau de copie existe pour ce jour-là. La même commande, lancée sans envoi depuis le dépôt du site, sert aux scénarios 15 et 19. La reprise part du dépôt public tel que GitHub le donne ce jour-là, et non des notes de la veille : une note retirée entre-temps ne reviendrait pas sur le site. Pour la même raison, toute mise à jour des copies redemande à GitHub où en sont les deux dépôts avant son envoi (hypothèse H95). Sur un même poste, les commandes passent une par une : celle qui trouve un tour de publication en cours attend le sien, et le dit, au lieu de renoncer (hypothèse H107). Deux précisions, venues de la cinquième contre-lecture. Un refus n'est pas un silence : ici GitHub a dit non, et l'envoi n'a pas eu lieu ; un envoi dont la réponse ne revient pas peut encore aboutir, et la reprise commence par redemander à GitHub où en est le dépôt du site (hypothèse H116). Et cette reprise ne convient que parce que la publication des notes est acquise : GitHub a répondu à l'étape 2. Si c'était l'envoi des notes qui était resté sans réponse, la chaîne de publication se serait arrêtée avant la mise à jour des copies, et rien n'en serait gardé sur le poste : c'est la publication qu'il faudrait reprendre, et les copies froides resteraient celles de la veille jusque-là (réponse Q33, hypothèse H120).

Cas d'utilisation : « Mettre à jour les copies ». Retour à l'analyse : [analyse.md](../analyse.md).
