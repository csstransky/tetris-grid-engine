import pytest

from tetris_engine.engine import BOARD_WIDTH, height_after_dropping
from tetris_engine.pieces import PIECES


@pytest.mark.parametrize(
    ("placements", "expected_height"),
    [
        ([("Q", 0)], 2),
        ([("I", 0), ("I", 4), ("Q", 8)], 1),
        ([("T", 1), ("Z", 3), ("I", 4)], 4),
        (
            [
                ("Q", 0),
                ("I", 2),
                ("I", 6),
                ("I", 0),
                ("I", 6),
                ("I", 6),
                ("Q", 2),
                ("Q", 4),
            ],
            3,
        ),
    ],
    ids=[
        "Q0",
        "I0,I4,Q8",
        "T1,Z3,I4",
        "Q0,I2,I6,I0,I6,I6,Q2,Q4",
    ],
)
def test_assessment_examples(
    placements: list[tuple[str, int]],
    expected_height: int,
) -> None:
    assert height_after_dropping(placements) == expected_height


def test_each_piece_has_four_distinct_cells() -> None:
    for piece in PIECES.values():
        assert len(piece) == 4
        assert len(set(piece)) == 4


@pytest.mark.parametrize(
    ("name", "expected_rows"),
    [
        ("Q", ("##", "##")),
        ("Z", ("##.", ".##")),
        ("S", (".##", "##.")),
        ("T", ("###", ".#.")),
        ("I", ("####",)),
        ("L", ("#.", "#.", "##")),
        ("J", (".#", ".#", "##")),
    ],
)
def test_piece_orientations_match_documentation(
    name: str,
    expected_rows: tuple[str, ...],
) -> None:
    piece = set(PIECES[name])
    width = max(x for x, _ in piece) + 1
    height = max(y for _, y in piece) + 1
    rows = tuple(
        "".join("#" if (x, y) in piece else "." for x in range(width))
        for y in range(height - 1, -1, -1)
    )

    assert rows == expected_rows


def test_piece_stacks_on_an_identical_piece() -> None:
    assert height_after_dropping([("I", 0), ("I", 0)]) == 2


def test_piece_lands_on_an_uneven_stack() -> None:
    assert height_after_dropping([("Q", 0), ("Q", 1)]) == 4


@pytest.mark.parametrize("column", [-1, 9])
def test_piece_outside_board_raises_value_error(column: int) -> None:
    with pytest.raises(ValueError, match=f"{BOARD_WIDTH}-column board"):
        height_after_dropping([("Q", column)])
