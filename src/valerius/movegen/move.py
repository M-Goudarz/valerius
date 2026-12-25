from dataclasses import dataclass

from valerius.pieces.types import PieceType


@dataclass(frozen=True, slots=True)
class Move:
    from_row: int
    from_col: int
    to_row: int
    to_col: int
    promotion: PieceType | None = None
    is_en_passant: bool = False

    def __post_init__(self) -> None:
        coordinates = (
            self.from_row,
            self.from_col,
            self.to_row,
            self.to_col,
        )

        if any(not 0 <= coordinate < 8 for coordinate in coordinates):
            raise ValueError("Move coordinates must be between 0 and 7!")

        if (self.from_row, self.from_col) == (self.to_row, self.to_col):
            raise ValueError("Source and destination squares cannot be identical!")

        valid_promotions = {
            PieceType.QUEEN,
            PieceType.ROOK,
            PieceType.BISHOP,
            PieceType.KNIGHT,
        }
        if self.promotion is not None and self.promotion not in valid_promotions:
            raise ValueError("Invalid promotion piece.")
