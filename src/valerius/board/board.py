from valerius.pieces.piece import Piece
from valerius.pieces.types import Color, PieceType


class Board:
    def __init__(self) -> None:
        self.squares: list[list[Piece | None]] = self._create_empty_board()
        self.en_passant_target: tuple[int, int] | None = None
        self._setup_initial_position()

    def _create_empty_board(self) -> list[list[Piece | None]]:
        return [[None for _ in range(8)] for _ in range(8)]

    def _setup_initial_position(self) -> None:
        back_rank = [
            PieceType.ROOK,
            PieceType.KNIGHT,
            PieceType.BISHOP,
            PieceType.QUEEN,
            PieceType.KING,
            PieceType.BISHOP,
            PieceType.KNIGHT,
            PieceType.ROOK,
        ]

        for col, piece_type in enumerate(back_rank):
            self.squares[0][col] = Piece(piece_type, Color.WHITE)
            self.squares[1][col] = Piece(PieceType.PAWN, Color.WHITE)
            self.squares[6][col] = Piece(PieceType.PAWN, Color.BLACK)
            self.squares[7][col] = Piece(piece_type, Color.BLACK)

    def _validate_coordinates(self, row: int, col: int) -> None:
        if not (0 <= row < 8):
            raise ValueError(f"row must be between 0 and 7, got {row!r}")
        if not (0 <= col < 8):
            raise ValueError(f"col must be between 0 and 7, got {col!r}")

    def get_piece(self, row: int, col: int) -> Piece | None:
        self._validate_coordinates(row, col)
        return self.squares[row][col]

    def set_piece(self, row: int, col: int, piece: Piece | None) -> None:
        self._validate_coordinates(row, col)
        if piece is not None and not isinstance(piece, Piece):
            raise TypeError(f"piece must be a Piece or None, got {type(piece).__name__}")
        self.squares[row][col] = piece

    def remove_piece(self, row: int, col: int) -> Piece | None:
        self._validate_coordinates(row, col)
        piece = self.squares[row][col]
        self.squares[row][col] = None
        return piece
