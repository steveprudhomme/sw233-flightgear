# 62 — Séparer la peau de la porte

[English](../en/construction/62-peau-porte.md)

**Public :** contributeurs du modèle. **But :** préparer un panneau distinct sans changer la silhouette fermée.
Plan préalable : `bfef35e`. Version préparée : **0.1.0-alpha.22**.

## Comprendre la découpe

La peau est la surface extérieure d’une pièce. La planche E7 nomme celle de la porte métallique : `33317H-39`.
E4 représente cette peau dans l’ensemble de porte, pour les appareils 380 et suivants.
Ces pages ne donnent pas ses dimensions totales. La profondeur de 430 mm reste l’estimation présentée dans l’[atelier 61](61-contour-porte.md).

Le nouveau groupe `porte-peau` contient 17 faces. Une face est une petite surface du modèle.
Ces faces sont retirées du groupe fixe `fuselage`. Aucune copie fixe n’est conservée derrière le panneau.
La porte reste fermée : cette étape prépare sa séparation, sans ajouter de commande d’ouverture.

## Conserver la forme et la peinture

La découpe suit le triangle existant sur les faces réelles du flanc droit.
Chaque nouveau point reste sur la surface triangulée d’origine. Les faces voisines partagent les points du raccord.
Cette précaution évite une jonction en T : un bord coupé face à un bord voisin resté entier.

Le panneau peint et le panneau quadrillé utilisent les mêmes positions et coordonnées de texture que la coque.
Les modes brut, peint et quadrillé restent exclusifs. Le groupe brut disparaît lorsque son remplacement est affiché.

![Le panneau bleu remplit le triangle inférieur du dessin E4. Le vitrage dépasse encore le dessin dans sa partie haute.](../images/lot86/overlay/e4-door-fr.png)

Cette superposition conserve les repères précédents. Comparer avec l’[image alpha.21](../images/lot85/overlay/e4-door-fr.png).
E4 reste une illustration de pièces, sans garantie de projection orthographique. Le dépassement du vitrage exige une vérification séparée.
La découpe ne justifie aucun changement automatique de hauteur du vitrage.

Le [rapport géométrique](../images/lot86/geometry-diff.json) conserve les empreintes et les surfaces calculées.
Les 113 autres groupes restent identiques. L’écart de surface total vaut environ **0,00000030 m²** après arrondi des coordonnées exportées.
Cette surface calculée concerne le modèle. Ce n’est pas une cote du constructeur.

## Vérifier dans FlightGear

![Vue droite peinte : le triangle inférieur reste fermé, sans trou ni rupture visible de peinture.](../images/lot86/native/door-90-paint-000.jpg)

![Vue droite quadrillée : les lignes traversent le panneau et la coque sans décalage visible.](../images/lot86/native/door-90-grid-000.jpg)

La séance utilise le paquet complet dans FlightGear 2024.1.7. Douze images couvrent deux côtés, trois modes et deux positions de verrière.
Les occupants sont affichés. Le moteur de vol est désactivé pour cette comparaison statique ; aucun essai en vol n’est annoncé.
L’ombre de l’aile assombrit le flanc. Les images conservent cet éclairage.
Le [rapport de capture](../images/lot86/native/report.json) enregistre les images. Le processus FlightGear est fermé après la séance.

## Refaire les contrôles

Prérequis : Python et les dépendances du projet. Depuis la racine du dépôt :

1. Vérifier la projection et la séparation du panneau.

```powershell
python -m unittest discover -s tests -p test_rear_door.py -v
```

2. Vérifier la continuité de la coque.

```powershell
python -m unittest discover -s tests -p test_enclosure.py -v
```

3. Vérifier les surfaces peintes et leurs coordonnées.

```powershell
python -m unittest discover -s tests -p test_livery_surfaces.py -v
```

4. Reconstruire le tutoriel dans un dossier neuf.

```powershell
python -m tools.check_workbook build/door-skin-workbook
```

Les trois premières commandes doivent réussir respectivement 4, 7 et 12 tests. La reconstruction doit correspondre aux sources.
Si un raccord échoue, vérifier les points partagés avant de modifier les textures.

## Suite du travail

Le vitrage et les cadres ne sont pas encore regroupés dans une porte mobile.
L’axe, la course, le verrou, la doublure intérieure et les dégagements restent à vérifier avant l’ouverture au sol.
La recette de coque figure dans l’[atelier 24](24-formes-avant.md), celle de peinture dans l’[atelier 20](20-livree.md).
