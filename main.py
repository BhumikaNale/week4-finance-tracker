import json
import csv
import os
from datetime import datetime

DATA_FILE = "data/expenses.json"
BACKUP_FILE = "data/backup_expenses.json"


class FinanceTracker:
    def __init__(self):
        self.expenses = []
        self.budget = 0
        self.load_data()

    # ---------- File Handling ----------
    def load_data(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as file:
                self.expenses = json.load(file)
        else:
            self.expenses = []

    def save_data(self):
        with open(DATA_FILE, "w") as file:
            json.dump(self.expenses, file, indent=4)

    # ---------- Menu Functions ----------
    def add_expense(self):
        print("\n--- ADD NEW EXPENSE ---")
        date = input("Date (YYYY-MM-DD): ")
        amount = float(input("Amount: "))
        category = input("Category: ")
        description = input("Description: ")

        expense = {
            "date": date,
            "amount": amount,
            "category": category,
            "description": description
        }

        self.expenses.append(expense)
        self.save_data()
        print("Expense added successfully!")

    def view_expenses(self):
        print("\n--- ALL EXPENSES ---")
        if not self.expenses:
            print("No expenses found.")
            return

        for e in self.expenses:
            print(f"{e['date']} | {e['category']} | ₹{e['amount']} | {e['description']}")

    def search_expenses(self):
        print("\n--- SEARCH EXPENSES ---")
        keyword = input("Enter category or description: ").lower()

        found = False
        for e in self.expenses:
            if keyword in e["category"].lower() or keyword in e["description"].lower():
                print(f"{e['date']} | {e['category']} | ₹{e['amount']} | {e['description']}")
                found = True

        if not found:
            print("No matching expenses found.")

    def generate_monthly_report(self):
        print("\n--- MONTHLY REPORT ---")
        month = input("Enter month (YYYY-MM): ")
        total = 0

        for e in self.expenses:
            if e["date"].startswith(month):
                total += e["amount"]

        print(f"Total expense for {month}: ₹{total}")

    def view_category_breakdown(self):
        print("\n--- CATEGORY BREAKDOWN ---")
        summary = {}

        for e in self.expenses:
            summary[e["category"]] = summary.get(e["category"], 0) + e["amount"]

        for category, amount in summary.items():
            print(f"{category}: ₹{amount}")

    def set_budget(self):
        print("\n--- SET/UPDATE BUDGET ---")
        self.budget = float(input("Enter monthly budget: "))
        print("Budget updated successfully!")

    def export_data(self):
        print("\n--- EXPORT DATA TO CSV ---")
        with open("data/expenses.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Amount", "Category", "Description"])

            for e in self.expenses:
                writer.writerow([e["date"], e["amount"], e["category"], e["description"]])

        print("Data exported to expenses.csv")

    def view_statistics(self):
        print("\n--- STATISTICS ---")
        if not self.expenses:
            print("No data available.")
            return

        total = sum(e["amount"] for e in self.expenses)
        average = total / len(self.expenses)

        print(f"Total Expenses: ₹{total}")
        print(f"Average Expense: ₹{average:.2f}")
        print(f"Number of Expenses: {len(self.expenses)}")

        if self.budget > 0:
            print(f"Budget Remaining: ₹{self.budget - total}")

    def backup_restore(self):
        print("\n--- BACKUP / RESTORE ---")
        print("1. Backup Data")
        print("2. Restore Data")

        choice = input("Choose option: ")

        if choice == "1":
            with open(BACKUP_FILE, "w") as file:
                json.dump(self.expenses, file, indent=4)
            print("Backup created successfully!")

        elif choice == "2":
            if os.path.exists(BACKUP_FILE):
                with open(BACKUP_FILE, "r") as file:
                    self.expenses = json.load(file)
                self.save_data()
                print("Data restored successfully!")
            else:
                print("No backup file found!")

    # ---------- Main Menu ----------
    def run(self):
        print("=" * 60)
        print("          PERSONAL FINANCE TRACKER")
        print("=" * 60)

        while True:
            print("\n" + "=" * 40)
            print("              MAIN MENU")
            print("=" * 40)
            print("1. Add New Expense")
            print("2. View All Expenses")
            print("3. Search Expenses")
            print("4. Generate Monthly Report")
            print("5. View Category Breakdown")
            print("6. Set/Update Budget")
            print("7. Export Data to CSV")
            print("8. View Statistics")
            print("9. Backup/Restore Data")
            print("0. Exit")
            print("=" * 40)

            choice = input("\nEnter your choice (0-9): ").strip()

            if choice == '1':
                self.add_expense()
            elif choice == '2':
                self.view_expenses()
            elif choice == '3':
                self.search_expenses()
            elif choice == '4':
                self.generate_monthly_report()
            elif choice == '5':
                self.view_category_breakdown()
            elif choice == '6':
                self.set_budget()
            elif choice == '7':
                self.export_data()
            elif choice == '8':
                self.view_statistics()
            elif choice == '9':
                self.backup_restore()
            elif choice == '0':
                print("\nThank you for using Personal Finance Tracker!")
                break
            else:
                print("Invalid choice! Please enter 0-9.")


def main():
    tracker = FinanceTracker()
    tracker.run()


if __name__ == "__main__":
    main()
