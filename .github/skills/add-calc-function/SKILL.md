---
name: add-calc-function
description: Use when adding a new function to the calc library. Covers implementation, input validation, tests and README update.
---

# Adding a function to calc

1. Implement it in `calc/core.py` with type hints and a Google-style docstring.
2. Validate inputs. Raise `ValueError` with a clear message for invalid ones.
3. Export it from `calc/__init__.py` (import and `__all__`).
4. Add tests in `tests/test_core.py`: one happy path, one edge case, one invalid-input case (`pytest.raises(ValueError)`).
5. Run `pytest -q`. Every test must pass.
6. Add the function to the "Functions" list in `README.md`.
