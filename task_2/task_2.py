from decimal import Decimal
from typing import Callable, Generator
import re


def generator_numbers(text: str) -> Generator[Decimal, None, None]:
    """
    Yield all valid real numbers found in the text.

    Valid numbers are separated by spaces on both sides.

    Args:
        text: Input text to analyze.

    Yields:
        Floating-point numbers found in the text.
    """
    # Match numbers that are surrounded by spaces:
    # (?<=\s)  - left boundary is a whitespace character
    # (?:...)  - non-capturing group for the number pattern
    # \d+\.\d+ - integer and fractional part (e.g., 1000.01)
    # |        - or
    # \d+     - integer part only (e.g., 324)
    # (?=\s)  - right boundary is a whitespace character
    pattern = r"(?<=\s)(?:\d+\.\d+|\d+)(?=\s)"

    for match in re.finditer(pattern, text):
        yield Decimal(match.group())


def sum_profit(
    text: str,
    func: Callable[[str], Generator[Decimal, None, None]],
) -> Decimal:
    """
    Calculate the total sum of numbers extracted by the generator function.

    Args:
        text: Input text to analyze.
        func: Generator function used to extract numbers from the text.

    Returns:
        Sum of all extracted numbers.
    """
    total = sum(func(text), Decimal("0"))

    return total.quantize(Decimal("0.01"))


# For testing purposes
if __name__ == "__main__":
    SAMPLE_TEXT = (
        "The employee's total income consists of several parts: "
        "1000.01 as the base income, supplemented by additional revenues "
        "27.45 and 324.00 dollars."
    )

    total_income = sum_profit(SAMPLE_TEXT, generator_numbers)

    print(f"Total income: {total_income:.2f}")
