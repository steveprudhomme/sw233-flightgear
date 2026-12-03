# 49 — Garder les gouvernes de profondeur bleues

[English](../en/construction/49-profondeur-bleue.md)

Alpha.14 corrige la peinture des deux gouvernes de profondeur.
Ces parties mobiles commandent le mouvement du nez vers le haut ou le bas.
Leur matériau original était bleu. La texture de livrée les recouvrait pourtant en jaune.

La livrée utilise maintenant deux textures bleues réservées au dessus et au dessous des gouvernes.
Le stabilisateur fixe garde sa peinture jaune.
La couleur reprend la demande et les photos fournies. Elle ne constitue pas une mesure de teinte de peinture.

![Vue native de dessus : stabilisateur fixe jaune, gouvernes de profondeur bleues.](../images/lot76/top.jpg)

## Vérifier le résultat

1. Activer la livrée du modèle.
2. Observer l’empennage depuis le dessus.
3. Déplacer la commande de profondeur.
4. Vérifier que la zone bleue suit les deux parties mobiles.

Les essais imposent les positions −23°, 0° et +23° dans FlightGear 2024.1.7.
Ils vérifient l’animation visuelle, pas le comportement en vol ni une commande au joystick.
Les dimensions et les charnières ne changent pas. La séance de test est fermée après les captures.
Les 12 tests de livrée passent. La reconstruction complète du tutoriel passe aussi.

```powershell
python -m unittest discover -s tests -p test_livery_surfaces.py
```

![Gouvernes bleues en débattement négatif de 23°, dans FlightGear.](../images/lot76/elevator-negative.jpg)
