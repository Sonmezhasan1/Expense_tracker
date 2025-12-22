import json
import os


def load_expenses():
    # if there is no file start with an empty set
    if not os.path.exists("expenses.json"):
        return []

    # if a file exists load the file
    try:
        with open("expenses.json", "r") as file:
            expenses = json.load(file)
    except json.JSONDecodeError:
        return []

    return expenses


def save_expenses(expenses):
    with open("expenses.json", "w") as file:
        json.dump(expenses, file)
