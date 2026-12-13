"""How does a piston turn a shaft?"""
from math import asin, cos, degrees, sin, sqrt

from layout import DetailInk, mesh, ref


_BLOCK = "models/bottom-end-block"
_CRANK = "models/bottom-end-crank"
_RINGS = "models/bottom-end-piston"
_JOINT = "models/piston-cutaway"

CRANK_Z = -251
_MAINS = (-192, -96, 0, 96, 192)
CYLINDERS = (-144, -48, 48, 144)
_PIN_Z = 23
_EYE_SPACING = 165.1
_THROW = 44.5
# Shared with the crank model. The outside cylinders are up and toward the viewer.
_THROW_Y = -0.8 * _THROW
_THROW_Z = 0.6 * _THROW

_SECTION = [
    mesh(_BLOCK, "section_body"),
    mesh(_BLOCK, "section_deck"),
    mesh(_BLOCK, "section_face"),
]
_LINED_CAP = ("main_cap", "main_lower_shell")


def stationary_block():
    return [ref("Engine block")] + [
        mesh(_CRANK, part, at=(x, 0, CRANK_Z))
        for x in _MAINS
        for part in (*_LINED_CAP, "main_fasteners")
    ]


def _throw_pose(x, turn):
    sign = 1 if abs(x) == 144 else -1
    y = _THROW_Y * cos(turn) - _THROW_Z * sin(turn)
    z = _THROW_Y * sin(turn) + _THROW_Z * cos(turn)
    return (x, sign * y, CRANK_Z + sign * z)


def piston_and_rod(x, turn=0):
    journal = _throw_pose(x, turn)
    rise = sqrt(_EYE_SPACING ** 2 - journal[1] ** 2)
    piston = (x, 0, journal[2] + rise - _PIN_Z)
    angle = degrees(asin(journal[1] / _EYE_SPACING))
    rotation = (0, angle, -90)
    # Rotating the rod about its wrist pin preserves that pin's centre in the piston.
    rod = (x, _PIN_Z * journal[1] / _EYE_SPACING,
           piston[2] + _PIN_Z * (1 - rise / _EYE_SPACING))
    return [
        ref("Piston with all its rings", at=piston),
        mesh(_JOINT, "pin", at=piston, rot=(0, 0, -90)),
        mesh(_JOINT, "rod", at=rod, rot=rotation),
        *(mesh(_RINGS, name, at=journal, rot=rotation)
          for name in ("rod_upper_shell", "rod_cap", "rod_lower_shell", "rod_fasteners")),
    ]


ITEMS = {
    "Sealing ring": [mesh(_RINGS, "loose_compression_ring", rot=(0, 0, 38))],
    "Piston": [mesh(_JOINT, "piston", rot=(0, 0, -90))],
    "Lined bearing cap": [mesh(_CRANK, part) for part in _LINED_CAP],
    "Engine block": _SECTION + [mesh(_CRANK, "main_upper_shell", at=(x, 0, CRANK_Z)) for x in _MAINS],
    "Crankshaft": [
        mesh(_CRANK, "main_journals"),
        mesh(_CRANK, "rod_journals"),
        mesh(_CRANK, "crank_cheeks"),
        mesh(_CRANK, "crank_nose"),
        mesh(_CRANK, "crank_key"),
        mesh(_CRANK, "crank_flange"),
    ],
    "Piston pivot pin": [mesh(_JOINT, "pin", rot=(0, 0, -90))],
    "Connecting rod": [
        mesh(_JOINT, "rod", rot=(0, 0, -90)),
        *(mesh(_RINGS, piece, at=(0, 0, _PIN_Z - _EYE_SPACING), rot=(0, 0, -90))
          for piece in ("rod_cap", "rod_upper_shell", "rod_lower_shell", "rod_fasteners")),
    ],
    "Piston with all its rings": [
        ref("Piston"),
        mesh(_RINGS, "end_gap_top", at=(0, 0, 3), rot=(0, 0, 38)),
        mesh(_RINGS, "end_gap_second", at=(0, 0, 4.8), rot=(0, 0, 146)),
        mesh(_RINGS, "end_gap_second", rot=(0, 0, -26)),
        mesh(_RINGS, "oil_ring", rot=(0, 0, 9)),
    ],
    "Block without bearing caps": [ref("Engine block"), ref("Crankshaft")],
    "Crankshaft in its bearings": [*stationary_block(), ref("Crankshaft")],
    "Unpinned piston and rod": [ref("Piston with all its rings"), ref("Connecting rod")],
    "Pinned piston and rod": [ref("Unpinned piston and rod"), ref("Piston pivot pin")],
}
# Work from the back of the drawing towards the front. Each drop adds exactly
# one wrist pin, rod, cap and piston at the throw belonging to that cylinder.
previous = "Crankshaft in its bearings"
for x, title in zip(CYLINDERS, (
    "One piston in the block", "Two pistons in the block", "Block with one empty cylinder",
    "Moving pistons and crank",
)):
    ITEMS[title] = [ref(previous), *piston_and_rod(x)]
    previous = title

VIEWS = {}

DETAILS = {
    "Piston with all its rings": DetailInk(_RINGS, ("end_gap_top", "end_gap_second", "oil_ring")),
    "Block without bearing caps": DetailInk(_CRANK, owner="Crankshaft"),
    "Crankshaft in its bearings": DetailInk(_CRANK, (*_LINED_CAP, "main_fasteners")),
    "Pinned piston and rod": DetailInk(_JOINT, ("pin",)),
}
