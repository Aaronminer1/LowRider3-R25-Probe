# LowRider 3 • R25 adjustable probe

> [!WARNING]
> **Experimental • Feedback welcome from the V1E community**
>
> **This probe has not been tested on a CNC machine.** Both videos are animations. Fit, switch repeatability and clearance during machine travel still need to be verified.
>
> I’d love to hear what you’d change, especially around the mount, pin return and storage latch. Please leave a comment **[on YouTube](https://youtu.be/L1S26BigpKM)** or **[in the GitHub feedback thread](https://github.com/Aaronminer1/LowRider3-R25-Probe/issues/1)**. Photos and measurements from your build are welcome, too.

A six-piece printable accessory for the V1 Engineering LowRider 3. Two bushings guide a 3 mm steel pin. Lifting the pin trips a roller switch for Z touch-off. A sliding door holds the pin up for storage. A spring-loaded slide adjusts height while the two carriage bolts stay tight.

**Open hardware • Commercial use welcome.** Make, modify, share and sell the R25 probe without asking permission. The original hardware is licensed under [CERN-OHL-P-2.0](LICENSE). Give buyers access to the [notices](NOTICE). The V1E-based visuals have separate terms.

**[Hardware-only ZIP for makers and sellers](https://github.com/Aaronminer1/LowRider3-R25-Probe/releases/download/r25/R25-Open-Hardware.zip)** · [Editable source and build instructions](design/README.md) · [Reuse and sales guide](LICENSING.md)

**[Download the complete R25 ZIP](https://github.com/Aaronminer1/LowRider3-R25-Probe/archive/refs/heads/main.zip)** · **[Probing simulation](https://github.com/Aaronminer1/LowRider3-R25-Probe/releases/download/r25/R25-Probing.mp4)** · **[Parts and shopping links](SOURCING.md)** · **[Assembly instructions](guide/Shop.md)**

**After downloading, extract the ZIP and open `START-HERE.html` in a browser.** The assembly instructions, shopping list, captioned video, 3D model and fit calculator work offline. Shopping links and community feedback require internet access.

## Watch the pin touch a workpiece

[![Simulated LowRider 3 Z probing on wood, with a close-up of the roller switch and pin collar](guide/R25-Probing.gif)](https://github.com/Aaronminer1/LowRider3-R25-Probe/releases/download/r25/R25-Probing.mp4)

**[Full 54-second narrated MP4](https://github.com/Aaronminer1/LowRider3-R25-Probe/releases/download/r25/R25-Probing.mp4)** · [English captions](guide/R25-Probing.srt) · [Model assumptions](guide/Shop.md#probing-on-wood)

The preview runs at 3× speed. In the full video, watch the pin stop on the wood at 0:17. The housing keeps descending until the collar trips the switch at 0:27. The gantry retracts at 0:36. At 0:44 the cutaway shows how to park the pin by hand.

With the example 82 mm cutter projection, the bit sits 7.60 mm above the surface at first contact. After 2.03 mm of relative pin lift, the model shows 5.57 mm of clearance at switch closure. Actual stopping travel is unknown.

## Assemble the probe

[![Watch the R25 probe assembly animation on YouTube](guide/R25-Assembly.jpg)](https://youtu.be/L1S26BigpKM)

[Assembly on YouTube](https://youtu.be/L1S26BigpKM) · [Download the assembly video](https://github.com/Aaronminer1/LowRider3-R25-Probe/releases/download/r25/R25-Assembly-Andrew.mp4) · [English captions](guide/R25-Assembly-Andrew.srt) · [Printable checklist](guide/R25-Hardware.pdf)

## Check fit before buying parts

The model uses the LR3 carriage and Makita mount as its reference. Check other mount and dust shoe configurations individually. The roller switch senses **Z only**. The separate conductive mode is for manual bench checks.

| Check | What matters |
|---|---|
| Carriage | Two existing M5 locations on 45 mm centers. Measure for the replacement bolts. The 65 mm listing is an example. |
| Pin and guides | One 3 × 75 mm pin, two 4 × 90 mm rods. Some listings supply longer stock. Arrange for cutting and deburring before ordering. |
| Collar and switch | Both collar options are **5 mm wide**. With 7 mm OD, start 0.10 mm toward the pin from slot center. With 8 mm OD, start 0.40 mm away. Fine-tune by hand. |
| Spring stack | Four matching compression springs, two per guide rod. Verify bore and coil gaps. The separator needs a 4.3 mm bore and 7 mm OD. See [washer alternatives](SOURCING.md#slide-and-springs). |

## Start at the bench

1. Read the [mount notes](SOURCING.md#mount). Unplug the router, disable motion and disconnect the probe input before assembly.
2. Use the [hardware checklist](guide/R25-Hardware.pdf) and [shopping guide](SOURCING.md). The [shopping CSV](guide/Shopping.csv) includes quantities and supplier URLs. Choose one collar configuration and the matching switch position.
3. Pick one print option below. Print one each of Bracket, Slide, Cap, Carrier, Door and V1-Separate-Dock.
4. In the offline guide, use **Assembly video** to step through the build. **3D model** shows the slide and storage positions. **Fit calculator** estimates how pin and sleeve dimensions affect the trigger point.
5. Follow the [assembly steps](guide/Shop.md). Fit the springs before the switch and dock. Check free return, collar retention, switch closure and release, the parking catch and actual tool clearance. Record repeated measurements in the [bench log](guide/Bench-log.csv).

## Print one complete set

| File | Use |
|---|---|
| [Bambu Studio project](print/R25-P2S-Red.3mf) | Single P2S plate, red PLA, 0.4 mm nozzle, 0.12 mm layers, five walls and 40% gyroid. Supports and brim disabled. |
| [Geometry-only 3MF](print/R25-Complete.3mf) | Same six parts together for another slicer or profile. |
| [Individual STLs](print/STL) | Reprint one part at a time. Units are millimeters. |

The original slice estimate was about 64.5 g and 4 h 58 min. Confirm the printer, nozzle, material, bed and first layer in your slicer. Inspect the horizontal bores, bridges and door catch. Clear any debris before fitting hardware.

## Use and storage

- **Z touch-off** • Back out the side lock. The pin must slide freely. Adjust height at the M3 × 0.5 top screw. One quarter turn changes nominal height by 0.125 mm. Verify the actual trigger point with the installed cutter.
- **Conductive contact** • For hand testing on conductive work, gently secure the pin with the flat-ended side screw. Use the clip on the pin and the other lead on the conductive surface. A rigid pin has no designed crash travel. The roller switch senses upward motion only.
- **Storage** • Unlock and raise the pin, close the door and verify that the catch engages. Keep the clip and pad isolated on the dock. Check that the normally open probe circuit stays open when parked.

Unplug the router, disable motion and disconnect the probe input for assembly and meter checks. Confirm the controller sees the intended state before any powered use. A disconnected normally open lead can look like an idle probe. Check the entire signal path and clearance to the bit, travel limits, end switches, hose and wiring. The [motion study](guide/R25-Motion.mp4) illustrates the design. It cannot establish the clearance or accuracy of your machine.

## Design and references

The probe was designed with AI assistance. AI generated both animations and their Andrew Neural narration. The measurements in the simulation files are model outputs. Use the blank bench log to record physical results.

[LowRider 3 instructions](https://docs.v1e.com/lowrider/lowrider3/) · [Model attribution and third-party notices](THIRD_PARTY.md) · [Hardware CSV](guide/R25-Hardware.csv) · [Andrew Neural captions](guide/R25-Assembly-Andrew.srt)

The machine illustrations adapt V1 Engineering's [LR3 core](https://www.printables.com/model/204709-lowrider-3-cnc) and [Makita mount](https://www.printables.com/model/167678-makita-700-series-mount-and-removable-dust-shoe-fo) reference geometry under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The [six printable probe parts](print/STL) are built independently. Original guide code and documentation are available under [MIT](LICENSES/MIT.txt). This is an independent accessory project.
