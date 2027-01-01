# 80 — Protéger les anciens outils de capture

[English](../en/construction/80-captures-anciennes.md) · [Sommaire](README.md) · [Règles de rejet](79-captures-valides.md)

**Public :** personnes qui vérifient le modèle. **But :** refuser une image vide avant son enregistrement.
**Prérequis :** environnement Python du projet, dépendances installées et FlightGear pour les essais réels.
Le plan VIS-81.8 a été commité sous `4b7f4ae` avant les modifications.
Le modèle reste en version 0.1.0-alpha.33. Aucune dimension de l’appareil ne change.

## Ce qui change

Les 24 anciens outils de l’[inventaire](../images/lot119/inventory.json) utilisent maintenant le contrôle partagé `validate_capture`.
Cela comprend les captures du tableau de bord, des occupants, de la verrière, des ailes et des séquences enregistrées.
Le contrôle agit après la lecture des données, avant toute écriture de l’image.
Les règles de résolution plus strictes de chaque outil restent actives.
Une image acceptée conserve ses données originales. Aucune reprise automatique ne masque un refus.

Les fichiers vides, illisibles, tronqués, trop petits ou uniformes sont refusés, selon l’[atelier 79](79-captures-valides.md).
Les anciens outils gardent leur mode de lancement : certains sont des scripts, d’autres des modules Python.
Leurs 24 commandes d’aide ont été vérifiées avec les dépendances du projet.

## Refaire les tests sans FlightGear

Depuis la racine du dépôt :

1. Lance les tests des anciens chemins de capture.

```powershell
python -m unittest discover -s tests -p test_legacy_capture_validation.py -v
```

2. Vérifie que les quatre tests réussissent.
3. Lance les tests de restauration de la scène.

```powershell
python -m unittest discover -s tests -p test_visual_demo.py -v
```

4. Vérifie que les quatre tests réussissent.

Les tests simulent des réponses reçues par les outils JPEG et PNG.
Ils vérifient le refus avant écriture, la conservation des images valides et la restauration des réglages.
Un contrôle de l’inventaire repère les accès directs sans validation proche. Il ne remplace pas les essais réels de chaque outil.
L’exemple valide des anciens tests est maintenant une image à deux couleurs.
Un test distinct vérifie qu’une image unie interrompt la capture et restaure la scène.

## Refaire l’essai réel

Le [script archivé](../images/lot119/run_native.py) décrit exactement les chemins et la préparation du dernier essai.
Il lance une scène immobile avec `--fdm=null`. Ce réglage désactive le calcul du vol.
Il active explicitement la pause et initialise les valeurs d’affichage requises par l’ancien outil PNG.
Ces valeurs servent à observer le modèle ; elles ne constituent pas des mesures physiques.

1. Adapte les chemins du script à ton installation.
2. Choisis un dossier de sortie qui n’existe pas.
3. Lance le script depuis l’environnement Python du projet.

```powershell
python docs/images/lot119/run_native.py D:/SW233-work/vis119/replay
```

4. Ouvre `report.json` dans le dossier de sortie.
5. Vérifie `passed: true` et `session_closed: true`.
6. Ouvre les images des dossiers `jpeg` et `png`.
7. Vérifie que le planeur apparaît dans chaque vue.
8. Ouvre `png/checks.json` pour vérifier `restored: true`.

Le script ferme uniquement le processus qu’il a lancé, même en cas d’échec.
Les outils seuls utilisent une séance existante : ils ne ferment pas une fenêtre appartenant à une autre personne.

## Résultats et preuves

| Contrôle | Résultat |
|---|---|
| Suite complète | 193 tests réussis |
| Style Python et reconstruction du tutoriel | Réussis |
| Commandes d’aide | 24 outils chargés avec leurs dépendances |
| Refus réel JPEG | Réponse 1 × 1 refusée avant écriture ; séance fermée |
| Essai réel accepté | FlightGear 2024.1.7 : 1 JPEG et 10 PNG de 1280 × 720 |
| Restauration | Réglages PNG restaurés ; toutes les séances créées sont fermées |
| Examen visuel | Les 11 images montrent le modèle dans les vues demandées |

Les deux premiers lancements ont signalé une préparation incomplète : pause absente, puis valeurs d’affichage non initialisées.
Le script a été corrigé. Le troisième lancement a détecté une véritable réponse de 1 × 1 pixel.
Le quatrième lancement a réussi. Aucun défaut d’image n’a été injecté dans ces essais réels.

Consulte les rapports : [pause](../images/lot119/native-report.json), [initialisation](../images/lot119/native-repeat-report.json),
[refus 1 × 1](../images/lot119/native-final-report.json) et [essai accepté](../images/lot119/native-valid-report.json).
Les images refusées n’ont pas été remplacées dans leurs dossiers par les images d’un autre essai.

![Capture JPEG acceptée : planeur jaune et bleu vu de trois quarts au-dessus du terrain.](../images/lot119/jpeg/exterior.jpg)

Image originale de l’ancien outil de présentation, sans retouche.

![Capture PNG acceptée : vue du dessus du planeur avec un damier sur les ailes.](../images/lot119/png/grid-top.png)

Le damier sert à examiner la texture. Cette image vérifie le parcours PNG.
Les [mesures et empreintes](../images/lot119/validation.json) permettent de retrouver les onze fichiers contrôlés.

## Ce qui reste à vérifier

Les 24 outils sont raccordés au contrôle partagé ; deux ont été exécutés dans FlightGear pendant ce lot.
Les autres scénarios complets restent à rejouer avant de certifier leur comportement dans FlightGear.
La cause des réponses de 1 × 1 pixel reste inconnue. Le contrôle les détecte sans réparer le rendu.
Une image non vide peut montrer le mauvais cadrage. Chaque nouvelle preuve demande une revue visuelle.
Ce lot ne valide ni les dimensions du modèle, ni le clavier physique, ni le treuillage complet, ni le vol remorqué.
L’essai avec un lecteur débutant et l’audit d’accessibilité restent ouverts.
