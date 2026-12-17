# 59 — Incliner le petit bord avant de la verrière

[English](../en/construction/59-bord-avant-verriere.md)

**But :** rapprocher le raccord avant du dessin E15, en conservant le bombé observé sur la photo.
Cette fiche s’adresse aux contributeurs. Le plan préalable est `fbd5882` ; le candidat est **0.1.0-alpha.20**.

## Lire deux références différentes

E15 montre le bord avant incliné. La photo `verriere-bombe-annote.png` montre aussi une petite bosse près de l’aile.
La comparaison conserve les mêmes repères avant et après correction. Une seule échelle et une rotation sont utilisées.
Le reflet horizontal sert uniquement à orienter le modèle comme la photo, dont le nez pointe vers la droite.
Les photos originales et leurs superpositions restent conservées localement. Le [relevé](../images/lot83/landmarks/front-rim.json) donne les repères utilisés.

| Repère graphique | Avant | Après | Marge de lecture |
|---|---:|---:|---:|
| Sommet du bord avant sur E15 | 16,2 pixels | 4,2 pixels | 8 pixels |
| Même point sur la photo | 2,9 pixels | 0,7 pixel | 3 pixels |

Ces valeurs sont des distances sur les images. Elles ne mesurent pas une erreur dimensionnelle de l’appareil réel.
La photo était déjà dans sa marge de lecture avant correction. Elle confirme une compatibilité, pas une amélioration dimensionnelle mesurée.

![Gros plan E15 : ancien raccord rouge presque vertical, nouveau raccord bleu incliné, repère choisi entouré en violet.](../images/lot83/landmarks/front-rim-fr.png)

## Faire suivre le nez et le cadre

Le sommet du petit bord avant avance de 25 mm. Cette valeur est estimée ; E15 ne fournit pas cette cote.
Le déplacement diminue vers le nez et disparaît à x = 1,075 m dans le vitrage.
Les coordonnées suivent le repère du modèle, où x augmente vers la queue.
Les sections du nez, du verre et du cadre restent raccordées. Les 33 sommets de leur arc commun sont conservés.
La fonction `build_enclosure`, dans `tools/airframe_geometry.py`, contient ce réglage et ses commentaires bilingues.

Le bombé reste à la même place : x = 1,864 m et z = 0,815 m environ.
La superposition photographique le situe près du contour visible. Les écarts restants sur E15 ne justifient pas de l’aplatir automatiquement.
Le seuil, le pivot et le dégagement de l’aile obtenu en alpha.19 restent conservés.

![Profil E15 superposé au candidat : bord avant incliné et bombé conservé près du cadre arrière.](../images/lot83/survey/e15-canopy-fr.png)

## Vérifier les autres vues

Les superpositions [A12](../images/lot83/profile/a12-profile-fr.png) et [A1 vue de dessus](../images/lot83/plan/a1-top-fr.png) sont régénérées.
Le dessin de face A1 reste tronqué à gauche. Le calage utilise son centre et sa demi-aile droite complète.
Ces plans généraux ne permettent pas de confirmer seuls un déplacement aussi petit.

Dans FlightGear 2024.1.7, 50 captures couvrent les mêmes vues et positions que l’atelier 58.
Les 14 assertions natives réussissent. Les deux occupants sont visibles dans les captures prévues.
Les positions sont imposées avec le moteur de vol désactivé ; aucun essai de vol ni de durée n’est annoncé.

![FlightGear : raccord avant fermé, nez et cadre joints, deux occupants visibles.](../images/lot83/native/close-140-crew-1-000.jpg)

![FlightGear : début d’ouverture à 12 %, avec les deux occupants.](../images/lot83/native/close-140-crew-1-012.jpg)

La séance a été fermée. Les rapports des [vues générales](../images/lot83/native/canopy-report.json) et des [gros plans](../images/lot83/native/close-report.json) conservent les empreintes.

## Reproduire les vérifications

Prérequis : Python et les dépendances de développement, depuis la racine du dépôt.

1. Exécute les tests du raccord et des contacts.

```powershell
python -m unittest tests.test_front_rim tests.test_mesh_contact -v
```

2. Reconstruis le tutoriel dans un dossier neuf.

```powershell
python -m tools.check_workbook build/front-rim-workbook
```

3. Consulte le [rapport des 137 positions](../images/lot83/contacts.json).

Le contrôle ne détecte aucun sommet intérieur ni aucune traversée franche avec les ailes aux positions examinées.
Les surfaces coplanaires, le mouvement continu et l’acceptation finale de la silhouette restent ouverts.
La correction ne termine pas la porte arrière ni les autres détails du cockpit.
