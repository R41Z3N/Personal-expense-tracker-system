# =============================================================
# Student Name:BARAYA, ROHAN DAVE G.
# Course: IPT
# Final Project: Personal Expense Tracker
# Date:04-26-2026
# Description:
#   A menu-driven expense tracker that stores expenses in memory.
#   Implements lists, dictionaries, functions, loops, and validation.
# =============================================================

# Constants
VALID_CATEGORIES = ["Food", "Transport", "Entertainment", "Bills", "Other"]


def display_menu():
    print("\n" + "=" * 45)
    print("       PERSONAL EXPENSE TRACKER")
    print("=" * 45)
    print("  1. Add Expense")
    print("  2. View All Expenses")
    print("  3. Show Total Spending")
    print("  4. Filter Expenses by Category")
    print("  5. Delete Expense")
    print("  6. Exit")
    print("=" * 45)


def add_expense(expenses):
    print("\n--- Add New Expense ---")

    # Get description
    description = input("Enter description: ").strip()
    if not description:
        print("Description cannot be empty.")
        return

    # Validate amount
    while True:
        amount_input = input("Enter amount (Php): ").strip()
        try:
            amount = float(amount_input)
            if amount <= 0:
                print("Error: Amount must be greater than 0. Please try again.")
            else:
                break
        except ValueError:
            print("Error: Invalid amount. Please enter a numeric value.")

    # Validate category
    print("Valid categories: " + ", ".join(VALID_CATEGORIES))
    while True:
        category_input = input("Enter category: ").strip()
        # Case-insensitive matching
        matched_category = None
        for valid_cat in VALID_CATEGORIES:
            if category_input.lower() == valid_cat.lower():
                matched_category = valid_cat
                break

        if matched_category:
            break
        else:
            print("Error: Invalid category. Choose from: " + ", ".join(VALID_CATEGORIES))

    # Build expense dictionary and append
    expense = {
        "description": description,
        "amount": amount,
        "category": matched_category
    }
    expenses.append(expense)
    print(f"\nExpense '{description}' of Php{amount:.2f} ({matched_category}) added successfully!")


def view_expenses(expenses):
    print("\n" + " " * 15 + "ALL EXPENSES")
    print("-" * 50)

    if not expenses:
        print("  No expenses recorded yet.")
        print("-" * 50)
        return

    print(f"{'No.':<5} {'Description':<20} {'Amount':<13} {'Category'}")
    print("-" * 50)

    for index, expense in enumerate(expenses):
        no = index + 1
        description = expense["description"]
        amount = f"Php{expense['amount']:.2f}"
        category = expense["category"]
        print(f"{no:<5} {description:<20} {amount:<13} {category}")

    print("-" * 50)


def total_spending(expenses):
    print("\n--- Total Spending ---")

    if not expenses:
        print("No expenses recorded yet.")
        return

    grand_total = 0.0
    category_totals = {}

    for expense in expenses:
        grand_total += expense["amount"]
        cat = expense["category"]
        if cat in category_totals:
            category_totals[cat] += expense["amount"]
        else:
            category_totals[cat] = expense["amount"]

    print(f"Total spending across all categories: Php{grand_total:.2f}")
    print("\nBreakdown by category:")
    for category, total in category_totals.items():
        print(f"  {category}: Php{total:.2f}")


def filter_by_category(expenses):
    print("\n--- Filter Expenses by Category ---")

    if not expenses:
        print("No expenses recorded yet.")
        return

    print("Valid categories: " + ", ".join(VALID_CATEGORIES))

    # Validate category input
    while True:
        category_input = input("Enter category to filter: ").strip()
        matched_category = None
        for valid_cat in VALID_CATEGORIES:
            if category_input.lower() == valid_cat.lower():
                matched_category = valid_cat
                break

        if matched_category:
            break
        else:
            print("Error: Invalid category. Choose from: " + ", ".join(VALID_CATEGORIES))

    # Filter expenses
    filtered = [e for e in expenses if e["category"] == matched_category]

    print(f"\nExpenses in '{matched_category}':")
    print("-" * 40)

    if not filtered:
        print(f"  No expenses found in '{matched_category}'.")
        print("-" * 40)
        return

    subtotal = 0.0
    for i, expense in enumerate(filtered):
        subtotal += expense["amount"]
        print(f"{i + 1}. {expense['description']} - Php{expense['amount']:.2f}")

    print("-" * 40)
    print(f"Total spent on {matched_category}: Php{subtotal:.2f}")


def delete_expense(expenses):
    print("\n--- Delete Expense ---")

    if not expenses:
        print("No expenses to delete.")
        return

    view_expenses(expenses)

    print("Enter 0 to cancel.")

    while True:
        choice_input = input(f"Enter expense number to delete (1-{len(expenses)}): ").strip()
        try:
            choice = int(choice_input)
            if choice == 0:
                print("Delete cancelled.")
                return
            elif 1 <= choice <= len(expenses):
                removed = expenses.pop(choice - 1)
                print(f"\nExpense '{removed['description']}' (Php{removed['amount']:.2f}) deleted successfully.")
                return
            else:
                print(f"Error: Please enter a number between 1 and {len(expenses)}, or 0 to cancel.")
        except ValueError:
            print("Error: Please enter a valid integer.")


def main():
    expenses = []  # Initialize empty list

    print("\nWelcome to the Personal Expense Tracker!")

    while True:
        display_menu()

        # Validate menu choice
        choice_input = input("Enter your choice (1-6): ").strip()
        try:
            choice = int(choice_input)
        except ValueError:
            print("Error: Please enter a valid integer between 1 and 6.")
            continue

        if choice == 1:
            add_expense(expenses)
        elif choice == 2:
            view_expenses(expenses)
        elif choice == 3:
            total_spending(expenses)
        elif choice == 4:
            filter_by_category(expenses)
        elif choice == 5:
            delete_expense(expenses)
        elif choice == 6:
            print("\nThank you for using Personal Expense Tracker. Goodbye!")
            break
        else:
            print("Error: Invalid choice. Please enter a number between 1 and 6.")


# Program entry point
if __name__ == "__main__":
    main()