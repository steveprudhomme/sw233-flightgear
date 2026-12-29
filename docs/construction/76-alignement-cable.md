# 76 — Vérifier le raccord du câble sous le nez

[English](../en/construction/76-alignement-cable.md) · [Essai du largage](75-cable-natif.md)

**Public :** personnes qui contrôlent le modèle et ses dimensions.
**Résultat :** l’alignement n’est pas validé. Le câble commence dans le vide sous le nez.
La vérification est terminée ; la correction du crochet reste ouverte.
Le plan a été commité avant les travaux : `bc90dd7`.

## Comparer avec le manuel

Le manuel de maintenance fourni montre le montage **33100-5**, page **D44**, soit la page PDF **127**.
Les pages **D45–D48**, soit les pages PDF **128–131**, donnent sa nomenclature.
La nomenclature est la liste des pièces associées aux numéros du dessin.

| Repère | Référence | Ce que nous pouvons retenir |
|---|---|---|
| 44 | 1B221-3, grand crochet ; 10232A-1, petit crochet | Deux variantes du crochet principal, selon le numéro de série |
| 45 | 1B217-1 ou 1B217-5 | Bras de largage correspondant |
| 63 | 1B221-1A ou 10232A-1 | Crochet de centrage optionnel, distinct du montage principal |

Ces pages montrent un crochet fixé à la structure. Elles ne cotent pas son point de contact avec l’anneau du câble.
Les [stations de centrage A11/A12](../references/manuel-stations-369.md) ne donnent pas non plus cette position.
Le grand dessin de centrage ne remplace donc pas une cote du crochet.
Le diamètre 3/32 po du renvoi intérieur ne donne pas le diamètre du câble extérieur de remorquage.
Le tube de manutention au bout du nez reste une pièce distincte.

## Mesurer le modèle actuel

Le repère du modèle utilise des mètres : **x vers l’arrière, y vers la droite, z vers le haut**.
Le point de référence visuel, nommé `VRP` dans JSBSim, vaut zéro.

| Mesure | Valeur |
|---|---:|
| Point de traction, x / y / z | 0,270 / 0 / −0,420 m |
| Dessous de la coque à ce même x et y | z = −0,208959 m |
| Vide vertical entre le point et la coque | **211,0 mm** |

Ces valeurs décrivent les fichiers du modèle. Elles ne sont pas des dimensions mesurées sur le vrai planeur.
Le vide vertical n’est pas la plus courte distance à la coque.
Le relevé coupe les triangles du fuselage avec une verticale passant par le point de traction.

![Projection du nez du modèle. Le point de traction rouge se trouve 211 millimètres sous la coque à la même position longitudinale.](../images/lot115/section-fr.png)

Figure 1 — Relevé du modèle, avec le tube de manutention séparé. [Valeurs et empreintes des sources](../images/lot115/survey.json).

L’inventaire géométrique contient le fuselage et `poignee-nez`, mais aucun crochet extérieur de remorquage.
Le point estimé ne peut donc pas être comparé à un crochet visible déjà construit.

## Vérifier dans FlightGear

L’essai utilise **FlightGear 2024.1.7**, JSBSim, CYJN et le paquet **alpha.32**.
Le câble natif utilise les axes x vers l’avant, y vers la gauche et z vers le haut.
FlightGear convertit correctement le point du treuil en **−0,270 / 0 / −0,420 m**.
Le défaut ne vient donc pas d’un signe inversé dans cette conversion.
Le crochet aérien, non accroché dans cet essai, conserve ses coordonnées visuelles initiales ; son raccord natif reste à vérifier séparément.

![Gros plan FlightGear : le câble blanc s’arrête dans le vide sous le nez ; le tube de manutention se trouve plus haut.](../images/lot115/rear-attached.jpg)

Figure 2 — Avant largage. Le cadrage rapproché confirme le vide visible ; il ne sert pas à mesurer une cote réelle.

![Même gros plan après largage : le câble n’est plus présent près du nez.](../images/lot115/rear-released.jpg)

Figure 3 — Après largage arrière. Le modèle reste inchangé entre les deux images.

Les commandes arrière et avant coupent respectivement une traction calculée de **57,88 lb** et **59,77 lb**.
La force reste nulle après une seconde. Le contact au sol reste vrai dans les relevés.
La session est fermée. Le [rapport natif](../images/lot115/report.json) conserve les coordonnées et les quatre captures.
Les messages anciens affichés à l’écran ne décrivent pas nécessairement l’état actuel du crochet.

## Reproduire les mesures

Prérequis : Python et les [dépendances du projet](../../requirements-dev.txt), puis FlightGear avec les données et la scène installées.

1. Ouvrir un terminal à la racine du dépôt.
2. Exécuter le relevé dans un dossier neuf.

```powershell
python -m tools.hitch_survey "PATH/new-survey"
```

Le dossier contient `survey.json`, `section-fr.png` et `section-en.png`.

3. Remplacer les chemins de la commande suivante par les chemins locaux.
4. Exécuter l’essai dans un autre dossier neuf.

```powershell
python -m tools.cable_bench --fgfs "PATH/fgfs.exe" --fg-root "PATH/fgdata" --aircraft "PATH/Aircraft" --scenery "PATH/TerraSync" --output "PATH/new-nose-check" --nose-view
```

Les [options de l’essai](75-cable-natif.md) restent les mêmes. `--nose-view` ajoute le gros plan et les coordonnées natives.
Le rapport doit indiquer `passed: true` et `session_closed: true` pour le fonctionnement du largage.
Ce résultat ne signifie pas que l’alignement géométrique est correct.

## Correction encore nécessaire

Construire le crochet principal et son support avant de fixer le point de contact du câble.
Confirmer la variante par le numéro de série, puis obtenir une cote ou définir explicitement une estimation visuelle.
Faire coïncider le raccord visible et le point de force ; reprendre ensuite cet essai.
Déplacer uniquement le câble jusqu’à la coque masquerait l’absence du crochet.
EXT-47e et la correction VIS-81.4 restent ouverts. Aucun fichier de l’appareil n’a été modifié ; la version reste alpha.32.
Les images du manuel restent locales. Les illustrations publiées ici proviennent du modèle et de FlightGear.
