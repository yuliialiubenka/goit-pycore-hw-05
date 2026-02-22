import sys
from pathlib import Path
from colorama import init

from log_parser import load_logs
from log_analysis import filter_logs_by_level, count_logs_by_level
from display import display_log_counts, display_filtered_logs
from messages import error_message, warning_message

# Initialize colorama for Windows compatibility
init(autoreset=True)


def main() -> None:
    """
    Entry point for log analysis script.

    Parses command-line arguments, loads the log file, and displays
    the analysis results with optional filtering by log level.
    """
    if len(sys.argv) < 2:
        print(
            warning_message("Usage: python task_3/main.py /path/to/logfile.log [level]")
        )
        return

    file_path = Path(sys.argv[1])
    level_arg = sys.argv[2] if len(sys.argv) > 2 else None

    # Validate file path exists
    if not file_path.exists():
        print(error_message(f"File not found: {file_path}"))
        return

    if not file_path.is_file():
        print(error_message(f"Path is not a file: {file_path}"))
        return

    # Load and analyze logs (error handling via decorator)
    logs = load_logs(str(file_path))

    if logs is None:
        print(error_message("Failed to read or parse the log file"))
        return

    # Display log counts
    counts = count_logs_by_level(logs)

    display_log_counts(counts)

    # Display filtered logs if level specified
    if level_arg:
        filtered = filter_logs_by_level(logs, level_arg)

        display_filtered_logs(filtered, level_arg)


if __name__ == "__main__":
    main()
