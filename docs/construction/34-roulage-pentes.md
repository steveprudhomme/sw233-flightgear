# 34 · Observer le pneu pendant un déplacement sur pente

[English](../en/construction/34-roulage-pentes.md) · Français

**Public :** débutant accompagné pour les commandes.
**But :** comprendre comment le pneu visible suit le sol quand le planeur bouge.

## Avant de commencer

Lire l'[atelier 33](33-pneu-pentes.md). Prévoir FlightGear et Python, puis un paquet de travail du lot55.
Utiliser une séance de test séparée. Le lanceur ferme cette séance à la fin, même après une erreur.

## Comprendre

Une **image** est une étape de l'affichage du simulateur.
Le calcul de vol peut reprendre contact avec le sol entre deux mises à jour du dessin.
Le pneu traversait alors brièvement la rampe.
Le programme ajuste maintenant sa position à chaque image.
La forme du pneu, les dimensions et les forces du vol restent identiques.

Les rampes sont des surfaces créées pour le test.
Leurs angles ne sont pas des réglages du planeur indiqués par le constructeur.
Le manuel confirme certains repères du train, mais pas la déformation du pneu simulé.

## Voir le résultat

1. Observer la rampe quadrillée et le pneu dans cette capture.
2. Repérer leur point de rencontre, sous le centre de la roue.

![La roue principale rejoint une rampe inclinée, sous le fuselage du planeur.](../images/lot55/pente-2.jpg)

*Figure 1 — FlightGear, lot55 : scène arrêtée à la fin du déplacement longitudinal.*

3. Comparer avec la surface horizontale.

![Le pneu rejoint la surface horizontale quadrillée, sous le fuselage incliné.](../images/lot55/pente-0.jpg)

*Figure 2 — FlightGear, lot55 : contrôle sur la rampe horizontale après le déplacement.*

Une image montre une pose. Les mesures successives vérifient aussi les instants entre les poses photographiées.
Le relevé distingue les instants au sol et ceux sans contact.

## Refaire l'essai avec un adulte

1. Construire les sept rampes comme dans l'atelier 33.
2. Construire le paquet de travail à partir du dépôt.
3. Choisir un dossier de résultats vide et un port libre.
4. Adapter les chemins de cette commande à votre installation.

```powershell
python -m tools.rolling_session --executable "C:/Program Files/FlightGear 2024.1/bin/fgfs.exe" --fg-root "C:/Users/steve/FlightGear/Downloads/fgdata_2024_1" --aircraft "D:/SW233-work/rolling-55/candidate/Aircraft" --scenery "D:/SW233-work/slope-54/scenery" --terrain "C:/Users/steve/FlightGear/Downloads/TerraSync" --case 2 --output "D:/SW233-work/mon-essai-pente" --port 18200
```

Le **port** est le numéro utilisé pour communiquer avec cette séance FlightGear.
Le lanceur refuse un port déjà occupé, pour protéger les autres séances.
Il vérifie aussi l’identifiant unique de sa séance avant de lui envoyer une commande.
Le [contrôle CODE-01B](../developpement/revision-code.md#lot-code-01b--code-01b-batch) décrit les essais de fermeture.

5. Attendre la fin du test et la fermeture de sa fenêtre.
6. Ouvrir `measure/fin.jpg` et `measure/results.json` dans le dossier choisi.

Le test suit environ trois secondes de simulation, puis arrête l'horloge avant la capture.
Il donne une petite vitesse initiale après une demi-seconde.
La pente peut ensuite accélérer, ralentir ou faire reculer le planeur.
Ce test ne constitue pas une procédure réelle de pilotage.

## Vérifier et corriger

Le dossier doit contenir la capture, les mesures et le journal `flightgear.log`.
Le nombre d'échantillons dépend de la fréquence d'affichage.
Une différence négative indique un pneu trop bas par rapport au plan mesuré.
Une différence positive indique un pneu trop haut.
Consulter le [rapport du lot55](../validation/roulage-pentes-lot55.md) pour les résultats et leur portée.

Si le chargement échoue, vérifier les chemins et le journal.
Si aucune mesure de contact n'est disponible, ne pas annoncer une réussite.
Si un essai dépasse les limites de la rampe, raccourcir ou repenser le parcours avant de conclure.

## Retrouver les références

Le manuel de maintenance, page PDF 20 / A12, donne les stations des roues de l'exemple no 369.
Leur différence vaut 196,25 pouces, soit 4,98475 m.
Cette cote ne confirme ni le rayon estimé du pneu ni la raideur de suspension choisie pour le prototype.
Voir le [relevé du manuel](../references/manuel-stations-369.md).

La recette du programme reste dans l'[atelier 32](32-pneu-au-sol.md#recette-du-mouvement).
Les commentaires ajoutés expliquent les repères et la fréquence de mise à jour en français et en anglais.
La [documentation FlightGear sur les signaux](https://wiki.flightgear.org/Using_listeners_and_signals_with_Nasal)
explique le signal utilisé pour observer les images achevées.

Le texte suit le guide de rédaction du projet. L'essai avec un enfant et l'audit de la page publiée restent à faire.
