"""رابط خط فرمان Qcat."""

from __future__ import annotations

import argparse

from .calculator import CalculationError, calculate, format_result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="ber",
        description="محاسبه‌گر سریع Qcat؛ نمونه: ber 'sqrt(81) + 2**3'",
    )
    parser.add_argument("expression", nargs="*", help="عبارت ریاضی")
    args = parser.parse_args(argv)

    if args.expression:
        expressions = [" ".join(args.expression)]
    else:
        print("Qcat ber — برای خروج exit یا Ctrl-D را وارد کنید.")
        expressions = []
        try:
            while True:
                expression = input("ber> ").strip()
                if expression.lower() in {"exit", "quit"}:
                    break
                if expression:
                    expressions.append(expression)
        except EOFError:
            pass

    for expression in expressions:
        try:
            print(format_result(calculate(expression)))
        except CalculationError as error:
            print(f"خطا: {error}")
            if args.expression:
                return 2
    return 0
