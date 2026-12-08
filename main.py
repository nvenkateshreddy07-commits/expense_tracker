
import json
from datetime import datetime

# -------------------------------
# LOAD EXPENSES
# -------------------------------

def load_expenses():
    try:
        with open("expenses.json", "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

# -------------------------------
# SAVE EXPENSES
# -------------------------------

def save_expenses():
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)

# -------------------------------
# LOAD BUDGET
# -------------------------------

def load_budget():
    try:
        with open("budget.json", "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

# -------------------------------
# SAVE BUDGET
# -------------------------------

def save_budget():
    with open("budget.json", "w") as file:
        json.dump(monthly_budget, file, indent=4)

# -------------------------------
# AMOUNT VALIDATION
# -------------------------------

def get_amount(message):
    while True:
        try:
            amount = float(input(message))

            if amount <= 0:
                print("Amount must be greater than zero!")
            else:
                return amount

        except ValueError:
            print("Please enter a valid number!")

# -------------------------------
# LOAD DATA
# -------------------------------

expenses = load_expenses()
monthly_budget = load_budget()

# -------------------------------
# MAIN PROGRAM
# -------------------------------

print("===== EXPENSE TRACKER =====")

while True:

    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Exit")
    print("5. Edit Expense")
    print("6. Category-wise Report")
    print("7. Search Expense")
    print("8. Monthly Report")
    print("9. Set Monthly Budget")
    print("10. View Budget Status")

    choice = input("\nEnter your choice: ").strip()

    # ---------------------------
    # 1. ADD EXPENSE
    # ---------------------------

    if choice == "1":

        name = input("Enter expense name: ").strip()

        if not name:
            print("Expense name cannot be empty!")
            continue

        amount = get_amount("Enter amount: ₹")
        category = input("Enter category: ").strip()

        if not category:
            print("Category cannot be empty!")
            continue

        expense = {
            "name": name,
            "amount": amount,
            "category": category,
            "date": datetime.now().strftime("%Y-%m-%d")
        }

        expenses.append(expense)
        save_expenses()

        print("Expense added successfully!")

    # ---------------------------
    # 2. VIEW EXPENSES
    # ---------------------------

    elif choice == "2":

        if not expenses:
            print("No expenses found!")

        else:
            total = 0

            print("\n===== YOUR EXPENSES =====")

            for i, expense in enumerate(expenses):

                print("\nExpense:", i + 1)
                print("Name:", expense["name"])
                print("Amount: ₹", expense["amount"])
                print("Category:", expense.get("category", "Uncategorized"))
                print("Date:", expense.get("date", "Not available"))

                total += expense["amount"]

            print("\n----------------------")
            print("Total Expenses: ₹", total)

    # ---------------------------
    # 3. DELETE EXPENSE
    # ---------------------------

    elif choice == "3":

        if not expenses:
            print("No expenses to delete!")

        else:
            for i, expense in enumerate(expenses):
                print(i + 1, expense["name"], "₹", expense["amount"])

            try:
                number = int(input("Enter expense number to delete: "))

                if 1 <= number <= len(expenses):

                    deleted = expenses.pop(number - 1)
                    save_expenses()

                    print(deleted["name"], "deleted successfully!")

                else:
                    print("Invalid expense number!")

            except ValueError:
                print("Please enter a valid number!")

    # ---------------------------
    # 4. EXIT
    # ---------------------------

    elif choice == "4":

        print("Thank you for using Expense Tracker!")
        break

    # ---------------------------
    # 5. EDIT EXPENSE
    # ---------------------------

    elif choice == "5":

        if not expenses:
            print("No expenses to edit!")

        else:
            for i, expense in enumerate(expenses):
                print(i + 1, expense["name"], "₹", expense["amount"])

            try:
                number = int(input("Enter expense number to edit: "))

                if 1 <= number <= len(expenses):

                    name = input("Enter new expense name: ").strip()

                    if not name:
                        print("Expense name cannot be empty!")
                        continue

                    amount = get_amount("Enter new amount: ₹")
                    category = input("Enter new category: ").strip()

                    if not category:
                        print("Category cannot be empty!")
                        continue

                    expenses[number - 1]["name"] = name
                    expenses[number - 1]["amount"] = amount
                    expenses[number - 1]["category"] = category

                    save_expenses()

                    print("Expense updated successfully!")

                else:
                    print("Invalid expense number!")

            except ValueError:
                print("Please enter a valid number!")

    # ---------------------------
    # 6. CATEGORY-WISE REPORT
    # ---------------------------

    elif choice == "6":

        if not expenses:
            print("No expenses found!")

        else:
            categories = {}

            for expense in expenses:

                category = expense.get("category", "Uncategorized")
                amount = expense["amount"]

                categories[category] = categories.get(category, 0) + amount

            print("\n===== CATEGORY REPORT =====")

            for category, total in categories.items():
                print(category, ": ₹", total)

    # ---------------------------
    # 7. SEARCH EXPENSE
    # ---------------------------

    elif choice == "7":

        search_name = input("Enter expense name to search: ").strip().lower()

        if not search_name:
            print("Please enter a search name!")
            continue

        found = False

        for expense in expenses:

            if search_name in expense["name"].lower():

                print("\nName:", expense["name"])
                print("Amount: ₹", expense["amount"])
                print("Category:", expense.get("category", "Uncategorized"))
                print("Date:", expense.get("date", "Not available"))

                found = True

        if not found:
            print("Expense not found!")

    # ---------------------------
    # 8. MONTHLY REPORT
    # ---------------------------

    elif choice == "8":

        monthly_totals = {}

        for expense in expenses:

            date = expense.get("date")

            if date:
                month = date[:7]

                monthly_totals[month] = (
                    monthly_totals.get(month, 0) + expense["amount"]
                )

        print("\n===== MONTHLY REPORT =====")

        if not monthly_totals:
            print("No dated expenses found!")

        else:
            for month, total in sorted(monthly_totals.items()):
                print(month, ": ₹", total)

    # ---------------------------
    # 9. SET MONTHLY BUDGET
    # ---------------------------

    elif choice == "9":

        month = datetime.now().strftime("%Y-%m")

        amount = get_amount("Enter your monthly budget: ₹")

        monthly_budget[month] = amount
        save_budget()

        print("Monthly budget saved successfully!")

    # ---------------------------
    # 10. VIEW BUDGET STATUS
    # ---------------------------

    elif choice == "10":

        month = datetime.now().strftime("%Y-%m")

        budget = monthly_budget.get(month)

        if budget is None:
            print("Please set your monthly budget first!")

        else:

            spent = sum(
                expense["amount"]
                for expense in expenses
                if expense.get("date", "").startswith(month)
            )

            remaining = budget - spent

            print("\n===== BUDGET STATUS =====")
            print("Month:", month)
            print("Monthly Budget: ₹", budget)
            print("Total Spent: ₹", spent)
            print("Remaining Budget: ₹", remaining)

            if remaining < 0:
                print("Warning! You exceeded your budget!")

            else:
                print("You are within your budget!")

    # ---------------------------
    # INVALID CHOICE
    # ---------------------------

    else:
        print("Invalid choice! Please select 1 to 10.")
