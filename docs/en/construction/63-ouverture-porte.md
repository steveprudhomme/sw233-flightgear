# 63 — Open the rear door on the ground

[Français](../../construction/63-ouverture-porte.md)

**Audience:** model users and contributors. **Goal:** open the door and understand the simulated mechanism’s limits.
Prior plan: `c3d99e4`. Version: **0.1.0-alpha.23**.

## What changes

The right door now has a moving window, outer skin and grey inner liner.
Frames, handle, screws and moving hinge sections follow the panel.
A hinge lets a part turn around an axis.
The small glass section next to the wing stays fixed. The front canopy retains its independent control.

The manual distinguishes door variants. E4 and E7 cover the metal door, from serial number 380.
These plates identify two hinges below the forward post. E7 names skin `33317H-39` and liner `33317H-41`.
The corresponding PDF pages are 138 and 141. They do not give complete dimensions or opening travel.
The [previous survey](60-releves-porte.md) retains references and their limits.

## Identify estimates

The **90°** travel and **3-second** duration are simulation choices.
The **15 mm** axis offset and **20 mm** upper clearance are also estimates.
The liner is scaled to 94% about the triangle centre to clear its edge.
Hinges have an estimated 0.5 mm axial gap. These values are not manufacturer dimensions.
The handle and small frames remain simplified. Direction and travel still require comparison with a real open door.
The mechanism does not simulate lock strength or aerodynamic effects.

The initial moving window crossed the wing during the geometry trial.
The current cut separates the fixed junction from the moving panel without changing the closed outer surface.
Fixed duplicates do not remain in the opening.

![Moving window and lower triangle in blue over plate E4. Purple marks identify the illustrated hinges.](../../images/lot87/overlay/e4-door-en.png)

This image overlay retains the same two sill landmarks as [workshop 62](62-peau-porte.md).
E4 is a parts illustration, not a dimensioned orthographic drawing.
The overlay helps locate differences; it does not prove dimensions or opening angle.

## Try the control

Prerequisite: alpha.23 package installed in FlightGear. The glider must be on the ground, stopped and unpaused.

1. Open the **SW233** menu.
2. Select **Porte / Door**.
3. Select **Ouvrir / Open**.
4. Observe the gradual motion of the right panel.
5. Select **Stop** to retain an intermediate position.
6. Select **Fermer et verrouiller / Close and lock**.
7. Check the **Closed and locked** status.

Clicking the handle also requests opening or closing.
The checklist footer also shows the independent door status.
The menu provides access without aiming at this small part. A physical handle click still requires verification.
Opening is denied in flight or above 0.2 kt on the ground. Closing remains available.
Pause suspends motion. Reinitialization closes the door.

## Examine evidence

![Right door closed in FlightGear: paint covers the triangular skin.](../../images/lot87/modes/door-paint-canopy-0-000.jpg)

![Right door open in FlightGear: window, frame and skin turn outward together.](../../images/lot87/modes/door-paint-canopy-0-100.jpg)

![Door and canopy open with an inspection grid on painted surfaces.](../../images/lot87/modes/door-grid-canopy-1-100.jpg)

Captures use FlightGear 2024.1.7 and the complete package. The null flight model is used only for static views.
Twenty images check five positions, two views and occupant visibility.
Eighteen more images check three finishes, three door positions and two canopy positions.
The [read-back positions](../../images/lot87/native/report.json) and [displayed modes](../../images/lot87/modes/report.json) are recorded.
FlightGear sessions are closed after use. These images are not a flight test.

Fifteen native assertions check commands, stopping, pause, denial, closing and reset.
An assertion is a condition that the program checks during a test.
Ground contact and speed are imposed for these checks. Physical menu operation still requires verification.

The geometry check examines 91 positions with the canopy closed, then 19 positions for each of four canopy angles.
It searches for face crossings and points inside wings.
Reports cover the [closed canopy](../../images/lot87/clearance-closed.json) and angles [25°](../../images/lot87/clearance-canopy25.json), [50°](../../images/lot87/clearance-canopy50.json), [75°](../../images/lot87/clearance-canopy75.json) and [100°](../../images/lot87/clearance-canopy100.json). The [occupant check](../../images/lot87/crew-clearance.json) compares their lateral bounds with the door bounds.
These checks cover calculated poses. They do not certify all continuous motion or contacts between exactly overlapping surfaces.

![English checklist: canopy closed and door open. Both states are named separately.](../../images/lot87/ui/door-checklist-en-1.jpg)

Eight additional captures check dialogs and checklists in French and English, with the door open and closed.
The check program calls commands; no physical menu click is claimed.
The labels **Porte / Door** and **Stop** avoid an accent-rendering fault in the native dialog.
Detailed states retain accents in the project’s text area.
The [parts report](../../images/lot87/geometry-diff.json) separates changed and unchanged groups.

## Repeat checks

Prerequisites: Python and project dependencies. From the repository root:

1. Check the axis, moving parts and control.

```powershell
python -m unittest discover -s tests -p test_door_motion.py -v
```

2. Search for contacts with the canopy closed.

```powershell
python -m tools.door_motion build/door-clearance.json --step 1
```

3. Search for contacts with the canopy open.

```powershell
python -m tools.door_motion build/door-canopy-open.json --step 5 --canopy-degrees 100
```

4. Rebuild the tutorial in a new directory.

```powershell
python -m tools.check_workbook build/door-motion-workbook
```

Both tests must pass. Reports must show zero positions with contact.
If opening is denied, check ground contact, speed and pause before changing the model.
If a part stays fixed, check its name in the animation and paint recipe.
Overall resemblance, a beginner trial and lock details remain open.

## Control recipes

Complete geometry is in [workshop 24](../../construction/24-formes-avant.md), paint in [workshop 20](../../construction/20-livree.md).
Menu and animation configuration is in [workshop 4](../../construction/04-configuration.md).
These shared recipe pages are in French; their code is language-independent.
The following two files add the control and its dialog.

`src/SW233/Nasal/door.nas`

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

`src/SW233/gui/dialogs/door.xml`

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
