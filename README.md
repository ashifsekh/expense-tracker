# Expense Tracker

A simple, lightweight command-line expense tracker built in Python. Track your daily expenses without any external dependencies or complex setup.

---

## Features

- **Add Expenses** - Record expenses with amount, category, and description
- **List All Expenses** - View all recorded expenses in a clean, formatted table
- **View Total** - See your total spending at a glance
- **Clear Data** - Remove all expenses with a single command
- **Persistent Storage** - Data is automatically saved to a local JSON file
- **Zero Dependencies** - Uses only Python's built-in libraries
- **Auto-initialization** - Creates data file automatically on first run
- **Input Validation** - Handles invalid inputs and edge cases gracefully

---

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/expense-tracker.git
   cd expense-tracker
   ```

2. **Ensure Python is installed** (Python 3.7 or higher recommended)
   ```bash
   python --version
   ```

That's it! No additional dependencies to install.

---

## Usage

Run the tracker using Python:

```bash
python tracker.py <command> [arguments]
```

### Available Commands

| Command | Description | Arguments |
|---------|-------------|-----------|
| `add` | Add a new expense | `<amount> <category> <description>` |
| `list` | Display all expenses | None |
| `total` | Show total amount spent | None |
| `clear` | Delete all expense records | None |

---

## Example Commands

### Add an Expense

```bash
python tracker.py add 250 food "lunch"
```

Output:
```
Added: ₹250.00 - food - lunch
```

### List All Expenses

```bash
python tracker.py list
```

Output:
```
  ID    Amount  Category  Description  Date
------------------------------------------------
   1  ₹250.00  food      lunch        2026-04-18 10:30:00
   2  ₹500.00  travel    cab fare     2026-04-18 14:15:00
   3  ₹1200.00  groceries  monthly shopping  2026-04-18 18:00:00
```

### Show Total

```bash
python tracker.py total
```

Output:
```
Total expenses: 3
Total amount: ₹1950.00
```

### Clear All Expenses

```bash
python tracker.py clear
```

Output:
```
All expenses cleared.
```

---

## Project Structure

```
expense-tracker/
│
├── tracker.py        # Main application script (single file)
├── expenses.json     # Data storage file (auto-created)
├── README.md         # This file
└── .gitignore        # Ignores expenses.json
```

### File Descriptions

| File | Description |
|------|-------------|
| `tracker.py` | The main CLI application containing all functionality |
| `expenses.json` | JSON file that stores all expense records (auto-created) |
| `README.md` | Project documentation |
| `.gitignore` | Ensures `expenses.json` is not tracked by git |

---

## Data Storage

Expenses are stored in a local JSON file (`expenses.json`) with the following structure:

```json
[
  {
    "id": 1,
    "amount": 250.0,
    "category": "food",
    "description": "lunch",
    "date": "2026-04-18 10:30:00"
  },
  {
    "id": 2,
    "amount": 500.0,
    "category": "travel",
    "description": "cab fare",
    "date": "2026-04-18 14:15:00"
  }
]
```

### Data Fields

| Field | Type | Description |
|-------|------|-------------|
| `id` | Integer | Unique identifier for each expense (auto-incremented) |
| `amount` | Float | The expense amount in Indian Rupees (₹) |
| `category` | String | Category for grouping expenses (e.g., food, travel) |
| `description` | String | Brief description of the expense |
| `date` | String | Timestamp when the expense was recorded (YYYY-MM-DD HH:MM:SS) |

**Note:** The `expenses.json` file is automatically created when you add your first expense and is listed in `.gitignore` to keep your personal data out of version control.

---

## Constraints

This project is intentionally built with simplicity in mind:

- **Built-in Libraries Only**
  - `json` - For data serialization
  - `sys` - For command-line arguments
  - `os` - For file operations
  - `datetime` - For timestamps

- **No External Dependencies**
  - No pip install required
  - No virtual environment needed
  - Works with any standard Python installation

- **Single File Application**
  - All functionality contained in `tracker.py`
  - Easy to understand and modify

- **Manual Text Alignment**
  - Table formatting is done manually without external libraries
  - No ASCII borders for clean, simple output

---

## Future Improvements

Potential enhancements for this project:

### Core Features
- **Delete by ID** - Remove specific expenses: `python tracker.py delete <id>`
- **Filter by Category** - View expenses for a specific category: `python tracker.py filter <category>`
- **Edit Expense** - Modify existing records: `python tracker.py edit <id>`
- **Date Range Filter** - View expenses within a date range

### Enhanced Functionality
- **Export to CSV** - Export data for use in spreadsheet applications
- **Monthly Summary** - Show expenses grouped by month
- **Category-wise Total** - Breakdown of spending by category
- **Budget Setting** - Set monthly budgets and track progress

### User Experience
- **Interactive Mode** - Guided prompts for adding expenses
- **Search Function** - Search expenses by description or category
- **Undo Functionality** - Undo the last operation

---

## License

MIT License

```
Copyright (c) 2026 Expense Tracker Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## Contributing

This is a simple learning project. Feel free to fork and modify it to suit your needs!
