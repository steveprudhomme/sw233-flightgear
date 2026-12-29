# 74 · Release from either seat

[Français](../../construction/74-largage-fonctionnel.md) · English

**Audience:** people testing SW233 in FlightGear. **Goal:** open the hitches from either seat.
**Requirements:** alpha.32, the JSBSim flight model and FlightGear data containing the JSBSim-compatible towing module.
The test uses FlightGear 2024.1.7 with local `fgdata_2024_1` data.
This program version does not guarantee that every distribution includes the module.

## Try the release

1. Open **SW233 > Largage / Release (o)**.
2. Click **Larguer : poste 2 / Release: rear seat (o)**.
3. Check the **Hitches open** message.
4. Click **Larguer depuis l'avant / Release from front**.
5. Check that the hitches stay open.

You can also click either burgundy knob or press **o**, without Shift.
The control works on the ground and in flight. It never closes a hitch.
The knob returns after 0.6 seconds; this return does not mean that the cable is attached again.
The SW233 language menu changes the message to French or English.

![Burgundy rear knob on the left and dialog showing Hitches open.](../../images/lot113/release-en.jpg)

Native capture from the rear seat, with crew hidden to show the control.
Green FlightGear messages can describe an earlier state; read the current state in the release dialog.

## Understand the connection

Both handles call `sw233_release.request` with seat `front` or `rear`.
This function calls `towing.releaseHitch` for `aerotow` and `winch`.
These names identify FlightGear's two cable modes: towing by an aircraft and a ground winch.
The native module opens the hitches and removes the forces applied to JSBSim.
The independent forces are named `sw233-aerotow` and `sw233-winch`.
Their estimated shared point is x = 0.27 m, y = 0 m, z = −0.42 m in the construction frame.
This represents a connection below the nose, not the optional centre-of-gravity hook.
Pulling performance, the visible cable connection and a complete aerotow flight still need acceptance tests.
This stage does not provide an attachment procedure or qualify winch launching.

## Compare the references

The maintenance manual, D44–D48, shows the shared controls and two R-16 knobs.
The flight manual, section 4.16, places the rear knob at the top left of the front seat back.
The [previous investigation](73-commandes-largage.md) identifies pages and photo limitations.
The alpha.31 geometry is unchanged; only knobs and tubes move during the action.
The 25 mm travel, 0.6-second delay and force locations are simulation choices.
The manual does not confirm these values. The rear bracket and guide stay fixed.

## Read the checks

The [native report](../../images/lot113/report.json) records tests and values.
In a frozen JSBSim session, both hitches are closed and each force input receives 125 lb.
Each seat then opens both hitches and sets each force to zero.
This test fixture injects values; it does not represent a towplane in flight.
A separate JSBSim test checks that each force produces 125 lb in the calculation, then zero after removal.
Tests also cover repeated commands, already-open hitches, visual return and display reset.
A missing native API causes an explicit failure; the control does not report a successful release.
Clicks on both knobs and the menu path are checked in the FlightGear window.
The **o** shortcut is configured but still needs a physical keyboard check.
Automation sends null key 0 instead of the letter; this test does not validate the shortcut. Test windows are closed afterwards.

## Troubleshoot

**“Release unavailable” message:** check JSBSim and the compatible module in the FlightGear data.
**Handle outside the view:** use the menu or the **o** key.
**No visible cable:** an open hitch does not prove that a cable was attached.
**Cable attached again after release:** check other controls; this function does not close a hitch.

## Rebuild the files

The following blocks produce the controller and its dialog.
[Chapter 4](../../construction/04-configuration.md), currently in French, contains animations, the menu, key and controller registration.
[Chapter 3](../../construction/03-vol.md), currently in French, produces the JSBSim forces.
The same sources feed the package; the complete rebuild checks that they match.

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

## Verified publication

[Alpha.32](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/v0.1.0-alpha.32) corresponds to revision `f053c83`.
All 176 local tests and four GitHub checks passed.
The complete tutorial rebuild and 57 translation pairs were checked.
All 62 aircraft files match the package tested in FlightGear, apart from line endings.
The archive and four published asset digests were verified. All FlightGear sessions are closed.
Attached PDFs are unchanged from the previous version; this page contains the new workshop.

The [motion check](../../images/lot113/motion.json) evaluates positions 0, 12.5 and 25 mm.
It detects no proper crossing with seats or occupants at either detail level.
This sampled check does not prove the absence of tangency or containment between positions.

[Verified package](../../images/lot113/package-verification.json) · [GitHub assets](../../images/lot113/github-assets.json)

Next: [check the native cable on the ground](75-cable-natif.md).
