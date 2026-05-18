# Specification: Expense Tracker CLI

## Overview

A lightweight command-line application for tracking personal expenses. Users can add, view, filter, and manage expense records stored in a local JSON file. The application emphasizes simplicity, manual operation, and direct file-based persistence.

---

## Core Features

### 1. Add Expense
**What**: User can record a new expense with description, amount, category, and date.

**Command**:
```
python main.py add --amount 25.50 --description "Lunch at cafe" --category food --date 2026-05-16
```

**Input Parameters**:
- `--amount`: Required. Positive decimal number (e.g., 25.50). Must be > 0.
- `--description`: Required. Text describing the expense (max 200 characters).
- `--category`: Required. One of: food, transport, utilities, entertainment, health, other.
- `--date`: Optional. Date in YYYY-MM-DD format. Defaults to today if not provided.

**Output**:
```
✓ Expense added: $25.50 - Lunch at cafe (food) on 2026-05-16
```

**Validation Rules**:
- Amount must be a valid positive number
- Description cannot be empty
- Category must be from allowed list
- Date must be valid and not in future
- Reject and show error if validation fails

**Data Stored**:
```json
{
  "id": "unique-id",
  "amount": 25.50,
  "description": "Lunch at cafe",
  "category": "food",
  "date": "2026-05-16",
  "timestamp": "2026-05-16T12:34:56"
}
```

---

### 2. List Expenses
**What**: User can view all expenses or filter by category/date range.

**Command**:
```
python main.py list
python main.py list --category food
python main.py list --from 2026-05-01 --to 2026-05-31
```

**Output** (default - all expenses):
```
ID     | Date       | Description          | Category      | Amount
-------|------------|----------------------|---------------|--------
abc123 | 2026-05-16 | Lunch at cafe        | food          | $25.50
def456 | 2026-05-15 | Taxi ride            | transport     | $15.00
ghi789 | 2026-05-14 | Electric bill        | utilities     | $120.00

Total: $160.50
```

**Options**:
- `--category`: Filter by single category (food, transport, utilities, entertainment, health, other)
- `--from`: Start date (YYYY-MM-DD) for date range filter
- `--to`: End date (YYYY-MM-DD) for date range filter
- Both `--from` and `--to` must be provided together
- If no expenses match filter, show: "No expenses found."

**Edge Cases**:
- Empty database: "No expenses recorded yet."
- Invalid category: Show error "Invalid category. Must be one of: food, transport, utilities, entertainment, health, other"
- From date > to date: Show error "From date must be before or equal to to date"

---

### 3. View Expense Details
**What**: User can view full details of a specific expense by ID.

**Command**:
```
python main.py show abc123
```

**Output**:
```
Expense: abc123
Description: Lunch at cafe
Amount: $25.50
Category: food
Date: 2026-05-16
Created: 2026-05-16T12:34:56
```

**Validation**:
- If ID not found, show error: "Expense not found: abc123"

---

### 4. Delete Expense
**What**: User can remove an expense record by ID.

**Command**:
```
python main.py delete abc123
```

**Output**:
```
✓ Expense deleted: abc123 - Lunch at cafe ($25.50)
```

**Validation**:
- If ID not found, show error: "Expense not found: abc123"

---

### 5. Summary
**What**: User can view summary statistics: total spending, breakdown by category.

**Command**:
```
python main.py summary
python main.py summary --from 2026-05-01 --to 2026-05-31
```

**Output** (default - all time):
```
Total Expenses: $160.50
Number of Records: 3

Breakdown by Category:
  food: $25.50 (1 expense)
  transport: $15.00 (1 expense)
  utilities: $120.00 (1 expense)
```

**With Date Range**:
```
Total Expenses (2026-05-01 to 2026-05-31): $160.50
Number of Records: 3

Breakdown by Category:
  food: $25.50 (1 expense)
  transport: $15.00 (1 expense)
  utilities: $120.00 (1 expense)
```

**Edge Cases**:
- No expenses: "No expenses found for the specified period."
- Empty database: "No expenses recorded yet."

---

## Data Persistence

### File: `expenses.json`

**Format**:
```json
{
  "version": "1.0",
  "expenses": [
    {
      "id": "unique-uuid",
      "amount": 25.50,
      "description": "Lunch at cafe",
      "category": "food",
      "date": "2026-05-16",
      "timestamp": "2026-05-16T12:34:56"
    }
  ]
}
```

**Behavior**:
- Auto-create if missing: Application creates empty `expenses.json` on first run
- Error on corruption: If file exists but contains invalid JSON, show error:
  ```
  Error: expenses.json is corrupted or invalid JSON. Fix manually or delete to start fresh.
  ```
  Application exits with code 1.
- Simple JSON format (not nested beyond one level)

---

## CLI Interface & Validation

### Entry Point: `main.py`

**Responsibilities**:
1. Parse command-line arguments using `argparse`
2. Validate all user input at the boundary
3. Reject invalid input with clear error messages
4. Call internal functions with validated data
5. Display results

**Validation Examples**:
```
$ python main.py add --amount -10 --description "Test" --category food
Error: Amount must be positive. Got: -10

$ python main.py add --amount 25.50 --description "" --category food
Error: Description cannot be empty.

$ python main.py add --amount 25.50 --description "Test" --category invalid
Error: Invalid category. Must be one of: food, transport, utilities, entertainment, health, other

$ python main.py add --amount 25.50 --description "Test" --category food --date 2099-01-01
Error: Date cannot be in the future. Got: 2099-01-01

$ python main.py add --amount 25.50 --description "Test" --category food --date 2026-13-01
Error: Invalid date format or date does not exist. Expected: YYYY-MM-DD

$ python main.py list --from 2026-05-15
Error: --from and --to must be used together.
```

### Error Exit Codes
- `0`: Success
- `1`: Invalid input or data file error
- `2`: File I/O error
- `1`: Unhandled exception (general error)

---

## Behavior & Edge Cases

### Database Initialization
- **First run**: Application auto-creates `expenses.json` with empty structure
- **Subsequent runs**: Load existing data from file

### Concurrent Access
- Not a concern: Designed for single-user, manual operation
- No locking mechanism needed

### Data Integrity
- Read entire file before operations
- Write entire file after modifications
- Validation occurs on read (check JSON integrity)

### ID Generation
- Use UUID or timestamp-based unique ID
- Ensure uniqueness across all records

### Date Handling
- Accept dates in YYYY-MM-DD format only
- Validate dates are real (no Feb 30, etc.)
- Reject future dates
- Use `datetime` standard library for date validation

### Currency Handling
- All amounts in default currency (USD)
- Display with two decimal places ($XX.XX)
- Accept user input as decimals (25.50, 100, etc.)

---

## User Workflows

### Workflow 1: Record Daily Expense
```
python main.py add --amount 5.50 --description "Coffee" --category food
# Output: ✓ Expense added...
```

### Workflow 2: View Month's Spending
```
python main.py summary --from 2026-05-01 --to 2026-05-31
# Output: Total spending for May, breakdown by category
```

### Workflow 3: Find Specific Expense
```
python main.py list --category food
# Output: All food expenses
python main.py show abc123
# Output: Full details of that expense
```

### Workflow 4: Correct a Mistake
```
python main.py list
# Output: All expenses; user finds the ID
python main.py delete abc123
# Output: ✓ Expense deleted...
python main.py add --amount 30.00 --description "Corrected entry" --category food
# Output: ✓ Expense added...
```

---

## Help & Usage

**Command**:
```
python main.py --help
```

**Output**:
```
usage: main.py [-h] {add,list,show,delete,summary} ...

Expense Tracker - A simple CLI for tracking personal expenses.

positional arguments:
  {add,list,show,delete,summary}
    add                 Add a new expense
    list                List all expenses (with optional filters)
    show                Show details of a specific expense
    delete              Delete an expense by ID
    summary             Show expense summary statistics

optional arguments:
  -h, --help            show this help message and exit
```

**Per-Command Help**:
```
python main.py add --help
usage: main.py add [-h] --amount AMOUNT --description DESCRIPTION 
                   --category {food,transport,utilities,entertainment,health,other}
                   [--date DATE]

Add a new expense

optional arguments:
  -h, --help            show this help message and exit
  --amount AMOUNT       Amount in currency (required, must be positive)
  --description DESCRIPTION
                        Description of expense (required, max 200 chars)
  --category {food,transport,utilities,entertainment,health,other}
                        Expense category (required)
  --date DATE           Date in YYYY-MM-DD format (optional, defaults to today)
```

---

## Testing Checklist (Manual)

### Add Expense Tests
- [ ] Add valid expense with all parameters
- [ ] Add expense with default date (today)
- [ ] Reject negative amount
- [ ] Reject zero amount
- [ ] Reject empty description
- [ ] Reject invalid category
- [ ] Reject future date
- [ ] Reject invalid date format
- [ ] Verify data saved to expenses.json

### List Expense Tests
- [ ] List all expenses (empty database)
- [ ] List all expenses (multiple records)
- [ ] Filter by category (valid category)
- [ ] Filter by category (invalid category)
- [ ] Filter by date range (valid range)
- [ ] Filter by date range (from > to - error)
- [ ] Filter by date range (no matches)
- [ ] Show total at bottom of list

### Show Expense Tests
- [ ] Show valid expense by ID
- [ ] Show invalid ID (error)

### Delete Expense Tests
- [ ] Delete valid expense
- [ ] Delete invalid ID (error)
- [ ] Verify deletion reflected in list

### Summary Tests
- [ ] Summary of all expenses
- [ ] Summary with date range
- [ ] Summary of empty database
- [ ] Breakdown by category shows correct counts

### File Handling Tests
- [ ] First run creates expenses.json
- [ ] Second run loads existing data
- [ ] Corrupted JSON shows error and exits
- [ ] Manual edit to expenses.json works (if valid JSON)

---

## Non-Functional Requirements

### Performance
- Commands complete in < 1 second
- No performance issues with up to 10,000 expense records

### Portability
- Runs on Windows, macOS, Linux
- Uses only Python standard library
- No external dependencies

### Simplicity
- Code is readable and direct
- No unnecessary abstractions
- Plain functions and dictionaries

---

**Specification Status**: Complete  
**Last Updated**: May 16, 2026  
**Version**: 1.0
