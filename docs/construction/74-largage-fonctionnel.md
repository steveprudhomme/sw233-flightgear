# 74 · Larguer depuis les deux postes

[English](../en/construction/74-largage-fonctionnel.md) · Français

**Public :** personne qui essaie SW233 dans FlightGear. **But :** ouvrir les crochets depuis chaque poste.
**Prérequis :** alpha.32, modèle de vol JSBSim et données FlightGear contenant le module de remorquage compatible JSBSim.
L'essai utilise FlightGear 2024.1.7 avec les données locales `fgdata_2024_1`.
La présence de cette version du programme ne garantit pas celle du module dans toutes les distributions.

## Essayer le largage

1. Ouvrir **SW233 > Largage / Release (o)**.
2. Cliquer sur **Larguer : poste 2 / Release: rear seat (o)**.
3. Vérifier le message **Crochets ouverts**.
4. Cliquer sur **Larguer depuis l'avant / Release from front**.
5. Vérifier que les crochets restent ouverts.

On peut aussi cliquer directement sur chaque boule bordeaux ou appuyer sur **o**, sans Majuscule.
La commande fonctionne au sol et en vol. Elle ne referme jamais un crochet.
Le bouton revient après 0,6 seconde ; ce retour ne signifie pas que le câble est raccroché.
Le menu de langue SW233 change le message en français ou en anglais.

![Poignée arrière bordeaux à gauche et fenêtre indiquant Crochets ouverts.](../images/lot113/release-fr.jpg)

Capture native depuis le poste arrière, équipage masqué pour montrer la commande.
Les messages verts de FlightGear peuvent rappeler un ancien état ; lire l'état courant dans la fenêtre de largage.

## Comprendre le branchement

Les deux poignées appellent `sw233_release.request` avec le poste `front` ou `rear`.
Cette fonction appelle `towing.releaseHitch` pour `aerotow` et `winch`.
Ces noms désignent les deux modes de câble de FlightGear : remorquage par avion et treuil au sol.
Le module natif ouvre les crochets et annule les forces appliquées à JSBSim.
Les forces indépendantes s'appellent `sw233-aerotow` et `sw233-winch`.
Leur point commun estimé est x = 0,27 m, y = 0 m, z = −0,42 m, dans le repère de construction.
Cela représente un raccord sous le nez, pas le crochet optionnel de centrage.
Les performances de traction, le raccord visuel du câble et un vol remorqué complet demandent encore une recette.
Ce lot ne fournit pas une procédure d'accrochage ni une qualification du treuillage.

## Comparer aux références

Le manuel de maintenance, D44–D48, présente les commandes communes et deux boutons R-16.
Le manuel de vol, section 4.16, situe le bouton arrière en haut à gauche du dossier avant.
La [recherche précédente](73-commandes-largage.md) précise les pages et les limites des photos.
La géométrie alpha.31 reste inchangée ; seuls les boutons et tubes se déplacent pendant l'action.
La course de 25 mm, le délai de 0,6 seconde et les points de traction sont des choix de simulation.
Le manuel ne confirme pas ces valeurs. Le support et le guide arrière restent fixes.

## Lire les vérifications

Le [rapport natif](../images/lot113/report.json) décrit les essais et leurs valeurs.
Dans une séance JSBSim figée, les deux crochets sont fermés et chaque entrée de force reçoit 125 lb.
Chaque poste ouvre ensuite les deux crochets et ramène chaque force à zéro.
Ce montage d'essai injecte des valeurs ; il ne représente pas un avion remorqueur en vol.
Un test JSBSim séparé vérifie que chaque force produit 125 lb dans le calcul, puis zéro après annulation.
Les essais couvrent aussi les commandes répétées, les crochets déjà ouverts, le retour visuel et la réinitialisation de l'affichage.
Une API native absente donne un échec explicite ; aucun largage réussi n'est annoncé.
Les clics sur les deux boules et le parcours du menu sont vérifiés dans la fenêtre FlightGear.
Le raccourci **o** est configuré mais reste à confirmer avec un clavier physique.
L’automatisation transmet la touche nulle 0 au lieu de la lettre ; cet essai ne valide pas le raccourci. Les fenêtres de test sont fermées ensuite.

## Dépanner

**Message « Largage indisponible » :** vérifier JSBSim et la présence du module compatible dans les données FlightGear.
**Poignée inaccessible dans la vue :** utiliser le menu ou la touche **o**.
**Aucun câble visible :** un crochet ouvert ne prouve pas qu'un câble était attaché.
**Câble raccroché après le largage :** vérifier les autres commandes ; cette fonction ne ferme aucun crochet.

## Reconstruire les fichiers

Les blocs suivants produisent le contrôleur et sa fenêtre.
Le [chapitre 4](04-configuration.md) contient les animations, le menu, la touche et l'enregistrement du contrôleur.
Le [chapitre 3](03-vol.md) produit les forces JSBSim.
Les mêmes sources alimentent le paquet ; la reconstruction complète vérifie leur égalité.

<!-- atelier-fichier: src/SW233/Nasal/release.nas -->
```nasal
# SPDX-License-Identifier: GPL-3.0-only
# FR : Les deux postes ouvrent les crochets natifs ; aucun verrou au sol.
# EN: Both seats open native hitches; no ground-only interlock.
var base = "/sim/sw233/release/";
var generation = 0;
var line = nil;
var available = func {
    return getprop("/sim/flight-model") == "jsb"
        and contains(globals, "towing") and contains(towing, "releaseHitch")
        and getprop("/fdm/jsbsim/external_reactions/sw233-aerotow/magnitude") != nil
        and getprop("/fdm/jsbsim/external_reactions/sw233-winch/magnitude") != nil;
};
var publish = func {
    var fr = getprop("/sim/sw233/language") != "en";
    var ready = available();
    setprop(base ~ "available", ready);
    var text = fr ? "Largage indisponible : vérifier JSBSim et les données FlightGear"
                  : "Release unavailable: check JSBSim and FlightGear data";
    if (ready) {
        var open = getprop("/sim/hitches/aerotow/open") == 1
            and getprop("/sim/hitches/winch/open") == 1;
        text = open ? (fr ? "Crochets ouverts" : "Hitches open")
                    : (fr ? "Au moins un crochet fermé" : "At least one hitch closed");
    }
    setprop(base ~ "status", text);
    if (line != nil) line.setText(text);
};
var request = func(seat) {
    if (seat != "front" and seat != "rear") return 0;
    if (!available()) { publish(); return 0; }
    # FR : Même action pour remorquage et treuil, conformément au montage commun.
    # EN: Same action for aerotow and winch, following the shared installation.
    towing.releaseHitch("aerotow");
    towing.releaseHitch("winch");
    generation += 1;
    var token = generation;
    setprop(base ~ seat ~ "-position", 1);
    setprop(base ~ "last-seat", seat);
    # FR : Course de 25 mm et retour après 0,6 s estimés pour le retour visuel.
    # EN: Estimated 25 mm travel and return after 0.6 s provide visual feedback.
    settimer(func {
        if (token != generation) return;
        setprop(base ~ "front-position", 0);
        setprop(base ~ "rear-position", 0);
    }, 0.6);
    publish();
    return 1;
};
var reset = func {
    generation += 1;
    setprop(base ~ "front-position", 0);
    setprop(base ~ "rear-position", 0);
    setprop(base ~ "last-seat", "");
    # FR : Réinitialiser l'affichage ne referme jamais un crochet.
    # EN: Resetting the display never closes a hitch.
    publish();
};
var render_status = func(surface) {
    surface.set("view[0]",700).set("view[1]",55);
    surface.setColorBackground(0.96,0.96,0.93,1);
    line = surface.createGroup().createChild("text")
        .setFont("LiberationFonts/LiberationSans-Regular.ttf")
        .setFontSize(18).set("fill","#151515").setTranslation(10,32);
    publish();
};
var dialog = gui.Dialog.new(base ~ "dialog", "Aircraft/SW233/gui/dialogs/release.xml");
setlistener("/sim/sw233/language", publish);
setlistener("/sim/hitches/aerotow/open", publish);
setlistener("/sim/hitches/winch/open", publish);
setlistener("/sim/signals/fdm-initialized", publish);
setlistener("/sim/signals/reinit", func(n) { if (!n.getValue()) reset(); });
reset();
```

<!-- atelier-fichier: src/SW233/gui/dialogs/release.xml -->
```xml
<PropertyList>
  <name>sw233-release</name><layout>vbox</layout>
  <text><label>Largage / Release</label></text>
  <canvas><name>release-status</name><pref-width>700</pref-width><pref-height>55</pref-height>
    <nasal><load>sw233_release.render_status(canvas.get(cmdarg()));</load></nasal></canvas>
  <button><legend>Larguer : poste 2 / Release: rear seat (o)</legend>
    <binding><command>nasal</command><script>sw233_release.request("rear");</script></binding></button>
  <button><legend>Larguer depuis l'avant / Release from front</legend>
    <binding><command>nasal</command><script>sw233_release.request("front");</script></binding></button>
  <button><legend>Retour / Back</legend><binding><command>dialog-close</command></binding></button>
</PropertyList>
```

## Publication vérifiée

[Alpha.32](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/v0.1.0-alpha.32) correspond à la révision `f053c83`.
Les 176 tests locaux et les quatre contrôles GitHub ont réussi.
Le tutoriel est reconstruit intégralement ; 57 paires de traductions sont contrôlées.
Les 62 fichiers de l'appareil correspondent au paquet essayé dans FlightGear, hors fins de ligne.
L'archive et les quatre empreintes publiées sont vérifiées. Toutes les séances FlightGear sont fermées.
Les PDF joints restent ceux de la version précédente ; cette page contient le nouvel atelier.

Le [contrôle de mouvement](../images/lot113/motion.json) évalue les positions 0, 12,5 et 25 mm.
Il ne détecte aucun croisement franc avec les sièges ou les occupants aux deux niveaux de détail.
Ce contrôle échantillonné ne prouve pas l'absence de tangence ou d'inclusion entre les positions.

[Paquet vérifié](../images/lot113/package-verification.json) · [Fichiers GitHub](../images/lot113/github-assets.json)

Suite : [vérifier le câble natif au sol](75-cable-natif.md).
