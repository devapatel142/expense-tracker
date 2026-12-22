from storage import load_expenses, save_expenses


def calculate_total(expenses):
    amounts = [item["amount"] for item in expenses]
    return sum(amounts)


def add_expense(expenses):
    name = input("What did you buy? ")

    while True:
        try:
            amount = float(input("How much did it cost? "))
            if amount > 0:
                break
            print("Please enter an amount greater than 0.")
        except ValueError:
            print("Please enter a number, like 50.")

    category = input("What category is it? ")

    expense = {
        "name": name,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    save_expenses(expenses)
    print("Expense saved.")


def show_expenses(expenses):
    if not expenses:
        print("No expenses saved yet.")
        return

    for item in expenses:
        print(item["name"], "-", item["amount"], "-", item["category"])


def main():
    expenses = load_expenses()

    while True:
        print("\nExpense Tracker")
        print("1. Add an expense")
        print("2. Show expenses")
        print("3. Show total")
        print("4. Exit")

        choice = input("Choose 1, 2, 3, or 4: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            print("Total spent:", calculate_total(expenses))
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()