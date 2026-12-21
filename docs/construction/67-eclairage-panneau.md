# 67 — Examiner le panneau gris sous plusieurs lumières

[English](../en/construction/67-eclairage-panneau.md) · [Sommaire](README.md)

**Public :** personnes qui vérifient le cockpit. **But :** distinguer un panneau sombre d’un moulage absent.
**Préparation :** utiliser FlightGear 2024.1 et comparer les paquets alpha.24 et alpha.25.

## Comprendre la correction

Une surface tournée à l’opposé du soleil reçoit moins de lumière directe.
Le premier cadrage masquait ainsi presque tout le relief. Tourner l’appareil révèle déjà le moulage dans alpha.24.

Alpha.25 applique un matériau gris mat au seul groupe `dossier-arriere-moule`.
La composante diffuse décrit sa réponse à la lumière directe. La composante ambiante règle sa réponse à la lumière générale.
Les deux utilisent les valeurs rouge, vert et bleu 0,55 / 0,58 / 0,60.
Le reflet utilise 0,05 par canal et une brillance de 8. Ces valeurs sont des choix de rendu, pas des mesures de peinture.
L’émission reste nulle : le panneau ne produit pas sa propre lumière.
Le matériau noir de la demi-lune, la sangle et les autres pièces restent inchangés.

## Comparer les images

![Avant et après, appareil orienté à 0 puis 180 degrés. Le gris devient plus lisible ; le relief dépend encore du soleil.](../images/lot91/comparison-fr.jpg)

Les captures utilisent la même caméra intérieure, tournée de 180 degrés, avec un champ de 85 degrés.
L’appareil est testé aux caps 0, 90, 180 et 270 degrés. L’heure de jour est 16 h 45 UTC, le 21 juin 2026.
Les paramètres de scène sont repris ; les nuages peuvent varier entre les séances.
Le moteur de vol est désactivé pour ces poses. Ce ne sont pas des essais en vol.

![Superposition à moitié des images avant et après, au cap 180 degrés : les contours du panneau restent alignés.](../images/lot91/overlay-fr.jpg)

La superposition conserve les pixels et le cadrage des deux images. Aucune déformation du dessin n’est appliquée.
Le [rapport de comparaison](../images/lot91/comparison.json) confirme que le maillage des deux paquets est identique.
La moyenne du canal vert passe de 30,00 à 59,51 dans la zone observée à l’ombre.
Ce relevé décrit des pixels affichés ; il ne mesure pas la couleur réelle du matériau.

![Essai nocturne : panneau presque noir, sans émission lumineuse artificielle.](../images/lot91/night/cabin-yaw-180.jpg)

À 4 h 45 UTC, la moyenne verte de cette zone descend à 10,00. La réponse à la nuit est conservée.
Neuf captures et trois séances ont été réalisées. Chaque séance FlightGear a été fermée.
Les rapports [avant](../images/lot91/before/report.json), [après](../images/lot91/after/report.json) et [nuit](../images/lot91/night/report.json) conservent les valeurs relues.

## Vérifier le moulage avec les références

Le manuel, B22/B23, pages PDF 45–46, distingue le panneau 33326-7, le rembourrage 33326-11 et la garniture 33326-15.
La mention de 14 pouces concerne cette garniture ; elle ne donne pas un diamètre de demi-lune.
La photo DET-06 du cockpit vide montre une tête arrondie, des épaules élargies et une ouverture noire.

| Partie | Résultat du contrôle | Suite |
|---|---|---|
| Creux de tête | Présent, mais plus aplati que sur DET-06 | Affiner après relevé des contours |
| Épaules | Relief visible sous lumière directe | Comparer leurs proportions sur une vue recalée |
| Demi-lune | Ouverture noire et passage de sangle visibles | Dimensions réelles encore inconnues |
| Raccord supérieur | Le panneau suit le toit du modèle dans ces vues | Valider sa forme réelle séparément |
| Profondeur | Variation totale du modèle : 65,54 mm | Estimation, aucune cote correspondante retrouvée |

La couleur plus claire permet l’inspection. Elle ne certifie pas la forme.
VIS-79C.3 conserve les retouches de moulage dans le ROADMAP. Aucune dimension n’est changée dans ce lot.

## Refaire les contrôles

1. Depuis la racine du dépôt, lancer les tests du panneau.

```powershell
python -m unittest discover -s tests -p test_head_protector_normals.py -v
```

2. Vérifier le résultat `OK`.
3. Reconstruire le tutoriel dans un dossier neuf.

```powershell
python -m tools.check_workbook build/workbook-panel
```

4. Comparer dans FlightGear sous deux orientations et de nuit.
5. Fermer FlightGear après les captures.

La recette du matériau figure dans [la configuration](04-configuration.md). Le contrôle vérifie sa portée locale et son émission nulle.
La suite complète réussit 168 tests. La reconstruction du tutoriel reproduit les sources livrées.

## Remettre les états à jour

Le ROADMAP a été rapproché des ateliers, des résultats et des publications GitHub.
Les tâches anciennes terminées sont cochées avec leurs preuves. Les dimensions inconnues, l’acceptation finale et les essais avec débutants restent ouverts.
Le CHANGELOG distingue désormais alpha.12 publiée et les étapes alpha.4 à alpha.11, intégrées sans publication indépendante.
Les ateliers 64 et 65 sont rattachés à alpha.24, qui contient leur documentation.
