expenses = []

def add_expense(expenses):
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

    expense = {"amount": amount, "category": category, "description": description}
    expenses.append(expense)
    print("Expense added successfully!")

def list_expenses(expenses):
    if not expenses:
        print("No expenses to show")
    else:
        total = 0
        for i, expense in enumerate(expenses, start=1):
            print(f"{i}. {expense['amount']} | {expense['category']} | {expense['description']}")
            total += expense["amount"]
        print(f"Total expenses: {total}")
while True:
    print("====expense tracker====")
    print("1. Add an expense")
    print("2. List expenses")
    print("3. Quit")

    choice = input("Enter your choice: ")

    if choice=="1":
        print("Adding an expense...")
        add_expense(expenses)
    elif choice=="2":
        print("Listing expenses...")
        list_expenses(expenses)

    elif choice=="3":
        print("good bye")
        break
    else:
        print("Invalid choice. Please try again")

    