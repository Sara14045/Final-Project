import csv
import json
from math import isfinite

from spending_book import valid_date


def write_list(filename, expenses):
    # Write the whole list so it can be read back later.
    try:
        with open(filename, "w", encoding="utf-8") as output:
            json.dump(expenses, output, indent=4)
        print("Saved expenses.")
    except (OSError, ValueError):
        print("Could not save that file.")


def read_list(filename):
    try:
        with open(filename, encoding="utf-8-sig") as source:
            expenses = json.load(source)

        # Check the file before letting it replace the current list.
        if not isinstance(expenses, list):
            raise ValueError("Expected a list of expenses.")

        for expense in expenses:
            day = expense["date"]
            category = expense["category"]
            amount = expense["amount"]
            note = expense["note"]
            if not valid_date(day):
                raise ValueError("Invalid date.")
            if not isinstance(category, str) or not category.strip():
                raise ValueError("Invalid category.")
            if type(amount) not in (int, float) or not isfinite(amount) or amount <= 0:
                raise ValueError("Invalid amount.")
            if not isinstance(note, str):
                raise ValueError("Invalid note.")
    except (OSError, ValueError, KeyError, TypeError, OverflowError):
        print("Could not open a valid expense file.")
        return None

    return expenses


def write_spreadsheet(filename, expenses):
    try:
        # csv.writer handles commas in notes. The encoding helps Excel read the text.
        with open(filename, "w", newline="", encoding="utf-8-sig") as output:
            writer = csv.writer(output)
            writer.writerow(["Date", "Category", "Amount", "Note"])

            # Write one spreadsheet row per expense.
            for expense in expenses:
                writer.writerow([
                    expense["date"],
                    expense["category"],
                    f"{expense['amount']:.2f}",
                    expense["note"],
                ])
        print("Exported expenses.")
    except (OSError, ValueError):
        print("Could not export that file.")
