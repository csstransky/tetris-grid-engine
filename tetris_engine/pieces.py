"""Fixed-orientation tetromino geometry.

Coordinates are local to the piece: x increases to the right, and y increases
upward from the piece's bottom row.

Shape of the characters; # is occupied and . is empty.
Q: ##   Z: ##.   S: .##   T: ###   I: ####   L: #.   J: .#
   ##      .##      ##.      .#.                #.      .#
                                                ##      ##
"""

from collections.abc import Mapping
from types import MappingProxyType
from typing import Final

Coordinate = tuple[int, int]
Piece = tuple[Coordinate, ...]

PIECES: Final[Mapping[str, Piece]] = MappingProxyType(
    {
        "Q": ((0, 0), (1, 0), (0, 1), (1, 1)),
        "Z": ((0, 1), (1, 1), (1, 0), (2, 0)),
        "S": ((1, 1), (2, 1), (0, 0), (1, 0)),
        "T": ((0, 1), (1, 1), (2, 1), (1, 0)),
        "I": ((0, 0), (1, 0), (2, 0), (3, 0)),
        "L": ((0, 2), (0, 1), (0, 0), (1, 0)),
        "J": ((1, 2), (1, 1), (0, 0), (1, 0)),
    }
)
