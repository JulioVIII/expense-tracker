
import json


def menu():
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add expense")
    print("2. View expenses")
    print("3. Show total expenses")
    print("4. Find highest spending")
    print("5. Exit")


def load_expenses():
    try:
        with open("expenses.json", "r", encoding="utf-8") as file:
            expenses = json.load(file)
            return expenses
    except FileNotFoundError:
        return []


def save_expenses(expenses):
    with open("expenses.json", "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):
    description = input("Enter expense description: ")
    amount = float(input("Enter expense amount: "))

    expense = {
        "description": description,
        "amount": amount
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("Expense added successfully!")


def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded.")
        return

    for expense in expenses:
        print(f"{expense['description']} - €{expense['amount']}")


def total_expenses(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    print(f"Total expenses: €{total}")


def highest_expense(expenses):
    if not expenses:
        print("No expenses recorded.")
        return

    highest = expenses[0]

    for expense in expenses:
        if expense["amount"] > highest["amount"]:
            highest = expense

    print(f"Highest expense: {highest['description']} - €{highest['amount']}")


expenses = load_expenses()


while True:
    menu()
    option = input("Choose an option: ")

    if option == "1":
        add_expense(expenses)

    elif option == "2":
        view_expenses(expenses)

    elif option == "3":
        total_expenses(expenses)

    elif option == "4":
        highest_expense(expenses)

    elif option == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid option")
