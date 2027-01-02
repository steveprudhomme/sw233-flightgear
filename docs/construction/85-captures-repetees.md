# 85 — Contrôler chaque capture ancienne

[English](../en/construction/85-captures-repetees.md)

**But :** arrêter un outil si sa fenêtre FlightGear devient inutilisable pendant les captures.
**Public :** personnes qui vérifient le modèle. **Avant de commencer :** disposer de FlightGear, du paquet SW233 et de Python avec les dépendances du projet.

## Comprendre le changement

VIS-81.12 vérifiait la fenêtre avant le lancement des anciens outils. Une réduction après ce contrôle pouvait encore atteindre leur requête d’image.
VIS-81.13 contrôle chaque requête JPEG ou PNG des 24 outils recensés, lorsqu’ils reçoivent le contexte du lanceur.
Un contexte contient le numéro du processus, le port local et l’identifiant unique de la séance.
Le numéro du processus, appelé PID, désigne le programme FlightGear créé pour cet essai.

Avant chaque image, le contrôle suit cet ordre :

1. Vérifier que l’adresse vise le port local prévu.
2. Vérifier que la fenêtre du processus est visible, non réduite et assez grande.
3. Lire l’identifiant de séance dans FlightGear.
4. Demander l’image si cet identifiant correspond au contexte.

Le contrôle ne restaure pas la fenêtre. Il ne recommence pas une capture refusée.
La validation du contenu des images reste active après leur réception.
Les demandes de propriétés continuent à fonctionner pour permettre aux outils de rétablir leurs réglages.

## Lancer un essai

1. Adapter les chemins de la commande à votre installation.
2. Choisir un dossier de sortie neuf.
3. Exécuter la commande suivante depuis le dépôt.

```powershell
python -m tools.legacy_native_suite `
  --fgfs "C:/Program Files/FlightGear 2024.1/bin/fgfs.exe" `
  --fg-root "C:/Users/steve/FlightGear/Downloads/fgdata_2024_1" `
  --package "D:/SW233-work/vis116/package" `
  --scenery "C:/Users/steve/FlightGear/Downloads/TerraSync" `
  --output "D:/SW233-work/vis124/replay" `
  --only airspeed_bench root_junction_bench
```

4. Lire `report.json` dans chaque dossier d’outil.
5. Vérifier `passed` et `session_closed`.
6. En cas de refus, lire `window-rejections.jsonl` et `tool.log`.

Un résultat `passed: false` ne constitue pas une validation visuelle. Le lanceur ferme son outil et son simulateur même après un refus.
Il conserve les images déjà écrites. Son tableau `images` peut rester vide si l’enfant échoue avant le bilan final.

## Vérifier une réduction pendant l’essai

1. Lancer seulement `airspeed_bench` dans un nouveau dossier.
2. Attendre la première image dans `captures`.
3. Réduire la fenêtre FlightGear de cet essai.
4. Vérifier le refus de la capture suivante dans le journal.
5. Vérifier la fermeture de la séance dans `report.json`.

L’outil avance rapidement. Le banc utilisé pour ce lot surveille la première image et réduit ensuite la fenêtre du processus créé.
Le banc restaure explicitement la fenêtre au début pour établir une condition de test. Le code de production ne le fait jamais.

## Portée et limites

Le lanceur transmet `SW233_CAPTURE_CONTEXT` uniquement à son enfant. Il ne modifie pas l’environnement global.
Un outil lancé seul sans ce contexte conserve son ancien comportement : validation de l’image, mais pas de contrôle Windows hérité.
Le diagnostic brut de l’atelier 83 reste séparé pour reproduire les défauts.
Sur les autres plateformes, le contrôle Windows est indisponible ; la validation des images et l’identifiant de séance restent utilisés.
La fenêtre peut changer après le contrôle. La validation de l’image reste nécessaire pour ce court intervalle.

L’origine des réductions spontanées, les autres postes et plateformes restent à vérifier.
Ce lot ne valide ni les dimensions du modèle, ni le vol, ni toutes les vidéos des anciens outils.
La version de l’appareil reste **0.1.0-alpha.33**. Le plan a été commité avant le code : `6a0f3fe`.

## Résultats observés

Trois séances FlightGear ont été créées et fermées. Le scénario JPEG normal produit quatre images ; le scénario PNG en produit vingt.
Le scénario de réduction conserve sa première image, puis échoue avec le motif « Fenêtre réduite ». Aucune seconde image n’est écrite.
Les 25 images écrites passent la validation automatique. Les deux images ci-dessous ont été examinées visuellement.

![Première capture JPEG conservée : indicateur de vitesse avant la réduction.](../images/lot124/jpeg-midtest-minimized/airspeed_bench/captures/ias-40.jpg)

Figure 1 — Image valide conservée avant le refus. Ce cadran ne constitue pas un essai de vol.

![Capture PNG de la jonction gauche avec grille et cadre de verrière.](../images/lot124/png-normal/root_junction_bench/captures/racine-gauche-equipage-0-ouvert-0.png)

Figure 2 — Capture PNG obtenue avec les contrôles actifs.

Consulter le [bilan des trois séances](../images/lot124/summary.json), le [refus enregistré](../images/lot124/jpeg-midtest-minimized/airspeed_bench/window-rejections.jsonl) et les [empreintes des images](../images/lot124/selection.json).
Le [banc natif utilisé](../images/lot124/native_fixture.txt) conserve les chemins de cette machine ; adapter ces chemins avant de le rejouer.
Les captures complètes restent dans `D:/SW233-work/vis124/native`. Seules deux images sont publiées.

La première exécution des tests a signalé quatre erreurs Git. Une simulation d’environnement supprimait une valeur vide sous Windows.
Le test utilise maintenant un dictionnaire simulé, sans modifier l’environnement système. Le contrôle du lanceur vérifie aussi le contexte transmis à son enfant.

Les 218 tests automatisés réussissent. Le suivi des traductions couvre 69 paires FR/EN.
