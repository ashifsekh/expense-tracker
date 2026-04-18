# Expense Tracker - Agent Instructions

## Project Structure
- `tracker.py` - Single-file CLI application
- `expenses.json` - Data file (auto-created, in `.gitignore`)

## Commands

```bash
# Add expense
python tracker.py add <amount> <category> <description>
python tracker.py add 250 food "lunch at dhaba"

# List all expenses
python tracker.py list

# Show total spent
python tracker.py total

# Clear all expenses
python tracker.py clear
```

## Constraints
- Only built-in libraries: `json`, `sys`, `os`, `datetime`
- No external dependencies
- Formatted table output uses simple text alignment (no ASCII borders)
- Currency shown as `₹` (Indian Rupees)
