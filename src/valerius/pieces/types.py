from enum import Enum, auto


class Color(Enum):
    WHITE = auto()
    BLACK = auto()


class PieceType(Enum):
    KING = auto()
    QUEEN = auto()
    ROOK = auto()
    BISHOP = auto()
    KNIGHT = auto()
    PAWN = auto()
