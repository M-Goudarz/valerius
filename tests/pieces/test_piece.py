from dataclasses import FrozenInstanceError

import pytest

from valerius.pieces.piece import Piece
from valerius.pieces.types import Color, PieceType


def test_create_piece():
    knight = Piece(PieceType.KNIGHT, Color.WHITE)

    assert knight.piece_type == PieceType.KNIGHT
    assert knight.color == Color.WHITE


def test_piece_is_immutable():
    knight = Piece(PieceType.KNIGHT, Color.WHITE)

    with pytest.raises(FrozenInstanceError):
        knight.color = Color.BLACK
                      