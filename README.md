# Expense Tracker

A small command-line app that keeps track of what I spend. This is my first Python project. I built it to practise using Python, SQL and pandas together.

You can add an expense, list everything you've saved, and see your spending by category and by month. Expenses are stored in MySQL, so they're still there the next time you open the app.

## Running it

You'll need Python and a MySQL server.

1. Install the packages:

   ```
   pip install -r requirements.txt
   ```

2. Run `schema.sql` in MySQL Workbench to create the database and table.
3. Copy `config.example.py`, name the copy `config.py`, and put your MySQL password in it.
4. Start the app:

   ```
   python main.py
   ```

## Example report

```
=====Spending by month=====
month
2026-11     650.0
2026-12    1030.0
```

## What's in each file

- `main.py`: the menu, plus adding and listing expenses
- `reports.py`: the category and month reports
- `db.py`: the MySQL connection
- `schema.sql`: creates the database and table

## What I'd like to add next

- Deleting and editing expenses
- Choosing the date instead of always using today's
