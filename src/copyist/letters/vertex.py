"""Vertex dataclasses and vertex group data classes."""

from dataclasses import dataclass, field
from statistics import fmean


@dataclass
class Vertex:
    ord_num: int
    xy_pos: tuple[float, float]


def find_average_loc(group: list[Vertex]) -> tuple[float, float]:
    """Return the average x and y coordinate in a group of vertices."""
    if not group:
        raise ValueError("Cannot average an empty vertex group")

    return (
        fmean(vertex.xy_pos[0] for vertex in group),
        fmean(vertex.xy_pos[1] for vertex in group),
    )


@dataclass
class OrdVertexGroup:
    letter: str
    collection: list[Vertex]
    loc_average: tuple[float, float] = field(init=False)
    ord_num: int

    def __post_init__(self):
        self.loc_average = find_average_loc(self.collection)
        self.ord_num = self.collection[0].ord_num
