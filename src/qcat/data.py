"""ابزارهای سبک برای خواندن، تبدیل و تحلیل داده با Pandas."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterable, Mapping

import pandas as pd


def load_csv(path: str | Path, **kwargs: Any) -> pd.DataFrame:
    """فایل CSV را می‌خواند و یک DataFrame برمی‌گرداند."""
    return pd.read_csv(path, **kwargs)


def load_json(path: str | Path, **kwargs: Any) -> pd.DataFrame:
    """فایل JSON را با ``pandas.read_json`` به DataFrame تبدیل می‌کند."""
    return pd.read_json(path, **kwargs)


def moving_average(values, window: int) -> pd.Series:
    """میانگین متحرک را به شکل Series محاسبه می‌کند."""
    if not isinstance(window, int) or isinstance(window, bool) or window < 1:
        raise ValueError("window باید عدد صحیحی بزرگ‌تر از صفر باشد.")
    return pd.Series(values, dtype="float64").rolling(window=window, min_periods=1).mean()


def summarize(data) -> pd.DataFrame:
    """خلاصهٔ آماری داده‌ها را با Pandas تولید می‌کند."""
    frame = data if isinstance(data, pd.DataFrame) else pd.DataFrame(data)
    return frame.describe(include="all")


def clean_numeric(data, columns: Iterable[str] | None = None) -> pd.DataFrame:
    """مقادیر متنی عددی را تبدیل و ردیف‌های نامعتبر را حذف می‌کند."""
    frame = data.copy() if isinstance(data, pd.DataFrame) else pd.DataFrame(data)
    selected = list(columns) if columns is not None else list(frame.columns)
    for column in selected:
        if column not in frame:
            raise KeyError(f"ستون پیدا نشد: {column}")
        frame[column] = pd.to_numeric(frame[column], errors="coerce")
    return frame.dropna(subset=selected).reset_index(drop=True)


def normalize_columns(data, columns: Iterable[str] | None = None) -> pd.DataFrame:
    """ستون‌های عددی را با روش min-max به بازهٔ صفر تا یک می‌برد."""
    frame = data.copy() if isinstance(data, pd.DataFrame) else pd.DataFrame(data)
    selected = list(columns) if columns is not None else list(frame.select_dtypes(include="number").columns)
    for column in selected:
        if column not in frame:
            raise KeyError(f"ستون پیدا نشد: {column}")
        values = pd.to_numeric(frame[column], errors="raise")
        minimum, maximum = values.min(), values.max()
        frame[column] = 0.0 if maximum == minimum else (values - minimum) / (maximum - minimum)
    return frame


def group_summary(data, by: str | list[str], value: str, agg: str = "mean") -> pd.DataFrame:
    """یک خلاصهٔ گروه‌بندی‌شده را با نام ستون‌های خوانا برمی‌گرداند."""
    frame = data if isinstance(data, pd.DataFrame) else pd.DataFrame(data)
    if by not in frame.columns if isinstance(by, str) else any(column not in frame.columns for column in by):
        raise KeyError("ستون گروه‌بندی پیدا نشد.")
    if value not in frame.columns:
        raise KeyError(f"ستون مقدار پیدا نشد: {value}")
    return frame.groupby(by, dropna=False)[value].agg(agg).reset_index(name=f"{value}_{agg}")


def save_json(data, path: str | Path, **kwargs: Any) -> Path:
    """DataFrame یا mapping را به JSON UTF-8 ذخیره می‌کند و مسیر را برمی‌گرداند."""
    destination = Path(path)
    if isinstance(data, pd.DataFrame):
        payload = data.to_dict(orient="records")
    else:
        payload = data
    destination.write_text(json.dumps(payload, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    return destination
