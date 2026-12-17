# 58 — Dégager le cadre mobile de la racine d’aile

[English](../en/construction/58-degagement-cadre.md)

**But :** supprimer le contact constaté dans l’[atelier 57](57-contacts-verriere.md).
Cette fiche s’adresse aux contributeurs qui comparent la géométrie et le rendu.
Le plan préalable est `854c1b8`. Cette correction prépare **0.1.0-alpha.19**.

## Déplacer les trois pièces concernées

Le cadre arrière mobile avance de 20 mm au maximum. Le joint et les vis suivent ce déplacement.
Le déplacement commence progressivement à x = 1,60 m et atteint 20 mm à x = 1,84 m.
Ces coordonnées appartiennent au repère de construction, où x augmente vers la queue.
Cette valeur est un réglage du modèle, pas une cote du constructeur.
Le vitrage, les ailes et le pivot restent inchangés. La comparaison des sources confirme seulement trois groupes modifiés.
La recette se trouve dans `tools/airframe_geometry.py`, fonction `build_enclosure`, puis `inset_trim`.
Le même code figure dans l’[atelier de construction de la coque](24-formes-avant.md).

## Comparer au manuel

E15 montre le cadre et sa forme inclinée. E16 identifie ses pièces ; aucune cote extérieure de verrière n’y est écrite.
La superposition conserve les deux repères, une rotation et une échelle uniforme de l’atelier 56.
Le brun montre le cadre mobile. Le bleu montre le vitrage.

![Dessin E15 et modèle superposé : le cadre brun reste incliné ; des écarts de silhouette demeurent au sommet et à l’avant.](../images/lot82/survey/e15-canopy-fr.png)

Les écarts du sommet et du montant avant restent à traiter. Ce lot corrige le contact, sans déclarer la silhouette terminée.
La superposition A12 reste identique pour la coque et le verre, car ces pièces ne changent pas.

![Superposition A12 du nez, du vitrage et du patin : leurs contours sont conservés dans ce lot.](../images/lot82/profile/a12-canopy.png)

## Vérifier le résultat

Prérequis : Python et les dépendances de développement installées. Utiliser la racine du dépôt.

1. Lance le contrôle des contacts.

```powershell
python -m tools.canopy_contact build/canopy-contacts.json --faces
```

2. Vérifie que les 137 positions ne contiennent aucun élément dans `hits` ou `proper_face_crossings`.
3. Reconstruis le tutoriel dans un dossier neuf.

```powershell
python -m tools.check_workbook build/canopy-workbook
```

Le [rapport alpha.19](../images/lot82/alpha19-contacts.json) ne détecte aucun sommet intérieur ni aucune traversée franche.
Le test automatique vérifie désormais les 137 positions sur le maillage exporté.
Les surfaces coplanaires et le mouvement entre deux positions restent hors certification.

## Regarder dans FlightGear

Le paquet complet a été vérifié dans FlightGear 2024.1.7 : 50 captures et 14 assertions natives.
Les vues couvrent 0, 25, 50, 75 et 100 %, avec et sans occupants.
Des gros plans supplémentaires couvrent 0, 5, 12, 25 et 100 %, de chaque côté.
Le raccord fermé ne montre pas de fente visible dans ces vues. Les occupants apparaissent dans les captures prévues.

![Gros plan FlightGear, verrière fermée et deux occupants : raccord du cadre à l’aile visible.](../images/lot82/native/close-140-crew-1-000.jpg)

![Gros plan FlightGear à pleine ouverture : cadre dégagé à côté des deux occupants.](../images/lot82/native/close-220-crew-1-100.jpg)

Les positions sont imposées avec le moteur de vol désactivé. Ce ne sont pas des mesures de durée ni des essais en vol.
Les rapports [des vues générales](../images/lot82/native/canopy-report.json) et [des gros plans](../images/lot82/native/close-report.json) conservent les empreintes.
Les premières captures ont été rejetées : fenêtre réduite, puis ressources absentes dans les sources non assemblées.
Seul le paquet complet produit les images publiées ici. Les séances FlightGear sont fermées après chaque essai.
La porte arrière, le dossier et l’acceptation finale de la silhouette restent ouverts dans le ROADMAP.
