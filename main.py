from datetime import date
from db import get_connection


def add_expense():
    try:
        amount = float(input("enter the amount: "))
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return
    if amount <= 0:
        print("Amount must be a positive number.")
        return

    category = input("enter the category: ")
    description = input("enter the description: ")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO expenses (amount, category, description, expense_date) VALUES (%s, %s, %s, %s)",
        (amount, category, description, date.today()),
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
        for i, expense in enumerate(expenses, start=1):
            print(f"{i}. {expense['expense_date']} | {expense['amount']} | {expense['category']} | {expense['description']}")
            total += expense["amount"]
        print(f"Total expenses: {total}")


while True:
    print("====expense tracker====")
    print("1. Add an expense")
    print("2. List expenses")
    print("3. Quit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Adding an expense...")
        add_expense()
    elif choice == "2":
        print("Listing expenses...")
        list_expenses()
    elif choice == "3":
        print("good bye")
        break
    else:
        print("Invalid choice. Please try again")
