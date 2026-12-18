"""
Venture Expense Tracker
------------------------
A console-based application to track personal and startup expenses.

Built as Minor Project 1 during Python internship.
Covers: variables, data types, operators, conditionals, loops,
functions, lists, tuples, dictionaries, sets, string manipulation,
and file handling.
"""

import csv
import os
from datetime import datetime

# ---------- Constants ----------
FILE_NAME = "expenses.csv"
CATEGORIES = ("Computer Devices", "Travel", "GYM", "Personal/College")


# ---------- File Handling Functions ----------

def load_expenses():
    """Read all expenses from the CSV file into a list of dictionaries."""
    expenses = []

    # If the file doesn't exist yet, return an empty list
    if not os.path.exists(FILE_NAME):
        return expenses

    with open(FILE_NAME, mode="r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            # Convert amount back to float since CSV stores everything as text
            row["amount"] = float(row["amount"])
            expenses.append(row)

    return expenses


def save_expenses(expenses):
    """Write the full list of expense dictionaries back to the CSV file."""
    with open(FILE_NAME, mode="w", newline="") as file:
        fieldnames = ["date", "category", "description", "amount"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for expense in expenses:
            writer.writerow(expense)


# ---------- Core Functions ----------

def add_expense(expenses):
    """Ask the user for expense details and add it to the list."""
    print("\n--- Add New Expense ---")

    # Show categories using a loop
    print("Choose a category:")
    for index, category in enumerate(CATEGORIES, start=1):
        print(f"{index}. {category}")

    # Basic input validation using a loop + conditional
    while True:
        choice = input("Enter category number: ")
        if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
            category = CATEGORIES[int(choice) - 1]
            break
        else:
            print("Invalid choice. Please enter a valid number.")

    description = input("Enter a short description: ")

    # Validate amount input
    while True:
        amount_input = input("Enter amount spent (Rs.): ")
        try:
            amount = float(amount_input)
            if amount <= 0:
                print("Amount must be greater than 0.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    date_today = datetime.now().strftime("%d-%m-%Y")

    # Store the expense as a dictionary
    expense = {
        "date": date_today,
        "category": category,
        "description": description,
        "amount": amount
    }

    expenses.append(expense)
    save_expenses(expenses)
    print(f"\nExpense of Rs.{amount:.2f} added under '{category}'.")


def view_expenses(expenses):
    """Display all recorded expenses in a readable table format."""
    print("\n--- All Expenses ---")

    if not expenses:
        print("No expenses recorded yet.")
        return

    # String formatting for a clean table
    print(f"{'Date':<12}{'Category':<18}{'Description':<25}{'Amount':>10}")
    print("-" * 65)

    for expense in expenses:
        print(f"{expense['date']:<12}{expense['category']:<18}"
              f"{expense['description']:<25}{expense['amount']:>10.2f}")


def delete_expense(expenses):
    """Delete an expense by its position in the list."""
    view_expenses(expenses)

    if not expenses:
        return

    while True:
        choice = input("\nEnter the row number to delete (or 0 to cancel): ")
        if choice.isdigit():
            choice = int(choice)
            if choice == 0:
                return
            if 1 <= choice <= len(expenses):
                removed = expenses.pop(choice - 1)
                save_expenses(expenses)
                print(f"Deleted: {removed['description']} (Rs.{removed['amount']:.2f})")
                return
        print("Invalid input. Try again.")


def show_summary(expenses):
    """Show category-wise totals and a grand total using a set + dictionary."""
    print("\n--- Expense Summary ---")

    if not expenses:
        print("No expenses recorded yet.")
        return

    # Using a set to get unique categories that were actually used
    used_categories = set(expense["category"] for expense in expenses)

    category_totals = {}
    for category in used_categories:
        category_totals[category] = 0.0

    grand_total = 0.0

    for expense in expenses:
        category_totals[expense["category"]] += expense["amount"]
        grand_total += expense["amount"]

    print(f"{'Category':<20}{'Total Spent':>15}")
    print("-" * 35)
    for category, total in category_totals.items():
        print(f"{category:<20}{total:>15.2f}")

    print("-" * 35)
    print(f"{'Grand Total':<20}{grand_total:>15.2f}")


# ---------- Main Program ----------

def main():
    expenses = load_expenses()

    print("=" * 40)
    print("   VENTURE EXPENSE TRACKER")
    print("=" * 40)

    while True:
        print("\n1. Add Expense")
        print("2. View All Expenses")
        print("3. Delete an Expense")
        print("4. View Summary (Category-wise + Grand Total)")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            delete_expense(expenses)
        elif choice == "4":
            show_summary(expenses)
        elif choice == "5":
            print("\nExiting... All data saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()