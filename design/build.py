# SPDX-License-Identifier: CERN-OHL-P-2.0
# Copyright (c) 2026 Aaronminer1 and R25 contributors
"""Rebuild the six independent R25 prints in millimeters.

Axes follow the design model. Y is up the probe, Z is depth.
No CAD files, reference meshes, slicer or network access are needed.
See the accompanying NOTICE and LICENSE. Bench prototype, no warranty.
"""

import argparse
import math as m
from pathlib import Path

import trimesh as tr
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union as union

# Centers and radii in mm. Change one fit at a time, then check the assembly.
PIN_X, PIN_Z = -12.0, 10.0
SWITCH_X = 7.1513
SWITCH_ROWS = (-70.8293, -61.3043)
BUSHING_OD = 5.0
BUSHING_POCKET_ALLOWANCE = 0.0  # diametral
GUIDE_SOCKET_DIAMETER = 4.16
SLIDE_BORE_DIAMETER = 4.22
SECOND_GUIDE_RELIEF = 0.34  # extra clearance each side, X only
MOUNT_SLEEVE_BORE = 8.30
DOOR_THROUGH_DIAMETER = 4.9
PARK_POCKET_DIAMETER = 3.9
LINK_HOLES = ((-11, -10.8), (-11.65, -41), (-23.7, -29.7))
ADJUSTER_X = -18.0
GUIDE_Z = -6.45
ROD_CENTERS = (-30.0, -4.85)


def ext(p, z, d):
    return tr.creation.extrude_polygon(p, d, engine="earcut").apply_translation(
        [0, 0, z]
    )


def fuse(*tools):
    return tr.boolean.union(tools, engine="manifold")


def cut(o, *tools):
    return tr.boolean.difference([o, *tools], engine="manifold")


def by(x, y, z, r, h):
    return (
        tr.creation.cylinder(r, h, sections=96)
        .apply_transform(tr.transformations.rotation_matrix(-m.pi / 2, [1, 0, 0]))
        .apply_translation([x, y + h / 2, z])
    )


def hole_z(x, y, r, z, h):
    return ext(Point(0, 0).buffer(r, quad_segs=32), z, h).apply_translation([x, y, 0])


def rib(a, b, r):
    return LineString([a, b]).buffer(r)


def blk(x, y, z, a, b, c):
    return ext(box(x, y, a, b), z, c - z)


def cross(x, y, z, r, h):
    return (
        tr.creation.cylinder(r, h, sections=96)
        .apply_transform(tr.transformations.rotation_matrix(m.pi / 2, [0, 1, 0]))
        .apply_translation([x + h / 2, y, z])
    )


def prismZ(x, y, z, af, h):
    return (
        tr.creation.cylinder(radius=af / m.sqrt(3), height=h, sections=6)
        .apply_transform(tr.transformations.rotation_matrix(m.pi / 6, [0, 0, 1]))
        .apply_translation([x, y, z + h / 2])
    )


def make_carrier():
    """Switch mount, lock nut slot, retaining ears and two bushing seats."""
    web = ext(
        union(
            [
                rib((-33, 0), (-33, -45), 4),
                rib((-33, -1), (-12, -55), 4.6),
                rib((-33, -45), (-12, -45), 5),
                rib((-12, -44), (-12, -94), 5.5),
                rib((-12, -76), (10, -66), 5.5),
                rib((-12, -53), (9, -63), 4.5),
            ]
        ),
        0,
        4.6,
    )
    pad = ext(box(-1, -73, 12, -60).buffer(2), 0, PIN_Z - 3.21945)
    # Y slide for the head. Outboard wall kept low below the fork.
    g1 = fuse(
        blk(-18, -109, 0, -7.9, -66, 16),
        blk(-18, -67, 0, -9.1, -61, 16),
        blk(-20, -108.95, 0, -4, -96, 18),
    )
    # Flat-backed extension between switch and ears. Shoulder supports an M3 cross bolt.
    tower = fuse(
        blk(-17.5, -50, 0, -6.5, -19, 4.6),
        blk(-20.5, -25, 0, -3.5, -17, 4.6),
        blk(-20.5, -25, 0, -16.6, -17, 15),
        blk(-7.4, -25, 0, -3.5, -17, 15),
    )
    tower = cut(tower, cross(-22, -21, 10, 1.72, 22))
    # Build the blank before cropping the mounting side for the slide.

    boss = cut(
        blk(-37.725, -60, 0, -29.575, 20, 17),
        ext(
            Polygon([(-40, 14.95), (-37.73, 14.95), (-33, 19.68), (-40, 19.68)]),
            -24,
            88,
        ).apply_transform(tr.transformations.rotation_matrix(m.pi / 2, [1, 0, 0])),
    )
    carrier = fuse(web, boss, pad, g1, tower)
    for cy in [0, -45]:
        carrier = cut(
            carrier,
            cross(-40, cy - 8.25, 10, 4.18, 14),
            cross(-40, cy + 8.25, 10, 4.18, 14),
            blk(-40, cy - 8.25, 5.82, -26, cy + 8.25, 14.18),
        )
    carrier = cut(
        carrier, by(-33.65, 7, 10, 1.72, 16), blk(-37.05, 14.5, 7.1, -27, 17.25, 12.9)
    )
    for y in SWITCH_ROWS:
        x = SWITCH_X
        carrier = cut(carrier, ext(rib((x - 1, y), (x + 1, y), 1.17), -1, 10))
    carrier = cut(
        carrier,
        by(PIN_X, -111, PIN_Z, 1.78, 54),
        blk(-24, -104.3, 5.7, 3, -100.7, 15.9),
        blk(-5.25, -111, 0, -2, -107.0, 17),
        blk(-16.5, -111, 11.9, -13.5, -106.9, 16.25),
    )
    ear = ext(rib((-42.3, 20.5), (-33.65, 19.9), 4.1), 0, 6)
    carrier = fuse(carrier, ear)
    # Straight shank clamp. Nut load from the front. Screw contacts the nail at y=-85.
    CY = -85
    carrier = fuse(carrier, blk(-9.4, CY - 5, 0, 0.7, CY + 5, 16))
    carrier = cut(
        carrier,
        cross(-12, CY, 10, 1.75, 15),
        blk(-6.5, CY - 3.02, 6.45, -3.8, CY + 3.02, 18),
    )
    carrier = cut(carrier, blk(-60, -75, -1, -24.3, 40, 24))
    carrier = fuse(
        carrier,
        blk(-24.4, -48, 0, -6, -7, 4.6),
        blk(-24.4, -9, 0, -13, 21, 4.6),
        ext(rib((-42.3, 20.5), (-16, 20.5), 4.1), 0, 6),
        ext(rib((-23.7, -29.7), (-20, -28), 4.15), 0, 4.6),
    )
    carrier = cut(carrier, blk(-55, -5, -1, 0, 35, 25))
    # Countersinks for the three M3 links to the slide.
    for x, y in LINK_HOLES:
        tap = hole_z(x, y, 1.7, -13, 19)
        cone = (
            tr.creation.cone(3.3, 3.3, sections=64)
            .apply_transform(tr.transformations.rotation_matrix(m.pi, [1, 0, 0]))
            .apply_translation([x, y, 4.6])
        )
        carrier = cut(carrier, tap, cone)
    # Both pockets are accessible from their respective ends before inserting door.
    carrier = cut(carrier, blk(-19, -64.6, 5, -7, -60, 17))
    carrier = fuse(carrier, blk(-11, -70, 5, -8.1, -64.6, 16))
    seat = (BUSHING_OD + BUSHING_POCKET_ALLOWANCE) / 2
    carrier = cut(
        carrier,
        by(PIN_X, -101, PIN_Z, 1.78, 38),
        by(PIN_X, -69.8, PIN_Z, seat, 6),
        by(PIN_X, -101.2, PIN_Z, seat, 5.7),
        by(PIN_X, -110, PIN_Z, 2.7, 6),
    )

    return carrier


def make_door():
    """Retaining tongue, open passage and blind parking pocket."""
    flat = blk(-29, -104.3, 6, -3.5, -101.3, 15.6)
    flat = cut(
        flat,
        by(-12, -106, PIN_Z, DOOR_THROUGH_DIAMETER / 2, 8),
        by(-20, -102.3, PIN_Z, 1.45, 3),
    )
    knob = blk(-4, -110.8, 6, 0, -99.6, 15.6)
    # 1.35 mm spring web, relief radius at root. Flat load faces on the hook.
    p = (
        box(-29, -110.8, -1, -109.45)
        .union(box(-24, -110, -22, -107.7))
        .union(box(-29, -112.35, -25.5, -110))
    )
    p = p.union(
        box(-6, -110.8, -2, -107.45).difference(
            Point(-6, -107.45).buffer(2, quad_segs=16)
        )
    )
    tongue = ext(p, 12.5, 3.1)
    door = fuse(flat, knob, tongue)
    # Flat end has to fit in the parking pocket
    door = cut(door, by(-20, -102.3, PIN_Z, PARK_POCKET_DIAMETER / 2, 3))

    return door


def make_dock():
    """Separate insulating clip tab and plate rails."""
    # Backing face at Z=0. The top posts remain completely separate.
    profile = union(
        [
            box(4.7, -75.2, 42.8, -60).buffer(1.7),
            box(25.5, -74.9, 42.5, -46).buffer(2),
            box(11.9, -65, 18.1, -40.5).buffer(1.9),
        ]
    )
    dock = ext(profile, -4.5, 4.5)

    # Open pocket, 16.2 mm clear. Chamfered rails above the 1.05 mm sheet gap.
    def lip(points):
        return ext(Polygon(points), 53, 23).apply_transform(
            tr.transformations.rotation_matrix(m.pi / 2, [1, 0, 0])
        )

    dock = fuse(
        dock,
        blk(23.55, -76.55, -7.9, 44.45, -73, -4.2),
        lip(
            [
                (23.6, -4.3),
                (25.9, -4.3),
                (25.9, -5.55),
                (26.25, -5.55),
                (28.15, -7.45),
                (28.15, -7.9),
                (23.6, -7.9),
            ]
        ),
        lip(
            [
                (44.4, -4.3),
                (42.1, -4.3),
                (42.1, -5.55),
                (41.75, -5.55),
                (39.85, -7.45),
                (39.85, -7.9),
                (44.4, -7.9),
            ]
        ),
    )
    dock = cut(
        dock, *[blk(10.7, y, -5, 19.3, y + 0.65, -4.08) for y in (-43.6, -42.2, -40.8)]
    )
    dock = cut(dock, blk(22, -51.9, -6, 25, -48.4, 1), blk(43, -51.9, -6, 46, -48.4, 1))
    dock = cut(
        dock,
        *[
            ext(rib((SWITCH_X - 1, y), (SWITCH_X + 1, y), 1.18), -6, 8)
            for y in SWITCH_ROWS
        ],
    )

    return dock


def make_mount():
    """Fixed bracket, crush sleeve seats and guide cap."""
    bevel = ext(
        Polygon([(-40, 14.95), (-37.73, 14.95), (-33, 19.68), (-40, 19.68)]), -12, 70
    ).apply_transform(tr.transformations.rotation_matrix(m.pi / 2, [1, 0, 0]))
    # Solid fixed cheeks and flat spine. Through sleeves have round holes.
    cheek = cut(blk(-37.725, -53, -14.8, -29.575, 7, 17), bevel)
    for yy in (0, -45):
        cheek = cut(cheek, cross(-40, yy, 10, MOUNT_SLEEVE_BORE / 2, 12))
    base = fuse(
        cheek,
        blk(-37.72, -84, -14.8, -0.7, 10, -12.15),
        blk(-37.72, 2, -14.8, -0.7, 10, -2.2),
        blk(-37.72, -84, -14.8, -0.7, -69, -2.2),
    )
    # Open the inside of the fixed spine leaving a side column and head and foot bridges.
    base = cut(base, blk(-34.75, -54, -12.15, -28.8, 2, -1.2))
    base = cut(
        base,
        blk(-40, -75, -12.15, -34.75, -53, -1.2),
        blk(-25.25, -12.8, -16, -10.75, 2, -11.6),
    )
    # Ramp the overhanging M5 cheek for printing on the rear face.
    ramp = ext(
        Polygon([(-34.75, -1.2), (-29, -1.2), (-29, 4.55)]), -2, 56
    ).apply_transform(tr.transformations.rotation_matrix(m.pi / 2, [1, 0, 0]))
    base = cut(base, ramp)
    base = fuse(base, blk(-23, -70, -13, -13, -54, -2.2))
    # Guide rods are supported at both ends with a blind lower shoulder.
    base = cut(
        base,
        *[by(x, -80.5, GUIDE_Z, GUIDE_SOCKET_DIAMETER / 2, 93) for x in ROD_CENTERS],
        by(ADJUSTER_X, 0, GUIDE_Z, 1.72, 12),
    )
    cap = cut(
        blk(-34.25, 10, -11.35, -0.9, 13, -1.75), by(ADJUSTER_X, 9, GUIDE_Z, 1.72, 6)
    )
    # Index the cap by two locating nubs in matching recesses
    for x in [-24, -12]:
        cap = fuse(cap, by(x, 8.8, GUIDE_Z, 1.6, 1.6))
        base = cut(base, by(x, 8.5, GUIDE_Z, 1.82, 3))

    return base, cap


def make_slide():
    """Guide lands, traveling nut pocket and rear hex traps."""
    # Floating-in-X secondary guide. Two short lands per side separated by a relieved section.
    shoe = blk(-34, -46, -11, -0.7, -6, 0)
    shoe = cut(shoe, blk(-36, -48, -2, -27, -3, 2))

    def bore(x, y, r, h, extra):
        if not extra:
            return by(x, y, GUIDE_Z, r, h)
        return fuse(
            by(x - extra, y, GUIDE_Z, r, h),
            by(x + extra, y, GUIDE_Z, r, h),
            blk(x - extra, y, GUIDE_Z - r, x + extra, y + h, GUIDE_Z + r),
        )

    for k, x in enumerate(ROD_CENTERS):
        shoe = cut(
            shoe,
            bore(x, -47, SLIDE_BORE_DIAMETER / 2, 43, SECOND_GUIDE_RELIEF * k),
            bore(x, -39, 2.55, 26, SECOND_GUIDE_RELIEF * k),
        )
    # Relief below rotating keeper, captive nut loaded through the rear
    shoe = cut(
        shoe,
        blk(-21.65, -13, -12, -14.35, -4, -1.8),
        by(ADJUSTER_X, -48, GUIDE_Z, 1.95, 44),
        blk(-21, -18.25, -12, -15, -15.65, -3),
    )
    for x, y in LINK_HOLES:
        tap = hole_z(x, y, 1.7, -13, 19)
        shoe = cut(shoe, tap, prismZ(x, y, -12, 5.75, 3.7))

    return shoe


def build():
    bracket, cap = make_mount()
    # X-axis rotations put the flat faces on the plate.
    return {
        "Bracket": (bracket, 0),
        "Slide": (make_slide(), 90),
        "Cap": (cap, -90),
        "Carrier": (make_carrier(), 0),
        "Door": (make_door(), 180),
        "V1-Separate-Dock": (make_dock(), 180),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("build"))
    parser.add_argument(
        "--check",
        action="store_true",
        help="Compare the default solids with the released STLs",
    )
    options = parser.parse_args()
    results = {}
    for name, (part, rotation) in build().items():
        if not part.is_volume or part.body_count != 1:
            raise ValueError(f"Invalid solid for {name}")
        part.apply_transform(
            tr.transformations.rotation_matrix(m.radians(rotation), [1, 0, 0])
        )
        part.apply_translation(-part.bounds[0])
        results[name] = part.export(file_type="stl")
        if options.check:
            ref = (
                Path(__file__).resolve().parent.parent
                / "print"
                / "STL"
                / (name + ".stl")
            )
            if ref.read_bytes() != results[name]:
                raise ValueError(
                    f"{name} differs from the release. Check your parameters and package versions."
                )
        print(name, "x".join(f"{a:.3f}" for a in part.extents), "mm")
    if not options.check:
        options.output.mkdir(parents=True, exist_ok=True)
        for name, buf in results.items():
            (options.output / (name + ".stl")).write_bytes(buf)


if __name__ == "__main__":
    main()
