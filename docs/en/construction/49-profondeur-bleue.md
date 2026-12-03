# 49 — Keep elevator surfaces blue

[Français](../../construction/49-profondeur-bleue.md)

Alpha.14 corrects paint on both elevator surfaces.
These moving parts control nose-up and nose-down motion.
Their original material was blue. The livery texture incorrectly covered them in yellow.

The livery now uses two blue textures for the upper and lower elevator surfaces.
The fixed stabilizer retains yellow paint.
The color follows the request and supplied photos. It is not a measured paint shade.

![Native top view: yellow fixed stabilizer and blue elevator surfaces.](../../images/lot76/top.jpg)

## Check the result

1. Enable the model livery.
2. Observe the tail from above.
3. Move the elevator control.
4. Check that the blue area follows both moving surfaces.

Tests impose −23°, 0° and +23° positions in FlightGear 2024.1.7.
They check visual animation, not flight behavior or a joystick command.
Dimensions and hinges do not change. The test session closes after capture.
All 12 livery tests pass. Full tutorial reconstruction also passes.

```powershell
python -m unittest discover -s tests -p test_livery_surfaces.py
```

![Blue elevator surfaces at negative 23° travel in FlightGear.](../../images/lot76/elevator-negative.jpg)
