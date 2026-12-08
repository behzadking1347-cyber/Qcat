"""محاسبه‌گر سریع و امن برای دستور ``ber``."""

from __future__ import annotations

import ast
import math
import operator
from typing import Any


_BINARY_OPERATORS: dict[type[ast.operator], Any] = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}
_UNARY_OPERATORS: dict[type[ast.unaryop], Any] = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}
_FUNCTIONS = {
    "abs": abs,
    "ceil": math.ceil,
    "cos": math.cos,
    "floor": math.floor,
    "round": round,
    "sin": math.sin,
    "sqrt": math.sqrt,
    "tan": math.tan,
}
_CONSTANTS = {"pi": math.pi, "e": math.e, "tau": math.tau}


class CalculationError(ValueError):
    """خطای عبارت نامعتبر یا ناامن."""


def calculate(expression: str) -> int | float:
    """یک عبارت ریاضی ساده را بدون اجرای کد دلخواه محاسبه می‌کند."""
    if not expression or not expression.strip():
        raise CalculationError("عبارت خالی است.")
    try:
        tree = ast.parse(expression, mode="eval")
        result = _evaluate(tree.body)
    except (SyntaxError, ZeroDivisionError, OverflowError, TypeError, ValueError) as error:
        if isinstance(error, CalculationError):
            raise
        raise CalculationError(f"عبارت نامعتبر است: {expression}") from error
    if isinstance(result, complex) or not isinstance(result, (int, float)):
        raise CalculationError("نتیجه باید یک عدد حقیقی باشد.")
    return result


def _evaluate(node: ast.AST) -> int | float:
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
        return node.value
    if isinstance(node, ast.Name) and node.id in _CONSTANTS:
        return _CONSTANTS[node.id]
    if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPERATORS:
        return _UNARY_OPERATORS[type(node.op)](_evaluate(node.operand))
    if isinstance(node, ast.BinOp) and type(node.op) in _BINARY_OPERATORS:
        left, right = _evaluate(node.left), _evaluate(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 1000:
            raise CalculationError("توان بیش از حد بزرگ است.")
        return _BINARY_OPERATORS[type(node.op)](left, right)
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in _FUNCTIONS:
        if node.keywords or len(node.args) != 1:
            raise CalculationError("هر تابع دقیقاً یک آرگومان می‌گیرد.")
        return _FUNCTIONS[node.func.id](_evaluate(node.args[0]))
    raise CalculationError("فقط عملگرهای ریاضی و توابع مجاز پشتیبانی می‌شوند.")


def format_result(value: int | float) -> str:
    """نتیجه را بدون اعشار اضافی برای خروجی CLI قالب‌بندی می‌کند."""
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)
