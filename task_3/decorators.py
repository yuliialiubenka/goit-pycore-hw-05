"""
Decorators module for log analysis.

This module provides reusable decorators for:
- Error handling in file operations
- Colored output for different message types
"""

from functools import wraps
from typing import Callable, Any
from colorama import Style


def colored_message(color: str) -> Callable:
    """
    Decorator to apply colored formatting to function output.

    Args:
        color: Colorama color constant (e.g., Fore.RED, Fore.GREEN).

    Returns:
        Decorator function that wraps the target function.

    Example:
        >>> @colored_message(Fore.RED)
        ... def error_msg():
        ...     return "Error occurred"
    """

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> str:
            result = func(*args, **kwargs)

            if isinstance(result, str):
                # Don't re-color if already colored
                if Style.RESET_ALL in result:
                    return result
                return f"{color}{result}{Style.RESET_ALL}"

            return result

        return wrapper

    return decorator


def handle_file_errors(func: Callable) -> Callable:
    """
    Decorator to handle file-related errors gracefully.

    Catches common file exceptions and returns None instead of crashing.
    The caller is responsible for checking the return value and displaying errors.

    Args:
        func: Function to wrap with error handling.

    Returns:
        Wrapped function that handles file exceptions gracefully.

    Example:
        >>> @handle_file_errors
        ... def read_log(file_path: Path):
        ...     return load_logs(file_path)
    """

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        try:
            return func(*args, **kwargs)
        except (FileNotFoundError, PermissionError, OSError):
            # Silently catch file errors and return None
            # Caller should handle None return value
            return None

    return wrapper
