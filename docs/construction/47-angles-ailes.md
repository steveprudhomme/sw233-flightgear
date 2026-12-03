# 47 — Mesurer les angles avant de corriger l’aile

[English](../en/construction/47-angles-ailes.md)

Le modèle alpha.12 ne reproduit pas encore le vrillage de J1.
Le vrillage est la variation de l’angle de corde entre la racine et le bout d’aile.

![Plan J1 : stations, incidences, vrillage et dièdre publiés par le constructeur.](../images/lot71/manual-j1.png)

## Comparer les valeurs

| Grandeur | Maillage alpha.12 | Plan J1, page PDF 236 |
| --- | --- | --- |
| Angle de corde, repère du modèle | Environ 9,885° aux trois sections | Repère constructeur à vérifier avant comparaison absolue |
| Diminution de l’angle vers le bout | Environ 0° | 3° |
| Incidences publiées | Non appliquées | 4° ; 2,315° ; 1° |
| Stations des incidences | Racine visible à 0,44 m | 2 ; 135,5 ; 306 pouces |
| Pente de la ligne à 30 % de corde | 1,128° puis 1,818° | Dièdre indiqué : 1°30′ |

La ligne à 30 % de corde donne un repère approché du longeron, la poutre interne de l’aile.
Elle ne prouve pas la position réelle du longeron dans notre profil approximatif.
La pente varie dans le maillage ; le plan indique un dièdre constant.

## Refaire la mesure

1. Ouvrir un terminal à la racine du dépôt.
2. Exécuter la commande suivante.

```powershell
python -m tools.wing_angles --output build/angles.json
```

3. Consulter les valeurs dans `build/angles.json`.

Le rapport lit les sommets exportés, sans reprendre les angles du générateur.
Il conserve l’empreinte du maillage pour identifier la version mesurée.
Les valeurs détaillées sont archivées dans [le rapport alpha.12](../images/lot73/angles.json).

## Corriger dans un ordre vérifiable

Le vrillage relatif peut être corrigé sans prétendre connaître l’incidence absolue du fuselage.
Il faut ensuite vérifier les aérofreins, les roues, les haubans et le raccord de la verrière.
La racine visible ne correspond pas à la station de 2 pouces du tableau J1.
Cette différence doit rester explicite pendant le recalage.
Le profil NACA 43012A demande sa propre source ; un profil générique ne suffit pas.

Cette étape mesure le modèle existant. Elle ne modifie ni la géométrie ni les paramètres de vol.
Les captures FlightGear de l’atelier 46 restent applicables au même maillage.
