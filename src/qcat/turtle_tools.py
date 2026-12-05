"""ابزارهای اختیاری Turtle برای رسم شکل‌های آموزشی و پارامتریک.

توابع رسم، شیء Turtle را به‌عنوان آرگومان می‌گیرند تا امکان استفاده با صفحهٔ دلخواه
و تست بدون ایجاد پنجره فراهم باشد.
"""

from __future__ import annotations

import math
from typing import Any


def regular_polygon(pen: Any, sides: int, length: float) -> None:
    """یک چندضلعی منتظم می‌کشد."""
    if not isinstance(sides, int) or isinstance(sides, bool) or sides < 3:
        raise ValueError("sides باید عدد صحیحی حداقل ۳ باشد.")
    if length <= 0:
        raise ValueError("length باید مثبت باشد.")
    for _ in range(sides):
        pen.forward(length)
        pen.left(360 / sides)


def star(pen: Any, points: int = 5, length: float = 100) -> None:
    """یک ستارهٔ چندپر رسم می‌کند."""
    if not isinstance(points, int) or isinstance(points, bool) or points < 2:
        raise ValueError("points باید عدد صحیحی حداقل ۲ باشد.")
    if length <= 0:
        raise ValueError("length باید مثبت باشد.")
    for _ in range(points):
        pen.forward(length)
        pen.right(180 - 180 / points)


def spiral(pen: Any, turns: int = 30, step: float = 4, angle: float = 25) -> None:
    """مارپیچی با فاصلهٔ رو به افزایش رسم می‌کند."""
    if not isinstance(turns, int) or isinstance(turns, bool) or turns < 1:
        raise ValueError("turns باید عدد صحیح مثبت باشد.")
    if step <= 0:
        raise ValueError("step باید مثبت باشد.")
    for index in range(1, turns + 1):
        pen.forward(index * step)
        pen.left(angle)


def polygon_points(sides: int, radius: float, center: tuple[float, float] = (0, 0)) -> list[tuple[float, float]]:
    """مختصات رأس‌های یک چندضلعی منتظم را تولید می‌کند."""
    if not isinstance(sides, int) or isinstance(sides, bool) or sides < 3:
        raise ValueError("sides باید عدد صحیحی حداقل ۳ باشد.")
    if radius <= 0:
        raise ValueError("radius باید مثبت باشد.")
    cx, cy = center
    return [
        (cx + radius * math.cos(2 * math.pi * index / sides),
         cy + radius * math.sin(2 * math.pi * index / sides))
        for index in range(sides)
    ]


def draw_polygon(pen: Any, points: list[tuple[float, float]], fill: bool = False) -> None:
    """چندضلعی را از روی فهرست مختصات رسم می‌کند."""
    if len(points) < 3:
        raise ValueError("points باید حداقل سه نقطه داشته باشد.")
    pen.penup()
    pen.goto(*points[0])
    pen.pendown()
    if fill:
        pen.begin_fill()
    for point in points[1:]:
        pen.goto(*point)
    pen.goto(*points[0])
    if fill:
        pen.end_fill()
