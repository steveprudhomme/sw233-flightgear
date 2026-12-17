# 63 — Ouvrir la porte arrière au sol

[English](../en/construction/63-ouverture-porte.md)

**Public :** personnes qui essaient le modèle et contributeurs. **But :** ouvrir la porte et comprendre les limites du mécanisme simulé.
Plan préalable : `c3d99e4`. Version : **0.1.0-alpha.23**.

## Ce qui change

La porte droite comporte maintenant une vitre, une peau extérieure et une doublure grise mobiles.
Les cadres, la poignée, les vis et les parties mobiles des charnières suivent le panneau.
Une charnière permet à une pièce de tourner autour d’un axe.
Le petit vitrage situé contre l’aile reste fixe. La verrière avant garde sa commande indépendante.

Le manuel distingue les versions de porte. E4 et E7 concernent la porte métallique, à partir du numéro de série 380.
Ces planches identifient deux charnières sous le montant avant. E7 nomme la peau `33317H-39` et la doublure `33317H-41`.
Les pages PDF correspondantes sont 138 et 141. Elles ne donnent pas les dimensions complètes ni la course d’ouverture.
Le [relevé précédent](60-releves-porte.md) conserve les références et leurs limites.

## Distinguer les estimations

La course de **90°** et la durée de **3 secondes** sont des choix de simulation.
Le déport d’axe de **15 mm** et le dégagement supérieur de **20 mm** sont aussi estimés.
La doublure est réduite à 94 % autour du centre du triangle pour dégager son bord.
Les charnières ont un jeu axial estimé de 0,5 mm. Ces valeurs ne viennent pas d’une cote constructeur.
La poignée et les petits cadres restent simplifiés. Le sens et l’amplitude doivent encore être comparés à une porte réelle ouverte.
Le mécanisme ne simule ni résistance du verrou ni effet aérodynamique.

Le vitrage mobile initial traversait l’aile pendant l’essai géométrique.
La découpe actuelle sépare le raccord fixe du panneau mobile, sans changer la surface extérieure fermée.
Les parties fixes ne restent pas en double dans l’ouverture.

![La vitre mobile et le triangle inférieur apparaissent en bleu sur la planche E4. Les charnières dessinées sont repérées en violet.](../images/lot87/overlay/e4-door-fr.png)

Cette comparaison image sur image garde les mêmes deux repères au seuil que l’[atelier 62](62-peau-porte.md).
Le dessin E4 est une illustration de pièces, pas un plan coté orthographique.
La superposition permet de repérer des écarts ; elle ne prouve pas les dimensions ou l’angle d’ouverture.

## Essayer la commande

Prérequis : paquet alpha.23 installé dans FlightGear. Le planeur doit être posé, immobile et hors pause.

1. Ouvrir le menu **SW233**.
2. Choisir **Porte / Door**.
3. Choisir **Ouvrir / Open**.
4. Observer le déplacement progressif du panneau droit.
5. Choisir **Stop** pour conserver une position intermédiaire.
6. Choisir **Fermer et verrouiller / Close and lock**.
7. Vérifier l’état **Fermée et verrouillée**.

Le clic sur la poignée demande aussi une ouverture ou une fermeture.
Le pied de la liste de vérification affiche aussi l’état indépendant de la porte.
Le menu donne un accès sans devoir viser cette petite pièce. Le clic réel sur la poignée reste à vérifier.
L’ouverture est refusée en vol ou au-delà de 0,2 kt au sol. La fermeture reste disponible.
La pause suspend le déplacement. La réinitialisation referme la porte.

## Examiner les preuves

![Porte droite fermée dans FlightGear : la peinture couvre la peau triangulaire.](../images/lot87/modes/door-paint-canopy-0-000.jpg)

![Porte droite ouverte dans FlightGear : vitre, cadre et peau tournent ensemble vers l’extérieur.](../images/lot87/modes/door-paint-canopy-0-100.jpg)

![Porte et verrière ouvertes avec une grille de contrôle sur les surfaces peintes.](../images/lot87/modes/door-grid-canopy-1-100.jpg)

Les captures utilisent FlightGear 2024.1.7 et le paquet complet. Le moteur de vol nul sert uniquement aux vues statiques.
Vingt images contrôlent cinq positions, deux vues et la présence des occupants.
Dix-huit autres images contrôlent trois finitions, trois positions de porte et deux positions de verrière.
Les [positions lues](../images/lot87/native/report.json) et les [modes affichés](../images/lot87/modes/report.json) sont enregistrés.
Les séances FlightGear sont fermées après usage. Ces images ne constituent pas un essai en vol.

Quinze assertions natives vérifient la commande, l’arrêt, la pause, les refus, la fermeture et la réinitialisation.
Une assertion est une condition que le programme vérifie pendant un essai.
Les contacts au sol et les vitesses sont imposés pour ces contrôles. Le parcours physique du menu reste à vérifier.

Le contrôle géométrique examine 91 positions avec la verrière fermée, puis 19 positions pour chacun de quatre angles de verrière.
Il recherche les traversées de faces et les points situés dans les ailes.
Les rapports couvrent la [verrière fermée](../images/lot87/clearance-closed.json) et les angles [25°](../images/lot87/clearance-canopy25.json), [50°](../images/lot87/clearance-canopy50.json), [75°](../images/lot87/clearance-canopy75.json) et [100°](../images/lot87/clearance-canopy100.json). Le [contrôle des occupants](../images/lot87/crew-clearance.json) compare leurs limites latérales à celles de la porte.
Ces contrôles portent sur les poses calculées. Ils ne certifient pas tout le mouvement continu ni les contacts entre surfaces exactement superposées.

![Liste anglaise : la verrière est fermée et la porte est ouverte. Les deux états sont nommés séparément.](../images/lot87/ui/door-checklist-en-1.jpg)

Huit captures supplémentaires vérifient les dialogues et les listes en français et en anglais, porte ouverte puis fermée.
Les commandes sont appelées par le programme de contrôle ; aucun clic physique sur le menu n’est revendiqué.
Les libellés **Porte / Door** et **Stop** évitent un défaut d’accents du dialogue natif.
Les états détaillés conservent leurs accents dans la zone de texte du projet.
Le [rapport des pièces](../images/lot87/geometry-diff.json) distingue les groupes modifiés des groupes inchangés.

## Refaire les contrôles

Prérequis : Python et les dépendances du projet. Depuis la racine du dépôt :

1. Vérifier l’axe, les pièces mobiles et la commande.

```powershell
python -m unittest discover -s tests -p test_door_motion.py -v
```

2. Rechercher les contacts avec la verrière fermée.

```powershell
python -m tools.door_motion build/door-clearance.json --step 1
```

3. Rechercher les contacts avec la verrière ouverte.

```powershell
python -m tools.door_motion build/door-canopy-open.json --step 5 --canopy-degrees 100
```

4. Reconstruire le tutoriel dans un dossier neuf.

```powershell
python -m tools.check_workbook build/door-motion-workbook
```

Les deux tests doivent réussir. Les rapports doivent indiquer zéro position avec contact.
Si l’ouverture est refusée, vérifier le contact au sol, la vitesse et la pause avant de modifier le modèle.
Si une pièce reste fixe, vérifier son nom dans l’animation et dans la recette de peinture.
La ressemblance générale, l’essai par un débutant et les détails du verrou restent ouverts.

## Recettes de la commande

La géométrie complète figure dans l’[atelier 24](24-formes-avant.md), la peinture dans l’[atelier 20](20-livree.md).
La configuration du menu et des animations figure dans l’[atelier 4](04-configuration.md).
Les deux fichiers suivants ajoutent la commande et son dialogue.

<!-- atelier-fichier: src/SW233/Nasal/door.nas -->
```nasal
# SPDX-License-Identifier: GPL-3.0-only
# FR : Porte visuelle ; dimensions, durée et verrou sont des choix de simulation.
# EN: Visual door; dimensions, duration and lock are simulation choices.
var base = "/sim/sw233/door/";
var position = 0;
var target = 0;
var refused = 0;
var stationary = func(wow, speed) {
    return wow == 1 and speed != nil and abs(speed) <= 0.2;
};
var publish = func {
    setprop(base ~ "position", position);
    setprop(base ~ "target", target);
    setprop(base ~ "locked", position == 0 and target == 0);
    var fr = getprop("/sim/sw233/language") != "en";
    var state = position == 0 and target == 0 ? (fr ? "Fermée et verrouillée" : "Closed and locked")
        : position == 1 ? (fr ? "Ouverte" : "Open")
        : (fr ? "En mouvement ou arrêtée" : "Moving or stopped");
    if (refused) state = fr ? "Refus : poser et immobiliser le planeur" : "Denied: land and stop the glider";
    setprop(base ~ "status", state);
};
var request = func(open) {
    if (open != 0 and open != 1) return 0;
    if (open and !stationary(getprop("/gear/gear/wow"), getprop("/velocities/groundspeed-kt"))) {
        refused = 1; publish(); return 0;
    }
    refused = 0; target = open; publish(); return 1;
};
var toggle = func { request(target == 0); };
var stop = func { target = position; refused = 0; publish(); };
var step = func(dt) {
    if (dt <= 0 or dt > 0.1) return;
    if (getprop("/sim/freeze/master") or getprop("/sim/freeze/clock")) return;
    # FR : Au début du roulage, arrêter l’ouverture sans déplacer brutalement la porte.
    # EN: When rolling starts, stop opening without abruptly moving the door.
    if (target > position and !stationary(getprop("/gear/gear/wow"),
                                         getprop("/velocities/groundspeed-kt"))) {
        target = position; refused = 1;
    }
    if (position < target) position = math.min(target, position + dt / 3);
    if (position > target) position = math.max(target, position - dt / 3);
    publish();
};
var reset = func { position = 0; target = 0; refused = 0; publish(); };
var status_line = nil;
var render_status = func(surface) {
    surface.set("view[0]",520).set("view[1]",55);
    surface.setColorBackground(0.96,0.96,0.93,1);
    status_line = surface.createGroup().createChild("text")
        .setFont("LiberationFonts/LiberationSans-Regular.ttf")
        .setFontSize(18).set("fill","#151515").setTranslation(10,32);
    status_line.setText(getprop(base ~ "status"));
};
setlistener(base ~ "status", func {
    if (status_line != nil) status_line.setText(getprop(base ~ "status"));
});
var loop = func { step(0.05); settimer(loop, 0.05); };
var dialog = gui.Dialog.new("/sim/sw233/door/dialog", "Aircraft/SW233/gui/dialogs/door.xml");
setlistener("/sim/sw233/language", publish);
setlistener("/sim/signals/reinit", func(n) { if (!n.getValue()) reset(); });
reset();
settimer(loop, 0.05);
```

<!-- atelier-fichier: src/SW233/gui/dialogs/door.xml -->
```xml
<PropertyList>
  <name>sw233-door</name><layout>vbox</layout>
  <text><label>Porte / Door</label></text>
  <canvas><name>door-status</name><pref-width>520</pref-width><pref-height>55</pref-height>
    <nasal><load>sw233_door.render_status(canvas.get(cmdarg()));</load></nasal></canvas>
  <button><legend>Ouvrir / Open</legend><binding><command>nasal</command>
    <script>sw233_door.request(1);</script></binding></button>
  <button><legend>Fermer et verrouiller / Close and lock</legend><binding><command>nasal</command>
    <script>sw233_door.request(0);</script></binding></button>
  <button><legend>Stop</legend><binding><command>nasal</command>
    <script>sw233_door.stop();</script></binding></button>
  <button><legend>Retour / Back</legend>
    <binding><command>dialog-close</command></binding></button>
</PropertyList>
```
