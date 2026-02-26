import csv
import os
from datetime import datetime
import matplotlib.pyplot as plt

FILE_NAME = "data.csv"
expenses = []


# ================= LOAD DATA =================
def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                row["amount"] = float(row["amount"])
                expenses.append(row)


# ================= SAVE DATA =================
def save_expense(expense):
    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, mode="a", newline="") as file:
        fieldnames = ["amount", "category", "description", "date"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if not file_exists or os.stat(FILE_NAME).st_size == 0:
            writer.writeheader()

        writer.writerow(expense)


# ================= MENU =================
def show_menu():
    print("\n====== EXPENSE TRACKER ======")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Analytics Dashboard")
    print("4. Monthly Summary")
    print("5. Show Expense Graph")
    print("6. Exit")


# ================= ANALYTICS =================
def show_analytics():
    if not expenses:
        print("No expenses recorded yet.")
        return

    total = sum(exp["amount"] for exp in expenses)
    highest = max(expenses, key=lambda x: x["amount"])

    print("\n====== ANALYTICS DASHBOARD ======")
    print(f"Total Spent: ₹{total}")
    print(f"Highest Expense: ₹{highest['amount']} ({highest['category']})")

    category_totals = {}

    for exp in expenses:
        category = exp["category"]
        category_totals[category] = category_totals.get(category, 0) + exp["amount"]

    print("\nCategory Breakdown:")
    for category, amount in category_totals.items():
        print(f"{category}: ₹{amount}")


# ================= MONTHLY SUMMARY =================
def show_monthly_summary():
    if not expenses:
        print("No expenses recorded yet.")
        return

    month = input("Enter month (YYYY-MM): ")
    monthly_total = 0

    for exp in expenses:
        if exp["date"].startswith(month):
            monthly_total += exp["amount"]

    print(f"Total Expenses for {month}: ₹{monthly_total}")


# ================= GRAPH =================
def show_graph():
    if not expenses:
        print("No expenses recorded yet.")
        return

    category_totals = {}

    for exp in expenses:
        category = exp["category"]
        category_totals[category] = category_totals.get(category, 0) + exp["amount"]

    categories = list(category_totals.keys())
    amounts = list(category_totals.values())

    plt.figure()
    plt.bar(categories, amounts)
    plt.xlabel("Category")
    plt.ylabel("Total Amount")
    plt.title("Expense Distribution by Category")
    plt.show()


# ================= MAIN LOOP =================
def main():
    load_expenses()

    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            try:
                amount = float(input("Enter amount: "))
                category = input("Enter category: ")
                description = input("Enter description: ")

                date = datetime.now().strftime("%Y-%m-%d")

                expense = {
                    "amount": amount,
                    "category": category,
                    "description": description,
                    "date": date
                }

                expenses.append(expense)
                save_expense(expense)

                print("Expense added successfully!")

            except ValueError:
                print("Invalid amount! Please enter a number.")

        elif choice == "2":
            if not expenses:
                print("No expenses recorded yet.")
            else:
                print("\n--- All Expenses ---")
                for index, expense in enumerate(expenses, start=1):
                    print(
                        f"{index}. ₹{expense['amount']} | {expense['category']} | "
                        f"{expense['description']} | {expense['date']}"
                    )

        elif choice == "3":
            show_analytics()

        elif choice == "4":
            show_monthly_summary()

        elif choice == "5":
            show_graph()

        elif choice == "6":
            print("Exiting program...")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()