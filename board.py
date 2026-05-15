from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Iterable, Optional

from coordinate import TwoDValue
from gamePiece import ChessPiece


@dataclass(frozen=True)
class BoardSquare:
    location: TwoDValue
    owner: ChessPiece | None = None
    threatened_by: list[ChessPiece] = field(default_factory=list[ChessPiece])


@dataclass(frozen=True)
class ChessBoard:
    width: int
    height: int
    squares: dict[TwoDValue, BoardSquare] = field(
        default_factory=dict[TwoDValue, BoardSquare]
    )

    min_coord: TwoDValue = field(init=False)
    max_coord: TwoDValue = field(init=False)
    count: int = field(init=False)

    def __post_init__(self):
        object.__setattr__(self, "count", self.width * self.height)
        object.__setattr__(self, "min_coord", TwoDValue(0, 0))
        object.__setattr__(self, "max_coord", TwoDValue(self.width, self.height))
        for y in range(self.min_coord.y, self.max_coord.y):
            for x in range(self.min_coord.x, self.max_coord.x):
                coord = TwoDValue(x, y)
                self.squares[coord] = BoardSquare(coord)

    def place_piece(self, square: BoardSquare, piece: ChessPiece):
        newSquare = BoardSquare(square.location, piece, square.threatened_by[:])
        self.squares[newSquare.location] = newSquare
        for threatenedSquare in [
            self.get_square(location)
            for location in piece.piece_type.getThreatenedSquares(square.location)
        ]:
            if not threatenedSquare:
                continue
            threatenedSquare.threatened_by.append(piece)

    def get_square(self, coord: TwoDValue) -> Optional[BoardSquare]:
        return self.squares.get(coord)

    def in_bounds(self, coord: TwoDValue) -> bool:
        return coord in self.squares


ChessBoardSquareIterator = Callable[[ChessBoard], Iterable[BoardSquare]]
