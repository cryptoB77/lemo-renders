#!/usr/bin/env python3
"""Set anchors and acting marks for the Cadaver Synod film.

Single source of truth for WHERE things are in each of the seven sets, taken from web/sets.js.
tools/mkstory.py uses this to place cameras and actors. CONTINUITY.md explains the rules these encode.
"""

LX, PX, RX, GZ, TZ, CX, BX = 0.0, 300.0, -300.0, 300.0, -300.0, 600.0, -600.0

# interior shells: (centre x, centre z, half width x, half depth z, ceiling height)
SHELL = {
    "L": (LX, 0.0, 15.0, 10.0, 12.0),
    "P": (PX, 0.0, 5.5, 4.5, 4.6),
    "C": (CX, 0.0, 3.0, 2.5, 3.4),
    "B": (BX, 0.0, 6.0, 4.0, 4.2),
}
EXTERIOR = {"R", "G", "T"}

# Anchors: the things a camera can be pointed at. (x, y, z)
A = {
    # ---- L Lateran hall
    "L.throne":   (LX + 0.0, 1.55, -7.6),    # the corpse's seat
    "L.face":     (LX + 0.0, 2.05, -7.6),    # corpse head height
    "L.dais":     (LX + 0.0, 0.60, -6.5),
    "L.podium":   (LX - 2.5, 1.30, -4.2),    # Stephen prosecutes from camera-LEFT
    "L.deacon":   (LX + 2.2, 1.30, -3.6),    # deacon camera-RIGHT (CONTINUITY section 4)
    "L.benchL":   (LX - 4.3, 1.00, 3.0),
    "L.benchR":   (LX + 4.3, 1.00, 3.0),
    "L.aisle":    (LX + 0.0, 1.30, 1.0),
    "L.door":     (LX + 0.0, 2.40, 9.4),
    "L.ceiling":  (LX - 2.0, 9.80, -2.0),
    "L.pillar":   (LX - 8.5, 5.00, -2.6),
    "L.brazier":  (LX - 3.0, 1.60, -6.0),
    # ---- P papal study
    "P.desk":     (PX + 0.0, 0.95, 0.0),
    "P.deskTop":  (PX + 0.3, 0.92, -0.3),
    "P.chair":    (PX + 0.0, 1.20, 1.9),
    "P.shelf":    (PX - 4.9, 2.10, -0.6),
    "P.window":   (PX + 5.2, 2.70, 0.0),
    "P.mapwall":  (PX + 2.8, 2.60, -4.3),
    "P.banner":   (PX - 1.1, 2.70, -4.3),
    "P.chest":    (PX + 3.4, 0.60, -3.8),
    "P.door":     (PX + 3.2, 1.60, 4.4),
    "P.mark":     (PX - 2.8, 1.30, 1.4),
    # ---- R Rome square
    "R.well":     (RX - 4.2, 1.20, 0.5),
    "R.gate":     (RX + 0.0, 3.60, -11.4),
    "R.centre":   (RX + 0.0, 1.30, 0.0),
    "R.steps":    (RX + 3.6, 1.20, -4.0),
    "R.facade":   (RX + 6.0, 4.00, -6.0),
    # ---- G graveyard
    "G.tomb":     (0.0, 1.30, GZ + 0.0),
    "G.cross":    (0.0, 3.10, GZ + 0.0),
    "G.graves":   (3.4, 0.90, GZ + 6.0),
    "G.lantern":  (-5.4, 2.70, GZ + 7.6),
    "G.wall":     (0.0, 1.60, GZ - 24.0),
    # ---- T Tiber
    "T.post":     (-1.4, 1.00, TZ + 1.3),
    "T.water":    (0.0, 0.10, TZ - 10.0),
    "T.bank":     (0.0, 0.60, TZ + 5.0),
    "T.farbank":  (0.0, 4.00, TZ - 118.0),
    # ---- C cell
    "C.bars":     (CX + 0.0, 1.35, 1.88),
    "C.bench":    (CX - 1.6, 0.60, -1.4),
    "C.floor":    (CX + 0.0, 0.30, -0.4),
    "C.slit":     (CX + 0.0, 2.75, -2.45),
    # ---- B board
    "B.slate":    (BX + 0.0, 2.15, -3.74),
    "B.slateL":   (BX - 2.0, 2.15, -3.74),
    "B.slateR":   (BX + 2.0, 2.15, -3.74),
    "B.tray":     (BX + 0.0, 0.78, -3.60),
    "B.table":    (BX + 0.0, 0.85, 2.2),
    "B.crate":    (BX + 3.0, 0.80, 2.8),
    "B.mug":      (BX + 2.9, 0.88, -3.60),
}

# Acting marks per set: where a standing figure may be placed. Chosen so nothing stands inside
# scenery and (in G) so each has a cleared circle in sets.js.
MARKS = {
    "L": [(LX - 2.5, -4.2), (LX + 2.2, -3.6), (LX - 0.95, 1.6), (LX + 1.05, 0.2),
          (LX - 1.2, 4.6), (LX + 1.3, 5.2), (LX + 0.0, -5.6)],
    "P": [(PX - 2.8, 1.4), (PX + 2.2, 1.2), (PX - 1.0, -2.2), (PX + 1.4, -2.4), (PX + 3.0, 2.6)],
    "R": [(RX + 0.0, 1.0), (RX + 2.6, -0.6), (RX - 1.8, 2.2), (RX + 1.2, 3.4), (RX - 2.8, -1.4)],
    "G": [(-1.2, GZ + 5.2), (2.2, GZ + 5.0), (-3.5, GZ + 11.0), (0.0, GZ + 3.0), (2.6, GZ + 9.0)],
    "T": [(-0.8, TZ + 5.5), (-6.0, TZ + 4.0), (3.0, TZ + 6.2), (1.4, TZ + 9.0)],
    "C": [(CX + 1.2, 0.9), (CX + 0.9, -1.9), (CX - 1.0, 0.4)],
    "B": [(BX - 1.2, -0.2), (BX + 1.6, 0.4), (BX - 2.6, 1.2), (BX + 0.2, -1.4)],
}

# Default camera station per set: the azimuth (degrees, 0 = +z looking toward -z) the lens sits on,
# and the eye height band. Shots vary the azimuth around this so no two neighbours share an angle.
STATION = {
    "L": (0.0, 2.1), "P": (28.0, 1.9), "R": (6.0, 2.2),
    "G": (14.0, 2.0), "T": (10.0, 2.0), "C": (-32.0, 1.75), "B": (24.0, 1.85),
}

# Per camera type: (distance from target, eye height, fov, dolly in over the shot, pedestal)
# Distances respect the framing rule in CONTINUITY.md section 2.
CAM = {
    "wide establishing":   dict(d=11.0, h=2.30, fov=46, push=0.9,  ped=0.0),
    "locked wide":         dict(d=10.0, h=2.20, fov=44, push=0.12, ped=0.0),
    "tracking ms":         dict(d=6.4,  h=1.95, fov=42, push=0.5,  ped=0.0),
    "group ms":            dict(d=7.0,  h=2.00, fov=44, push=0.5,  ped=0.0),
    "two-shot":            dict(d=6.0,  h=1.85, fov=40, push=0.7,  ped=0.0),
    "over-the-shoulder":   dict(d=5.2,  h=1.90, fov=38, push=0.7,  ped=0.0),
    "reveal ms":           dict(d=4.2,  h=1.85, fov=40, push=-2.2, ped=0.0),   # pulls back
    "low-angle ms":        dict(d=5.0,  h=0.70, fov=44, push=0.4,  ped=1.15),  # tilts up
    # fov 44 at the 8 m stand-off the framing rule demands left figures at 22-25%, under the floor,
    # and filled 70% of frame with floor. A longer lens keeps the stand-off and grows the figure.
    "high-angle 35 deg ms":dict(d=7.2,  h=4.10, fov=38, push=-0.8, ped=0.0),
    "mcu":                 dict(d=2.2,  h=1.70, fov=36, push=0.45, ped=0.0),
    "reaction cu":         dict(d=2.4,  h=1.68, fov=34, push=0.10, ped=0.0),   # holds, 1% creep
    "insert close-up":     dict(d=1.5,  h=1.20, fov=34, push=0.28, ped=0.0),
    "board straight-on":   dict(d=5.0,  h=2.00, fov=42, push=0.4,  ped=0.0),
}
