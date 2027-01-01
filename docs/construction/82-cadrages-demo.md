# 82 — Cadrer le poste arrière et les spoilers

[English](../en/construction/82-cadrages-demo.md) · [Sommaire](README.md) · [Bilan précédent](81-outils-natifs.md)

**Public :** personnes qui vérifient les images du modèle. **But :** montrer le harnais arrière et le mouvement des spoilers.
**Prérequis :** environnement Python du projet, FlightGear, ses données, son terrain et le paquet SW233.
Le plan VIS-81.10 a été commité sous `a1b3444` avant les changements.
Le modèle reste en alpha.33. Seul l’outil de présentation change ; aucune pièce ni dimension ne change.

## Comprendre la correction

Le script demandait une rotation arrière de 180° sans désactiver les limites de la vue cockpit.
Les limites étaient actives pendant les essais exploratoires. La vue latérale restait trop basse pour montrer le dessus de l’aile.
Le script désactive maintenant ces limites pendant la présentation, puis restaure leur état initial.
Il règle aussi les trois positions de caméra et les restaure après réussite ou échec.
Le rapport conserve les réglages observés pour chaque scène.

La vue surélevée est une caméra d’inspection, pas la position réelle des yeux du pilote.
Les valeurs ci-dessous sont des réglages du simulateur, pas des mesures du manuel de maintenance.

| Scène | Rotation | Inclinaison | Champ de vision | Position x, y, z en mètres |
|---|---|---|---|---|
| Latérale — spoilers | 105° | −20° | 65° | 0 ; 1,8 ; 1,65 |
| Arrière — tenue et harnais | 180° | −25° | 90° | 0 ; 0,5 ; 1,65 |
| Retour avant | 0° | −18° | 65° | 0 ; 0,5 ; 1,65 |

## Refaire l’essai

1. Activer l’environnement Python du projet.
2. Adapter les chemins à votre installation.
3. Choisir un dossier de sortie qui n’existe pas.
4. Lancer les sept scènes depuis la racine du dépôt.

```powershell
python -m tools.legacy_native_suite `
  --fgfs "C:/Program Files/FlightGear 2024.1/bin/fgfs.exe" `
  --fg-root "C:/Users/steve/FlightGear/Downloads/fgdata_2024_1" `
  --package D:/SW233-work/vis116/package `
  --scenery "C:/Users/steve/FlightGear/Downloads/TerraSync" `
  --output D:/SW233-work/vis121/replay --only visual_demo
```

5. Ouvrir `visual_demo/report.json` dans le dossier choisi.
6. Vérifier `passed: true` et `session_closed: true`.
7. Ouvrir `visual_demo/captures/record.json`.
8. Vérifier `restored: true` et une liste `restoration_errors` vide.
9. Comparer les images `0128.jpg`, `0144.jpg` et `0159.jpg` : spoiler rentré, sorti, puis rentré.
10. Ouvrir `0176.jpg` pour examiner le siège, la tenue et les sangles arrière.
11. Ouvrir `0208.jpg` pour vérifier le retour aux instruments avant.

Le lanceur ferme uniquement sa propre séance. Une capture refusée interrompt l’essai et conserve un rapport d’échec.
Si une capture de 1 × 1 pixel est refusée, garder les traces et utiliser un nouveau dossier pour une autre tentative.

## Comparer les images

### Poste arrière

![Avant : la scène arrière montre le cadre, l’aile et le ciel ; le passager est hors champ.](../images/lot120/attempt2/visual_demo/captures/0176.jpg)

Avant, lot120 : le sujet attendu n’apparaît pas.

![Après : passager arrière au centre, sangles vertes, boucle et coussins bleus visibles.](../images/lot121/0176.jpg)

Après, lot121 : le cadrage montre le buste et le harnais. La tête reste proche du bord supérieur.

### Spoilers

![Avant : la scène latérale regarde surtout sous l’aile et vers le ciel.](../images/lot120/attempt2/visual_demo/captures/0144.jpg)

Avant : le dessus de l’aile n’est pas observable.

![Après, spoiler rentré : surface supérieure de l’aile et logement visibles.](../images/lot121/0128.jpg)

Début de scène : position commandée égale à zéro.

![Après, spoiler sorti : panneau relevé au-dessus de l’aile.](../images/lot121/0144.jpg)

Milieu de scène : position commandée proche de 0,97. La fin revient à zéro dans `0159.jpg`.
Cette animation de présentation ne mesure pas les performances aérodynamiques.

## Résultats et limites

FlightGear 2024.1.7, Windows, images de 1280 × 720 pixels.
Les sept scènes produisent 224 images valides. Le rapport confirme la restauration des caméras et des propriétés modifiées.
Les premières, médianes et dernières images des sept scènes ont été examinées : 21 images originales, publiées sans retouche.
Consulter le [rapport du lanceur](../images/lot121/report.json), le [rapport des scènes](../images/lot121/record.json) et la [sélection](../images/lot121/selection.json).
Les autres images restent dans `D:/SW233-work/vis121/attempt1/visual_demo/captures` sur le poste d’essai.
Le rapport du lanceur conserve leurs dimensions et empreintes pour identifier les fichiers.

Cinq séances exploratoires ont précédé l’essai complet. Deux ont refusé une capture 1 × 1 ; leurs traces locales sont conservées.
Les six séances créées sont fermées. Le [journal des essais](../images/lot121/exploration.json) distingue exploration et scénario complet.
La cause intermittente des captures 1 × 1 reste ouverte.
La revue image par image avant publication d’une vidéo, les validations physiques et l’essai avec un lecteur débutant restent ouverts.

Les 197 tests automatisés passent, dont cinq tests de cadrage et de restauration. Les 66 paires de documents bilingues passent le contrôle.
