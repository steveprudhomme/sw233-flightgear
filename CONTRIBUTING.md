# Contribuer

[English](CONTRIBUTING.en.md) · Français

Merci de discuter les changements importants dans une Issue avant de coder.
Créer une branche courte, proposer une pull request et expliquer le problème,
le comportement obtenu et les vérifications effectuées. Français et anglais
sont acceptés ; les échanges doivent respecter CODE_OF_CONDUCT.md.

## Qualité et provenance

- XML et Python : quatre espaces ; YAML : deux espaces ; UTF-8, fins de ligne LF.
- Conserver les unités et conventions de signe explicites.
- Commenter les calculs, les hypothèses et les passages complexes en français et en anglais.
  Expliquer les raisons des choix, puis synchroniser les recettes du tutoriel.
- Chaque nouveau coefficient doit avoir une source, un statut (mesuré, dérivé,
  historique ou hypothèse) et une justification dans docs/sources.md.
- Ne pas copier de code, texture ou modèle dont la licence est inconnue.
- Ne pas ajouter build/, archives, journaux ou environnements Python.
- Ajouter des tests de comportement pour une modification du FDM et actualiser
  CHANGELOG.md. Un test de chargement n'établit pas la fidélité de l'aéronef.
- Mentionner l'assistance IA et vérifier les résultats avant soumission.

## Vérifications locales

```sh
python -m pip install -r requirements-dev.txt
python tools/check.py
python -m ruff check .
python -m unittest discover -s tests -v
```

## Commits et DCO

Des commits atomiques : `docs:`, `feat:`, `fix:` ou `test:` suivis d'une description.
Ne mettre `Fixes #123` que si le ticket existe et est effectivement résolu.
Lire le [Developer Certificate of Origin 1.1](https://developercertificate.org/).
Signer chaque commit avec son identité réelle ou une identité de contribution
constante et une adresse vérifiable (l'adresse GitHub noreply est acceptée) :

```sh
git commit -s -m "fix: corriger le signe de la commande de direction"
```

`Signed-off-by:` est une attestation DCO, pas une signature cryptographique.
Ne signer que des contributions que l'on est autorisé à soumettre sous GPL-3.0-only.
La CI vérifie le trailer de chaque commit proposé ; le mainteneur examine
également la provenance. Éviter le squash qui effacerait les attestations.

Le fichier [VERSION](VERSION) indique la version en préparation. Consulter la [politique SemVer](VERSIONING.md).

## Rédiger la documentation

Appliquer le [guide de rédaction accessible](docs/guide-redaction.md) à toute la documentation, aux formulaires et aux textes d’interface.
Réviser les pages anciennes par lots, selon le [suivi de rédaction](docs/redaction/suivi.md).
Mettre à jour le français et l’anglais dans le même commit.
Conserver les libellés exacts et placer les conditions avant les actions.

Utiliser la grille de relecture du guide. Consigner les contrôles réalisés et ceux qui restent à faire.
Une relecture ne vaut pas un audit WCAG, une vérification complète STE ou une évaluation ISO.

## Publier le manuel

Modifier les cartes et sujets DITA FR/EN ensemble. Suivre le [guide de publication](docs/dita/publishing/README.md).
Une commande par langue produit PDF, HTML5, man et GNU Info. Aucun moteur LaTeX n’est requis.
Conserver les illustrations, légendes, exemples et références. Valider les DTD officielles avant les contrôles dans chaque lecteur.
Ne publier que les sorties complètes ; joindre la preuve des contrôles et leurs limites.
