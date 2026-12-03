# 45 — Ouvrir les quatre aérofreins

[English](../en/construction/45-quatre-aerofreins.md)

La version 0.1.0-alpha.11 possède deux panneaux supérieurs et deux panneaux inférieurs.
Un aérofrein augmente la résistance de l’air. Ici, nous corrigeons ses pièces visibles ; les coefficients de vol restent inchangés.

## Reprendre les dimensions du manuel

L’[atelier 44](44-aerofreins.md) conserve le diagnostic et les pages J1 et J38.
Chaque panneau occupe les stations transversales 75,50 à 120 pouces : 1,9177 à 3,048 m.
Sa longueur est donc de 1,1303 m. Sa largeur vaut 0,1397 m au-dessus et 0,1016 m au-dessous.

La charnière supérieure se place à 29 pouces du bord avant, soit 0,7366 m.
Pour le dessous, la lecture retenue de J1 place la charnière arrière à 28,05 pouces, soit 0,71247 m.
Cette seconde cote combine les 18 pouces du longeron et les 10,05 pouces du panneau.
J38 confirme une commande commune par tiges et tube. Le détail de cette commande n’est pas encore reproduit.

La hauteur suit la peau actuelle de l’aile. Un dégagement visuel estimé de 1 mm évite les surfaces superposées.
L’axe suit les deux extrémités de la charnière, y compris leur légère différence de hauteur.
Le panneau supérieur s’ouvre autour de son bord avant ; le panneau inférieur autour de son bord arrière.
A2 donne respectivement 85° ± 5° et 75° ± 5°. Le modèle utilise les valeurs centrales.

## Comparer les positions

1. Observer les panneaux fermés sur la première image.
2. Comparer avec la seconde image, prise après ouverture.
3. Refaire la comparaison pour le dessous.

![Vue native rapprochée : les panneaux supérieurs sont fermés sur les ailes.](../images/lot71b/upper-closed.jpg)

![Même vue native : les deux panneaux supérieurs se dressent au-dessus des ailes.](../images/lot71b/upper-open.jpg)

![Dessous éclairé du modèle retourné : les panneaux inférieurs sont fermés et partiellement masqués par les haubans.](../images/lot71b/lower-closed.jpg)

![Même dessous éclairé : les panneaux inférieurs ont pivoté vers l’extérieur de l’aile.](../images/lot71b/lower-open.jpg)

Le retournement sert uniquement à éclairer les pièces. Il ne représente pas un essai de vol.
Les premières vues du dessous étaient trop sombres pour valider clairement le mouvement.

## Vérifier la recette

Depuis la racine du dépôt :

```powershell
python -m unittest discover -s tests -p test_dive_brakes.py
python -m unittest discover -s tests -p test_livery_surfaces.py
```

Trois tests vérifient cotes, symétrie et axes. Douze tests contrôlent la peinture, la grille et leurs animations.
La reconstruction du tutoriel produit les mêmes sources que le dépôt.

Les séances natives utilisent FlightGear 2024.1.7, avec un modèle de vol nul.
Les positions 0, 0,5 et 1 sont imposées à `fdm/jsbsim/fcs/speedbrake-pos-norm`.
La position 0 ferme les panneaux ; 1 les ouvre complètement. La peinture et la grille suivent les mêmes axes.
Ce contrôle ne valide pas la commande au clavier ou au joystick.
Les processus créés pour ces essais sont fermés ; leur code 1 provient de l’arrêt demandé après les captures.

## Limites à conserver

Les panneaux sont encore des plaques sans épaisseur. Leurs découpes, charnières détaillées et tringles restent à construire.
La peau d’aile n’a pas encore de logements découpés sous les panneaux.
Le profil, le vrillage et l’incidence générale de l’aile restent ceux de la version précédente.
La correction des ailes, des ailerons, des raccords et de la verrière reste ouverte dans VIS-71.
Aucun audit global d’accessibilité ni essai avec un lecteur débutant n’est revendiqué.

La suite complète compte 136 tests réussis en 56,021 secondes.
