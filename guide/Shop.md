# LowRider 3 • R25 assembly and checks

[Shopping list](../SOURCING.md) · [Hardware checklist](R25-Hardware.pdf) · [Video](R25-Assembly-Andrew.mp4) · [Bench log](Bench-log.csv)

Use the [interactive guide](Assembly.html), [3D model](Explore.html) and [fit tool](Fit.html) locally after extracting the full ZIP. The colors in the model distinguish parts.

**Experimental • This probe has not been tested on a CNC machine.** Work with the router unplugged, motion disabled and probe input disconnected. Support the pin during assembly and wear eye protection when fitting springs.

## Before you start

- Have calipers, matching drivers and nut tools, a continuity meter and an indicator ready. Check that stock has been cut to length, squared and deburred. Keep chips out of the sleeves.
- Confirm the two M5 centers are 45 mm apart. Measure cutter projection from the lower bolt center to the bit tip. Measure bolt engagement before removing hardware. See the [mount sizing notes](../SOURCING.md#mount).
- Sort the six regular M3 nuts into three for the carrier, one for the traveling nut, one for the side lock and one for the upper stop. Reserve the separate M3 locknut for the adjuster.
- Use the [hardware checklist](R25-Hardware.pdf) and choose the collar before setting the roller position. The [video](Assembly.html) shows assembly order.

## Head hardware

- One straight, conductive, precision-ground steel pin 3 mm diameter × 75 mm **overall**, flat square end, edges free of burrs. Measure the actual shaft at both guides. The 5 mm wide collar sits flush with the upper end. Its width is included in the 75 mm overall length.
- Two nominal 3 ID × 5 OD × 5 mm long sintered bronze sleeve bearings. [Example nominal size](https://www.lowes.com/pd/Unique-Bargains-30pcs-Sleeve-Bearings-3mm-Bore-x-5mm-OD-x-5mm-Length-Self-Lubricating-Sintered-Bronze-Bushings/5022855628). The model uses a **measured installed bore target of 3.040 mm for a 3.000 mm pin**. A nominal 3 mm catalog size does not guarantee this. The 5 mm carrier pockets are nominal CAD geometry. Verify the actual fit after printing. No interference value or adhesive has been validated.
- One 3 mm bore × 7 mm OD × 5 mm wide steel set-screw collar, e.g. [Climax GMC-03-B size reference](https://www.raptorsupplies.com/pd/climax-metal/gmc-03-b). The simulation uses its outside envelope with a flush screw. Confirm set screw length, edge chamfer and runout on the actual part. If the shaft slips, it can fall out. An integral headed pin made to the same outer dimensions would remove this failure mode.
- Keep the [goBILDA red roller switch](https://www.gobilda.com/micro-limit-switch-roller-lever-2-pack/), both M2 × 20 screws with nuts, the M3 × 12 flat-ended side lock and M3 × 20 cross stop with their nuts. A pointed screw can mark the shaft and jam a guide. Use only light pressure for conductive mode.

### Fit the head

1. Keep motion disabled, the router unplugged and the input disconnected. Clean both sleeve seats. Before fitting the door, insert one sleeve from above and the other from below through the enlarged access hole. Both go against shoulders. Faces at the openings are recessed 0.2 mm. Sleeve centers are 30.7 mm apart.
2. Support the carrier and check alignment with the actual pin. Do not force the bearings into undersize plastic. Verify the sleeves stay fixed and the pin slides through both under its own weight with the lock fully backed off. Check again after fastening the carrier. A loose seat or a sticking pin fails this test.
3. Install the side nut and side screw backed clear. Fit the door thin end first, pocket up, flexible catch underneath. Fit the collar flush with the top of the shaft, with a smooth uninterrupted sector toward the roller. Secure per the hardware maker. Mark the shaft at the collar and check for axial slip or rotation. The collar can turn with the pin, so check the entire circumference for snags. Feed the shaft from above through the open door. Fit the cross stop.

## Fixed bracket and spring slide

- Two existing M5 clamp sites on 45 mm centers, two 25 mm long × 10 mm OD spacers, two 8 mm long × 8 mm OD sleeves with M5 clearance, washers and M5 bolts of verified engagement for your carriage.

- Two smooth 4 × 90 mm rods. Four matched flat-ended compression springs, nominal 7/32 × 11/16 inch, about 5.56 × 17.46 mm, from [Harbor Freight 67562](https://www.harborfreight.com/200-piece-assorted-spring-set-67562.html). Two flat separator washers about 4.3 ID × 7 OD × 0.6 mm. Confirm spring ID clears 4 mm along the full stroke. The model assumes 4.34 mm ID. Check the wire ends as well.

- Three 90° countersunk M3 × 16 screws, overall length including head, and three regular M3 nuts to join slide and carrier. Use flush heads. Clearance behind the screw tails is only 0.65 mm.

- One fully threaded M3 × 45, pitch 0.5, two M3 flat washers about 7 OD × 0.5 mm, one M3 prevailing-torque locknut about 4 mm tall and one regular M3 traveling nut. Regular nuts modeled at 5.5 mm across flats and 2.4 thick.

1. Check the bare guides. The bracket has round sleeve holes and the slide has two short bearing surfaces per rod. The secondary bore is relieved along the rod-spacing direction. Verify both rods run parallel and the slide travels freely before adding springs. Remove the rods again. Fit the M5 hardware with the bracket stationary, verifying clamping before the sleeve bottoms out. Keep both bolts snug throughout height adjustment.

2. Seat the three link nuts in the rear hex recesses of Slide. Fit the three countersunk screws from the carrier face. Load the fourth regular nut sideways into the rectangular rear opening for the height screw. Hold it there temporarily as you feed the unit in through the open side of the bracket. Ensure flush seating and no proud screw ends. Check rod passage again.

3. Hold the slide high. With eye protection and the springs restrained, feed the far rod from the top through the slide, a spring, a separator washer and a second spring into the blind bottom socket. Repeat for the near rod. Compress only enough for insertion. Check that neither spring snags in a hole. Seat both cap locating pegs over the rods. The rod sockets have 0.5 mm nominal total end clearance. Keep the cap restrained until the adjuster is installed.

4. Hold the slide low enough to access the rear window, within the actual spring limits. Put a washer under the adjuster head. Insert the screw through the cap and top bridge. Fit the other washer and the M3 locknut under the bridge using the window. Hold the locknut while advancing the screw through it into the traveling nut. Set a small running gap, modeled at 0.15 mm. The keeper must rotate with the screw and the screw must turn freely without clamping the bridge. Check at both ends for binding. Check wrench access during a dry fit without springs. Do not force the spring stack down to gain access.

5. Set equal upper and lower slide gaps near 8 mm. Approach the final setting from the same direction. Measure pin height after reversing direction and after gentle upward contact. Verify no lift, sticking or creep. Check driver access, actual cutter projection, hose, dust shoe, wiring, end switches and carriage travel on the actual machine before any use.

- Each pair shares the travel. With a 0.6 mm separator the nominal installed length of each spring is 11.2 mm at center, 9.2 to 13.2 mm over the central ±4 mm and 7.2 to 15.2 mm over the whole range. **The lower stop may be unreachable if coils go solid first.** Do not compress to solid height. Verify spring load and remaining coil gaps at the intended limits. The kit listing does not establish spring rate, inside diameter or solid height.

## Roller switch and height

| Collar OD | Starting offset from switch slot center |
|---|---|
| 7 mm | 0.10 mm toward the shaft |
| 8 mm | 0.40 mm away from the shaft |

Use these as starting positions. Both collar widths are 5 mm. Check closure and release with a continuity meter.

1. Fit the roller switch with the two M2 screws and the separate dock on the opposite face. Move both M2 screws together and keep the dock centered. Fine-tune by observed click and release. Check that the switch releases completely when the shaft is down and while parked. Do not force the collar past a bottomed-out lever.
2. Turn the M3 adjuster clockwise as viewed from above to raise the slide, counterclockwise to lower it. Nominal travel is 0.50 mm per turn and 0.125 mm per quarter turn. Leave both mounting bolts tight. Confirm the direction with a measurement. With an example 82 mm cutter projection the model gives 5.57 mm clearance at trigger at mid-height. At +8 mm the bit would hit first by 2.43 mm. Check your cutter and recalibrate after each change.

## Parking and conductive bench checks

1. To park, release the side lock, lift about 35 mm by hand, flex the catch down, move the door 8 mm and release. Let the pin settle into its pocket at 32.3 mm of lift. The modeled upper stop is at 37.1 mm. A switch pulse during passage is expected. Verify catch retention and an open input. Check clip and plate clearance on the separate plastic tab and pocket. The locked pin has no deliberate crash travel. Do not use powered probing or rapid moves based on CAD alone.

2. To deploy, support the pin, raise it just clear of the pocket, release the catch and slide the door fully open. Lower the pin under control. Verify that it returns freely with the side lock backed out.
3. For a conductive bench check, lightly lock the pin, clip to clean exposed steel below the carrier away from the bushing travel and connect the other lead to the plate or clean conductive work. Check for an open circuit at rest and closure on contact using a meter with the controller disconnected. Check for unintended continuity through the machine. Keep the jaws clear of the cutter and work. Remove the clip and release the lock before returning to switch mode. Keep the clip and plate on separate insulated parking points.

## Bench checks

Use the [40-trial bench log](Bench-log.csv) with the input disconnected. Zero an indicator at rest and measure pin lift in millimeters. The roller switch operates on Z only.

| State | Expected result at COM and NO |
|---|---|
| Deployed, side lock clear | Open with the pin seated |
| Pin lifted gently | Closes before the cutter could touch the surface |
| Pin released | Reopens and returns freely to the same seat |
| Pin parked | Open after the collar passes the roller, catch retained |
| Redeployed | Open again with no sticking or slip |

1. Record first closure and release for ten hand cycles. Repeat ten times with light side bias toward the roller and ten away. Finally park and redeploy before each of ten more trials.
2. Report each set separately. Subtract the smallest closing lift from the largest for its spread. Record any missed closure, failed return or failure to reopen. A small spread alone cannot establish accuracy.
3. Stop if a bushing moves, the collar witness mark shifts, the pin sticks, the spring coils touch or a switch check fails. Recheck the parked clip and plate for isolation. Confirm clearances and calibrate the actual Z offset against a known reference independently.

[Share measurements with the V1E community](https://github.com/Aaronminer1/LowRider3-R25-Probe/issues/1)

## Probing on wood

[Watch the simulated cycle offline](../START-HERE.html#probing) · [MP4](R25-Probing.mp4) · [Captions](R25-Probing.srt)

The steel pin is free to move, the router is off and the workpiece stays fixed. The example uses a 75 mm pin, a 7 mm collar, a centered slide and an 82 mm cutter projection measured from the lower M5 bolt center.

| Time | What to watch |
|---|---|
| 0:00 | The carriage moves along the gantry with the probe beside the router. |
| 0:08 | The gantry approaches the wood. The side lock is released. |
| 0:17 | The pin rests on the wood. The normally open input is still open. |
| 0:20 | The cutaway shows the collar moving relative to the roller as the housing continues downward. |
| 0:27 | About 2.03 mm of pin lift produces 1.40 mm of modeled roller movement. The switch closes. The bit is 5.57 mm above the surface in this example. |
| 0:36 | As the gantry rises the switch reopens. The pin remains on the surface until the collar seats, then lifts free. |
| 0:44 | The dust shoe is hidden to show the manual lift, latch and parking pocket. The collar can pulse the switch during parking. Verify the final open state. |

This animation stops downward travel at the modeled contact threshold. Timing is illustrative. It excludes controller latency, stopping distance, switch hysteresis, flex, friction and dust. The illustrated clearance is at switch closure only. Do not use it as a stopping allowance, probing speed or tool offset. The pin and cutter are at different locations on the stock.

## What the simulation predicts

[Motion](R25-Motion.mp4) · [Trigger sweep](Sensitivity.csv) · [Alignment sweep](Alignment.csv) · [Height sweep](Travel.csv) · [8 mm collar sweep](collar8-sensitivity.csv) · [8 mm height sweep](shop8travel.csv)

The standard 7 mm collar model uses a 2.4765 mm radius roller moving on an arc and assumes 1.40 mm of switch travel to click. The model predicts 2.027 mm centered pin lift to trigger. With 0.040 mm diametral play the estimated limits including tilt are 1.982 to 2.075 mm. No physical accuracy or repeatability has been established.

Tilt uses the four limiting combinations of the pin center at the two outer support planes, 35.7 mm apart in R25. It assumes a rigid, straight pin moving along its tilted axis and a square collar corner. The range is a sensitivity envelope. Forces may favor one side. The additional 0.20 mm shift in the sweep is for sensitivity testing only. At 0.02, 0.04, 0.06 and 0.08 mm total diametral clearance, the tilt-inclusive ranges are 0.046, 0.092, 0.139 and 0.186 mm. The tighter the fit, the less margin for dust and alignment errors.

The alignment check treats two parallel but offset bores as a separate case. With 0.10 mm offset the tip shifts about 0.119 mm from the lower centerline and about 0.012 mm radial margin remains at the tight edge. This affects conductive side probing even when Z seems consistent. Sleeve angular error, collar chamfer, friction, load, slide play, dust, clip tension and switching hysteresis are unmeasured.

The carrier and door passed external solid overlap checks across 33 height positions and separate sweeps for pin lift, parking, lock motion and sleeve insertion. The parked shank clears the roller by 0.284 mm in the centered model. The vendor switch geometry was supplied as one solid. The simulated lever overlaps that static internal boundary by 2.18 mm³ at 2.2 mm lift. Internal motion is excluded from external checks. Verify real release, travel, collar passage and retention by hand.

Carriage reference adapted from V1 Engineering's [LR3 core](https://www.printables.com/model/204709-lowrider-3-cnc) and [Makita mounts](https://www.printables.com/model/167678-makita-700-series-mount-and-removable-dust-shoe-fo). Modified assembly under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
