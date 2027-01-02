# 89 — Cadrer les deux roues d’aile

[English](../en/construction/89-cadrage-roues-aile.md) · [Sommaire](README.md)

## But

Public : personnes qui vérifient les captures avec Python et FlightGear.
Montrer chaque roue d’aile, son support et son ressort sans couper le pneu au bord de l’image.
Le plan VIS-81.17 a été commité avant la correction : `bfd726e`.

## Comprendre la correction

La caméra était trop haute et trop proche pour montrer tout l’ensemble.
Le relevé du modèle place son bas vers 0,407 m et sa fixation haute vers 0,897 m.
Ce sont des coordonnées du modèle, pas de nouvelles mesures de l’appareil réel.
La caméra descend à 0,65 m et recule de 0,50 m vers l’extérieur de l’aile.
Les réglages des deux côtés sont symétriques.

| Réglage | Avant | Après |
|---|---:|---:|
| Décalage latéral absolu | 8,507 m | 9,007 m |
| Hauteur de caméra | 0,73 m | 0,65 m |
| Décalage longitudinal | 2,50 m | 2,50 m |
| Champ de vision | 60° | 50° |
| Inclinaison latérale de caméra | Non imposée | 0° |

Le champ de vision décrit la largeur angulaire de la vue.
Les roues et leurs supports ne changent pas. Seuls le cadrage et les paramètres consignés par l’outil changent.

## Rejouer les vues

1. Prépare une séance dédiée avec `--fdm=null` selon [l’atelier 87](87-captures-autonomes.md).
2. Remplace le PID, le port et l’identifiant dans la commande suivante.
3. Choisis un dossier de sortie neuf.
4. Lance la commande depuis la racine du dépôt.

```powershell
python -m tools.wingtip_bench --port 18367 --capture-pid 12345 --capture-session-id essai-roues --output work/roues-cadrees
```

5. Ouvre `roue--1.jpg` et `roue-1.jpg` dans le dossier choisi.
6. Vérifie que le pneu et le support restent entièrement dans chaque image.
7. Ferme la séance dédiée après les essais.

Résultat attendu : deux JPEG et `views.json`, qui contient les réglages de caméra.
Le PID est le numéro du processus FlightGear. L’identifiant doit correspondre à celui fourni au lancement de cette séance.
L’outil ne ferme pas la séance de l’utilisateur.

## Comparer avant et après

![Avant : pneu du côté négatif coupé au bord inférieur.](../images/lot128/before/roue--1.jpg)

Côté négatif avant correction : le bas du pneu sort de l’image.

![Après : roue et support du côté négatif entièrement visibles.](../images/lot128/after/roue--1.jpg)

Côté négatif après correction : une marge reste sous le pneu.

![Avant : pneu du côté positif coupé au bord inférieur.](../images/lot128/before/roue-1.jpg)

Côté positif avant correction : le cadrage coupe aussi le pneu.

![Après : roue et support du côté positif entièrement visibles.](../images/lot128/after/roue-1.jpg)

Côté positif après correction : roue, support et ressort sont dans le cadre.
Les signes correspondent aux décalages latéraux consignés dans le rapport.

## Vérifications et limites

La commande autonome a réussi dans FlightGear 2024.1.7 sous Windows, en 1280 × 720 pixels.
Les deux nouvelles images sont examinées visuellement. Les quatre fichiers avant/après passent le contrôle de contenu et d’empreinte SHA-256.
La séance créée par le banc est fermée ; aucun processus FlightGear ne restait après l’essai.
Les 25 tests ciblés de protection des captures passent. Le modèle alpha.33 reste inchangé.

Preuves : [rapport natif](../images/lot128/after/report.json), [réglages](../images/lot128/after/views.json),
[coordonnées relevées](../images/lot128/bounds.json), [empreintes](../images/lot128/images.json) et [banc archivé](../images/lot128/fixture.py.txt).
Le banc prépare sa fenêtre avant l’essai ; aucun refus ni nouvel essai n’a été nécessaire dans ce lot.
Le script archivé contient les chemins du poste de test à adapter.

Le fuselage et la roue principale restent visibles derrière la pièce. Les ombres limitent certains détails.
Les autres formats d’écran, plateformes, dimensions réelles et contacts physiques restent à vérifier.
Cet essai de cadrage ne valide pas la fidélité mécanique ni le comportement au sol.
