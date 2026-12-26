"""Utilities for coding puzzle competitions."""

from typing import NamedTuple

from .io import puzzle_info, read_input_lines, read_input_text


def manhattan_distance(point1: tuple, point2: tuple) -> int:
    return sum([abs(point2[i] - point1[i]) for i in range(len(point1))])


class Point(NamedTuple):
    x: int
    y: int

    # TODO: If I want to get rid of that ignore, turn this into a frozen dataclass
    def __add__(self, other: Vector) -> Point:  # type: ignore[override]
        return Point(self.x + other.dx, self.y + other.dy)


class Vector(NamedTuple):
    dx: int
    dy: int

    @staticmethod
    def from_points(point1: Point, point2: Point) -> Vector:
        return Vector(point2.x - point1.x, point2.y - point1.y)

    def rotate_cw(self) -> Vector:
        return Vector(-self.dy, self.dx)

    def rotate_ccw(self) -> Vector:
        return Vector(self.dy, -self.dx)

    def reverse(self) -> Vector:
        return Vector(-self.dx, -self.dy)


__version__ = "0.1.0"
__all__ = [
    "Point",
    "manhattan_distance",
    "puzzle_info",
    "read_input_lines",
    "read_input_text",
]
