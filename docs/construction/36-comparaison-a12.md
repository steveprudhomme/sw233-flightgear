# 36 · Comparer le profil au manuel A12

[English](../en/construction/36-comparaison-a12.md) · Français

**Public :** personne qui vérifie le modèle. **But :** repérer les écarts de forme sans déformer les images.

## Préparer la comparaison

Disposer de Python, de Pillow et du projet. Une projection montre le modèle de côté, sans perspective.
Cette image utilise le maillage de FlightGear. Ce n’est pas une capture du simulateur.

La source est la page A12, page 20 du PDF de maintenance fourni.
Le dessin concerne l’exemple de masse et centrage de l’appareil no 369, daté du 27 février 1975.
Le mainteneur a confirmé ce profil comme référence visuelle le 3 décembre 2026.
Les cotes écrites ont priorité sur une distance mesurée dans le dessin.

## Reproduire l’image

Depuis le dossier du projet, exécuter :

```powershell
python -m tools.manual_overlay --scan docs/images/lot57/manual-a12.png --output build/comparaison-a12
```

Ouvrir `a12-profile-fr.png` dans le dossier de sortie.
Le fichier `registration.json` conserve les repères, l’échelle, la rotation et les empreintes des entrées.
Une empreinte permet de reconnaître exactement le fichier utilisé.

![Trois vues de profil : manuel, maillage et superposition. Les centres des deux roues servent de repères communs.](../images/lot57/a12-profile-fr.png)

*Figure 1 — État avant correction VIS-58. Rose : coque, patin, train et queue ; bleu : vitrage ; brun : ailes.*

## Comprendre le calage

Le centre de la roue principale est le repère 1. Celui de la roulette est le repère 2.
Le programme applique la même échelle dans toutes les directions.
Il tourne et déplace ensuite la projection pour faire coïncider ces deux points.
Il ne déplace aucune pièce dans le modèle.

Le premier calage donne 110,96 pixels par mètre et une rotation d’image de −3,36 degrés.
Cette rotation décrit le calage ; elle ne certifie pas l’assiette réelle de l’appareil.
Les centres dessinés sont pointés à la main, avec une incertitude estimée de quatre pixels.
Cela représente environ 3,6 cm à cette échelle, avant les déformations éventuelles du scan.
Cette valeur n’est pas une tolérance constructeur.

## Lire les repères des pilotes

Une station est une distance depuis le repère commun Sta.0.

| Repère | Station du manuel | Position x dans le modèle actuel |
|---|---:|---:|
| Centre de gravité du pilote avant | 43,80 pouces | 1,417484 m |
| Centre de gravité du pilote arrière | 74,70 pouces | 2,202344 m |
| Bord avant de l’aile à la racine | 66,34 pouces | 1,990000 m |

Ces positions utilisent le bord avant actuel de l’aile comme référence.
Les centres de gravité sont séparés de 0,78486 m.
Ils ne donnent pas directement la position du dossier, du bassin ou de la tête.
Vérifier ces éléments avec les photos avant de déplacer les occupants.

## Observer les écarts

![Détail superposé : le nez du modèle est plus arrondi, le seuil plus bas et le patin plus court que dans le dessin.](../images/lot57/a12-canopy.png)

*Figure 2 — Détail avant correction. Les contours noirs appartiennent au manuel.*

Le nez du modèle dépasse vers l’avant et présente une courbure différente.
Le seuil de la verrière apparaît plus bas. Le raccord supérieur arrière demande aussi une reprise.
Le patin est actuellement une tige droite ; sa longueur, sa position et sa courbure doivent être corrigées.
La dérive présente des différences de contour. Les roues coïncident par construction : cela ne valide pas leurs diamètres.

Les groupes projetés sont consignés dans le fichier de calage.
Les textures, les occupants, les petits accessoires et les animations ne sont pas représentés.
La correction du pneu selon le sol n’est pas appliquée dans cette projection statique.

## Vérifier le résultat

Trois essais automatiques contrôlent le calage, la conservation des proportions et le refus des repères confondus.
L’image seule ne valide ni les dimensions non cotées ni le comportement en vol.
Le prochain lot VIS-58 corrige les formes, puis les vérifie dans FlightGear.
La validation de la nouvelle silhouette reste ouverte.

**Version de travail :** 0.1.0-alpha.4, lot VIS-57. Cette comparaison ne constitue pas une nouvelle publication.

## Contrôle dans FlightGear

![Profil natif du modèle avant correction, vu dans FlightGear.](../images/lot57/native-before.jpg)

*Figure 3 — FlightGear 2024.1.7, paquet isolé, avant correction. Cette vue comporte de la perspective.*

La seconde méthode de lancement a permis la capture. La première tentative s’était arrêtée pendant le chargement.
Le processus créé a été fermé après la capture ; aucun processus FlightGear ne reste au contrôle.
La suite locale compte 120 tests réussis. Les treize paires de documents suivies passent le contrôle de traduction.
