#!/usr/bin/env python3
"""
Simple CLI Expense Tracker
Usage:
    python tracker.py add <amount> <category> <description>
    python tracker.py list
    python tracker.py total
    python tracker.py clear
"""

import json
import sys
import os
from datetime import datetime

DATA_FILE = "expenses.json"


def load_expenses():
    """Load expenses from JSON file."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []


def save_expenses(expenses):
    """Save expenses to JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=2)


def get_next_id(expenses):
    """Get the next available ID."""
    if not expenses:
        return 1
    return max(e.get("id", 0) for e in expenses) + 1


def format_currency(amount):
    """Format amount as currency."""
    return f"₹{amount:.2f}"


def add_expense(amount_str, category, description):
    """Add a new expense."""
    try:
        amount = float(amount_str)
        if amount <= 0:
            print("Error: Amount must be positive")
            return
    except ValueError:
        print("Error: Amount must be a valid number")
        return

    expenses = load_expenses()
    expense = {
        "id": get_next_id(expenses),
        "amount": amount,
        "category": category,
        "description": description,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    expenses.append(expense)
    save_expenses(expenses)
    print(f"Added: {format_currency(amount)} - {category} - {description}")


def list_expenses():
    """List all expenses in a formatted table."""
    expenses = load_expenses()
    if not expenses:
        print("No expenses found.")
        return

    # Calculate column widths
    id_width = max(len(str(e["id"])) for e in expenses)
    id_width = max(id_width, len("ID"))
    amount_width = max(len(format_currency(e["amount"])) for e in expenses)
    amount_width = max(amount_width, len("Amount"))
    cat_width = max(len(e["category"]) for e in expenses)
    cat_width = max(cat_width, len("Category"))
    desc_width = max(len(e["description"]) for e in expenses)
    desc_width = max(desc_width, len("Description"))
    date_width = max(len(e["date"]) for e in expenses)
    date_width = max(date_width, len("Date"))

    # Header
    header = f"{'ID':>{id_width}}  {'Amount':>{amount_width}}  {'Category':<{cat_width}}  {'Description':<{desc_width}}  {'Date':<{date_width}}"
    print(header)
    print("-" * len(header))

    # Rows
    for e in expenses:
        print(f"{e['id']:>{id_width}}  {format_currency(e['amount']):>{amount_width}}  {e['category']:<{cat_width}}  {e['description']:<{desc_width}}  {e['date']:<{date_width}}")


def show_total():
    """Show total amount spent."""
    expenses = load_expenses()
    total = sum(e["amount"] for e in expenses)
    count = len(expenses)
    print(f"Total expenses: {count}")
    print(f"Total amount: {format_currency(total)}")


def clear_expenses():
    """Clear all expenses."""
    if os.path.exists(DATA_FILE):
        os.remove(DATA_FILE)
        print("All expenses cleared.")
    else:
        print("No expenses to clear.")


def show_help():
    """Show help message."""
    print("Usage:")
    print("  python tracker.py add <amount> <category> <description>")
    print("  python tracker.py list")
    print("  python tracker.py total")
    print("  python tracker.py clear")


def main():
    if len(sys.argv) < 2:
        show_help()
        return

    command = sys.argv[1].lower()

    if command == "add":
        if len(sys.argv) < 5:
            print("Error: 'add' requires 3 arguments: amount, category, description")
            print("  python tracker.py add 250 food 'lunch at dhaba'")
            return
        add_expense(sys.argv[2], sys.argv[3], sys.argv[4])

    elif command == "list":
        list_expenses()

    elif command == "total":
        show_total()

    elif command == "clear":
        clear_expenses()

    else:
        print(f"Unknown command: {command}")
        show_help()


if __name__ == "__main__":
    main()
