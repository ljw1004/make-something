"""Named Sculta solids and previously built assemblies, with poses in mm and degrees."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Placement:
    source: str | None
    name: str
    at: tuple
    rot: tuple


def mesh(source, name, at=(0, 0, 0), rot=(0, 0, 0)):
    return Placement(source, name, at, rot)


def ref(name, at=(0, 0, 0), rot=(0, 0, 0)):
    return Placement(None, name, at, rot)


@dataclass(frozen=True)
class DetailInk:
    source: str | tuple[str, ...]
    pieces: tuple[str, ...] = ()
    output: str | None = None
    owner: str | None = None
