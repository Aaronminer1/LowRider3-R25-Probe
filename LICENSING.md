# R25 reuse and commercial sales

**You can modify, manufacture, share and sell the R25 probe, including your own versions, without asking the project author for permission.** The hardware licence is permissive. You can charge for parts, kits, assemblies or the design files. There is no royalty to the project and no requirement to publish your modified design.

## What each licence covers

| Material | Terms |
|---|---|
| Original R25 hardware, the six STL models, the R25 geometry in both 3MFs and the editable design under `design/` | [CERN Open Hardware Licence v2 – Permissive](LICENSE) (CERN-OHL-P-2.0). See the [hardware notice](NOTICE). |
| Original project documentation, tables, captions, checklist and guide software outside the hardware source | [MIT](LICENSES/MIT.txt). Retain the copyright and permission notice when redistributing copies or substantial portions. |
| Reference geometry, visualizations and animations incorporating the V1 Engineering machine | Separate [third-party terms](THIRD_PARTY.md). The attributed assembly illustrations use [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). They are excluded from the commercial hardware licence. |
| External libraries, slicer profiles, trademarks and linked supplier materials | Their respective owners’ terms apply. This project grants no additional rights to those items. |

## Selling printed probes

1. Give recipients access to applicable notices. A simple option is to include [NOTICE](NOTICE) with the product, or provide a working link to it and any applicable notices for your version. Include the licence with the files.
2. If you share design files, keep the applicable notices. For modified source, add the date and a short description of the changes. If you distribute the source on different terms, include a copy of the original hardware licence as required by section 3.4.
3. For a store listing, use photos of your print or render your own version from the standalone probe files. The machine-based videos, GIFs, stills and bundled reference scene have separate restrictions. You do not need them to make or sell the probe.

The [hardware-only ZIP](https://github.com/Aaronminer1/LowRider3-R25-Probe/releases/download/r25/R25-Open-Hardware.zip) includes editable source, six STLs, the geometry-only 3MF and the licence and notice files. It excludes the reference machine, animations, external software and printer-specific project.

## Scope and provenance

The standalone design builds the bracket, cap, slide, carrier, door and storage dock from dimensions and geometric primitives. It does not read, extract or convert V1 Engineering or switch vendor meshes. The word “V1” in the dock filename identifies the compatible touch plate. A byte comparison of all six default generated STLs with the distribution files is available through the [rebuild instructions](design/README.md).

These grants apply to the rights held by the project contributors. The full licence texts govern. No warranty or safety certification is provided.
