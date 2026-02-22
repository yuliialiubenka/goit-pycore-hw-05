"""
Centralized constants for log analysis.
"""

from colorama import Fore

# Mapping of log levels to their display colors
LEVEL_COLORS = {
    "INFO": Fore.BLUE,
    "DEBUG": Fore.GREEN,
    "ERROR": Fore.RED,
    "WARNING": Fore.YELLOW,
}

# Standard log levels in display order
LOG_LEVELS = ["INFO", "DEBUG", "ERROR", "WARNING"]

# Table formatting
TABLE_SEPARATOR = "-" * 25
TABLE_HEADER = "Log Level        | Count"

# Log line format components
LOG_LINE_PARTS_COUNT = 4
LOG_LINE_FORMAT = "YYYY-MM-DD HH:MM:SS LEVEL Message..."
