# Contrôles de la spécification (méthode MU26 : « ce qui se calcule est calculé par un script »).
#
#   make suivi      refait fr/analyse/suivi.md  (glossaire × scénarios)
#   make crud       refait fr/analyse/crud.md   (objets × scénarios)
#   make croquis    retrace en SVG les croquis de fr/analyse/croquis/ et vérifie qu'aucun texte ne déborde
#   make verifier   en-têtes, liens, numéros d'hypothèses, de décisions, de scénarios et d'essais,
#                   un essai par scénario et un scénario par essai, chaque essai dans un lot et un seul,
#                   recette non vide, aucune ligne d'essai ou d'hypothèse vidée de son texte ni sortie
#                   de son tableau, tableaux reconnus à leurs titres et à leur ligne de tirets, numéros
#                   écrits d'une seule façon, type, numéro, titre et nom de fichier qui s'accordent,
#                   cellules jugées sur ce qu'elles affichent (ni balise ni commentaire HTML hors du
#                   code), plan des lots qui se tient (un lot, une démonstration ; un essai dans le
#                   lot que dit la recette ; aucune cellule vide), index des fiches QQOQCP recompté et
#                   menant aux bonnes fiches, suites de caractères que l'outil de l'hébergeur prendrait
#                   pour des instructions, tableaux lus comme un lecteur les voit (ni dans un bloc de
#                   code, ni en retrait), liens suivis quelle que soit leur écriture, renvois lus
#                   jusqu'au bout de leurs chiffres, en-têtes sans clé répétée
#   make eprouver   fausse une copie de la spécification, une faute à la fois, et s'assure que le
#                   vérificateur, ou le contrôle des ordres de passage, refuse chacune : un contrôle
#                   qui ne refuse rien ne prouve rien
#   make ordres     recalcule, sur un modèle réduit, ce qui arrive quand deux commandes se croisent,
#                   et s'arrête en erreur si le tableau de la décision D04 cite d'autres nombres,
#                   d'autres règles ou d'autres titres de colonnes, ou si sa ligne de tirets n'a pas
#                   la largeur de ses titres
#   make controle   les six
#
# scripts/lecture.py est la lecture du Markdown commune à verifier et à ordres : ni cible ni commande.
#
# À lancer depuis le dossier docs/. LANGUE=en lira docs/en/ le jour où il existera ; les mots-clés
# que les programmes cherchent dans les fichiers, et les textes qu'ils fabriquent, sont en français.
# Il faut python3 avec PyYAML, et node pour les croquis.

LANGUE ?= fr
PYTHON ?= python3

.PHONY: suivi crud croquis verifier eprouver ordres controle

suivi:
	$(PYTHON) scripts/suivi_glossaire.py $(LANGUE)

crud:
	$(PYTHON) scripts/crud.py $(LANGUE)

croquis:
	node scripts/croquis_svg.js $(LANGUE)

verifier:
	$(PYTHON) scripts/verifier.py $(LANGUE)

eprouver:
	$(PYTHON) scripts/eprouver_verifier.py $(LANGUE)

ordres:
	$(PYTHON) scripts/ordres_de_passage.py $(LANGUE)

controle: suivi crud croquis verifier eprouver ordres
