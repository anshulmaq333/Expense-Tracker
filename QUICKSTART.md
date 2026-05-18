# Quick Start Guide

Get the Expense Tracker CLI running in 5 minutes.

## 1. Verify Python Installation

```bash
python --version
```

Expected: Python 3.7 or higher

## 2. Navigate to Project

```bash
cd c:\Users\AnshulMadnawatMAQSof\Desktop\testproject
```

## 3. View Help

```bash
python main.py --help
```

Expected: Help text showing available commands

## 4. Add Your First Expense

```bash
python main.py add --amount 25.50 --description "Lunch at cafe" --category food
```

Expected:
```
✓ Expense added: $25.50 - Lunch at cafe (food) on 2026-05-16
```

Check that `expenses.json` was created in your project directory.

## 5. Add More Expenses

```bash
python main.py add --amount 15.00 --description "Taxi" --category transport
python main.py add --amount 120.00 --description "Electric bill" --category utilities
```

## 6. View All Expenses

```bash
python main.py list
```

Expected: Table with all three expenses and total.

## 7. View by Category

```bash
python main.py list --category food
```

Expected: Only food expenses shown.

## 8. View Summary

```bash
python main.py summary
```

Expected: Total spending and breakdown by category.

## 9. View Details

```bash
# Get the ID from list command, then:
python main.py show <id>
```

Expected: Full details of that expense.

## 10. Delete an Expense

```bash
# Get the ID from list command, then:
python main.py delete <id>
```

Expected: Expense deleted; verify with `python main.py list`

---

## Common Commands Reference

```bash
# Add expense
python main.py add --amount 25.50 --description "Coffee" --category food

# List all
python main.py list

# List by category
python main.py list --category food

# List by date range
python main.py list --from 2026-05-01 --to 2026-05-31

# Show details
python main.py show <id>

# Delete
python main.py delete <id>

# Summary all time
python main.py summary

# Summary by date
python main.py summary --from 2026-05-01 --to 2026-05-31
```

---

## Valid Categories

- food
- transport
- utilities
- entertainment
- health
- other

---

## Testing Tips

1. **Try invalid input** to see error messages:
   ```bash
   python main.py add --amount -10 --description "Test" --category food
   ```

2. **Try future date** to verify validation:
   ```bash
   python main.py add --amount 25 --description "Test" --category food --date 2099-01-01
   ```

3. **Try invalid category** to see help:
   ```bash
   python main.py add --amount 25 --description "Test" --category invalid
   ```

4. **Check the JSON file**:
   ```bash
   # On Windows:
   type expenses.json
   
   # On Mac/Linux:
   cat expenses.json
   ```

---

## Troubleshooting

**Q: "expenses.json is corrupted..."**  
A: Delete the file and run any command to auto-create it fresh:
```bash
del expenses.json
python main.py list
```

**Q: "Error: Amount must be positive..."**  
A: Use a positive number: `--amount 25.50` not `--amount -25.50`

**Q: "Error: Date cannot be in the future..."**  
A: Use today's date or earlier: `--date 2026-05-16`

**Q: "Error: Invalid category..."**  
A: Use one of: food, transport, utilities, entertainment, health, other

**Q: Command not found**  
A: Make sure you're in the project directory: `cd c:\Users\AnshulMadnawatMAQSof\Desktop\testproject`

---

## Next Steps

- See **README.md** for detailed documentation
- See **TESTING.md** for comprehensive test cases
- See **IMPLEMENTATION_SUMMARY.md** for technical details
- See **specification.md** for full feature specification
