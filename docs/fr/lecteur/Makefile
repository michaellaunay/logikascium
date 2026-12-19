# Les trois générateurs de docs/ prennent le chemin du dossier à analyser.
.PHONY: controle suivi crud croquis

controle: suivi crud croquis
	$(MAKE) -C ../.. verifier

croquis:
	$(MAKE) -C ../.. LANGUE=fr/lecteur croquis

# Les générateurs de tableaux présument le préfixe CF (copies froides)
# et confondent le chemin du dossier avec le code de langue.
suivi crud:
	$(MAKE) -C ../.. LANGUE=fr/lecteur $@
	sed -i -e 's/^titre: "CF /titre: "Lecteur de notes — /' \
	       -e 's|^langue: fr/lecteur$$|langue: fr\nmetadata_verifiees: false|' \
	       -e 's|dossier `docs/`|dossier `docs/fr/lecteur/`|' analyse/$@.md
