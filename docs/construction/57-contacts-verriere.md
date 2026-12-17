# 57 — Localiser le contact entre le cadre et l’aile

[English](../en/construction/57-contacts-verriere.md)

**But :** retrouver les contacts avant de déplacer une pièce.
Cette fiche s’adresse aux contributeurs. Le plan préalable est le commit `854c1b8`.
Le modèle reste en alpha.18 à cette étape de diagnostic.

## Lire le résultat

Le cadre, le joint et les vis mobiles pénètrent dans les ailes près de la fermeture.
À 0 %, le contrôle trouve 28 sommets intérieurs et 30 faces mobiles traversant une face d’aile.
Les sommets restent détectés jusqu’à 10 %. Les traversées de faces persistent jusqu’à 12 % dans les positions examinées.
Un contrôle limité aux sommets aurait donc manqué certains contacts.

![Contacts alpha.18 : les sommets intérieurs disparaissent après 10 %, mais des faces traversent encore l’aile à 12 %.](../images/lot82/contacts-fr.png)

Chaque face est comptée une fois par aile. Ces nombres ne mesurent ni une profondeur ni une surface de pénétration.
Le [rapport complet](../images/lot82/alpha18-contacts.json) conserve les noms, positions, triangles et empreintes des fichiers.

## Reproduire le contrôle

Prérequis : Python, NumPy et Pillow, depuis la racine du dépôt.

1. Lance cette commande.

```powershell
python -m tools.canopy_contact build/canopy-contacts.json --faces
```

2. Ouvre `build/canopy-contacts.json`.
3. Consulte `hits` pour les sommets et `proper_face_crossings` pour les faces.

Le calcul reprend le pivot, l’axe, l’angle et les pièces du fichier d’animation exporté.
Il examine 137 positions : tous les 0,25 % jusqu’à 12 %, puis tous les 1 % jusqu’à 100 %.
La tolérance numérique vaut 0,02 mm. Ce n’est pas un jeu prescrit par le constructeur.

## Comprendre les limites

Les neuf tests utilisent des cubes et des triangles connus, indépendants de la recette du planeur.
Les rayons classent les sommets ; les intersections d’arêtes repèrent les traversées franches des faces.
Les faces coplanaires et le mouvement entre deux positions ne sont pas certifiés par ce contrôle.
Une position sans détection ne prouve donc pas une absence complète de collision.

Les [superpositions E15 et A12](56-releves-verriere.md) restent nécessaires pour préserver la forme.
E15 ne fournit aucune cote extérieure de verrière. Un déplacement choisi restera une estimation du modèle.
La correction et les nouvelles vues FlightGear restent à faire. Aucun nouveau test FlightGear n’est annoncé dans ce diagnostic.
