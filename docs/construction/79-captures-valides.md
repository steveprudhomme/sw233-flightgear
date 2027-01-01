# 79 — Refuser les captures vides

[English](../en/construction/79-captures-valides.md) · [Sommaire](README.md)

**Public :** personnes qui vérifient le modèle. **But :** empêcher une image vide de devenir une preuve.
**Prérequis :** Python, les dépendances du projet et FlightGear pour les essais réels.
Le plan VIS-81.7 a été commité sous `6e32ebe` avant les modifications.
Le modèle reste en version 0.1.0-alpha.33. Ce lot corrige les outils de capture.

## Comprendre le contrôle

Une capture est une image produite par FlightGear. Une image uniforme montre une seule couleur.
Le contrôle partagé se trouve dans `tools/capture_validation.py`.
`Session.screenshot` l’applique avant de transmettre les octets aux outils d’essai.
Les octets sont les données du fichier. Les captures acceptées restent intactes.

Le contrôle refuse :

- les données vides, illisibles ou tronquées ;
- une largeur inférieure à 320 pixels ou une hauteur inférieure à 180 pixels ;
- une image de plus de 16 777 216 pixels ;
- les formats autres que JPEG et PNG ;
- une image uniforme, y compris une image entièrement transparente.

Le minimum exclut les vignettes ; ce n’est pas une dimension du planeur.
La transparence est examinée sur un fond noir.
Aucune reprise automatique ne remplace l’image attendue par une image prise plus tard.
Une erreur interrompt l’essai. Les outils treuil et câble aérien écrivent un rapport d’échec, puis ferment leur séance.
Les captures valides déjà produites restent disponibles ; le rapport global reste en échec.

## Refaire les contrôles

Depuis la racine du dépôt :

1. Lance les tests ciblés.

```powershell
python -m unittest discover -s tests -p test_capture_validation.py -v
```

2. Vérifie que les sept tests réussissent.
3. Lance l’essai treuil avec un dossier de sortie neuf.

```powershell
python -m tools.cable_bench --fgfs 'C:/Program Files/FlightGear 2024.1/bin/fgfs.exe' --fg-root C:/Users/steve/FlightGear/Downloads/fgdata_2024_1 --aircraft D:/SW233-work/vis116/package/Aircraft --scenery C:/Users/steve/FlightGear/Downloads/TerraSync --output D:/SW233-work/vis118/winch --nose-view
```

4. Attends la fermeture de FlightGear.
5. Lance l’essai du câble aérien dans un autre dossier neuf.

```powershell
python -m tools.aerotow_bench --fgfs 'C:/Program Files/FlightGear 2024.1/bin/fgfs.exe' --fg-root C:/Users/steve/FlightGear/Downloads/fgdata_2024_1 --aircraft D:/SW233-work/vis116/package/Aircraft --scenery C:/Users/steve/FlightGear/Downloads/TerraSync --output D:/SW233-work/vis118/aerotow-repeat
```

6. Ouvre `report.json` dans chaque dossier.
7. Vérifie `passed: true` et `session_closed: true` pour un essai accepté.
8. Examine chaque image pour vérifier son cadrage.

Ces chemins décrivent la machine utilisée. Adapte-les à ton installation et choisis de nouveaux dossiers à chaque essai.

## Résultats réels

FlightGear 2024.1.7 a produit une image de 1 × 1 pixel au premier essai aérien.
Le contrôle l’a refusée sans injection de défaut. Aucune image n’a été enregistrée dans ce dossier.
Le [rapport de refus](../images/lot118/rejected/report.json) contient `passed: false`, le message bilingue et `session_closed: true`.
Un second lancement distinct a réussi. Le défaut de production de l’image reste intermittent ; sa cause n’est pas établie.

| Contrôle | Résultat |
|---|---|
| Tests ciblés | 7 réussis : décodage, taille, uniformité, transparence, conservation des octets et absence de reprise |
| Suite complète | 188 tests réussis |
| Style Python et reconstruction du tutoriel | Réussis |
| Treuil natif | 4 captures acceptées ; séance fermée |
| Premier essai aérien | Image 1 × 1 refusée ; zéro capture enregistrée ; séance fermée |
| Second essai aérien | 6 captures acceptées ; séance fermée |
| Examen visuel | 10 images de 1280 × 720 examinées ; nez et crochet visibles |

![Avant le largage au treuil : le câble rejoint la zone du crochet sous le nez.](../images/lot118/winch/rear-attached.jpg)

Capture originale acceptée : le câble du treuil est visible avant le largage.

![Après le largage au treuil : le crochet reste visible et le câble a disparu.](../images/lot118/winch/rear-released.jpg)

Capture originale acceptée après le largage.

![Vue acceptée lors du second essai aérien : nez, crochet et messages de FlightGear.](../images/lot118/aerotow/rear-attached.jpg)

L’image aérienne montre une scène lisible. Elle ne prouve pas, seule, la traction du câble.
Consulte les [mesures du treuil](../images/lot118/winch/report.json), les [mesures aériennes](../images/lot118/aerotow/report.json)
et le [relevé des dimensions et empreintes](../images/lot118/validation.json).
Une empreinte permet de vérifier que le fichier n’a pas changé.

## Dépannage et limites

Si le message indique « Capture too small », consulte le rapport avant de relancer l’essai.
Vérifie que la fenêtre FlightGear affiche la scène. Relance ensuite avec un nouveau dossier de sortie.
Ne remplace pas les images d’un rapport en échec par celles d’un autre essai.

Une image presque uniforme ou une mauvaise vue peut encore passer. La revue visuelle reste obligatoire.
Les anciens outils qui accèdent directement au serveur d’images restent à adapter.
Ce lot ne vérifie ni les dimensions du crochet, ni le clavier physique, ni un vol remorqué.
Le manuel de maintenance n’établit pas les critères de qualité des captures ; aucune géométrie n’est modifiée ici.
L’essai avec un lecteur débutant et l’audit complet d’accessibilité restent ouverts.
