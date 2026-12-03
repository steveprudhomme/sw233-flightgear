# 43 · Arrondir l’empennage horizontal

[English](../en/construction/43-empennage-arrondi.md) · Français

**Public :** personne qui compare les formes du planeur.
**But :** distinguer les dimensions publiées de la forme choisie pour le modèle.
**Prérequis :** consulter la [comparaison du dessus](42-vues-a1.md) et reconnaître la queue du planeur.

**État du lot :** candidat alpha.10 contrôlé. Les formes et le placement restent soumis à acceptation visuelle.

## Repérer les deux pièces

L’empennage horizontal comprend une partie fixe, le **stabilisateur**, et une partie mobile, la **gouverne de profondeur**.
La charnière est la ligne autour de laquelle tourne la partie mobile.
Le bord arrière est le dernier bord rencontré lorsqu’on suit la pièce vers la queue.

La comparaison précédente montrait des extrémités à coins coupés. Le nouveau contour remplace ces coins par des arcs de cercle.
Sa forme générale ressemble à une capsule : une partie centrale droite et des extrémités arrondies.
Cet arrondi est un choix de construction du modèle. Le contour exact du constructeur n’est pas démontré.

## Retrouver les dimensions du manuel

La planche A2, page PDF 9 du manuel de maintenance, donne les valeurs suivantes.
L’envergure est la distance entre les deux extrémités, vue du dessus.
La surface indiquée représente une aire ; elle ne désigne pas la longueur d’un bord.

| Grandeur | Valeur publiée | Conversion utilisée |
|---|---|---|
| Envergure de l’empennage horizontal | 93 pouces | 2,3622 m |
| Surface du stabilisateur | 11,28 pieds carrés | 1,0479462912 m² |
| Surface des gouvernes de profondeur | 9,23 pieds carrés | 0,8574950592 m² |

Un pouce vaut 0,0254 m. Un pied carré vaut 0,09290304 m².
Les décimales converties proviennent du calcul ; elles n’ajoutent pas de précision aux valeurs publiées.
Le contour est calculé pour respecter ces surfaces projetées et cette envergure.
Respecter une aire ne prouve pas que toutes les courbes et épaisseurs sont correctes.

## Comparer le nouveau contour

1. Repérer les extrémités du stabilisateur sur la vue du dessus.
2. Suivre chaque arrondi jusqu’au bord arrière.
3. Comparer le contour coloré au dessin A1.
4. Repérer le décalage vers l’avant qui reste à corriger.

![Vue du dessus du candidat alpha.10 dans FlightGear, montrant les extrémités arrondies de l’empennage horizontal.](../images/lot69/top.jpg)

*Figure 1 — Vue native vérifiée dans ce lot. La perspective ne permet pas de mesurer directement l’envergure.*

![Superposition du modèle et du dessin A1, destinée à comparer les arrondis et le décalage longitudinal de l’empennage.](../images/lot69/a1-top-overlay.png)

*Figure 2 — Comparaison du dessus. Le placement longitudinal reste provisoire ; le décalage signalé sur A1 n’est pas corrigé ici.*

Pour reconstruire la comparaison depuis le dépôt :

```powershell
python -m tools.orthographic_overlay --scan docs/images/lot66/manual-a1.png --output build/comparaison-empennage
```

Conserver la même échelle sur les deux axes. Ne pas étirer le dessin pour faire coïncider les contours.
Les limites du scan et du calage restent celles de l’[atelier 42](42-vues-a1.md).

## Examiner la rotation

1. Repérer le stabilisateur fixe.
2. Comparer les deux positions de la gouverne.
3. Vérifier que la partie mobile reste jointe à sa charnière.
4. Vérifier que le stabilisateur reste immobile.

![Gouverne de profondeur à la position d’inspection de moins 23 degrés, avec stabilisateur fixe.](../images/lot69/elevator--23.jpg)

*Figure 3 — Position effective imposée : −23°, avec modèle de vol nul.*

![Gouverne de profondeur à la position d’inspection de plus 23 degrés, avec stabilisateur fixe.](../images/lot69/elevator-23.jpg)

*Figure 4 — Position effective imposée : +23°, avec modèle de vol nul. Ces images ne valident pas, à elles seules, la commande depuis un joystick.*

## Retrouver les repères du modèle

Ces nombres sont des paramètres de construction, exprimés en mètres dans le repère local du modèle.
Ils ne sont pas des mesures constructeur certifiées.

| Repère | Valeur de construction |
|---|---|
| Position longitudinale de la charnière | `x = 7.450620064589117` |
| Hauteur de la charnière | `z = 0.11` |
| Position du bord arrière conservé | `x = 7.8486` |

Le modèle de vol conserve ses réglages. Cette correction porte sur la géométrie visible.
Elle ne valide ni les performances en vol ni les efforts aérodynamiques.

## Vérifier et consigner les résultats

Depuis le dépôt, lancer le contrôle géométrique ciblé :

```powershell
python -m unittest discover -s tests -p test_horizontal_tail.py
```

Consigner le résultat réel, le paquet utilisé et les positions observées avant de clôturer le lot.
Après les essais natifs, fermer la séance FlightGear créée pour cette vérification.
Les résultats locaux sont disponibles : 128 tests ont réussi en 54,679 secondes.
Trois nouveaux tests vérifient les surfaces A2, la symétrie et la charnière exportée. La reconstruction du tutoriel passe aussi.
Les six vues natives couvrent le dessus, le dessous, la face et trois positions de profondeur : −23°, 0° et +23°.
Les arrondis et le mouvement sont visibles. Le processus FlightGear créé pour cet essai est fermé.
L’API renvoie ±0,401426 rad pour une demande de ±0,40142572795869574 rad.
L’écart vaut environ 0,000000272 rad. Il dépasse le premier seuil de 0,00000001 rad.
La reprise réussit avec un seuil de 0,000001 rad, compatible avec cet arrondi numérique.
Les positions sont imposées avec un modèle de vol nul. Cet essai ne valide pas la chaîne depuis un joystick.
Les 128 tests locaux incluent aussi les essais JSBSim existants de profondeur.

**Version de travail :** 0.1.0-alpha.10. Arrondi choisi et placement longitudinal restent à faire accepter.
Essai avec un lecteur débutant et audit d’accessibilité du document publié : non réalisés.
