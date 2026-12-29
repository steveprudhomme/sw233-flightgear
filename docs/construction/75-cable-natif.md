# 75 — Vérifier le câble de treuil au sol

[English](../en/construction/75-cable-natif.md) · [Commande de largage](74-largage-fonctionnel.md)

**Public :** contributeurs capables de lancer une commande Python.
**But :** vérifier que les deux commandes libèrent un câble réellement calculé par FlightGear.
Le treuil tire le câble. Le crochet retient ce câble jusqu’au largage.

## Préparer l’essai

Utiliser le paquet SW233 **0.1.0-alpha.32**, Python avec les dépendances du projet et FlightGear.
L’essai enregistré utilise **FlightGear 2024.1.7**, JSBSim et la scène CYJN déjà installée.
Les données FlightGear doivent fournir le module natif `towing` compatible avec JSBSim.
La connexion Internet ne sert pas à télécharger la scène pendant cet essai.

1. Ouvrir un terminal à la racine du dépôt.
2. Remplacer les cinq chemins de la commande par les chemins locaux correspondants.
3. Choisir un dossier de sortie qui n’existe pas encore.
4. Exécuter la commande.

```powershell
python -m tools.cable_bench --fgfs "PATH/fgfs.exe" --fg-root "PATH/fgdata" --aircraft "PATH/Aircraft" --scenery "PATH/TerraSync" --output "PATH/new-cable-check"
```

`--fgfs` désigne le programme FlightGear. `--fg-root` désigne ses données.
`--aircraft` contient le dossier SW233 du paquet. `--scenery` contient la scène CYJN.
`--output` reçoit quatre images, `report.json` et `flightgear.log`.
Le port local 18334 doit être libre. L’option `--port` permet de choisir un autre port.

**Résultat attendu :** la commande affiche « Câble vérifié, séance fermée / Cable checked, session closed ».
Le rapport contient `passed: true` et `session_closed: true`.
Une vérification échouée renvoie un code d’échec. Le programme ferme uniquement la séance qu’il a lancée.

## Comprendre la vérification

Le programme accroche le câble natif, démarre brièvement le treuil et attend une traction supérieure à 10 livres-force.
Il appelle ensuite la commande arrière, puis répète l’essai avec la commande avant.
Il ne modifie aucune entrée de force pour fabriquer cette traction.
Les propriétés sont lues successivement ; elles ne représentent pas une mesure simultanée parfaite.

| Commande | Traction mesurée avant largage (lb) | Après largage (lb) | Une seconde après (lb) |
|---|---:|---:|---:|
| Arrière | 44,324237 | 0 | 0 |
| Avant | 44,747607 | 0 | 0 |

Le contact au sol reste vrai dans les relevés. La vitesse reste inférieure à 0,001 nœud.
Le statut passe de « Au moins un crochet fermé » à « Crochets ouverts ».
Le [rapport complet](../images/lot114/report.json) conserve les valeurs et les empreintes des images.

![Planeur au sol ; câble blanc visible devant le nez avant le largage arrière.](../images/lot114/rear-attached.jpg)

Figure 1 — Commande arrière : câble accroché, avant la mise en tension.

![Même vue après le largage arrière ; le câble ne rejoint plus le planeur.](../images/lot114/rear-released.jpg)

Figure 2 — Commande arrière : séparation visible après largage.

![Câble blanc à nouveau visible devant le nez avant l’essai de la commande avant.](../images/lot114/front-attached.jpg)

Figure 3 — Commande avant : nouvel accrochage, avec le même cadrage.

![Même vue après le largage avant ; le câble a quitté le nez.](../images/lot114/front-released.jpg)

Figure 4 — Commande avant : séparation visible après largage.

## Dépanner et respecter les limites

**Le câble existe encore après largage.** C’est normal pendant son rembobinage vers le treuil.
La propriété `rope/exist` reste vraie, mais le crochet est ouvert et la traction vaut zéro.
Les anciens messages en haut de l’image persistent brièvement. Ils ne donnent pas l’état actuel du crochet.

**Le programme refuse de démarrer.** Vérifier le dossier de sortie, le port libre et les chemins.
**La traction manque.** Consulter `flightgear.log` et vérifier la présence du module natif compatible.

Le montage D44 du manuel de maintenance confirme les deux commandes du crochet principal.
La référence D44–D48 ne fournit pas ici de nouvelle cote justifiant une modification du modèle.
La course de poignée et la position du point de traction restent estimées.
L’écart visuel près du nez demande encore une vérification dimensionnelle ; ces images ne valident pas un alignement exact.

Cet essai automatique appelle le contrôleur commun. Il ne valide pas une pression physique sur la touche **o**.
Il ne valide ni un vol remorqué, ni un treuillage complet, ni leurs performances.
Aucun défaut fonctionnel n’a été reproduit dans ce périmètre. Le modèle et sa version alpha.32 restent inchangés.
Ce guide complète les pages Markdown ; les PDF déjà publiés ne contiennent pas cet atelier.

Suite : [contrôler le raccord sous le nez](76-alignement-cable.md).
