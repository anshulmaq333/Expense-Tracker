#!/usr/bin/env python3
"""
Expense Tracker - A simple CLI for tracking personal expenses.
Standard library only: json, argparse, datetime, os, uuid.
"""

import json
import argparse
import os
from datetime import datetime, date
from uuid import uuid4


DATA_FILE = "expenses.json"
VALID_CATEGORIES = {"food", "transport", "utilities", "entertainment", "health", "other"}


def load_expenses():
    """
    Load expenses from JSON file.
    Auto-create if missing. Error if corrupted.
    Returns: dict with expenses list
    """
    if not os.path.exists(DATA_FILE):
        # Auto-create on first run
        initial_data = {"version": "1.0", "expenses": []}
        save_expenses(initial_data)
        return initial_data
    
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
        return data
    except json.JSONDecodeError:
        print(f"Error: {DATA_FILE} is corrupted or invalid JSON. Fix manually or delete to start fresh.")
        exit(1)
    except IOError as e:
        print(f"Error reading {DATA_FILE}: {e}")
        exit(2)


def save_expenses(data):
    """Save expenses to JSON file."""
    try:
        with open(DATA_FILE, "w") as f:
            json.dump(data, f, indent=2)
    except IOError as e:
        print(f"Error writing to {DATA_FILE}: {e}")
        exit(2)


def validate_amount(amount_str):
    """Validate amount is positive number. Return float or None if invalid."""
    try:
        amount = float(amount_str)
        if amount <= 0:
            print(f"Error: Amount must be positive. Got: {amount}")
            return None
        return amount
    except ValueError:
        print(f"Error: Amount must be a valid number. Got: {amount_str}")
        return None


def validate_date(date_str):
    """Validate date format YYYY-MM-DD. Return date object or None if invalid."""
    try:
        parsed_date = datetime.strptime(date_str, "%Y-%m-%d").date()
        today = date.today()
        if parsed_date > today:
            print(f"Error: Date cannot be in the future. Got: {date_str}")
            return None
        return parsed_date
    except ValueError:
        print(f"Error: Invalid date format or date does not exist. Expected: YYYY-MM-DD. Got: {date_str}")
        return None


def validate_category(category):
    """Validate category is in allowed list."""
    if category not in VALID_CATEGORIES:
        valid = ", ".join(sorted(VALID_CATEGORIES))
        print(f"Error: Invalid category. Must be one of: {valid}")
        return False
    return True


def validate_description(description):
    """Validate description is not empty."""
    if not description or not description.strip():
        print("Error: Description cannot be empty.")
        return False
    if len(description) > 200:
        print("Error: Description must be 200 characters or less.")
        return False
    return True


def add_expense(args):
    """Add a new expense to the database."""
    # Validate inputs at CLI boundary
    amount = validate_amount(args.amount)
    if amount is None:
        return
    
    if not validate_category(args.category):
        return
    
    if not validate_description(args.description):
        return
    
    # Determine date
    if args.date:
        expense_date = validate_date(args.date)
        if expense_date is None:
            return
    else:
        expense_date = date.today()
    
    # Load data
    data = load_expenses()
    
    # Create expense record
    expense = {
        "id": str(uuid4()),
        "amount": amount,
        "description": args.description.strip(),
        "category": args.category,
        "date": str(expense_date),
        "timestamp": datetime.now().isoformat()
    }
    
    # Add to database
    data["expenses"].append(expense)
    save_expenses(data)
    
    print(f"✓ Expense added: ${amount:.2f} - {expense['description']} ({args.category}) on {expense_date}")


def list_expenses(args):
    """List expenses with optional category filter."""
    data = load_expenses()
    expenses = data["expenses"]
    
    if not expenses:
        print("No expenses recorded yet.")
        return
    
    # Apply filters
    filtered = expenses
    
    if args.category:
        if not validate_category(args.category):
            return
        filtered = [e for e in filtered if e["category"] == args.category]
        if not filtered:
            print(f"No expenses found in category: {args.category}")
            return
    
    if args.from_date or args.to_date:
        if (args.from_date and not args.to_date) or (args.to_date and not args.from_date):
            print("Error: --from and --to must be used together.")
            return
        
        from_date = validate_date(args.from_date)
        to_date = validate_date(args.to_date)
        if from_date is None or to_date is None:
            return
        
        if from_date > to_date:
            print("Error: From date must be before or equal to to date")
            return
        
        filtered = [e for e in filtered if from_date <= datetime.strptime(e["date"], "%Y-%m-%d").date() <= to_date]
        if not filtered:
            print("No expenses found for the specified period.")
            return
    
    # Display table
    print("\n{:<8} | {:<10} | {:<22} | {:<13} | {:<10}".format(
        "ID", "Date", "Description", "Category", "Amount"))
    print("-" * 70)
    
    total = 0
    for expense in filtered:
        id_short = expense["id"][:8]
        print("{:<8} | {:<10} | {:<22} | {:<13} | ${:<9.2f}".format(
            id_short,
            expense["date"],
            expense["description"][:22],
            expense["category"],
            expense["amount"]
        ))
        total += expense["amount"]
    
    print("-" * 70)
    print(f"Total: ${total:.2f}")


def show_expense(args):
    """Show details of a specific expense by ID."""
    data = load_expenses()
    
    # Find expense by ID (can match by prefix)
    expense = None
    for e in data["expenses"]:
        if e["id"].startswith(args.id):
            expense = e
            break
    
    if not expense:
        print(f"Error: Expense not found: {args.id}")
        return
    
    print(f"\nExpense: {expense['id']}")
    print(f"Description: {expense['description']}")
    print(f"Amount: ${expense['amount']:.2f}")
    print(f"Category: {expense['category']}")
    print(f"Date: {expense['date']}")
    print(f"Created: {expense['timestamp']}")


def delete_expense(args):
    """Delete an expense by ID."""
    data = load_expenses()
    
    # Find expense by ID (can match by prefix)
    expense = None
    index = None
    for i, e in enumerate(data["expenses"]):
        if e["id"].startswith(args.id):
            expense = e
            index = i
            break
    
    if expense is None:
        print(f"Error: Expense not found: {args.id}")
        return
    
    # Delete from list
    del data["expenses"][index]
    save_expenses(data)
    
    print(f"✓ Expense deleted: {expense['id']} - {expense['description']} (${expense['amount']:.2f})")


def summary(args):
    """Show summary statistics: total spending, breakdown by category."""
    data = load_expenses()
    expenses = data["expenses"]
    
    if not expenses:
        print("No expenses recorded yet.")
        return
    
    # Apply date filter if provided
    filtered = expenses
    if args.from_date or args.to_date:
        if (args.from_date and not args.to_date) or (args.to_date and not args.from_date):
            print("Error: --from and --to must be used together.")
            return
        
        from_date = validate_date(args.from_date)
        to_date = validate_date(args.to_date)
        if from_date is None or to_date is None:
            return
        
        if from_date > to_date:
            print("Error: From date must be before or equal to to date")
            return
        
        filtered = [e for e in filtered if from_date <= datetime.strptime(e["date"], "%Y-%m-%d").date() <= to_date]
        if not filtered:
            print("No expenses found for the specified period.")
            return
    
    # Calculate totals
    total = sum(e["amount"] for e in filtered)
    category_totals = {}
    category_counts = {}
    
    for expense in filtered:
        cat = expense["category"]
        category_totals[cat] = category_totals.get(cat, 0) + expense["amount"]
        category_counts[cat] = category_counts.get(cat, 0) + 1
    
    # Display summary
    if args.from_date and args.to_date:
        print(f"Total Expenses ({args.from_date} to {args.to_date}): ${total:.2f}")
    else:
        print(f"Total Expenses: ${total:.2f}")
    
    print(f"Number of Records: {len(filtered)}")
    print("\nBreakdown by Category:")
    
    for cat in sorted(VALID_CATEGORIES):
        if cat in category_totals:
            count = category_counts[cat]
            amount = category_totals[cat]
            plural = "expense" if count == 1 else "expenses"
            print(f"  {cat}: ${amount:.2f} ({count} {plural})")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Expense Tracker - A simple CLI for tracking personal expenses."
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new expense")
    add_parser.add_argument(
        "--amount", required=True,
        help="Amount in currency (required, must be positive)"
    )
    add_parser.add_argument(
        "--description", required=True,
        help="Description of expense (required, max 200 chars)"
    )
    add_parser.add_argument(
        "--category", required=True,
        help=f"Expense category (required). One of: {', '.join(sorted(VALID_CATEGORIES))}"
    )
    add_parser.add_argument(
        "--date", default=None,
        help="Date in YYYY-MM-DD format (optional, defaults to today)"
    )
    add_parser.set_defaults(func=add_expense)
    
    # List command
    list_parser = subparsers.add_parser("list", help="List all expenses (with optional filters)")
    list_parser.add_argument(
        "--category", default=None,
        help="Filter by category"
    )
    list_parser.add_argument(
        "--from", dest="from_date", default=None,
        help="Start date (YYYY-MM-DD) for date range filter"
    )
    list_parser.add_argument(
        "--to", dest="to_date", default=None,
        help="End date (YYYY-MM-DD) for date range filter"
    )
    list_parser.set_defaults(func=list_expenses)
    
    # Show command
    show_parser = subparsers.add_parser("show", help="Show details of a specific expense")
    show_parser.add_argument(
        "id", help="Expense ID (or prefix)"
    )
    show_parser.set_defaults(func=show_expense)
    
    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete an expense by ID")
    delete_parser.add_argument(
        "id", help="Expense ID (or prefix)"
    )
    delete_parser.set_defaults(func=delete_expense)
    
    # Summary command
    summary_parser = subparsers.add_parser("summary", help="Show expense summary statistics")
    summary_parser.add_argument(
        "--from", dest="from_date", default=None,
        help="Start date (YYYY-MM-DD) for date range"
    )
    summary_parser.add_argument(
        "--to", dest="to_date", default=None,
        help="End date (YYYY-MM-DD) for date range"
    )
    summary_parser.set_defaults(func=summary)
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    args.func(args)


if __name__ == "__main__":
    main()
