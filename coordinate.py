import functools
from dataclasses import dataclass
from typing import Callable, Iterable, Iterator


@dataclass(frozen=True)
class TwoDValue:
    x: int
    y: int

    def __add__(self, other: "TwoDValue | int") -> "TwoDValue":
        if isinstance(other, TwoDValue):
            return TwoDValue(self.x + other.x, self.y + other.y)
        return TwoDValue(self.x + other, self.y + other)

    def __sub__(self, other: "TwoDValue | int") -> "TwoDValue":
        if isinstance(other, TwoDValue):
            return TwoDValue(self.x - other.x, self.y - other.y)
        return TwoDValue(self.x - other, self.y - other)

    def __mul__(self, scalar: int) -> "TwoDValue":
        return TwoDValue(self.x * scalar, self.y * scalar)

    def __floordiv__(self, scalar: int) -> "TwoDValue":
        return TwoDValue(self.x // scalar, self.y // scalar)


type Transform[TIn, TOut] = Callable[[TIn], TOut]
TwoDValueTransform = Transform[TwoDValue, TwoDValue]
TwoDValueGenerator = Transform[TwoDValue, Iterable[TwoDValue]]


def make_scale(factor: int) -> TwoDValueTransform:
    return lambda c: c * factor


def make_translate(offset: TwoDValue) -> TwoDValueTransform:
    return lambda c: c + offset


def make_board_to_canvas(board_size: int, canvas_size: int) -> TwoDValueTransform:
    scale = canvas_size // board_size
    translate = TwoDValue(-canvas_size // 2, -canvas_size // 2)
    return lambda c: c * scale + translate


def spiral_iterator(start: TwoDValue, iterations: int) -> Iterator[TwoDValue]:
    count = 0

    # Directions: right, down, left, up (clockwise, y increases downward)
    directions = [TwoDValue(1, 0), TwoDValue(0, 1), TwoDValue(-1, 0), TwoDValue(0, -1)]
    dir_idx = 0
    step_size = 1

    current = start
    yield current
    count += 1

    while count < iterations:
        for _ in range(2):
            direction = directions[dir_idx % 4]
            for _ in range(step_size):
                current = current + direction
                count += 1
                yield current
            dir_idx += 1
        step_size += 1


def compose(*transforms: TwoDValueTransform) -> TwoDValueTransform:
    if not transforms:
        return lambda c: c  # identity
    return functools.reduce(lambda acc, f: lambda c: f(acc(c)), transforms)
