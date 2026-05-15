from typing import Callable

from PIL import Image, ImageDraw, ImageFont

from coordinate import TwoDValue
from placementStrategy import FillUnthreatenedResult

type ImageStrategy[T] = Callable[[T], Image.Image]

CELL_SIZE = 60
PADDING = 4


def render_fill_minimal(result: FillUnthreatenedResult, scale: int) -> Image.Image:
    board = result.board
    img_width = board.width * scale
    img_height = board.height * scale
    img = Image.new("RGB", (img_width, img_height), color=(200, 200, 200))
    draw = ImageDraw.Draw(img)

    for coord, square in board.squares.items():
        if square.owner:
            c = square.owner.piece_type.color
            fill = (c.r, c.g, c.b)
        else:
            fill = (240, 240, 240)

        draw.rectangle(
            [
                (coord.x * scale, coord.y * scale),
                (scale * (coord.x + 1) - 1, scale * (coord.y + 1) - 1),
            ],
            fill=fill,
            width=2,
        )

    return img


def render_fill_unthreatened_full(result: FillUnthreatenedResult) -> Image.Image:
    board = result.board
    img_width = board.width * CELL_SIZE
    img_height = board.height * CELL_SIZE
    img = Image.new("RGB", (img_width, img_height), color=(200, 200, 200))
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("arial.ttf", size=12)
    except OSError:
        font = ImageFont.load_default()

    for coord, square in board.squares.items():
        x0 = coord.x * CELL_SIZE
        y0 = coord.y * CELL_SIZE
        x1 = x0 + CELL_SIZE - 1
        y1 = y0 + CELL_SIZE - 1

        if square.owner:
            c = square.owner.piece_type.color
            fill = (c.r, c.g, c.b)
        else:
            fill = (240, 240, 240)

        draw.rectangle([x0, y0, x1, y1], fill=fill, outline=(0, 0, 0))

        stats = result.board_square_stats.get(TwoDValue(coord.x, coord.y))
        if stats and stats.visit_order >= 0:
            draw.text(
                (x0 + PADDING, y0 + PADDING),
                str(stats.visit_order),
                fill=(255, 255, 255),
                font=font,
            )

    return img
