# 51 — Replacer l’empennage horizontal

[English](../en/construction/51-position-empennage.md)

**But :** rapprocher la queue du dessin de référence, sans modifier ses surfaces ni son envergure.
Alpha.15 recule l’empennage horizontal de 0,174 m.
La charnière et les zones de texture suivent ce déplacement.

![Après correction : le contour rose de l’empennage rejoint les bords noirs du dessin A1.](../images/lot77/after/audit-fr.png)

La [comparaison précédente](50-reperes-contours.md) utilise exactement les mêmes repères et la même échelle.
Le nez et les ailes gardent leurs positions.

| Bord de l’empennage | Écart avant | Écart après |
|---|---:|---:|
| Avant | +0,178 m | +0,004 m |
| Arrière | +0,205 m | +0,031 m |

Ces valeurs sont des lectures du dessin A1, avec une marge prudente d’environ 0,08 m.
Les petites valeurs finales ne prouvent donc pas une précision millimétrique.

## Conserver les cotes et expliquer le choix

A2 donne 93 pouces d’envergure, 11,28 pieds carrés de stabilisateur et 9,23 pieds carrés de gouvernes.
Les trois valeurs sont conservées.
G18 et G24 montrent le contour arrondi et la séparation des parties fixes et mobiles.
G20 décrit les attaches. Ces pages ne donnent pas ici une station longitudinale chiffrée de l’empennage.

La coque commence à x = 0,174 m depuis la correction du nez.
Le bord arrière passe à x = 8,0226 m.
La distance entre ces deux repères vaut 7,8486 m, la longueur nominale A2.
Cette convention de maquette exclut la poignée du nez.
**Le manuel A2 ne précise pas les extrémités de cette cote. Cette interprétation reste à confirmer.**
La longueur incluant la poignée devient 8,0226 m. Elle ne doit pas être annoncée comme une cote constructeur validée.
La décision combine cette convention et l’amélioration des superpositions A1 et A12.
Elle ne change ni les stations des roues ni le modèle de vol.

![Comparaison de profil A12 : manuel, maillage et superposition après déplacement de l’empennage.](../images/lot77/after-a12/a12-profile-fr.png)

La charnière est à x = 7,624620064589117 m et z = 0,11 m.
Son axe reste transversal. Les gouvernes conservent leur débattement de ±23°.

## Vérifier dans FlightGear

1. Charger le paquet alpha.15.
2. Activer la livrée.
3. Observer l’empennage depuis le dessus.
4. Déplacer la commande de profondeur.
5. Vérifier que les parties bleues tournent autour du bord commun.
6. Fermer FlightGear après la comparaison.

![Vue de dessus dans FlightGear : stabilisateur jaune et gouvernes bleues après correction.](../images/lot77/native/top.jpg)

Les captures couvrent dessus, dessous, face et trois positions imposées de profondeur.
FlightGear 2024.1.7 confirme les positions −23°, 0° et +23°, à son arrondi numérique près.
Ces essais visuels utilisent un modèle de vol nul. Ils ne valident pas une manœuvre réelle ni un joystick.
Les deux processus de test sont fermés après les captures.

## Reproduire les superpositions

```powershell
python -m tools.outline_audit --output docs/images/lot77/after
python -m tools.manual_overlay --scan docs/images/lot57/manual-a12.png --mesh src/SW233/Models/sw233.ac --output docs/images/lot77/after-a12
```

Les contrôles ciblés vérifient surfaces, symétrie, charnière, envergure et convention de longueur depuis la coque.
La reconstruction complète du tutoriel réussit.
La largeur du nez, les raccords d’ailes et les autres détails VIS-77 restent ouverts.

Résultat du lot : 140 tests réussis, 34 paires de traductions vérifiées et contrôle de style réussi.
