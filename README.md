# Python Core Homework 05

Solutions for Python Core homework assignment, module 5.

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
# Task 1: Salary Analysis
python task_1/task_1.py

# Task 2: Cat Information
python task_2/task_2.py

# Task 3: Directory Structure Visualization
python task_3/task_3.py <path_to_directory>

# Task 4: CLI Contact Assistant Bot
python task_4/main.py
```

## Implemented Functions

### Task 1: ``

### Task 2: ``

### Task 3: ``

### Task 4: CLI Contact Assistant Bot

Interactive console application for managing contacts with input validation,
error handling via decorators, and colored output.

**Available Commands:**

- `hello` - greeting
- `add <name> <phone>` - add contact
- `change <name> <phone>` - change phone number
- `phone <name>` - show phone number
- `all` - show all contacts
- `close` / `exit` - exit program

**Module Structure:**

- `main.py` - main entry point
- `input_parser.py` - user command parsing
- `handlers.py` - command handlers (add, change, view contacts)
- `decorators.py` - input error handling and output formatting
- `validators.py` - validation helpers for names and phones
- `messages.py` - formatted user-facing messages
- `message_texts.py` - centralized message text constants

## Project Structure

```
goit-pycore-hw-05/
├── task_4/
│   ├── main.py             # CLI bot entry point
│   ├── input_parser.py     # Command parser
│   ├── handlers.py         # Contact handlers
│   ├── decorators.py       # Decorators for errors/colors
│   ├── validators.py       # Input validators
│   ├── messages.py         # Message formatting
│   └── message_texts.py    # Message text constants
├── requirements.txt        # Dependencies
└── README.md              # Documentation
```

## Technologies

- Python 3.12+
- colorama for colored output
- Type hints for type safety
