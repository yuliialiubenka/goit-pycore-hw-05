"""
Messages module for log analysis tool.

This module provides user-friendly message functions with colored formatting:
- Error messages (red)
- Warning messages (yellow)
"""

from colorama import Fore
from decorators import colored_message


@colored_message(Fore.RED)
def error_message(msg: str) -> str:
    """Create a red error message."""
    return msg


@colored_message(Fore.YELLOW)
def warning_message(msg: str) -> str:
    """Create a yellow warning message."""
    return msg
