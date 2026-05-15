from typing import Iterator

from coordinate import TwoDValue, TwoDValueGenerator


def make_coordinate_generator(offsets: list[TwoDValue]) -> TwoDValueGenerator:
    def threatens(position: TwoDValue) -> Iterator[TwoDValue]:
        return iter([(position + offset) for offset in offsets])

    return threatens


def bishop_threatens(
    position: TwoDValue, minPoint: TwoDValue, maxPoint: TwoDValue
) -> Iterator[TwoDValue]:
    directions = [
        TwoDValue(1, 1),
        TwoDValue(1, -1),
        TwoDValue(-1, 1),
        TwoDValue(-1, -1),
    ]

    def in_bounds(value: TwoDValue) -> bool:
        return (
            value.x >= minPoint.x
            and value.x < maxPoint.x
            and value.y >= minPoint.y
            and value.y < maxPoint.y
        )

    for direction in directions:
        step: int = 1
        while True:
            threatenedPosition = position + (direction * step)
            if not in_bounds(threatenedPosition):
                break
            yield threatenedPosition
            step += 1


KNIGHT_THREATENS = make_coordinate_generator(
    [
        TwoDValue(-2, -1),
        TwoDValue(-2, 1),
        TwoDValue(-1, -2),
        TwoDValue(-1, 2),
        TwoDValue(1, -2),
        TwoDValue(1, 2),
        TwoDValue(2, -1),
        TwoDValue(2, 1),
    ]
)

KING_THREATENS = make_coordinate_generator(
    [
        TwoDValue(-1, -1),
        TwoDValue(-1, 1),
        TwoDValue(1, -1),
        TwoDValue(1, 1),
        TwoDValue(-1, 0),
        TwoDValue(1, 0),
        TwoDValue(0, -1),
        TwoDValue(0, 1),
    ]
)

# THREATEN_FNS: dict[str, CoordinateGenerator] = {
#     "knight":
#     ),
#     "bishop": lambda pos: bishop_threatens(pos),
# }
