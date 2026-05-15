from dataclasses import dataclass
from typing import Callable, Iterable

from board import ChessBoard
from coordinate import TwoDValue, spiral_iterator
from gamePiece import ChessPiece, ChessPieceType

type PlacementStrategy[TResult] = Callable[
    [ChessBoard, Iterable[ChessPieceType]], TResult
]


@dataclass
class BoardSquareStats:
    visit_order: int = -1


@dataclass(frozen=True)
class FillUnthreatenedResult:
    board: ChessBoard
    board_square_stats: dict[TwoDValue, BoardSquareStats]


def fill_unthreatened_squares(
    chessBoard: ChessBoard, pieceTypes: Iterable[ChessPieceType]
) -> FillUnthreatenedResult:
    result = FillUnthreatenedResult(
        chessBoard,
        {
            boardSquare.location: BoardSquareStats()
            for boardSquare in chessBoard.squares.values()
        },
    )

    pieceTypeIterator = iter(pieceTypes)
    current_type = next(pieceTypeIterator)
    visit_order = 0

    for board_square in [
        chessBoard.get_square(coord)
        for coord in spiral_iterator(
            ((chessBoard.min_coord + chessBoard.max_coord) - 1) // 2, chessBoard.count
        )
    ]:
        if not board_square or not current_type:
            return result

        result.board_square_stats[board_square.location].visit_order = visit_order
        visit_order += 1

        if not any(
            chessPiece.piece_type != current_type
            for chessPiece in board_square.threatened_by
        ):
            chessBoard.place_piece(
                board_square, ChessPiece(board_square.location, current_type)
            )
            current_type = next(pieceTypeIterator)
            continue

    return result
