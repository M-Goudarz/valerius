
from valerius.board.board import Board
from valerius.movegen.move import Move
from valerius.movegen.pawn import generate_pawn_moves
from valerius.pieces.piece import Piece
from valerius.pieces.types import Color, PieceType


def test_white_pawn_moves_one_and_two_squares():
    board = Board()

    moves = generate_pawn_moves(board, 1, 4)

    assert len(moves) == 2
    assert Move(1, 4, 2, 4) in moves
    assert Move(1, 4, 3, 4) in moves




def test_black_pawn_moves_one_and_two_squares():
    board = Board()

    moves = generate_pawn_moves(board, 6, 4)

    assert len(moves) == 2
    assert Move(6, 4, 5, 4) in moves
    assert Move(6, 4, 4, 4) in moves



def test_pawn_cannot_move_forward_when_blocked():
    board = Board()

    blocker = Piece(PieceType.KNIGHT, Color.BLACK)
    board.set_piece(2, 4, blocker)

    moves = generate_pawn_moves(board, 1, 4)

    assert moves == []




def test_pawn_can_move_one_square_when_second_square_is_blocked():
    board = Board()

    blocker = Piece(PieceType.KNIGHT, Color.BLACK)
    board.set_piece(3, 4, blocker)

    moves = generate_pawn_moves(board, 1, 4)

    assert len(moves) == 1
    assert Move(1, 4, 2, 4) in moves



def test_white_pawn_can_capture_enemy_piece():
    board = Board()

    enemy_piece = Piece(PieceType.KNIGHT, Color.BLACK)
    board.set_piece(2, 3, enemy_piece)

    moves = generate_pawn_moves(board, 1, 4)

    assert Move(1, 4, 2, 3) in moves





def test_white_pawn_cannot_capture_own_piece():
    board = Board()

    own_piece = Piece(PieceType.KNIGHT, Color.WHITE)
    board.set_piece(2, 3, own_piece)

    moves = generate_pawn_moves(board, 1, 4)

    assert Move(1, 4, 2, 3) not in moves



def test_black_pawn_can_capture_enemy_piece():
    board = Board()

    enemy_piece = Piece(PieceType.KNIGHT, Color.WHITE)
    board.set_piece(5, 3, enemy_piece)

    moves = generate_pawn_moves(board, 6, 4)

    assert Move(6, 4, 5, 3) in moves




def test_black_pawn_promotion():
    board = Board()

    board.set_piece(1, 4, Piece(PieceType.PAWN, Color.BLACK))
    board.set_piece(0, 4, None)
    board.set_piece(0, 3, None)
    board.set_piece(0, 5, None)

    moves = generate_pawn_moves(board, 1, 4)

    expected_moves = [
        Move(1, 4, 0, 4, PieceType.QUEEN),
        Move(1, 4, 0, 4, PieceType.ROOK),
        Move(1, 4, 0, 4, PieceType.BISHOP),
        Move(1, 4, 0, 4, PieceType.KNIGHT),
    ]

    assert moves == expected_moves




def test_black_pawn_capture_promotion():
    board = Board()

    board.set_piece(1, 4, Piece(PieceType.PAWN, Color.BLACK))
    board.set_piece(0, 4, None)
    board.set_piece(0, 3, Piece(PieceType.ROOK, Color.WHITE))
    board.set_piece(0, 5, None)

    moves = generate_pawn_moves(board, 1, 4)

    expected_moves = [
        Move(1, 4, 0, 4, PieceType.QUEEN),
        Move(1, 4, 0, 4, PieceType.ROOK),
        Move(1, 4, 0, 4, PieceType.BISHOP),
        Move(1, 4, 0, 4, PieceType.KNIGHT),
        Move(1, 4, 0, 3, PieceType.QUEEN),
        Move(1, 4, 0, 3, PieceType.ROOK),
        Move(1, 4, 0, 3, PieceType.BISHOP),
        Move(1, 4, 0, 3, PieceType.KNIGHT),
    ]

    assert moves == expected_moves
