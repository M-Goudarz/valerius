import pytest

from valerius.board.board import Board
from valerius.pieces.piece import Piece
from valerius.pieces.types import Color, PieceType


def test_board_dimensions():
    board = Board()

    assert len(board.squares) == 8
    assert all(len(row) == 8 for row in board.squares)


def test_initial_piece_count():
    board = Board()
    pieces = [piece for row in board.squares for piece in row if piece is not None]

    assert len(pieces) == 32
    assert sum(1 for p in pieces if p.color == Color.WHITE) == 16
    assert sum(1 for p in pieces if p.color == Color.BLACK) == 16


def test_white_and_black_starting_rows():
    board = Board()

    assert all(piece is not None and piece.color == Color.WHITE for piece in board.squares[0])
    assert all(piece is not None and piece.color == Color.WHITE for piece in board.squares[1])
    assert all(piece is not None and piece.color == Color.BLACK for piece in board.squares[6])
    assert all(piece is not None and piece.color == Color.BLACK for piece in board.squares[7])


def test_middle_rows_are_empty():
    board = Board()

    for row in range(2, 6):
        assert board.squares[row] == [None] * 8


def test_initial_piece_placement():
    board = Board()

    expected_back_rank = [
        PieceType.ROOK,
        PieceType.KNIGHT,
        PieceType.BISHOP,
        PieceType.QUEEN,
        PieceType.KING,
        PieceType.BISHOP,
        PieceType.KNIGHT,
        PieceType.ROOK,
    ]

    for col, piece_type in enumerate(expected_back_rank):
        assert board.squares[0][col] == Piece(piece_type, Color.WHITE)
        assert board.squares[7][col] == Piece(piece_type, Color.BLACK)

    for col in range(8):
        assert board.squares[1][col] == Piece(PieceType.PAWN, Color.WHITE)
        assert board.squares[6][col] == Piece(PieceType.PAWN, Color.BLACK)

    # Spot checks for kings and queens (a1=0,0 ... h1=0,7)
    assert board.squares[0][4] == Piece(PieceType.KING, Color.WHITE)
    assert board.squares[0][3] == Piece(PieceType.QUEEN, Color.WHITE)
    assert board.squares[7][4] == Piece(PieceType.KING, Color.BLACK)
    assert board.squares[7][3] == Piece(PieceType.QUEEN, Color.BLACK)


def test_boards_do_not_share_state():
    board_a = Board()
    board_b = Board()

    assert board_a.squares is not board_b.squares
    assert board_a.squares[0] is not board_b.squares[0]

    board_a.squares[0][0] = None
    board_a.squares[4][4] = Piece(PieceType.KNIGHT, Color.WHITE)

    assert board_b.squares[0][0] == Piece(PieceType.ROOK, Color.WHITE)
    assert board_b.squares[4][4] is None


def test_get_piece_occupied_square():
    board = Board()

    assert board.get_piece(0, 0) == Piece(PieceType.ROOK, Color.WHITE)
    assert board.get_piece(7, 4) == Piece(PieceType.KING, Color.BLACK)


def test_get_piece_empty_square():
    board = Board()

    assert board.get_piece(3, 3) is None
    assert board.get_piece(4, 0) is None


def test_set_piece_on_empty_square():
    board = Board()
    knight = Piece(PieceType.KNIGHT, Color.WHITE)

    board.set_piece(3, 3, knight)

    assert board.get_piece(3, 3) == knight


def test_set_piece_replaces_existing_piece():
    board = Board()
    queen = Piece(PieceType.QUEEN, Color.BLACK)

    board.set_piece(0, 0, queen)

    assert board.get_piece(0, 0) == queen


def test_set_piece_none_empties_square():
    board = Board()

    board.set_piece(0, 4, None)

    assert board.get_piece(0, 4) is None


def test_remove_piece_returns_existing_piece():
    board = Board()

    removed = board.remove_piece(0, 0)

    assert removed == Piece(PieceType.ROOK, Color.WHITE)
    assert board.get_piece(0, 0) is None


def test_remove_piece_on_empty_square_returns_none():
    board = Board()

    removed = board.remove_piece(4, 4)

    assert removed is None
    assert board.get_piece(4, 4) is None


def test_get_piece_invalid_negative_row():
    board = Board()

    with pytest.raises(ValueError):
        board.get_piece(-1, 0)


def test_get_piece_invalid_row_eight():
    board = Board()

    with pytest.raises(ValueError):
        board.get_piece(8, 0)


def test_get_piece_invalid_negative_column():
    board = Board()

    with pytest.raises(ValueError):
        board.get_piece(0, -1)


def test_get_piece_invalid_column_eight():
    board = Board()

    with pytest.raises(ValueError):
        board.get_piece(0, 8)


def test_set_piece_rejects_invalid_object():
    board = Board()

    with pytest.raises(TypeError):
        board.set_piece(0, 0, "not a piece")  # type: ignore[arg-type]


def test_set_piece_invalid_coordinates():
    board = Board()

    with pytest.raises(ValueError):
        board.set_piece(-1, 0, Piece(PieceType.PAWN, Color.WHITE))
    with pytest.raises(ValueError):
        board.set_piece(0, 9, None)


def test_remove_piece_invalid_coordinates():
    board = Board()

    with pytest.raises(ValueError):
        board.remove_piece(8, 0)
    with pytest.raises(ValueError):
        board.remove_piece(0, -1)
