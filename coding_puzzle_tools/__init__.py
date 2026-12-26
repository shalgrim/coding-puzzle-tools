"""Utilities for coding puzzle competitions."""

from typing import NamedTuple

from .io import puzzle_info, read_input_lines, read_input_text


def manhattan_distance(point1: tuple, point2: tuple) -> int:
    return sum([abs(point2[i] - point1[i]) for i in range(len(point1))])


class Point(NamedTuple):
    x: int
    y: int


__version__ = "0.1.0"
__all__ = [
    "Point",
    "manhattan_distance",
    "puzzle_info",
    "read_input_lines",
    "read_input_text",
]
