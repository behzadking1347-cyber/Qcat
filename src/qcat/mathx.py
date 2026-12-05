"""محاسبات کاربردی، عملیات برداری و ابزارهای حرکت مبتنی بر NumPy."""

from __future__ import annotations

import math
from typing import Iterable

import numpy as np


def _vector(value) -> np.ndarray:
    values = np.asarray(value, dtype=float)
    if values.ndim != 1:
        raise ValueError("بردار باید یک آرایهٔ یک‌بعدی باشد.")
    return values


def clamp(value: float, minimum: float, maximum: float) -> float:
    """مقدار را در بازهٔ بستهٔ minimum تا maximum محدود می‌کند."""
    if minimum > maximum:
        raise ValueError("minimum نباید از maximum بزرگ‌تر باشد.")
    return max(minimum, min(value, maximum))


def distance(a, b) -> float:
    """فاصلهٔ اقلیدسی دو نقطه یا بردار هم‌اندازه را برمی‌گرداند."""
    first = np.asarray(a, dtype=float)
    second = np.asarray(b, dtype=float)
    if first.shape != second.shape:
        raise ValueError("دو ورودی باید شکل یکسانی داشته باشند.")
    return float(np.linalg.norm(first - second))


def normalize(vector) -> np.ndarray:
    """بردار را واحد می‌کند؛ برای بردار صفر، آرایهٔ صفر برمی‌گرداند."""
    values = _vector(vector)
    magnitude = np.linalg.norm(values)
    if magnitude == 0:
        return np.zeros_like(values, dtype=float)
    return values / magnitude


def lerp(start: float, end: float, amount: float) -> float:
    """درون‌یابی خطی؛ amount خارج از بازهٔ صفر تا یک نیز مجاز است."""
    return start + (end - start) * amount


def dot(a, b) -> float:
    """ضرب داخلی دو بردار هم‌اندازه."""
    first, second = _vector(a), _vector(b)
    if first.shape != second.shape:
        raise ValueError("دو بردار باید شکل یکسانی داشته باشند.")
    return float(np.dot(first, second))


def angle_between(a, b) -> float:
    """زاویهٔ بین دو بردار را بر حسب رادیان برمی‌گرداند."""
    first, second = normalize(a), normalize(b)
    if np.linalg.norm(first) == 0 or np.linalg.norm(second) == 0:
        return 0.0
    cosine = float(np.clip(np.dot(first, second), -1.0, 1.0))
    return float(math.acos(cosine))


def rotate(vector, radians: float) -> np.ndarray:
    """بردار دوبعدی را به اندازهٔ radians حول مبدأ می‌چرخاند."""
    values = _vector(vector)
    if values.size != 2:
        raise ValueError("rotate فقط برای بردارهای دوبعدی قابل استفاده است.")
    cosine, sine = math.cos(radians), math.sin(radians)
    return np.array([cosine * values[0] - sine * values[1], sine * values[0] + cosine * values[1]])


def move_towards(current, target, max_distance: float) -> np.ndarray:
    """از current به سمت target حداکثر به اندازهٔ مشخص‌شده حرکت می‌کند."""
    if max_distance < 0:
        raise ValueError("max_distance نمی‌تواند منفی باشد.")
    current_values, target_values = _vector(current), _vector(target)
    if current_values.shape != target_values.shape:
        raise ValueError("current و target باید شکل یکسانی داشته باشند.")
    delta = target_values - current_values
    length = np.linalg.norm(delta)
    if length <= max_distance or length == 0:
        return target_values.copy()
    return current_values + delta / length * max_distance


def random_unit_vector(dimension: int = 2, rng: np.random.Generator | None = None) -> np.ndarray:
    """یک بردار واحد تصادفی در فضای dimension تولید می‌کند."""
    if not isinstance(dimension, int) or isinstance(dimension, bool) or dimension < 1:
        raise ValueError("dimension باید عدد صحیح مثبت باشد.")
    generator = rng or np.random.default_rng()
    return normalize(generator.normal(size=dimension))


def random_point_in_circle(radius: float = 1.0, rng: np.random.Generator | None = None) -> np.ndarray:
    """نقطه‌ای تصادفی و یکنواخت درون دایرهٔ مرکز-مبدأ تولید می‌کند."""
    if radius < 0:
        raise ValueError("radius نمی‌تواند منفی باشد.")
    generator = rng or np.random.default_rng()
    angle = generator.uniform(0, 2 * math.pi)
    distance_from_center = radius * math.sqrt(generator.uniform())
    return np.array([math.cos(angle), math.sin(angle)]) * distance_from_center
