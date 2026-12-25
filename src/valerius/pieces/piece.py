from dataclasses import dataclass

from valerius.pieces.types import Color, PieceType


@dataclass(frozen=True, slots=True)
class Piece:
    piece_type: PieceType
    color: Color
