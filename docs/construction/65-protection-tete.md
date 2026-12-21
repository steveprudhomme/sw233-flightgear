# 65 — Identifier le panneau derrière la tête

[English](../en/construction/65-protection-tete.md) · [Sommaire](README.md)

**Public :** personnes qui vérifient le cockpit. **But :** distinguer le dossier du siège et le panneau gris supérieur.
**Préparation :** lire [le relevé de position](64-dossier-passager.md). Utiliser le paquet alpha.23, Python et Pillow.

## Relire le manuel

B22/B23, pages PDF 45–46, nomme l’ensemble supérieur **Head Protector**, référence 33326-1.
Il comprend le panneau 33326-7 et le rembourrage 33326-11.
Le dessin présente une ouverture en demi-lune, avec une garniture de bord référencée 33326-15.
Le tableau indique « 14.00 » pour cette garniture. Cela ne donne pas un diamètre de l’ouverture.

Les habillages des racines d’ailes sont deux ensembles distincts : 33326-3 à gauche et 33326-4 à droite.
Leurs panneaux portent les références 33326-9 et 33326-10.
B15/B16 présente séparément le dossier arrière 22D328-5 et ses coussins.
Le nom `dossier-arriere-moule` du modèle regroupe donc visuellement des fonctions que le manuel distingue.

La photo du cockpit vide fournie par le mainteneur montre une forme arrondie pour la tête, des épaules élargies et une demi-lune noire.
Elle montre aussi un coussin bleu plus bas. La perspective ne permet pas de mesurer la profondeur du moulage.
Ces planches ne prouvent ni la fonction d’aération supposée à gauche ni l’identité du tableau plastifié.

## Examiner le modèle

1. Extraire le paquet alpha.23 dans un dossier de travail.
2. Lancer la commande depuis la racine du dépôt, avec les chemins adaptés.

```powershell
python -m tools.head_protector_survey --mesh D:/SW233-work/release-87/package/Aircraft/SW233/Models/sw233.ac --output docs/images/lot89
```

3. Ouvrir les vues de profil, de dessus et de face dans l’image produite.
4. Lire la coupe centrale dans `survey.json`.

**Résultat attendu :** deux images FR/EN et un rapport. Chaque vue ajuste son échelle au cadre ; comparer les valeurs chiffrées.

![Trois vues du panneau gris exporté, avec sa demi-lune noire, sa sangle et ses fixations.](../images/lot89/head-protector-fr.png)

Le panneau mesure 0,660 m de large et environ 1,010 m de haut dans le modèle.
Sa profondeur varie de 65,54 mm entre les extrêmes du maillage.
La demi-lune représentée mesure 130 mm de large et 65 mm de haut.
Ces dimensions sont des choix de modélisation, sans cote constructeur correspondante retrouvée dans B22/B23.
La coupe centrale utilise les sommets exportés ; elle s’interrompt à l’ouverture de sangle.

## Vérifier la vue FlightGear

Les premiers essais relisent 220° pour une direction demandée de 180°.
Le fichier `defaults.xml` de FlightGear active une limite de tête de 140° de chaque côté.
Le code `Nasal/view.nas` applique cette limite et un déplacement latéral.
Ces valeurs expliquent le cadrage initial. Le modèle SW233 n’est pas modifié.

Pour cette séance dédiée seulement, ajouter cette option au lancement de FlightGear :

```text
--prop:/sim/view[0]/config/limits/enabled=false
```

La dernière séance relit bien 180° ; une assertion contrôle chaque capture.
Cinq séances ont été fermées. Quatre images finales montrent le panneau avec et sans occupants.
Les images sont des essais statiques, avec la porte ouverte, pas une validation de vol.

![Vue intérieure corrigée : le panneau gris est centré, mais son éclairage reste sombre.](../images/lot89/final/cabin-180-0-crew-0.jpg)

Le [rapport final](../images/lot89/final/report.json) conserve les valeurs demandées et relues.
Le [premier rapport conservé](../images/lot89/report.json) montre l’écart de caméra antérieur.
Le cadrage est résolu. L’éclairage sombre masque encore les détails du moulage et de la demi-lune.

## Suite nécessaire

Comparer le panneau sous un éclairage contrôlé avant toute correction de forme.
Vérifier les normales des faces, les matériaux, la demi-lune et le coussin ; conserver les estimations de profondeur explicites.
Préserver la séparation entre dossier, protection de tête et habillages de racine dans la future correction.
La géométrie reste inchangée, en **0.1.0-alpha.23**. Ce relevé ne certifie ni les dimensions ni une fonction de protection réelle.
Le travail est sauvegardé au seuil demandé de 50 % de quota hebdomadaire restant.

## Contrôle des normales — VIS-79B.5

Une normale indique le côté avant d’une face du maillage.
Dans nos axes, une face du panneau tournée vers le pilote doit pointer vers les x négatifs.
Le [rapport de normales](../images/lot89/normals.json) conserve l’empreinte du fichier contrôlé.

| Groupe | Vers le nez | Vers la queue | Triangles dégénérés |
|---|---:|---:|---:|
| Panneau gris | 3336 | 62 | 2 |
| Fond de demi-lune | 0 | 31 | 0 |
| Sangle | 6 | 0 | 0 |

Un triangle dégénéré a une aire nulle ou presque nulle ; il ne forme pas une surface utile.
Le panneau principal regarde majoritairement le pilote. Une inversion générale serait donc incorrecte.
Les faces ajoutées autour de la demi-lune et son fond demandent une correction locale d’orientation.
Ce relevé géométrique ne prouve pas que ces faces expliquent tout l’assombrissement dans FlightGear.
La prochaine étape doit corriger les faces concernées, puis comparer le rendu sous le même éclairage.
Aucune géométrie n’est modifiée dans ce relevé.
