# 66 — Corriger les faces de la demi-lune

[English](../en/construction/66-faces-demi-lune.md) · [Sommaire](README.md)

## Résultat

La version **0.1.0-alpha.24** corrige l’orientation des faces autour du passage de sangle derrière la tête.
Une normale indique le côté avant d’une face. Un triangle dégénéré possède une aire nulle ou presque nulle.

| Élément | Avant | Après |
|---|---:|---:|
| Triangles du panneau tournés vers la queue | 62 | 0 |
| Triangles du fond tournés vers la queue | 31 | 0 |
| Triangles dégénérés du panneau | 2 | 0 |

Le raccord utilise maintenant des triangles explicites tournés vers le pilote. Les deux triangles nuls au sommet sont omis.
Le fond de la demi-lune change seulement de sens. La sangle reste inchangée.
Les limites et les surfaces restent identiques. Les 120 autres groupes du paquet restent inchangés.
Le [rapport géométrique](../images/lot90/comparison.json) conserve les mesures avant et après.

## Comparer dans FlightGear

![Avant puis après : panneau gris centré depuis le cockpit, sans occupant. Le panneau reste sombre malgré la correction.](../images/lot90/comparison-fr.jpg)

Quatre captures nouvelles reprennent la caméra du témoin alpha.23 : orientation 180°, inclinaison 0° ou −15°, avec ou sans occupants.
Les paramètres de date, d’heure et de scène sont repris ; les nuages peuvent varier entre les séances.
Le [rapport natif](../images/lot90/report.json) conserve les valeurs relues. La séance FlightGear a été fermée après les captures.

Le panneau reste sombre. La correction géométrique est vérifiée ; la fidélité du moulage et son éclairage restent à examiner.
Les planches B22/B23 du manuel identifient les pièces, mais ne donnent pas ici toutes leurs dimensions.
Cette correction conserve donc les dimensions existantes ; elle ne les certifie pas.

## Reproduire le contrôle

1. Depuis la racine du dépôt, lance le contrôle des faces.

```powershell
python -m unittest discover -s tests -p test_head_protector_normals.py -v
```

2. Vérifie que le contrôle se termine avec `OK`.
3. Consulte la recette dans [Construire les formes avant](24-formes-avant.md), puis reconstruis le tutoriel selon ses instructions.

La suite existante réussit ses 166 tests. Le nouveau contrôle des faces réussit aussi.
La reconstruction complète du tutoriel reproduit le modèle corrigé.
