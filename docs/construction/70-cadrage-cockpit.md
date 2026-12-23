# 70 — Reprendre le cadrage cockpit

[English](../en/construction/70-cadrage-cockpit.md)

**Public :** personnes qui vérifient le modèle. **But :** voir les contacts pendant l’ouverture.

Le commit de planification précède les essais. Le modèle reste en alpha.26, sans modification.
Trente nouvelles captures couvrent trois directions, cinq positions et deux états des occupants.
Les 14 assertions natives réussissent. FlightGear a été fermé après la séance.
Les positions sont imposées au moteur de vol nul : ceci ne mesure pas la durée de l’animation.

![Cadre à mi-course, devant le passager arrière.](../images/lot94/arriere-1-050.jpg)

La vue arrière montre un cadre dégagé des occupants aux cinq positions examinées.
Le contrôle géométrique des ailes couvre 137 positions. Aucun sommet intérieur ni croisement de faces n’est détecté.
Ce contrôle ne couvre pas le nez, les instruments ou les personnages. Il ne certifie pas le mouvement continu.

![Vue latérale fermée : une forme masque le raccord près de la caméra.](../images/lot94/charniere-1-000.jpg)

Cette occultation empêche de conclure sur le raccord fermé. Il faut déplacer la caméra hors des volumes proches.
Une seconde séance ajoute 30 images depuis une caméra décalée de 0,35 m et relevée de 0,50 m.
Le raccord fermé redevient visible. Le cadre quitte le nez et reste au-dessus du tableau dans les poses examinées.
Aucune traversée visible des occupants n’est relevée. Les deux séances sont fermées.
VIS-79D est clos pour le contrôle visuel aux cinq poses et les assertions de commande.
Les zones masquées et le mouvement continu ne sont pas certifiés. Un menu apparaît dans certaines vues avant.

![Vue dégagée du raccord fermé.](../images/lot94/clearance/charniere-1-000.jpg)
![Cadre éloigné du tableau à 75 %.](../images/lot94/clearance/nez-0-075.jpg)

[Rapport de la caméra décalée](../images/lot94/clearance/report.json)
Les dimensions réelles et la course mécanique restent à confirmer dans le manuel et les références photographiques.

[Caméras et positions enregistrées](../images/lot94/report.json) · [Contrôle des ailes](../images/lot94/contacts.json)

## Dernier contrôle sans menu

Dix captures supplémentaires montrent le nez et le tableau sans menu, aux cinq positions, avec et sans occupants.
Le cadre se dégage du nez ; aucune traversée visible du tableau n’est relevée dans ces poses.
Les 14 assertions natives réussissent encore. La séance FlightGear est fermée.

![Verrière à mi-course, tableau visible sans menu.](../images/lot95/nez-1-050.jpg)

[Rapport final](../images/lot95/report.json). Le contrôle reste limité aux poses observées, sans certification du mouvement continu.

## Vérifier la publication

VIS-79E.1 : le tutoriel a été reconstruit dans un dossier neuf, sans écart avec les sources du dépôt.
Les contrôles des sources et des 53 paires de traduction réussissent. Les sommaires donnent accès aux ateliers 69 et 70.
Aucun fichier de l’appareil ne change ; la version publiée reste alpha.26.
L’acceptation visuelle du moulage et sa profondeur réelle restent ouvertes dans VIS-79C.
