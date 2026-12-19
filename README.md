# LowRider 3 • R25 adjustable probe

> [!WARNING]
> **Experimental • Feedback welcome from the V1E community**
>
> **This probe has not been tested on a CNC machine.** The video is an assembly animation. Fit, switch repeatability and clearance during machine travel still need to be verified.
>
> I’d love to hear what you’d change, especially around the mount, pin return and storage latch. Please leave a comment **[on YouTube](https://youtu.be/L1S26BigpKM)** or **[in the GitHub feedback thread](https://github.com/Aaronminer1/LowRider3-R25-Probe/issues/1)**. Photos and measurements from your build are welcome, too.

A six-piece printable accessory for the V1 Engineering LowRider 3. Two bushings guide a 3 mm steel pin. Lifting the pin trips a roller switch for Z touch-off. A sliding door holds the pin up for storage. A spring-loaded slide adjusts height while the two carriage bolts stay tight.

**[Watch the assembly on YouTube](https://youtu.be/L1S26BigpKM)** · **[Download the R25 build](https://github.com/Aaronminer1/LowRider3-R25-Probe/archive/refs/heads/main.zip)** · **[Parts and shopping links](SOURCING.md)** · **[Assembly instructions](guide/Shop.md)**

[![Watch the R25 probe assembly animation on YouTube](guide/R25-Assembly.jpg)](https://youtu.be/L1S26BigpKM)

[Download the video for offline viewing](https://github.com/Aaronminer1/LowRider3-R25-Probe/releases/download/r25/R25-Assembly-Andrew.mp4) · [English captions](guide/R25-Assembly-Andrew.srt)

The model uses the LR3 carriage and Makita mount as its reference. Check other mount and dust shoe configurations individually.

## Start at the bench

1. Measure the existing clamp points and bolt lengths. The bracket uses two M5 locations on 45 mm centers. Read the [mount notes](SOURCING.md#mount) before buying bolts.
2. Use the [hardware checklist](guide/R25-Hardware.pdf) and [shopping guide](SOURCING.md). The [shopping CSV](guide/Shopping.csv) includes quantities and supplier URLs. Choose one collar configuration and the matching switch position.
3. Pick one print option below. Print one each of Bracket, Slide, Cap, Carrier, Door and V1-Separate-Dock.
4. Extract the ZIP and open **guide/Assembly.html** in a browser for the narrated chapter guide. Keep the guide folder together. **guide/Explore.html** opens the 3D assembly and **guide/Fit.html** estimates the effect of measured pin and bushing dimensions for the 7 mm collar. The HTML tools run locally.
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

## References

[LowRider 3 instructions](https://docs.v1e.com/lowrider/lowrider3/) · [Model attribution and third-party notices](THIRD_PARTY.md) · [Hardware CSV](guide/R25-Hardware.csv) · [Andrew Neural captions](guide/R25-Assembly-Andrew.srt)

The assembly adapts V1 Engineering's [LR3 core](https://www.printables.com/model/204709-lowrider-3-cnc) and [Makita mount](https://www.printables.com/model/167678-makita-700-series-mount-and-removable-dust-shoe-fo) reference geometry under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). This is an independent accessory project.
