# 44 — Vérifier les aérofreins sur le plan J1

[English](../en/construction/44-aerofreins.md)

Un aérofrein est un panneau mobile qui augmente la résistance de l’air.
Le modèle alpha.10 possède deux panneaux supérieurs. Les panneaux inférieurs et les ailerons séparés restent à construire.

## Lire la comparaison

1. Ouvrir la superposition ci-dessous.
2. Repérer les deux rectangles violets près du fuselage.
3. Comparer leur position aux rectangles noirs marqués « DIVE BRAKE ».

![Les panneaux violets du modèle sont plus proches du fuselage et du bord avant que les panneaux noirs du manuel.](../images/lot71/a1-top-overlay.png)

Les aérofreins étaient omis du précédent dessin comparatif. Leur ajout révèle un défaut réel de position.
Cette étape corrige la comparaison, pas encore le modèle. Le maillage reste en version 0.1.0-alpha.10.
Aucun nouvel essai FlightGear n’est revendiqué pour cette étape de diagnostic.

## Relever les cotes explicites

Le manuel de maintenance donne les dimensions dans J1, page PDF 236.
Une station indique ici une position transversale sur le dessin d’aile. Un pouce vaut exactement 25,4 mm.

| Élément | Cote J1 | Conversion |
| --- | --- | --- |
| Limites transversales des panneaux | Stations 75,50 à 120 pouces | 1,9177 à 3,048 m |
| Longueur de chaque panneau | 44,50 pouces | 1,1303 m |
| Largeur du panneau supérieur | 5,50 pouces | 0,1397 m |
| Largeur du panneau inférieur | 4 pouces | 0,1016 m |
| Surface totale publiée | 5,88 pieds carrés | 0,54627 m² environ |

Le modèle utilise actuellement des limites transversales de 0,98 à 2,13 m.
La comparaison confirme donc le besoin de déplacer les panneaux vers les bouts d’ailes.
La somme des quatre rectangles cotés donne 5,8715 pieds carrés. Ne pas modifier les cotes pour effacer cet arrondi.

![Plan J1 : stations, dimensions des panneaux supérieur et inférieur, cordes et angles de l’aile.](../images/lot71/manual-j1.png)

J1 distingue aussi les incidences de 4°, 2,315° et 1° aux stations 2, 135,50 et 306 pouces.
L’incidence est l’angle du profil dans le repère constructeur. Le vrillage est sa variation le long de l’aile.
Le dièdre publié est de 1°30′ : les ailes montent légèrement vers leurs extrémités.
Ces valeurs doivent remplacer les estimations après vérification du repère du modèle.

## Vérifier les mouvements avant la correction

La page A2 indique 85° ± 5° pour les panneaux supérieurs et 75° ± 5° pour les panneaux inférieurs.
J38, page PDF 273, montre les panneaux et leurs commandes reliées.

![Assemblage J38 : panneaux supérieur et inférieur reliés par des tiges et un tube de commande.](../images/lot71/manual-j38.png)

1. Identifier les charnières sur J38.
2. Placer les panneaux selon J1.
3. Vérifier leur fermeture sur les deux faces de chaque aile.
4. Vérifier leur ouverture dans FlightGear.
5. Fermer la séance de test.

Les axes, le détail des découpes et la position longitudinale doivent encore être vérifiés avant construction.
Les contours d’ailes, la verrière et les raccords entourés restent suivis dans VIS-71.
Le dessin A1 sert de comparaison de forme ; ses pixels ne remplacent pas les cotes de J1.
