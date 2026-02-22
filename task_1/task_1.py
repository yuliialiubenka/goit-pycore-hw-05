from typing import Callable


def caching_fibonacci() -> Callable[[int], int]:
    """
    Create a cached Fibonacci function using a closure.

    Returns:
        A function that computes Fibonacci numbers with memoization.
    """
    cache: dict[int, int] = {}

    def fibonacci(n: int) -> int:
        """
        Compute the n-th Fibonacci number using recursion and cache.

        Args:
            n: Index of the Fibonacci number (0-based).

        Returns:
            The n-th Fibonacci number.
        """
        if n <= 0:
            return 0
        if n == 1:
            return 1
        if n in cache:
            return cache[n]

        # Cache computed value to avoid repeated recursive calls
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)

        return cache[n]

    return fibonacci


# For testing purposes
if __name__ == "__main__":
    FIRST_N = 10
    SECOND_N = 15

    fib = caching_fibonacci()

    print(fib(FIRST_N))
    print(fib(SECOND_N))
