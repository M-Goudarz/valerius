from valerius.board.board import Board
from valerius.movegen.move import Move
from valerius.pieces.types import Color, PieceType


def generate_pawn_moves(board: Board, row: int, col: int) -> list[Move]:
    piece = board.get_piece(row, col)

    if piece is None or piece.piece_type != PieceType.PAWN:
        raise ValueError("The selected square does not contain any pawn!")

    if piece.color == Color.WHITE:
        direction = 1
        start_row = 1
    else:
        direction = -1
        start_row = 6

    promotion_row = 7 if piece.color == Color.WHITE else 0

    if not 0 <= row + direction < 8:
        return []

    moves: list[Move] = []
    next_row = row + direction

    if board.get_piece(next_row, col) is None:
        if next_row == promotion_row:
            for promotion_piece in (
                PieceType.QUEEN,
                PieceType.ROOK,
                PieceType.BISHOP,
                PieceType.KNIGHT,
            ):
                moves.append(Move(row, col, next_row, col, promotion_piece))
        else:
            moves.append(Move(row, col, next_row, col))

        if row == start_row:
            double_step_row = row + (2 * direction)

            if board.get_piece(double_step_row, col) is None:
                moves.append(Move(row, col, double_step_row, col))

    for col_offset in (-1, 1):
        capture_col = col + col_offset
        capture_row = row + direction

        if 0 <= capture_col < 8:
            target = board.get_piece(capture_row, capture_col)

            if target is not None and target.color != piece.color:
                if capture_row == promotion_row:
                    for promotion_piece in (
                        PieceType.QUEEN,
                        PieceType.ROOK,
                        PieceType.BISHOP,
                        PieceType.KNIGHT,
                    ):
                        moves.append(
                            Move(
                                row,
                                col,
                                capture_row,
                                capture_col,
                                promotion_piece,
                            )
                        )
                else:
                    moves.append(Move(row, col, capture_row, capture_col))
            elif target is None and board.en_passant_target == (capture_row, capture_col):
                captured_pawn = board.get_piece(row, capture_col)
                if (
                    captured_pawn is not None
                    and captured_pawn.piece_type == PieceType.PAWN
                    and captured_pawn.color != piece.color
                ):
                    moves.append(
                        Move(
                            row,
                            col,
                            capture_row,
                            capture_col,
                            is_en_passant=True,
                        )
                    )

    return moves
