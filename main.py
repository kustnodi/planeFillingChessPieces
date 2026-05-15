from attack import KNIGHT_THREATENS
from board import ChessBoard
from gamePiece import ChessPieceType, Color, alternateItems
from image import (
    render_fill_minimal,  # type: ignore # noqa: F401
    render_fill_unthreatened_full,  # type: ignore # noqa: F401
)
from placementStrategy import fill_unthreatened_squares


def main():
    board = ChessBoard(2000, 2000)
    pieceTypes = [
        ChessPieceType("red_knight", Color(255, 0, 0), KNIGHT_THREATENS),
        ChessPieceType("black_knight", Color(0, 0, 0), KNIGHT_THREATENS),
        ChessPieceType("green_knight", Color(0, 255, 0), KNIGHT_THREATENS),
        ChessPieceType("blue_knight", Color(0, 0, 255), KNIGHT_THREATENS),
    ]
    result = fill_unthreatened_squares(board, alternateItems(pieceTypes))
    img = render_fill_minimal(result, 3)
    img.show()


# def printBoard(board: ChessBoard):
#     distinct_pieces_names = {sq.owner.piece_type.name for sq in board.squares.values() if sq.owner is not None }
#     longest_piece_name = max(distinct_pieces_names, key=len)
#     biggest_number = board.count - 1
#     length_biggest_number = len(str(biggest_number))
#     cell_width = len(longest_piece_name) + length_biggest_number + 2


if __name__ == "__main__":
    main()
