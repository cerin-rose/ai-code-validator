# Drop your AI-generated Python code here.
# This file is a placeholder with intentional issues to demo the validator.

import os


def add(a: int, b: int) -> int:
    return a + b


def get_user_input(name: str) -> str:
    # Intentional security issue: using eval on user input
    result = eval(name)  # noqa: S307 — remove this line to trigger bandit
    return result


def divide(a: float, b: float) -> float:
    return a / b  # no zero-division guard — intentional for demo
