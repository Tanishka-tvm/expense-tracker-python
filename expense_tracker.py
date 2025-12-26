# Expense Tracker - Project 2

# This list will store all expenses
expenses = []


def show_menu():
    print("\nExpense Tracker")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Total Spending")
    print("4. Exit")


def add_expense():
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")

    expense = {
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    print("Expense added successfully.")


def view_expenses():
    if not expenses:
        print("No expenses recorded.")
        return

    print("\nAll Expenses:")
    for idx, expense in enumerate(expenses, start=1):
        print(f"{idx}. {expense['category']} - ₹{expense['amount']}")


def view_total():
    total = sum(expense["amount"] for expense in expenses)
    print(f"\nTotal Spending: ₹{total}")


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-4): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            view_total()
        elif choice == "4":
            print("Exiting Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


# Program starts here
main()
