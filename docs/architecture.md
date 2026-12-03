# Architecture du projet

[English](en/architecture.md) · Français

**Public :** contributeurs qui savent lire XML et Python.
**But :** trouver le fichier à modifier et distinguer les calculs physiques du dessin.
**Avant de commencer :** disposer du dépôt et lire le [guide d’installation](../INSTALL.md).

## Du fichier à l’image

```mermaid
flowchart TD
  A["Sources XML et AC3D / XML and AC3D sources"] --> B["Paquet / Package"]
  R["Recettes et textures / Recipes and textures"] --> B
  B --> C["FlightGear : chargement / loading"]
  C --> D["JSBSim : forces et contacts / forces and contacts"]
  C --> E["Nasal : commandes et affichage / controls and display"]
  D --> F["Propriétés partagées / Shared properties"]
  E --> F
  F --> G["Animations et image / Animations and frame"]
```

*Figure 1 — Organisation du projet. Une propriété est une valeur partagée entre les calculs, les commandes et l’affichage.*

Le paquet installé contient `Aircraft/SW233`.
Le fichier [sw233-set.xml](../src/SW233/sw233-set.xml) choisit `jsb`, le moteur JSBSim, et `sw233.xml`.
Il charge aussi le modèle visuel, les listes et les scripts Nasal.
Nasal est le langage utilisé ici pour les petites commandes et les mises à jour de l’affichage.

Le [modèle de vol](../src/SW233/sw233.xml) définit les dimensions de référence, les masses, les contacts et les commandes.
Ses six axes portent les forces et les moments aérodynamiques.
Le maillage AC3D décrit les surfaces visibles. Il ne remplace pas les points de contact du calcul physique.

## Sources et fabrication

Les fichiers de [src/SW233](../src/SW233/sw233-set.xml) sont les sources éditables de l’appareil.
Le [fabricant du paquet](../tools/package.py) les copie, puis prépare les textures du tableau, de la livrée et des occupants.
Le résultat contient un lanceur, deux notices, la licence, la version et un manifeste d’empreintes.
Un manifeste permet de détecter des fichiers modifiés ; il ne certifie pas leur auteur.
Le dossier `build/` est généré et ignoré par Git.

Le [reconstructeur](../tools/check_workbook.py) assemble les blocs des ateliers français dans un nouveau dossier.
Il exécute les recettes et compare le résultat aux sources.
Les versions anglaises ne sont pas exécutées une seconde fois.
Après une modification, synchroniser la recette correspondante lorsque le tutoriel la contient.

## Repères et unités

Un **repère** définit le sens des trois axes. Vérifier aussi son origine avant de copier une position.

| Usage | Axes | Unité ou limite |
|---|---|---|
| Positions structurales JSBSim dans `sw233.xml` | X vers l’arrière, Y vers la droite, Z vers le haut | Pouces pour les positions marquées `IN` |
| Fichier AC3D | Arrière, haut, gauche | Mètres dans le projet |
| Animations du modèle FlightGear | Arrière, droite, haut | Mètres pour les translations |
| Appels `aircraftToCart` du script de roue | Avant, droite, bas | Conversion explicite dans `gear.nas` |

Les unités sont indiquées dans le XML. Les positions ne partagent pas automatiquement le même zéro.
La page A12 du manuel utilise des stations pour l’exemple de l’appareil369.
Une différence de stations fournit une distance ; elle ne donne pas directement une coordonnée depuis le nez du maillage.
Voir le [relevé A12](references/manuel-stations-369.md) et l’[atelier des repères](construction/30-reperes-et-train.md).

Le manuel donne une corde maximale de 60 pouces, soit 1,524 m, pour la géométrie de l’aile.
Le paramètre aérodynamique `chord` du modèle de vol vaut 4,3 pieds.
Ces deux valeurs n’ont pas le même rôle. Ne pas remplacer l’une par l’autre sans revoir les calculs concernés.
La valeur aérodynamique reste un paramètre du prototype ; la [correction visuelle](construction/29-dimensions-et-fuselage.md) cite la page A2.

## Commandes et calcul du vol

Les entrées de commande utilisent `fcs/*-cmd-norm`.
La profondeur et le trim sont additionnés, puis limités entre −1 et 1.
La sortie normalisée des aérofreins reste entre 0 et 1.
Les propriétés `aero/sw233/*` servent aux calculs internes du modèle.

Les coefficients sont sans unité. Ils sont multipliés par la pression dynamique et la surface pour obtenir les forces.
Les moments utilisent aussi l’envergure ou la corde de référence.
Les termes de vitesse angulaire utilisent les facteurs `b/(2V)` ou `c/(2V)` présents dans le modèle.
Les coefficients et les frottements restent des paramètres à valider, même lorsque le XML est correct.

## Affichage et scripts

Le [modèle visuel XML](../src/SW233/Models/sw233-model.xml) relie les pièces aux propriétés du simulateur.
Il anime notamment les instruments, les gouvernes, les aérofreins et le déplacement visible du pneu.
Les modèles de livrée et d’occupants sont inclus séparément.

| Script | Rôle |
|---|---|
| [occupants.nas](../src/SW233/Nasal/occupants.nas) | Régler les masses des occupants |
| [radio.nas](../src/SW233/Nasal/radio.nas) | Régler la fréquence COM1 générique |
| [language.nas](../src/SW233/Nasal/language.nas) | Choisir la langue des plaquettes et listes |
| [canopy.nas](../src/SW233/Nasal/canopy.nas) | Commander la verrière avant et appliquer les conditions d’ouverture |
| [gear.nas](../src/SW233/Nasal/gear.nas) | Adapter le pneu visible à la compression et au plan du terrain |

Le script du pneu utilise cinq sondes du terrain et met à jour l’affichage à chaque image.
Il ne simule pas une déformation élastique du caoutchouc.
Les [essais de pente](validation/roulage-pentes-lot55.md) expliquent la précision mesurée et ses limites.
La porte arrière reste fixe. Le remorquage et le freinage de roue restent à réaliser.

## Vérifier une modification

1. Modifier la source et sa recette, si elle existe.
2. Exécuter les contrôles de sources et les tests concernés.
3. Reconstruire le tutoriel lorsque la recette change.
4. Fabriquer un paquet neuf ; vérifier son manifeste et ses ressources.
5. Vérifier dans FlightGear les changements qui touchent le comportement ou l’image.
6. Fermer la séance créée et documenter les résultats, les images utiles et les limites.

Un contrôle de structure ne prouve pas la fidélité à l’appareil réel.
La silhouette de verrière, les terrains irréguliers et certaines dimensions restent à valider.
Cette page décrit les sources relues ; elle n’ajoute pas un nouvel essai de vol.
