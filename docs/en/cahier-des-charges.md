# SW233 requirements — flight model and instruments

[Français](../cahier-des-charges.md) · [Roadmap](../../ROADMAP.md)

The maintainer and simulator reviewer use these requirements to select and test a change. They supplement the existing project objectives. All tests below take place in simulation.

## REF-233 — Choose the source for the question

| Question | Preferred reference | Check first |
|---|---|---|
| Geometry, travel, limits | Applicable Schweizer manual, type certificate data sheet and supplements | Check model (2-33 or 2-33A), serial number, revision and modifications. The A model has a different rudder. |
| Weight and balance | Latest weighing report and equipment list for the target aircraft | Record datum, arm direction, units, occupants and ballast. Identify assumed loads. |
| Canadian fleet performance | Cadet operating instructions, figures 4-1 to 4-3 | Match speed and sink rate to load and dive brake position. |
| C-FYLP panel | Dated, legible photograph or equipment record for this aircraft | Record units, scale, variometer type and radio installation. A fleet photograph illustrates one possible configuration. |

For each value, record title, edition, page or figure, variant, unit and conditions. Check scans for legibility and completeness. If sources disagree, record both values and their applicability. Keep the target open until the discrepancy is explained.

## What the other simulators contribute

| Family | Conclusion for SW233 |
|---|---|
| Historical FlightGear and Captain Slug FS98 | Two distinct FS98 flight files. The high-visibility panel belongs to the FlightGear model’s lineage. The FlightGear netto reads vertical wind. The yaw string illustrates the response to sideslip. |
| Piper FS2004 v1a/v1c, initial FSX adaptation and RCAC pack | All four distributions share the standard flight file. The FS2004 releases also include a VET launch variant. Compare the string, slip ball and total-energy variometer. The USAFA repaint provides a visual reference only. |
| Piper FSX v2cx and Prepar3D v4 | Configurations specify 190 ft² and a maximum of 4,040 lb. Use documented dimensions and weights for the target aircraft. |
| GrandSkies 614 MSFS 2020, alpha 0.1.143 | The glider package specifies 612 lb empty, 1,080 lb maximum, 219.5 ft², 51 ft span and 952 lb at default loading. Compare the FSG71M radio, 3D yaw string and tandem stations. MSFS 2024 compatibility remains unverified. |
| X-Plane 8.64 v1.02 and XP12 beta | The v8 author identified the airfoil for improvement. XP9–11 conversions were reported. The XP12 listing describes 22:1. ACF files and native polars remain unverified. |

## FDM-233 — Tests before flight-model tuning

1. **Reproduce the baseline.** Use revision `a367856`, JSBSim 1.3.3, 1,000 ft, still air, dive brakes closed, 610 lb empty and 180 lb in the front seat. At a solver input of 45 mph calibrated airspeed, the previous test gave 12.01:1, 333 ft/min sink and −0.94 normalized elevator command. Also log actual deflection and trim position. At 38 mph solo and at 50 mph with 215 lb per seat, the solver found no accepted equilibrium. Retain those failures in the results.

2. **Check the controls.** Calculate the centre of gravity of each load in the manual’s reference frame. At neutral and full travel, compare command, JSBSim angle and 3D angle. Check elevator ±23°, ailerons 38° up and 18° down, rudder ±30° (documented tolerance ±2°). SW233 commands about 20.1° of rudder. Check the upper and lower dive brakes separately, 85° and 75° respectively (±5°).

3. **Plot the polar**, the curve of sink rate against speed. In steady straight flight, sample speeds on both sides of the targets below. Log indicated, calibrated and true airspeed, altitude, weight, centre of gravity, angle of attack, elevator command, glide ratio and sink rate. In still air, also calculate glide ratio from horizontal distance divided by altitude lost. Before testing, set stability criteria, measurement duration and tolerances based on source precision. Flag saturated controls and points without equilibrium.

| Cadet case | Best glide | Minimum sink | Wings-level stall |
|---|---|---|---|
| Solo, 790 lb | 23:1 at 45 mph | 156 ft/min at 38 mph | 34 mph |
| Dual, 1,040 lb | 23:1 at 50 mph | 186 ft/min at 42 mph | 38 mph |
| Dual, 1,080 lb, applicable variant | 23:1 at 52 mph | 192 ft/min at 42 mph | 39 mph |

4. **Isolate dive brakes and stall.** Repeat points at the same speed with brakes closed and then fully open. At 50 mph, figure 4-2 gives 566 ft/min and 7.7:1 with brakes open. Check the table conditions. Measure stall in a separate dynamic sequence. Check centre of gravity and pitching moment before proposing a drag change.

## INS-233 — Tests before changing instruments

- **Bench.** Compare injected value, FlightGear property and photographed indication. Check airspeed at 34, 38, 45 and 50 mph, including conversion from knots. At fixed altitude, vary the altimeter setting. Cross north on the compass in both directions. Apply zero, positive and negative steps to the vertical indicator. Record units, sign and response time.

- **Simulated flight.** Repeat the JSBSim glides in FlightGear. Compare altitude loss per minute with the vertical speed indicator (VSI). To identify total-energy response, compare a speed change in still air with steady flight in rising air. An ideal netto reads about zero in still air while the glider descends. If a yaw string is fitted, check centring, direction in left and right slips and low-speed response. For a missing instrument, record its absence and define the acceptance test before adding it.

## REV-233 — Decision criterion

For each test, archive the commit, versions, conditions, commands or scenario, raw log, relevant screenshot, source, target, measurement and difference. Classify each result as reproduced, divergent or undetermined. A solver failure leaves actual performance undetermined. Defer an affected change if its reference or measurement is missing. For each justified correction, change one cause at a time and repeat the same tests.

## References

- [Schweizer — SGS 2-33 / 2-33A, manual and type certificate data sheet](https://flsc.org/wordpress/wp-content/uploads/2023/01/POH_Schweizer_2-33.pdf)
- [Cadets — A-CR-CCP-402/MB-001, §1.12, fig. 1-3, 4-1, 4-2, 4-3](https://www.bc-aircadetleague.com/wp-content/uploads/2017/06/403-manual-en-acgp-2-33-aois-2017.pdf)
- [FGAddon r22056](https://svn.code.sf.net/p/flightgear/fgaddon/!svn/bc/22056/trunk/Aircraft/sgs233/) · [FS98](https://simviation.com/fsgliders_4.htm) · [Piper](https://www.fsglider.de/p_sg4_e.htm) · [GrandSkies 614](https://drive.google.com/file/d/1JLHXxfJIGtpR_dHtWKgDRJFJXV37y326/view)
- [XP8](https://forums.x-plane.org/profile/7106-lance/content/?type=downloads_file) · [XP12](https://forums.x-plane.org/files/file/98645-schweizer-2-33a-beta/)
