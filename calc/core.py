"""Tiny calculator library used as an agent playground.

The bugs below are deliberate: they are the practice issues in ISSUES.md.
"""


def add(a: float, b: float) -> float:
    return a + b


def divide(a: float, b: float) -> float:
    return a / b  # BUG (issue 1): ZeroDivisionError instead of a clear ValueError


def mean(values: list[float]) -> float:
    return sum(values) / len(values)  # BUG (issue 2): empty list crashes
