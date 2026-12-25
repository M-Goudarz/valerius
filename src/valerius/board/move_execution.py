from valerius.board.board import Board
from valerius.movegen.move import Move
from valerius.pieces.piece import Piece
from valerius.pieces.types import Color, PieceType


def make_move(board: Board, move: Move) -> None:
    piece = board.get_piece(move.from_row, move.from_col)
    if piece is None:
        raise ValueError("No piece on the source square.")

    if move.is_en_passant:
        if piece.piece_type != PieceType.PAWN:
            raise ValueError("Only pawns can perform en passant.")
        if board.en_passant_target != (move.to_row, move.to_col):
            raise ValueError("En passant target does not match the move destination.")
        if board.get_piece(move.to_row, move.to_col) is not None:
            raise ValueError("En passant destination must be empty.")
        if abs(move.to_col - move.from_col) != 1:
            raise ValueError("Invalid en passant move geometry.")
        expected_row_delta = 1 if piece.color == Color.WHITE else -1
        if move.to_row - move.from_row != expected_row_delta:
            raise ValueError("Invalid en passant move direction.")

        captured_pawn = board.get_piece(move.from_row, move.to_col)
        if (
            captured_pawn is None
            or captured_pawn.piece_type != PieceType.PAWN
            or captured_pawn.color == piece.color
        ):
            raise ValueError("No enemy pawn available for en passant capture.")

        board.remove_piece(move.from_row, move.from_col)
        board.remove_piece(move.from_row, move.to_col)
        board.set_piece(move.to_row, move.to_col, piece)
        board.en_passant_target = None
        return

    is_two_square_pawn_move = False
    if piece.piece_type == PieceType.PAWN:
        direction = 1 if piece.color == Color.WHITE else -1
        start_row = 1 if piece.color == Color.WHITE else 6
        promotion_row = 7 if piece.color == Color.WHITE else 0
        row_delta = move.to_row - move.from_row
        col_delta = move.to_col - move.from_col

        is_forward_one = col_delta == 0 and row_delta == direction
        is_forward_two = col_delta == 0 and row_delta == 2 * direction
        is_diagonal_capture = abs(col_delta) == 1 and row_delta == direction

        if is_forward_one:
            if board.get_piece(move.to_row, move.to_col) is not None:
                raise ValueError("Pawn cannot move forward into an occupied square.")
        elif is_forward_two:
            if move.from_row != start_row:
                raise ValueError("Invalid two-square pawn move from non-starting row.")
            intermediate_row = move.from_row + direction
            if board.get_piece(intermediate_row, move.from_col) is not None:
                raise ValueError("Intermediate square is not empty.")
            if board.get_piece(move.to_row, move.to_col) is not None:
                raise ValueError("Destination square is not empty.")
            is_two_square_pawn_move = True
        elif is_diagonal_capture:
            target = board.get_piece(move.to_row, move.to_col)
            if target is None:
                raise ValueError("Pawn cannot move diagonally to an empty square without en passant.")
            if target.color == piece.color:
                raise ValueError("Pawn cannot capture a friendly piece.")
        else:
            raise ValueError("Invalid pawn move.")

        if move.to_row == promotion_row:
            if move.promotion is None:
                raise ValueError("Promotion is required when a pawn reaches the final rank.")
        else:
            if move.promotion is not None:
                raise ValueError("Promotion is only allowed when a pawn reaches the final rank.")

    moved_piece = (
        Piece(move.promotion, piece.color)
        if move.promotion is not None
        else piece
    )
    board.remove_piece(move.from_row, move.from_col)
    board.set_piece(move.to_row, move.to_col, moved_piece)

    if is_two_square_pawn_move:
        passed_row = (move.from_row + move.to_row) // 2
        board.en_passant_target = (passed_row, move.from_col)
    else:
        board.en_passant_target = None
