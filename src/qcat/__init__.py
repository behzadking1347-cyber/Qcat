"""Qcat: ابزارهای بازی‌سازی، محاسبات، داده و رسم برای پایتون."""

import os

os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")

from .data import (
    clean_numeric,
    group_summary,
    load_csv,
    load_json,
    moving_average,
    normalize_columns,
    save_json,
    summarize,
)
from .calculator import calculate
from .game import Entity, QcatGame
from .mathx import (
    angle_between,
    clamp,
    distance,
    dot,
    lerp,
    move_towards,
    normalize,
    random_point_in_circle,
    random_unit_vector,
    rotate,
)
from .turtle_tools import draw_polygon, polygon_points, regular_polygon, spiral, star

__version__ = "0.3.0"

__all__ = [
    "Entity",
    "QcatGame",
    "angle_between",
    "calculate",
    "clamp",
    "clean_numeric",
    "distance",
    "dot",
    "draw_polygon",
    "group_summary",
    "lerp",
    "load_csv",
    "load_json",
    "move_towards",
    "moving_average",
    "normalize",
    "normalize_columns",
    "polygon_points",
    "random_point_in_circle",
    "random_unit_vector",
    "regular_polygon",
    "rotate",
    "save_json",
    "spiral",
    "star",
    "summarize",
    "__version__",
]
