# Contrôles de la spécification (méthode MU26 : « ce qui se calcule est calculé par un script »).
#
#   make suivi      refait fr/analyse/suivi.md  (glossaire × scénarios)
#   make crud       refait fr/analyse/crud.md   (objets × scénarios)
#   make croquis    retrace en SVG les croquis de fr/analyse/croquis/ et vérifie qu'aucun texte ne déborde
#   make verifier   en-têtes, liens, numéros d'hypothèses, de décisions, de scénarios et d'essais,
#                   un essai par scénario et au bon scénario, chaque essai dans un lot et un seul,
#                   recette non vide, index des fiches QQOQCP recompté, suites de caractères que
#                   l'outil de l'hébergeur prendrait pour des instructions
#   make eprouver   fausse dix fois une copie de la spécification et s'assure que le
#                   vérificateur refuse chacune : un contrôle qui ne refuse rien ne prouve rien
#   make controle   les cinq
#
# À lancer depuis le dossier docs/. LANGUE=en lira docs/en/ le jour où il existera ; les mots-clés
# que les programmes cherchent dans les fichiers, et les textes qu'ils fabriquent, sont en français.
# Il faut python3 avec PyYAML, et node pour les croquis.

LANGUE ?= fr
PYTHON ?= python3

.PHONY: suivi crud croquis verifier eprouver controle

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

controle: suivi crud croquis verifier eprouver
