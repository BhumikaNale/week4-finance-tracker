import json
import os
from finance_tracker.expense import Expense

FILE_PATH = "data/expenses.json"

def load_expenses():
    if not os.path.exists(FILE_PATH):
        return []

    with open(FILE_PATH, "r") as file:
        data = json.load(file)
        return [Expense(**item) for item in data]

def save_expenses(expenses):
    with open(FILE_PATH, "w") as file:
        json.dump([e.to_dict() for e in expenses], file, indent=4)
