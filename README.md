# Expense Tracker CLI

**A lightweight, zero-dependency command-line expense tracker built with Python's standard library.**

Manage your personal finances with ease using simple commands to add, list, summarize, and delete expenses. All data is automatically saved to `expenses.json`.

## Project Summary

This project is a command-line expense tracking application built entirely with Python's standard library, requiring no external dependencies. Created using Speckit, the application provides users with an intuitive interface to manage personal expenses through simple CLI commands. It supports expense categorization (food, transport, utilities, entertainment, health, other), date-based filtering, spending summaries with category breakdowns, and persistent JSON-based storage. The application includes comprehensive input validation, error handling, and is designed for ease of use with automatic data file initialization on first run. The project consists of 380+ lines of well-structured Python code, complete with a manual testing guide covering 60+ test cases.

## Quick Start

```bash
python main.py add --amount 25.50 --category food --description "Lunch"
python main.py list
python main.py summary
```

## Features

- ✅ Add, list, and delete expenses with validation
- ✅ Organize expenses by category (food, transport, utilities, entertainment, health, other)
- ✅ View spending summaries and category breakdowns
- ✅ Filter expenses by category and date range
- ✅ Auto-persisted JSON storage (created on first run)

## Requirements

- **Python 3.7+** only
- No external dependencies — uses only standard library (`json`, `argparse`, `datetime`, `os`, `uuid`)

## About

This project was created with **Speckit** — a rapid application development framework that streamlined the entire build process from requirements to testing.

## Installation

No installation needed. Just clone/download and run:

```bash
python main.py --help
```

## Usage Examples

### Add an Expense

```bash
# Add expense with all details
python main.py add --amount 25.50 --description "Lunch at cafe" --category food --date 2026-05-16

# Add expense (date defaults to today)
python main.py add --amount 15.00 --description "Taxi ride" --category transport

# Add expense with short description
python main.py add --amount 120.00 --description "Electric bill" --category utilities
```

### List Expenses

```bash
# List all expenses
python main.py list

# Filter by category
python main.py list --category food

# Filter by date range
python main.py list --from 2026-05-01 --to 2026-05-31

# Combine filters
python main.py list --category food --from 2026-05-01 --to 2026-05-31
```

### View Summary

```bash
# Total spending and category breakdown (all time)
python main.py summary

# Summary for specific date range
python main.py summary --from 2026-05-01 --to 2026-05-31
```

### Show Expense Details

```bash
# Show full details by ID (use full ID or prefix)
python main.py show abc12345
python main.py show abc
```

### Delete an Expense

```bash
# Delete by ID (use full ID or prefix)
python main.py delete abc12345
python main.py delete abc
```

## Data Format

Expenses are stored in `expenses.json`:

```json
{
  "version": "1.0",
  "expenses": [
    {
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "amount": 25.50,
      "description": "Lunch at cafe",
      "category": "food",
      "date": "2026-05-16",
      "timestamp": "2026-05-16T12:34:56.123456"
    }
  ]
}
```

## Valid Categories

- `food`
- `transport`
- `utilities`
- `entertainment`
- `health`
- `other`

## Validation Rules

### Input Validation
- **Amount**: Must be positive (> 0)
- **Description**: Cannot be empty, max 200 characters
- **Category**: Must be from valid categories list
- **Date**: Must be in YYYY-MM-DD format, cannot be in the future

### File Handling
- **Missing file**: `expenses.json` is auto-created on first run
- **Corrupted file**: Error message shown; user must fix or delete file manually
- **Empty database**: Shows "No expenses recorded yet."

## Error Handling

Invalid inputs are rejected with helpful error messages:

```
$ python main.py add --amount -10 --description "Test" --category food
Error: Amount must be positive. Got: -10

$ python main.py add --amount 25.50 --description "" --category food
Error: Description cannot be empty.

$ python main.py add --amount 25.50 --description "Test" --category invalid
Error: Invalid category. Must be one of: entertainment, food, health, other, transport, utilities

$ python main.py add --amount 25.50 --description "Test" --category food --date 2099-01-01
Error: Date cannot be in the future. Got: 2099-01-01
```

## Performance

- Fast startup (< 100ms)
- Efficient for up to 10,000+ records
- All operations complete in < 1 second

## File Structure

```
testproject/
├── main.py                          # Main CLI application
├── expenses.json                    # Data file (auto-created)
├── README.md                        # This file
└── .specify/
    ├── settings.json               # Spec-kit config
    └── artifacts/
        ├── constitution.md         # Project principles
        └── specification.md        # Full specification
```

## Testing

Manual testing checklist available in specification.md. Test commands:

```bash
# Test: Add multiple expenses
python main.py add --amount 25.50 --description "Lunch" --category food
python main.py add --amount 15.00 --description "Taxi" --category transport
python main.py add --amount 120.00 --description "Electric bill" --category utilities

# Test: List all
python main.py list

# Test: Summary
python main.py summary

# Test: Filter by category
python main.py list --category food

# Test: Show details
python main.py show <id-from-list>

# Test: Delete
python main.py delete <id-from-list>

# Test: Validation (should fail)
python main.py add --amount -10 --description "Test" --category food
```

## Exit Codes

- `0`: Success
- `1`: Invalid input or data file error
- `2`: File I/O error

## Author Notes

This is a minimal, spec-driven implementation focusing on:
- Simplicity (plain functions, no complex abstractions)
- Portability (standard library only)
- Manual operation and incremental delivery
- Direct JSON file persistence

All design decisions are documented in the project constitution.
