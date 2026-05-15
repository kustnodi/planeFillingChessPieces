from dataclasses import dataclass
from typing import Iterable, NamedTuple

from coordinate import TwoDValue, TwoDValueGenerator


class Color(NamedTuple):
    r: int
    g: int
    b: int


def alternateItems[T](items: list[T]) -> Iterable[T]:
    count: int = len(items)
    index: int = 0
    while True:
        yield items[index]
        index = (index + 1) % count


@dataclass(frozen=True)
class ChessPieceType:
    name: str
    color: Color
    threatens: TwoDValueGenerator

    def getThreatenedSquares(self, coordinate: TwoDValue) -> Iterable[TwoDValue]:
        return self.threatens(coordinate)

    def ___str___(self) -> str:
        return self.name


@dataclass(frozen=True)
class ChessPiece:
    location: TwoDValue
    piece_type: ChessPieceType

    def threatened_squares(self) -> Iterable[TwoDValue]:
        return self.piece_type.getThreatenedSquares(self.location)

    def ___str___(self) -> str:
        return str(self.piece_type.name)
