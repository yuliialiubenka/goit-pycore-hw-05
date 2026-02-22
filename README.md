# Python Core Homework 05

Solutions for Python Core homework assignment, module 5. 
This homework demonstrates the use of functional programming, built-in Python modules, closures, generators, decorators, and modular architecture.

## Quick Start

### 1. Activate Virtual Environment

**Windows:**

```bash
.venv/Scripts/activate
```

**Mac/Linux:**

```bash
source .venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Tasks

```bash
# Task 1: Cached Fibonacci
python task_1/task_1.py

# Task 2: Number generator and profit
python task_2/task_2.py

# Task 3: Log analysis (all records)
python task_3/main.py task_3/sample.log

# Task 3: Log analysis (filter by level)
python task_3/main.py task_3/sample.log error

# Task 4: CLI assistant bot
python task_4/main.py
```

## Tasks Overview

### Task 1: Cached Fibonacci

Implemented `caching_fibonacci()` function that returns inner `fibonacci(n)` function with memoization via closure.

**Technologies:**

- Closures for cache storage
- Recursion for Fibonacci number calculation
- Memoization for performance optimization

**Usage Example:**

```python
fib = caching_fibonacci()
print(fib(10))  # 55
print(fib(15))  # 610
```

### Task 2: Number Generator and Profit Calculation

Created `generator_numbers(text)` generator to extract real numbers from text and `sum_profit(text, func)` function to sum them.

**Technologies:**

- Generators for lazy evaluation
- Regular expressions (re) for number extraction
- `Decimal` for precise financial calculations
- Higher-order functions (passing generator as parameter)

**Usage Example:**

```python
text = "Total income of the employee consists of several parts: 1000.01 as base income, supplemented by additional income 27.45 and 324.00 dollars."
total = sum_profit(text, generator_numbers)
print(f"Total income: {total}")  # 1351.46
```

### Task 3: Log File Analysis

System for parsing and analyzing log files with the ability to filter by log level.

**Technologies:**

- Modular architecture (7 modules)
- `pathlib.Path` for file operations
- Decorators for error handling
- `colorama` for colored output
- List comprehension for filtering (functional programming)

**Functions:**

- `parse_log_line(line: str)` — parse log line
- `load_logs(file_path: str)` — load log file
- `filter_logs_by_level(logs, level)` — filter by level
- `count_logs_by_level(logs)` — count log records
- `display_log_counts(counts)` — display summary table
- `display_filtered_logs(logs, level)` — display filtered records

**Usage Examples:**

```bash
# Show all logs with counts
python task_3/main.py task_3/sample.log

# Filter by level (case-insensitive)
python task_3/main.py task_3/sample.log error
python task_3/main.py task_3/sample.log warning
python task_3/main.py task_3/sample.log info
```

### Task 4: CLI Contact Assistant Bot

Interactive console application for contact management with input validation and error handling.

**Technologies:**

- Modular architecture (7 modules)
- Decorators for error handling and output formatting
- `colorama` for colored messages
- Validation for names and phones (10 digits)
- Dictionary for contact storage

**Available Commands:**

- `hello` — greeting
- `add <name> <phone>` — add contact
- `change <name> <phone>` — change phone
- `phone <name>` — show phone number
- `all` — show all contacts
- `close` / `exit` — exit program

**Usage Examples:**

```bash
python task_4/main.py

# In interactive mode:
>>> add John 1234567890
>>> phone John
>>> change John 0987654321
>>> all
>>> close
```

## Project Structure

```
goit-pycore-hw-05/
├── task_1/
│   └── task_1.py              # Task 1: Cached Fibonacci
├── task_2/
│   └── task_2.py              # Task 2: Number generator + summation
├── task_3/                    # Task 3: Log file analysis
│   ├── main.py                # Entry point
│   ├── log_parser.py          # Log parsing
│   ├── log_analysis.py        # Filtering and counting
│   ├── display.py             # Colored output
│   ├── decorators.py          # Error handling decorators
│   ├── messages.py            # Message functions
│   ├── constants.py           # Constants (colors, levels)
│   └── sample.log             # Sample log file
├── task_4/                    # Task 4: CLI contact bot
│   ├── main.py                # Entry point
│   ├── input_parser.py        # Command parsing
│   ├── handlers.py            # Command handlers
│   ├── decorators.py          # Decorators
│   ├── validators.py          # Input validation
│   ├── messages.py            # Message formatting
│   └── message_texts.py       # Message texts
├── requirements.txt           # Dependencies
└── README.md                  # Documentation
```

## Technologies and Concepts

- **Python 3.12+** — modern version with support for all features
- **Functional Programming:**
    - Closures
    - Generators
    - List comprehension
    - Higher-order functions
- **Decorators** — for error handling and output formatting
- **Type hints** — for type safety
- **colorama** — colored terminal output
- **pathlib** — modern file path handling
- **re (regular expressions)** — for text parsing
- **Decimal** — precise financial calculations
- **Modular architecture** — code separation into logical modules
