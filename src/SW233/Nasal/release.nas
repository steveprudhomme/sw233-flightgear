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
