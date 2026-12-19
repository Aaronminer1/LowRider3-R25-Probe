# Editable R25 hardware source

[build.py](build.py) creates all six probe parts with Python, in millimeters. It builds the solids from primitives and profiles and applies the print rotations. It requires no machine CAD, prior release, STL inputs or network after dependency installation. The optional comparison mode reads the six reference STLs.

The design source and hardware are available under [CERN-OHL-P-2.0](../LICENSE). See [NOTICE](../NOTICE) and the [reuse guide](../LICENSING.md). Commercial use and modification are allowed. This is an experimental prototype.

## Rebuild

Run these commands from the extracted project root with Python 3.14. Use a fresh environment so other projects keep their own versions. The tested packages are pinned in [requirements.txt](requirements.txt).

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r design/requirements.txt
.\.venv\Scripts\python.exe design/build.py --check
.\.venv\Scripts\python.exe design/build.py --output build
```

### macOS or Linux

```sh
python3.14 -m venv .venv
.venv/bin/python -m pip install -r design/requirements.txt
.venv/bin/python design/build.py --check
.venv/bin/python design/build.py --output build
```

The default check tests for one closed solid per part and compares the generated STL bytes with the reference files. It passed on Windows x64 with CPython 3.14. A different platform or meshing library may change triangulation or triangle order. Inspect any differences before using the result.

The export writes six STLs to the chosen directory and overwrites files of the same names there. Use a new output directory for each revision. Slice the resulting files again. Existing 3MFs and simulations remain at the original dimensions.

## Modify a fit

Edit the constants at the top of the script, then export with a separate output folder. For example, changing `BUSHING_POCKET_ALLOWANCE` from `0.0` to `0.10` changes the two modeled pocket diameters from 5.00 to 5.10 mm. This is an example only. Measure a test print first.

| Parameter | Changes |
|---|---|
| `BUSHING_POCKET_ALLOWANCE` | Total diameter allowance for both bushing seats |
| `GUIDE_SOCKET_DIAMETER` | Rod pockets in the fixed bracket |
| `SLIDE_BORE_DIAMETER` | Running lands on the guided slide |
| `SECOND_GUIDE_RELIEF` | Additional sideways freedom per side on the second guide |
| `MOUNT_SLEEVE_BORE` | Clearance for the two crush sleeves |
| `DOOR_THROUGH_DIAMETER` | Opening through which the pin passes when deployed |
| `PARK_POCKET_DIAMETER` | Blind pocket retaining the raised pin |

After changing the geometry, the original byte check should fail for the modified parts. Run a normal export and inspect each changed solid. The parameters control individual features. Changes to pin position, rod spacing or fasteners can require coordinated edits elsewhere. Verify retention, free return, switch travel and cutter clearance on the actual hardware.

If you share a modified design, retain the notices and record your changes and date with the source.
