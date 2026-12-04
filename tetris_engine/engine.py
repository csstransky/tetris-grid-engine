"""Simulation of pieces falling into a 10-column grid."""

from collections.abc import Iterable
from typing import Final

from .pieces import PIECES, Piece

BOARD_WIDTH: Final = 10
PiecePlacement = tuple[str, int]

# TODO: Ask interviewer if it's worth checking for out of bounds, 
# documentation says to assume it's always within bounds, but I
# threw this in just in case (can easily be deleted).
def _validate_horizontal_bounds(
    piece_name: str,
    leftmost_column: int,
    piece: Piece,
) -> None:
    for offset_x, _ in piece:
        column = leftmost_column + offset_x

        is_out_of_bounds = not 0 <= column < BOARD_WIDTH
        if is_out_of_bounds:
            raise ValueError(
                f"{piece_name} at column {leftmost_column} extends beyond "
                f"the {BOARD_WIDTH}-column board"
            )


def _can_place(
    piece: Piece,
    leftmost_column: int,
    bottom_row: int,
    board: list[list[bool]],
) -> bool:
    for offset_x, offset_y in piece:
        column = leftmost_column + offset_x
        row = bottom_row + offset_y
        if row < 0:
            return False
        if row < len(board) and board[row][column]:
            return False
    return True


def _find_bottom_row(
    piece: Piece,
    leftmost_column: int,
    board: list[list[bool]],
) -> int:
    bottom_row = len(board)
    while _can_place(piece, leftmost_column, bottom_row - 1, board):
        bottom_row -= 1
    return bottom_row


def _grow_board_to_height(board: list[list[bool]], height: int) -> None:
    """Add empty rows until the board reaches ``height``."""
    while len(board) < height:
        board.append([False] * BOARD_WIDTH)


def _clear_complete_rows(board: list[list[bool]]) -> None:
    board[:] = [row for row in board if not all(row)]
   

def height_after_dropping(pieces: Iterable[PiecePlacement]) -> int:
    """Return the remaining stack height after a sequence of pieces lands."""
    board: list[list[bool]] = []

    for piece_name, leftmost_column in pieces:
        piece = PIECES[piece_name]

        # TODO: Ask interviewer if it's worth checking for out of bounds, 
        # documentation says to assume it's always within bounds, but I
        # threw this in just in case (can easily be deleted).
        _validate_horizontal_bounds(piece_name, leftmost_column, piece)

        bottom_row = _find_bottom_row(piece, leftmost_column, board)

        for offset_x, offset_y in piece:
            column = leftmost_column + offset_x
            row = bottom_row + offset_y

            _grow_board_to_height(board, row + 1)

            board[row][column] = True

        _clear_complete_rows(board)

    return len(board)
