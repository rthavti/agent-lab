"""Tiny calculator library used as an agent playground.

The bugs below are deliberate: they are the practice issues in ISSUES.md.
"""


def add(a: float, b: float) -> float:
    return a + b


def divide(a: float, b: float) -> float:
    """Divide a by b.

    Args:
        a: The dividend.
        b: The divisor.

    Returns:
        The quotient a / b.

    Raises:
        ValueError: If b is zero.
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def mean(values: list[float]) -> float:
    return sum(values) / len(values)  # BUG (issue 2): empty list crashes
