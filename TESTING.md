# Manual Testing Guide

Complete these tests manually to verify the Expense Tracker implementation.

## Setup

```bash
cd c:\Users\AnshulMadnawatMAQSof\Desktop\testproject
python main.py --help
```

Expected: Help message displayed with available commands.

---

## Test Group 1: File Initialization

### Test 1.1: First Run - Auto-Create expenses.json
```bash
# Delete expenses.json if it exists
rm expenses.json  # or del expenses.json on Windows

# Run any command
python main.py list
```

Expected:
- `expenses.json` is created
- Output: "No expenses recorded yet."

### Test 1.2: Corrupted File - Error Handling
```bash
# Create corrupted JSON
echo "{ invalid json" > expenses.json

# Run any command
python main.py list
```

Expected:
- Error message: "expenses.json is corrupted or invalid JSON..."
- Exit code: 1
- Application stops gracefully

---

## Test Group 2: Add Expense

### Test 2.1: Valid Expense
```bash
python main.py add --amount 25.50 --description "Lunch at cafe" --category food
```

Expected:
- Output: "✓ Expense added: $25.50 - Lunch at cafe (food) on 2026-05-16"
- `expenses.json` contains the record

### Test 2.2: Default Date (Today)
```bash
python main.py add --amount 15.00 --description "Taxi" --category transport
```

Expected:
- Date defaults to today
- No --date parameter needed
- Expense added successfully

### Test 2.3: Negative Amount - Rejection
```bash
python main.py add --amount -10 --description "Test" --category food
```

Expected:
- Error: "Amount must be positive. Got: -10"
- No expense added
- Exit code: 1

### Test 2.4: Zero Amount - Rejection
```bash
python main.py add --amount 0 --description "Test" --category food
```

Expected:
- Error: "Amount must be positive. Got: 0"
- No expense added

### Test 2.5: Invalid Category
```bash
python main.py add --amount 25.50 --description "Test" --category invalid
```

Expected:
- Error message lists valid categories
- No expense added

### Test 2.6: Empty Description
```bash
python main.py add --amount 25.50 --description "" --category food
```

Expected:
- Error: "Description cannot be empty."
- No expense added

### Test 2.7: Future Date - Rejection
```bash
python main.py add --amount 25.50 --description "Test" --category food --date 2099-01-01
```

Expected:
- Error: "Date cannot be in the future. Got: 2099-01-01"
- No expense added

### Test 2.8: Invalid Date Format
```bash
python main.py add --amount 25.50 --description "Test" --category food --date 2026-13-01
```

Expected:
- Error: "Invalid date format or date does not exist..."
- No expense added

### Test 2.9: Valid Specific Date
```bash
python main.py add --amount 100.00 --description "Electricity" --category utilities --date 2026-05-15
```

Expected:
- Expense added with specified date
- Date displays as 2026-05-15

### Test 2.10: All Categories
```bash
# Test each category
python main.py add --amount 5 --description "Coffee" --category food
python main.py add --amount 10 --description "Bus" --category transport
python main.py add --amount 50 --description "Water" --category utilities
python main.py add --amount 20 --description "Movie" --category entertainment
python main.py add --amount 30 --description "Medicine" --category health
python main.py add --amount 15 --description "Misc" --category other
```

Expected:
- All expenses added successfully
- Database now has 6+ records

---

## Test Group 3: List Expenses

### Test 3.1: List All Expenses
```bash
python main.py list
```

Expected:
- Table format with headers: ID | Date | Description | Category | Amount
- All expenses shown
- Total line at bottom
- Total = sum of all amounts

### Test 3.2: Empty Database
```bash
rm expenses.json
python main.py list
```

Expected:
- Output: "No expenses recorded yet."

### Test 3.3: Filter by Category (Match)
```bash
python main.py list --category food
```

Expected:
- Only food expenses shown
- Total reflects filtered sum
- Shows count of matching records

### Test 3.4: Filter by Category (No Match)
```bash
python main.py list --category food --category nonexistent
python main.py list --category nonexistent
```

Expected:
- Error: "Invalid category..." or "No expenses found..."

### Test 3.5: Filter by Date Range (Valid)
```bash
python main.py list --from 2026-05-01 --to 2026-05-31
```

Expected:
- Only expenses within date range shown
- Total reflects filtered sum

### Test 3.6: Filter by Date Range (Invalid - Missing Parameter)
```bash
python main.py list --from 2026-05-01
```

Expected:
- Error: "--from and --to must be used together."

### Test 3.7: Filter by Date Range (Invalid - From > To)
```bash
python main.py list --from 2026-05-31 --to 2026-05-01
```

Expected:
- Error: "From date must be before or equal to to date"

### Test 3.8: Filter by Date Range (No Match)
```bash
python main.py list --from 2020-01-01 --to 2020-12-31
```

Expected:
- Output: "No expenses found for the specified period."

### Test 3.9: Combine Filters
```bash
python main.py list --category food --from 2026-05-01 --to 2026-05-31
```

Expected:
- Only food expenses in May shown
- Correct total

---

## Test Group 4: Show Expense

### Test 4.1: Show Valid Expense
```bash
# Get ID from list output
python main.py show <full-id>
```

Expected:
- Full expense details displayed
- All fields shown: ID, Description, Amount, Category, Date, Created

### Test 4.2: Show by ID Prefix
```bash
# Use first 8 characters of ID
python main.py show <id-prefix>
```

Expected:
- Expense found and displayed (prefix matching works)

### Test 4.3: Show Invalid ID
```bash
python main.py show nonexistent12345
```

Expected:
- Error: "Expense not found: nonexistent12345"

---

## Test Group 5: Delete Expense

### Test 5.1: Delete Valid Expense
```bash
# Get ID from list
python main.py delete <id>
```

Expected:
- Output: "✓ Expense deleted: [id] - [description] ($[amount])"
- Verify with `python main.py list` - expense gone

### Test 5.2: Delete by Prefix
```bash
python main.py delete <id-prefix>
```

Expected:
- Expense deleted (prefix matching works)

### Test 5.3: Delete Invalid ID
```bash
python main.py delete invalid12345
```

Expected:
- Error: "Expense not found: invalid12345"
- Database unchanged

### Test 5.4: Delete from Empty Database
```bash
rm expenses.json
python main.py delete someid
```

Expected:
- Error: "Expense not found: someid"

---

## Test Group 6: Summary

### Test 6.1: Summary All Time
```bash
python main.py summary
```

Expected:
- "Total Expenses: $[amount]"
- "Number of Records: [count]"
- Breakdown by category with count and amount
- Only categories with expenses shown
- Totals match list command

### Test 6.2: Summary Empty Database
```bash
rm expenses.json
python main.py summary
```

Expected:
- Output: "No expenses recorded yet."

### Test 6.3: Summary with Date Range (Valid)
```bash
python main.py summary --from 2026-05-01 --to 2026-05-31
```

Expected:
- "Total Expenses (2026-05-01 to 2026-05-31): $[amount]"
- Only expenses in range counted
- Breakdown shows only categories with expenses in range

### Test 6.4: Summary Date Range (Missing Parameter)
```bash
python main.py summary --from 2026-05-01
```

Expected:
- Error: "--from and --to must be used together."

### Test 6.5: Summary Date Range (From > To)
```bash
python main.py summary --from 2026-05-31 --to 2026-05-01
```

Expected:
- Error: "From date must be before or equal to to date"

### Test 6.6: Summary Date Range (No Match)
```bash
python main.py summary --from 2020-01-01 --to 2020-12-31
```

Expected:
- Output: "No expenses found for the specified period."

### Test 6.7: Summary Breakdown Accuracy
```bash
# Manually verify category breakdown matches list
python main.py list --category food
# Note total for food

python main.py summary
# Verify food total matches
```

Expected:
- Summary food amount matches filtered list total
- Count matches number of food expenses

---

## Test Group 7: Data Persistence

### Test 7.1: Data Survives Across Commands
```bash
python main.py add --amount 50 --description "Test1" --category food
python main.py add --amount 60 --description "Test2" --category food
python main.py list
```

Expected:
- Both expenses shown
- expenses.json contains both records

### Test 7.2: Manual Edit to JSON Works
```bash
# Add via CLI
python main.py add --amount 100 --description "Original" --category food

# Edit expenses.json manually (keep valid JSON format)
# Change description to "Modified"

# Verify change
python main.py show <id>
```

Expected:
- Show displays modified description
- Application correctly reads hand-edited JSON

### Test 7.3: Invalid Manual JSON Edit
```bash
# Edit expenses.json to create invalid JSON (e.g., missing quote)

# Run any command
python main.py list
```

Expected:
- Error: "expenses.json is corrupted or invalid JSON..."
- Graceful exit

---

## Test Group 8: Edge Cases

### Test 8.1: Very Large Amount
```bash
python main.py add --amount 999999999.99 --description "Test" --category other
python main.py summary
```

Expected:
- Large amounts handled correctly
- Displayed with proper formatting

### Test 8.2: Very Long Description (At Limit)
```bash
python main.py add --amount 10 --description "$(printf 'x%.0s' {1..200})" --category other
```

Expected:
- 200 character description accepted
- Truncated to 22 chars in list view (but full in show/details)

### Test 8.3: Very Long Description (Over Limit)
```bash
python main.py add --amount 10 --description "$(printf 'x%.0s' {1..201})" --category other
```

Expected:
- Error: "Description must be 200 characters or less."

### Test 8.4: Special Characters in Description
```bash
python main.py add --amount 25.50 --description 'Test "with" special $chars & symbols' --category food
python main.py show <id>
```

Expected:
- Special characters preserved correctly
- JSON escaping works

### Test 8.5: Decimal Amount Precision
```bash
python main.py add --amount 25.999 --description "Test" --category food
python main.py list
```

Expected:
- Amount stored correctly
- Displayed as $26.00 (or $25.99 depending on rounding)

### Test 8.6: Integer Amount
```bash
python main.py add --amount 50 --description "Test" --category food
python main.py show <id>
```

Expected:
- Converts to float correctly
- Displayed as $50.00

---

## Test Group 9: Help & Documentation

### Test 9.1: Main Help
```bash
python main.py --help
```

Expected:
- Help message shown
- All commands listed
- Description of each command

### Test 9.2: Command-Specific Help
```bash
python main.py add --help
python main.py list --help
python main.py summary --help
```

Expected:
- Help for each command showing required/optional arguments
- Default values shown
- Descriptions clear

---

## Summary Checklist

- [ ] File initialization works (auto-create, error on corruption)
- [ ] Add command validates all inputs
- [ ] List command displays table correctly
- [ ] Summary shows accurate totals
- [ ] Show command displays details
- [ ] Delete command removes records
- [ ] Date validation prevents future dates
- [ ] Category validation enforces allowed list
- [ ] Amount validation rejects negative/zero
- [ ] Data persists correctly in JSON
- [ ] Manual JSON edits work (when valid)
- [ ] Help/documentation complete
- [ ] All 5 commands work as specified
- [ ] No external dependencies required
- [ ] Performance acceptable (< 1 second per command)

---

**Test Date**: ___________  
**Tester**: ___________  
**All Tests Passed**: [ ] Yes [ ] No  
**Issues Found**: ___________
