from datetime import date
from db import get_connection
from reports import category_report, monthly_report
from datetime import date, datetime

def ask_date():
    while True:
        text = input("enter the date (YYYY-MM-DD, blank for today): ").strip()
        if text == "":
            return date.today()
        try:
            return datetime.strptime(text, "%Y-%m-%d").date()
        except ValueError:
            print("Invalid date. Example: 2026-12-31")

def add_expense():
    try:
        amount = float(input("enter the amount: "))
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return
    if amount <= 0:
        print("Amount must be a positive number.")
        return

    category = input("enter the category: ").strip().lower()
    description = input("enter the description: ")
    expense_date = ask_date()

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO expenses (amount, category, description, expense_date) VALUES (%s, %s, %s, %s)",
        (amount, category, description, expense_date),
    )
    conn.commit()
    conn.close()
    print("Expense added successfully!")


def list_expenses():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        "SELECT id, amount, category, description, expense_date FROM expenses ORDER BY expense_date, id"
    )
    expenses = cursor.fetchall()
    conn.close()

    if not expenses:
        print("No expenses to show")
    else:
        total = 0
        for expense in expenses:
            print(f"{expense['id']}. {expense['expense_date']} | {expense['amount']} | {expense['category']} | {expense['description']}")
            total += expense["amount"]
        print(f"Total expenses: {total}")

def delete_expense():
    list_expenses()
    try:
        expense_id = int(input("enter the ID to delete: "))
    except ValueError:
        print("Invalid ID. Please enter a whole number.")
        return

    confirm = input(f"Delete expense {expense_id}? (y/n): ").strip().lower()
    if confirm != "y":
        print("Cancelled.")
        return

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE id = %s", (expense_id,))
    conn.commit()
    deleted = cursor.rowcount
    conn.close()

    if deleted == 0:
        print("No expense found with that ID.")
    else:
        print("Expense deleted.")


while True:
    print("====expense tracker====")
    print("1. Add an expense")
    print("2. List expenses")
    print("3. reports")
    print("4. Delete an expense")
    print("5. quit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Adding an expense...")
        add_expense()
    elif choice == "2":
        print("Listing expenses...")
        list_expenses()
    elif choice == "3":
        print("Generating reports...")
        category_report()
        monthly_report()
    elif choice == "4":
        print("Deleting an expense...")
        delete_expense()
    elif choice == "5":
        print("Exiting...")
        break
    else:
        print("Invalid choice. Please try again")
