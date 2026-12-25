from dataclasses import FrozenInstanceError

import pytest

from valerius.movegen.move import Move
from valerius.pieces.types import PieceType


def test_create_normal_move():
    move = Move(1, 4, 3, 4)

    assert move.from_row == 1
    assert move.from_col == 4
    assert move.to_row == 3
    assert move.to_col == 4
    assert move.promotion is None


def test_create_promotion_move():
    move = Move(6, 0, 7, 0, PieceType.QUEEN)

    assert move.promotion == PieceType.QUEEN


def test_move_is_immutable():
    move = Move(1, 4, 3, 4)

    with pytest.raises(FrozenInstanceError):
        move.from_row = 2


@pytest.mark.parametrize(
    "coordinates",
    [
        (-1, 0, 3, 4),
        (0, -1, 3, 4),
        (1, 4, 8, 4),
        (1, 4, 3, 8),
    ],
)
def test_invalid_coordinates(coordinates):
    with pytest.raises(ValueError):
        Move(*coordinates)


@pytest.mark.parametrize(
    "piece_type",
    [PieceType.KING, PieceType.PAWN],
)
def test_invalid_promotion_piece(piece_type):
    with pytest.raises(ValueError):
        Move(6, 0, 7, 0, piece_type)


def test_identical_source_and_destination():
    with pytest.raises(ValueError):
        Move(3, 3, 3, 3)
