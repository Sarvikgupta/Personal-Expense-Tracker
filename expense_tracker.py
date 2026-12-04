import csv
import os
from datetime import datetime

FILE = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]


# Create CSV file if it does not exist
def create_file():
    if not os.path.exists(FILE) or os.path.getsize(FILE) == 0:
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()


# Load all expenses from CSV
def load_expenses():
    create_file()

    with open(FILE, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


# Save a new expense
def save_expense(row):
    create_file()

    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow(row)


# Validate date input
def get_valid_date():
    while True:
        date = input("Enter date (YYYY-MM-DD): ").strip()

        try:
            datetime.strptime(date, "%Y-%m-%d")
            return date
        except ValueError:
            print("Invalid date! Use YYYY-MM-DD format.")


# Validate amount input
def get_valid_amount():
    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount < 0:
                print("Negative amounts are not allowed.")
                continue

            return amount

        except ValueError:
            print("Please enter a valid number.")


# Add a new expense
def add_expense():
    print("\n--- ADD EXPENSE ---")

    date = get_valid_date()

    category = input("Enter category: ").strip()

    while not category:
        print("Category cannot be empty.")
        category = input("Enter category: ").strip()

    description = input("Enter description: ").strip()

    while not description:
        print("Description cannot be empty.")
        description = input("Enter description: ").strip()

    amount = get_valid_amount()

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": f"{amount:.2f}"
    }

    save_expense(expense)
    print("Expense added successfully!")


# Display expenses in table format
def display_expenses(expenses):
    if not expenses:
        print("\nNo expenses found.")
        return

    print("\n" + "-" * 75)
    print(f"{'DATE':<15}{'CATEGORY':<15}{'DESCRIPTION':<25}{'AMOUNT':>15}")
    print("-" * 75)

    for expense in expenses:
        print(
            f"{expense['date']:<15}"
            f"{expense['category']:<15}"
            f"{expense['description']:<25}"
            f"{float(expense['amount']):>15.2f}"
        )

    print("-" * 75)


# View all expenses
def view_expenses():
    print("\n--- ALL EXPENSES ---")
    expenses = load_expenses()
    display_expenses(expenses)


# Filter expenses by category or month
def filter_expenses():
    expenses = load_expenses()

    print("\n--- FILTER EXPENSES ---")
    print("1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        category = input("Enter category: ").strip().lower()

        filtered = [
            e for e in expenses
            if e["category"].lower() == category
        ]

        display_expenses(filtered)

    elif choice == "2":
        month = input("Enter month (YYYY-MM): ").strip()

        try:
            datetime.strptime(month, "%Y-%m")

            filtered = [
                e for e in expenses
                if e["date"][:7] == month
            ]

            display_expenses(filtered)

        except ValueError:
            print("Invalid month! Use YYYY-MM format.")

    else:
        print("Invalid choice!")


# Show category totals and overall summary
def show_summary():
    expenses = load_expenses()

    if not expenses:
        print("\nNo expenses available for summary.")
        return

    print("\n--- EXPENSE SUMMARY ---")

    category_totals = {}

    grand_total = 0
    biggest_expense = None

    for expense in expenses:
        category = expense["category"]
        amount = float(expense["amount"])

        category_totals[category] = (
            category_totals.get(category, 0) + amount
        )

        grand_total += amount

        if biggest_expense is None or amount > float(biggest_expense["amount"]):
            biggest_expense = expense

    print("\nCategory-wise Spending:")

    for category, total in category_totals.items():
        print(f"{category:<20} Rs. {total:.2f}")

    print("\nGrand Total: Rs.", f"{grand_total:.2f}")

    print("\nBiggest Single Expense:")
    print("Date:", biggest_expense["date"])
    print("Category:", biggest_expense["category"])
    print("Description:", biggest_expense["description"])
    print("Amount: Rs.", biggest_expense["amount"])


# Main menu
def main():
    create_file()

    while True:
        print("\n====== PERSONAL EXPENSE TRACKER ======")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            show_summary()

        elif choice == "5":
            print("\nThank you for using Personal Expense Tracker!")
            break

        else:
            print("Invalid choice! Please select 1 to 5.")


if __name__ == "__main__":
    main()