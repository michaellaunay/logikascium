# Contrôles de la spécification (méthode MU26 : « ce qui se calcule est calculé par un script »).
#
#   make suivi      refait fr/analyse/suivi.md  (glossaire × scénarios)
#   make crud       refait fr/analyse/crud.md   (objets × scénarios)
#   make croquis    retrace en SVG les croquis de fr/analyse/croquis/ et vérifie qu'aucun texte ne déborde
#   make verifier   en-têtes, liens, numéros d'hypothèses, de décisions, de scénarios et d'essais,
#                   un essai par scénario et un scénario par essai, chaque essai dans un lot et un seul,
#                   recette non vide, aucune ligne d'essai ou d'hypothèse vidée de son texte ni sortie
#                   de son tableau, numéros écrits d'une seule façon, type, numéro, titre et nom de
#                   fichier qui s'accordent, plan des lots qui se tient, index des fiches QQOQCP
#                   recompté, suites de caractères que l'outil de l'hébergeur prendrait pour des
#                   instructions. Le Markdown est lu par un lecteur de Markdown, et jugé sur ce qu'il
#                   affiche : un titre, un tableau, une cellule, un lien sont ceux que le lecteur voit ;
#                   une ligne a autant de cellules que son tableau a de colonnes ; un lien mène à un
#                   fichier, et à un titre s'il en vise un ; rien n'est caché (ni balise ni commentaire
#                   HTML hors du code, ni caractère qui ne se voit pas, ni lettre d'un autre alphabet,
#                   ni écriture que GitHub ou le site lisent autrement que du texte) ; une image
#                   n'est pas du texte, n'a sa place ni dans une cellule ni dans un titre, et vise un
#                   fichier d'image ; une cible de lien se découpe avant de se décoder, et son chemin se
#                   lit segment par segment, comme dans un navigateur ; un lot ne cite pas deux fois le
#                   même essai ; une ligne qui s'affiche comme une ligne de tableau est dans un tableau
#   make eprouver   fausse une copie de la spécification, une faute à la fois, et s'assure que le
#                   vérificateur, le contrôle des ordres de passage ou celui des deux langues refuse
#                   chacune : un contrôle qui ne refuse rien ne prouve rien ; puis s'assure que des
#                   retouches que rien n'interdit sont acceptées
#   make ordres     recalcule, sur un modèle réduit, ce qui arrive quand deux commandes se croisent,
#                   sous sept règles, et s'arrête en erreur si le tableau de la décision D04 cite d'autres nombres,
#                   d'autres règles ou d'autres titres de colonnes, ou s'il ne s'affiche plus en tableau
#   make langues    recalcule toutes les configurations d'une paire de copies, française et anglaise,
#                   puis le choix final, dans les deux ordres de lecture, et s'arrête en erreur si
#                   l'hypothèse H121 cite d'autres nombres, les cite ailleurs que dans sa justification,
#                   ou garde à égalité une autre copie que l'essai T36
#   make controle   les sept
#   make journal    garde l'empreinte des entrées du journal d'élicitation qui n'en ont pas encore, dans
#                   fr/elicitation/journal.sha256, sans jamais en changer une : à lancer quand une entrée
#                   est arrêtée, avant de l'enregistrer. `make verifier` refuse ensuite qu'une entrée gardée
#                   change, et qu'une entrée reste sans empreinte. N'est pas dans `make controle`, qui ne
#                   doit rien écrire dans l'élicitation
#
# scripts/lecture.py est la lecture du Markdown commune à verifier, à ordres et à langues : ni cible ni commande.
# Elle confie le Markdown à markdown-it-py, réglé sur CommonMark avec les tableaux.
#
# À lancer depuis le dossier docs/. LANGUE=en lira docs/en/ le jour où il existera ; les mots-clés
# que les programmes cherchent dans les fichiers, et les textes qu'ils fabriquent, sont en français.
# Il faut python3 avec PyYAML et markdown-it-py (paquets python3-yaml et python3-markdown-it), et node
# pour les croquis.

LANGUE ?= fr
PYTHON ?= python3

.PHONY: suivi crud croquis verifier eprouver ordres langues controle journal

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

langues:
	$(PYTHON) scripts/deux_langues.py $(LANGUE)

controle: suivi crud croquis verifier eprouver ordres langues

journal:
	$(PYTHON) scripts/sceller_journal.py $(LANGUE)
