import pytest

from valerius.board.board import Board
from valerius.board.move_execution import make_move
from valerius.movegen.move import Move
from valerius.movegen.pawn import generate_pawn_moves
from valerius.pieces.piece import Piece
from valerius.pieces.types import Color, PieceType


def test_en_passant_target_set_after_white_two_square_move():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(1, 4, Piece(PieceType.PAWN, Color.WHITE))

    make_move(board, Move(1, 4, 3, 4))

    assert board.en_passant_target == (2, 4)
    assert board.get_piece(3, 4) == Piece(PieceType.PAWN, Color.WHITE)


def test_en_passant_target_set_after_black_two_square_move():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(6, 3, Piece(PieceType.PAWN, Color.BLACK))

    make_move(board, Move(6, 3, 4, 3))

    assert board.en_passant_target == (5, 3)


def test_no_en_passant_target_after_one_square_pawn_move():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(1, 4, Piece(PieceType.PAWN, Color.WHITE))
    board.en_passant_target = (5, 5)

    make_move(board, Move(1, 4, 2, 4))

    assert board.en_passant_target is None


def test_no_en_passant_target_after_non_pawn_move():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(0, 1, Piece(PieceType.KNIGHT, Color.WHITE))
    board.en_passant_target = (2, 4)

    make_move(board, Move(0, 1, 2, 2))

    assert board.en_passant_target is None


def test_white_en_passant_capture():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(4, 4, Piece(PieceType.PAWN, Color.WHITE))
    board.set_piece(6, 3, Piece(PieceType.PAWN, Color.BLACK))

    make_move(board, Move(6, 3, 4, 3))
    assert board.en_passant_target == (5, 3)

    moves = generate_pawn_moves(board, 4, 4)
    ep_move = Move(4, 4, 5, 3, is_en_passant=True)
    assert ep_move in moves

    make_move(board, ep_move)

    assert board.get_piece(5, 3) == Piece(PieceType.PAWN, Color.WHITE)
    assert board.get_piece(4, 4) is None
    assert board.get_piece(4, 3) is None
    assert board.en_passant_target is None


def test_black_en_passant_capture():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(3, 4, Piece(PieceType.PAWN, Color.BLACK))
    board.set_piece(1, 5, Piece(PieceType.PAWN, Color.WHITE))

    make_move(board, Move(1, 5, 3, 5))
    assert board.en_passant_target == (2, 5)

    moves = generate_pawn_moves(board, 3, 4)
    ep_move = Move(3, 4, 2, 5, is_en_passant=True)
    assert ep_move in moves

    make_move(board, ep_move)

    assert board.get_piece(2, 5) == Piece(PieceType.PAWN, Color.BLACK)
    assert board.get_piece(3, 4) is None
    assert board.get_piece(3, 5) is None
    assert board.en_passant_target is None


def test_en_passant_expires_after_one_turn():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(4, 4, Piece(PieceType.PAWN, Color.WHITE))
    board.set_piece(6, 3, Piece(PieceType.PAWN, Color.BLACK))
    board.set_piece(0, 0, Piece(PieceType.KING, Color.WHITE))
    board.set_piece(7, 7, Piece(PieceType.KING, Color.BLACK))

    make_move(board, Move(6, 3, 4, 3))
    assert board.en_passant_target == (5, 3)

    make_move(board, Move(0, 0, 0, 1))

    assert board.en_passant_target is None
    moves = generate_pawn_moves(board, 4, 4)
    assert Move(4, 4, 5, 3, is_en_passant=True) not in moves


def test_en_passant_unavailable_when_no_adjacent_pawn():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(4, 4, Piece(PieceType.PAWN, Color.WHITE))
    board.set_piece(6, 2, Piece(PieceType.PAWN, Color.BLACK))

    make_move(board, Move(6, 2, 4, 2))

    moves = generate_pawn_moves(board, 4, 4)
    assert not any(m.is_en_passant for m in moves)


def test_both_adjacent_capture_directions():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(4, 4, Piece(PieceType.PAWN, Color.WHITE))
    board.set_piece(4, 3, Piece(PieceType.PAWN, Color.BLACK))
    board.set_piece(4, 5, Piece(PieceType.PAWN, Color.BLACK))
    board.en_passant_target = (5, 3)

    moves = generate_pawn_moves(board, 4, 4)
    assert Move(4, 4, 5, 3, is_en_passant=True) in moves
    assert Move(4, 4, 5, 5, is_en_passant=True) not in moves

    board.en_passant_target = (5, 5)
    moves = generate_pawn_moves(board, 4, 4)
    assert Move(4, 4, 5, 5, is_en_passant=True) in moves
    assert Move(4, 4, 5, 3, is_en_passant=True) not in moves


def test_both_adjacent_capture_directions_for_black():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(3, 4, Piece(PieceType.PAWN, Color.BLACK))
    board.set_piece(3, 3, Piece(PieceType.PAWN, Color.WHITE))
    board.set_piece(3, 5, Piece(PieceType.PAWN, Color.WHITE))

    board.en_passant_target = (2, 3)
    moves = generate_pawn_moves(board, 3, 4)
    assert Move(3, 4, 2, 3, is_en_passant=True) in moves
    assert Move(3, 4, 2, 5, is_en_passant=True) not in moves

    board.en_passant_target = (2, 5)
    moves = generate_pawn_moves(board, 3, 4)
    assert Move(3, 4, 2, 5, is_en_passant=True) in moves
    assert Move(3, 4, 2, 3, is_en_passant=True) not in moves


def test_invalid_en_passant_capture_wrong_target():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(4, 4, Piece(PieceType.PAWN, Color.WHITE))
    board.set_piece(4, 3, Piece(PieceType.PAWN, Color.BLACK))
    board.en_passant_target = (5, 2)

    with pytest.raises(ValueError):
        make_move(board, Move(4, 4, 5, 3, is_en_passant=True))


def test_invalid_en_passant_capture_no_enemy_pawn():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(4, 4, Piece(PieceType.PAWN, Color.WHITE))
    board.set_piece(4, 3, Piece(PieceType.KNIGHT, Color.BLACK))
    board.en_passant_target = (5, 3)

    moves = generate_pawn_moves(board, 4, 4)
    assert not any(m.is_en_passant for m in moves)

    with pytest.raises(ValueError):
        make_move(board, Move(4, 4, 5, 3, is_en_passant=True))


def test_invalid_en_passant_capture_friendly_piece():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(4, 4, Piece(PieceType.PAWN, Color.WHITE))
    board.set_piece(4, 3, Piece(PieceType.PAWN, Color.WHITE))
    board.en_passant_target = (5, 3)

    moves = generate_pawn_moves(board, 4, 4)
    assert not any(m.is_en_passant for m in moves)

    with pytest.raises(ValueError):
        make_move(board, Move(4, 4, 5, 3, is_en_passant=True))


def test_invalid_en_passant_destination_not_empty():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(4, 4, Piece(PieceType.PAWN, Color.WHITE))
    board.set_piece(4, 3, Piece(PieceType.PAWN, Color.BLACK))
    board.set_piece(5, 3, Piece(PieceType.BISHOP, Color.BLACK))
    board.en_passant_target = (5, 3)

    with pytest.raises(ValueError):
        make_move(board, Move(4, 4, 5, 3, is_en_passant=True))


def test_invalid_white_two_square_move_from_non_starting_row():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(2, 4, Piece(PieceType.PAWN, Color.WHITE))

    with pytest.raises(ValueError):
        make_move(board, Move(2, 4, 4, 4))

    assert board.get_piece(2, 4) == Piece(PieceType.PAWN, Color.WHITE)
    assert board.get_piece(4, 4) is None
    assert board.en_passant_target is None


def test_invalid_black_two_square_move_from_non_starting_row():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(5, 3, Piece(PieceType.PAWN, Color.BLACK))

    with pytest.raises(ValueError):
        make_move(board, Move(5, 3, 3, 3))

    assert board.get_piece(5, 3) == Piece(PieceType.PAWN, Color.BLACK)
    assert board.get_piece(3, 3) is None
    assert board.en_passant_target is None


def test_two_square_pawn_move_blocked_intermediate_square():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(1, 4, Piece(PieceType.PAWN, Color.WHITE))
    board.set_piece(2, 4, Piece(PieceType.KNIGHT, Color.BLACK))

    with pytest.raises(ValueError):
        make_move(board, Move(1, 4, 3, 4))

    assert board.get_piece(1, 4) == Piece(PieceType.PAWN, Color.WHITE)
    assert board.get_piece(2, 4) == Piece(PieceType.KNIGHT, Color.BLACK)
    assert board.get_piece(3, 4) is None
    assert board.en_passant_target is None


def test_two_square_pawn_move_occupied_destination():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(1, 4, Piece(PieceType.PAWN, Color.WHITE))
    board.set_piece(3, 4, Piece(PieceType.KNIGHT, Color.BLACK))

    with pytest.raises(ValueError):
        make_move(board, Move(1, 4, 3, 4))

    assert board.get_piece(1, 4) == Piece(PieceType.PAWN, Color.WHITE)
    assert board.get_piece(3, 4) == Piece(PieceType.KNIGHT, Color.BLACK)
    assert board.en_passant_target is None


def test_en_passant_attempted_in_wrong_direction():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(4, 4, Piece(PieceType.PAWN, Color.WHITE))
    board.set_piece(4, 3, Piece(PieceType.PAWN, Color.BLACK))
    board.en_passant_target = (3, 3)

    with pytest.raises(ValueError):
        make_move(board, Move(4, 4, 3, 3, is_en_passant=True))

    assert board.get_piece(4, 4) == Piece(PieceType.PAWN, Color.WHITE)
    assert board.get_piece(4, 3) == Piece(PieceType.PAWN, Color.BLACK)
    assert board.get_piece(3, 3) is None
    assert board.en_passant_target == (3, 3)


def test_invalid_en_passant_leaves_board_and_target_unchanged():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(4, 4, Piece(PieceType.PAWN, Color.WHITE))
    board.set_piece(4, 3, Piece(PieceType.PAWN, Color.BLACK))
    board.set_piece(5, 3, Piece(PieceType.BISHOP, Color.BLACK))
    board.en_passant_target = (5, 3)

    with pytest.raises(ValueError):
        make_move(board, Move(4, 4, 5, 3, is_en_passant=True))

    assert board.get_piece(4, 4) == Piece(PieceType.PAWN, Color.WHITE)
    assert board.get_piece(4, 3) == Piece(PieceType.PAWN, Color.BLACK)
    assert board.get_piece(5, 3) == Piece(PieceType.BISHOP, Color.BLACK)
    assert board.en_passant_target == (5, 3)


def test_en_passant_not_generated_when_destination_occupied():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(4, 4, Piece(PieceType.PAWN, Color.WHITE))
    board.set_piece(4, 3, Piece(PieceType.PAWN, Color.BLACK))
    board.set_piece(5, 3, Piece(PieceType.BISHOP, Color.BLACK))
    board.en_passant_target = (5, 3)

    moves = generate_pawn_moves(board, 4, 4)

    assert not any(m.is_en_passant for m in moves)


def test_white_pawn_cannot_move_backward():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(3, 4, Piece(PieceType.PAWN, Color.WHITE))
    board.en_passant_target = (5, 0)

    with pytest.raises(ValueError):
        make_move(board, Move(3, 4, 2, 4))

    assert board.get_piece(3, 4) == Piece(PieceType.PAWN, Color.WHITE)
    assert board.get_piece(2, 4) is None
    assert board.en_passant_target == (5, 0)


def test_black_pawn_cannot_move_backward():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(4, 3, Piece(PieceType.PAWN, Color.BLACK))

    with pytest.raises(ValueError):
        make_move(board, Move(4, 3, 5, 3))

    assert board.get_piece(4, 3) == Piece(PieceType.PAWN, Color.BLACK)
    assert board.get_piece(5, 3) is None


def test_pawn_cannot_move_sideways():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(3, 4, Piece(PieceType.PAWN, Color.WHITE))

    with pytest.raises(ValueError):
        make_move(board, Move(3, 4, 3, 5))

    assert board.get_piece(3, 4) == Piece(PieceType.PAWN, Color.WHITE)
    assert board.get_piece(3, 5) is None


def test_pawn_cannot_move_diagonally_to_empty_square_without_en_passant():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(3, 4, Piece(PieceType.PAWN, Color.WHITE))

    with pytest.raises(ValueError):
        make_move(board, Move(3, 4, 4, 5))

    assert board.get_piece(3, 4) == Piece(PieceType.PAWN, Color.WHITE)
    assert board.get_piece(4, 5) is None


def test_pawn_cannot_capture_friendly_piece_diagonally():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(3, 4, Piece(PieceType.PAWN, Color.WHITE))
    board.set_piece(4, 5, Piece(PieceType.KNIGHT, Color.WHITE))

    with pytest.raises(ValueError):
        make_move(board, Move(3, 4, 4, 5))

    assert board.get_piece(3, 4) == Piece(PieceType.PAWN, Color.WHITE)
    assert board.get_piece(4, 5) == Piece(PieceType.KNIGHT, Color.WHITE)


def test_pawn_cannot_move_forward_into_occupied_square():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(3, 4, Piece(PieceType.PAWN, Color.WHITE))
    board.set_piece(4, 4, Piece(PieceType.PAWN, Color.BLACK))

    with pytest.raises(ValueError):
        make_move(board, Move(3, 4, 4, 4))

    assert board.get_piece(3, 4) == Piece(PieceType.PAWN, Color.WHITE)
    assert board.get_piece(4, 4) == Piece(PieceType.PAWN, Color.BLACK)


def test_promotion_rejected_before_final_rank():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(1, 4, Piece(PieceType.PAWN, Color.WHITE))

    with pytest.raises(ValueError):
        make_move(board, Move(1, 4, 2, 4, PieceType.QUEEN))

    assert board.get_piece(1, 4) == Piece(PieceType.PAWN, Color.WHITE)
    assert board.get_piece(2, 4) is None


def test_reaching_final_rank_without_promotion_is_rejected():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(6, 4, Piece(PieceType.PAWN, Color.WHITE))

    with pytest.raises(ValueError):
        make_move(board, Move(6, 4, 7, 4))

    assert board.get_piece(6, 4) == Piece(PieceType.PAWN, Color.WHITE)
    assert board.get_piece(7, 4) is None


def test_valid_forward_promotion_execution():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(6, 4, Piece(PieceType.PAWN, Color.WHITE))

    make_move(board, Move(6, 4, 7, 4, PieceType.QUEEN))

    assert board.get_piece(7, 4) == Piece(PieceType.QUEEN, Color.WHITE)
    assert board.get_piece(6, 4) is None
    assert board.en_passant_target is None


def test_valid_capture_promotion_execution():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(6, 4, Piece(PieceType.PAWN, Color.WHITE))
    board.set_piece(7, 5, Piece(PieceType.ROOK, Color.BLACK))

    make_move(board, Move(6, 4, 7, 5, PieceType.KNIGHT))

    assert board.get_piece(7, 5) == Piece(PieceType.KNIGHT, Color.WHITE)
    assert board.get_piece(6, 4) is None


def test_invalid_pawn_move_leaves_board_and_target_unchanged():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(3, 4, Piece(PieceType.PAWN, Color.WHITE))
    board.en_passant_target = (5, 1)

    with pytest.raises(ValueError):
        make_move(board, Move(3, 4, 5, 4))

    assert board.get_piece(3, 4) == Piece(PieceType.PAWN, Color.WHITE)
    assert board.get_piece(5, 4) is None
    assert board.en_passant_target == (5, 1)


def test_generate_pawn_moves_no_diagonal_capture_to_empty_without_en_passant():
    board = Board()
    board.squares = board._create_empty_board()
    board.set_piece(3, 4, Piece(PieceType.PAWN, Color.WHITE))

    moves = generate_pawn_moves(board, 3, 4)

    assert Move(3, 4, 4, 3) not in moves
    assert Move(3, 4, 4, 5) not in moves
