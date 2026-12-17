# 64 — Situer le dossier et le passager arrière

[English](../en/construction/64-dossier-passager.md) · [Sommaire](README.md)

**Public :** personnes qui vérifient le modèle. **But :** comparer le dossier, le passager et le hauban dans un même repère.
**Préparation :** utiliser le paquet alpha.23, Python, Pillow et la copie locale du manuel de maintenance.

Le hauban est la barre qui soutient l’aile. Le datum est l’origine utilisée pour mesurer les bras de chargement.
Un bras de chargement situe une masse dans le calcul du centrage. Il ne donne pas la position du dossier.

## Lire les preuves

| Source | Information retenue | Limite |
|---|---|---|
| A12, PDF 20 | Bras avant 43,80 in ; arrière 74,70 in ; bord avant de l’aile 66,34 in | Exemple de l’appareil 369 ; aucune position des yeux |
| B15–B16, PDF 38–39 | Dossier arrière 22D328-5 ; coussins arrière 33320D-1 et 33320D-3 | Aucune cote de montage exploitable sur ces pages |
| B24, PDF 47 | Habillage du dossier 33330-1, puis 33330-3 à partir du numéro 200 | Le dessin ne mesure pas le moulage observé sur les photos |
| Photo annotée du hauban | Le mainteneur demande d’aligner le dossier avec le hauban | Vue en perspective ; pas de cote exacte |

Voir [l’identification du manuel](../references/manuel-stations-369.md) et [le registre des photos](../references/corrections-lot46.md).
Les références des pièces ne prouvent pas leur présence exacte dans la cellule photographiée.

## Refaire la comparaison

1. Extraire le paquet alpha.23 dans un dossier de travail.
2. Préparer le scan A12 en 1082 × 1400 pixels, avec les mêmes marges que la comparaison précédente.
3. Lancer la commande depuis la racine du dépôt, en adaptant les trois chemins.

```powershell
python -m tools.rear_cabin_survey --aircraft D:/SW233-work/release-87/package/Aircraft/SW233 --scan D:/SW233-work/vis88/a12-020.png --output docs/images/lot88
```

4. Ouvrir les images de profil et de dessus.
5. Consulter `survey.json` pour retrouver les mesures et les empreintes des fichiers.

**Résultat attendu :** quatre images FR/EN et un rapport JSON. Le modèle et les sources du manuel restent inchangés.
Le contrôle utilise les centres des deux roues, comme les comparaisons précédentes.
Une seule échelle conserve les proportions ; le scan n’est pas étiré dans une direction.

![Superposition A12 : le dossier violet se trouve dans la zone du hauban gris ; le passager rouge est sous le raccord d’aile.](../images/lot88/a12-cabin-fr.png)

Le dessin noir vient du manuel. Les contours colorés viennent du maillage exporté, sans perspective.
Le choix des repères comporte une marge de quatre pixels, soit environ 36 mm dans ce calage.
Cette marge ne constitue pas une précision de mesure constructeur.

![Vue de dessus isolée : les occupants sont centrés, les sièges sont bruns et le dossier arrière est violet.](../images/lot88/cabin-top-fr.png)

Les ailes et la coque sont masquées dans cette vue analytique. Les couleurs sont décrites dans la légende du profil.

## Comprendre les mesures

L’axe x va du nez vers la queue. Toutes les valeurs suivantes appartiennent au modèle alpha.23.

| Élément | Limites longitudinales x |
|---|---|
| Dossier moulé | 2,420 à 2,486 m |
| Haubans | 2,322 à 2,530 m |
| Tête du passager arrière | 2,148 à 2,348 m |
| Corps du passager arrière | 1,601 à 2,395 m, pieds compris |

Le dossier reste dans l’étendue longitudinale des haubans. Cela répond au repère de profil demandé, sans prouver chaque fixation.
Le dossier commence 25 mm derrière la limite arrière du corps et 72 mm derrière celle de la tête.
Ces valeurs sont des séparations minimales selon x. Elles ne mesurent ni l’appui sur le coussin ni le confort.
Le dossier et ces deux groupes ne peuvent donc pas se traverser dans cette pose fixe.
Les autres contacts, les sangles et les différentes tailles humaines demandent des contrôles séparés.

Par rapport au bord avant de l’aile, A12 place la masse avant 0,572516 m en avant et la masse arrière 0,212344 m derrière.
Ces distances viennent des différences de stations, converties avec 0,0254 m par pouce.
Le fichier de vol contient encore les valeurs 43 et 85 in. Leur origine doit être raccordée au datum avant correction.
Ce lot ne les remplace pas : déplacer une masse à partir d’une silhouette pourrait modifier le comportement en vol sans justification.

## Vérifier dans FlightGear

La séance utilise le paquet publié et un modèle de vol arrêté, avec des propriétés d’essai pour ouvrir la porte.
Elle vérifie le rendu, pas une situation de vol réelle. La porte est ouverte à 100 % ; la verrière avant reste fermée.
Les vues montrent le cockpit avec et sans occupants. Chaque séance est fermée après les captures.

![Vue FlightGear de côté : le passager arrière est sous l’aile et devant le dossier, avec la porte ouverte.](../images/lot88/native/cabin-90--8-crew-1.jpg)

Le profil confirme la relation générale. Le hauban et l’aile masquent une partie du dossier.
Les fichiers de capture consignent la caméra, les occupants et la position de porte relue dans FlightGear.

![Vue FlightGear plongeante : les deux occupants et les coussins sont visibles entre les ailes.](../images/lot88/native/cabin-90-70-crew-1.jpg)

Dix captures natives ont été produites dans deux séances, toutes deux fermées.
La vue basse masque le cockpit ; elle ne constitue pas une preuve des appuis intérieurs.

## Résultat et suite

La position longitudinale du dossier n’exige pas de déplacement démontré par ces preuves.
La forme moulée, les coussins et les points d’appui restent à affiner avec les photos rapprochées.
Le modèle conserve **0.1.0-alpha.23** : ce lot ajoute un diagnostic, sans changement de géométrie ou de comportement.
Le contrôle des bras de chargement reste une tâche distincte, avec vérification des origines et essais de centrage.
La validation générale de la silhouette par le mainteneur reste ouverte.
