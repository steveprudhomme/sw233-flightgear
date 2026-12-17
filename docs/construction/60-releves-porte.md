# 60 — Relever la porte arrière avant sa découpe

[English](../en/construction/60-releves-porte.md)

**Public :** contributeurs qui préparent la porte mobile. **But :** distinguer contour, charnières et variantes.
Le plan préalable est `1fdf202`. Le relevé utilise le modèle **0.1.0-alpha.20**, sans modifier sa géométrie.

## Comparer le dessin et le modèle

Une charnière relie deux pièces et permet leur rotation.
La planche E4 montre deux charnières, près du seuil et de la pointe inférieure de la porte.
La fenêtre et le panneau inférieur appartiennent au même ensemble de porte.
Le dessin montre un panneau inférieur triangulaire. Le modèle possède actuellement un contour décoratif en U.
Ce contour ne découpe pas encore la coque.

![Superposition E4 : le vitrage bleu dépasse le dessin en hauteur. Le contour inférieur bleu forme un U, au lieu du triangle noir.](../images/lot84/e4-door-fr.png)

Le calage utilise les deux coins du seuil. Une seule échelle et une seule rotation sont appliquées.
Le [rapport de relevé](../images/lot84/door-survey.json) conserve les repères et les empreintes des fichiers.
E4 est une illustration de pièces : sa projection ne garantit pas des proportions orthographiques exactes.
La superposition indique où regarder. Elle ne justifie pas de réduire automatiquement le vitrage ni de déplacer les ailes.

Les photos annotées `porte-arriere-bord-annote.png` et `porte-arriere-oblique-annote.png` confirment le contour inférieur effilé.
Elles montrent aussi la bande bleue et les fixations visibles. Les originaux restent locaux, selon le [registre des références](../references/corrections-lot46.md).

## Séparer les variantes du manuel

Le manuel local est `SGS_233_Parts_and_Maintenance_Manua_A16CC38DA4B67.pdf`.
Les pages PDF comptent depuis la première page du fichier.

| Pages imprimées | Pages PDF | Information retenue |
|---|---|---|
| E1–E3 | 135–137 | Porte entoilée 33317H-1 et cadre 33317H-5, appareils 1 à 379 |
| E4, E6–E7 | 138, 140–141 | Porte métallique 33317H-7 et cadre 33317H-9, appareils 380 et suivants |
| E5, E7 | 139, 141 | Verrou modifié à partir de l’appareil 570 |

E4 et E7 identifient la charnière supérieure 22A312-3 et la charnière inférieure 22A312-1.
Ces références identifient des pièces. Elles ne donnent pas leurs positions en mètres.
Le numéro de série des appareils photographiés reste à confirmer avant de choisir tous les détails de verrouillage.

E2 fournit quelques dimensions pour la variante entoilée :

| Élément | Indication du manuel | Conversion |
|---|---|---|
| Plusieurs tubes carrés du cadre | 1/2 × 1/2 × .035 pouce | 12,7 × 12,7 mm ; paroi de 0,889 mm |
| Fenêtre en polycarbonate | 1/16 pouce | Épaisseur de 1,5875 mm |
| Tige de poignée | Diamètre de 1/8 pouce | Diamètre de 3,175 mm |

Ces épaisseurs ne donnent ni largeur totale, ni hauteur totale, ni angle d’ouverture de la porte.
Ne pas les appliquer à une autre variante sans vérifier sa nomenclature.

## Distinguer la porte et la fenêtre opposée

Le document M-ASA, version 2.0 de décembre 2014, situe l’accès arrière à droite et une fenêtre ouvrante à gauche.
Sa rubrique « Canopies » est répertoriée dans le [registre des sources](../references/ouverture-verriere.md).
Le texte indexé a été relu le 17 décembre 2026. Le téléchargement direct renvoie une erreur 403 ; aucune nouvelle copie complète n’a été vérifiée.
Il s’agit d’un autre appareil : cette référence confirme la disposition, sans fournir les dimensions de notre variante.

Le modèle porte aujourd’hui un contour inférieur sur chaque côté. Il faudra conserver la distinction entre porte droite et fenêtre gauche.
La demande d’ouverture « à l’envers » reste à confronter au mouvement réel.
Les charnières dessinées se trouvent sur le bord sous le montant oblique avant, pas sur le bord arrière du vitrage.
La course complète et le sens de rotation en vue de dessus ne sont pas établis par cette planche seule.

## Reproduire la comparaison

Prérequis : Python, les dépendances du projet et Poppler. Placer le manuel local dans `docs/references/originaux/`.
Depuis la racine du dépôt :

1. Crée le dossier de travail.

```powershell
New-Item -ItemType Directory -Force build/door-survey | Out-Null
```

2. Extrais la planche E4.

```powershell
pdftoppm -f 138 -l 138 -scale-to 2000 -png docs/references/originaux/SGS_233_Parts_and_Maintenance_Manua_A16CC38DA4B67.pdf build/door-survey/door
```

3. Génère les deux images et le rapport.

```powershell
python -m tools.rear_door_survey --scan build/door-survey/door-138.png --output build/door-survey/result
```

Le résultat attendu comprend `e4-door-fr.png`, `e4-door-en.png` et `door-survey.json`.
La géométrie alpha.20 reste inchangée ; ses derniers essais FlightGear sont décrits dans l’[atelier 59](59-bord-avant-verriere.md).
Ce relevé n’ajoute aucun nouvel essai natif. La découpe, l’animation et leurs contrôles restent à réaliser.
