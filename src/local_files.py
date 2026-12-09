# Import json to save and open lists.
import json

from spending_book import valid_date


def write_list(filename, expenses):
    # Write the whole list so it can be read back later.
    try:
        text = json.dumps(expenses)
        with open(filename, "w", encoding="utf-8") as output:
            output.write(text)
        print("Saved expenses.")
    except (OSError, ValueError):
        print("Could not save that file.")


def read_list(filename):
    try:
        with open(filename, "r", encoding="utf-8") as source:
            # Turn the saved text back into a list.
            expenses = json.loads(source.read())

        # Check the file before letting it replace the current list.
        if not isinstance(expenses, list):
            raise ValueError("Expected a list of expenses.")

        for expense in expenses:
            # Read the four fields in each expense.
            day = expense["date"]
            category = expense["category"]
            amount = expense["amount"]
            note = expense["note"]
            if not valid_date(day):
                raise ValueError("Invalid date.")
            if not isinstance(category, str) or not category.strip():
                raise ValueError("Invalid category.")
            if type(amount) not in (int, float) or not amount > 0 or str(amount) == "inf":
                raise ValueError("Invalid amount.")
            if not isinstance(note, str):
                raise ValueError("Invalid note.")
    except (OSError, ValueError, KeyError, TypeError):
        print("Could not open a valid expense file.")
        return None

    return expenses


def csv_text(value):
    # Double any quotes inside a CSV field.
    text = '"'
    for letter in value:
        if letter == '"':
            text += '"'
        text += letter
    return text + '"'


def write_spreadsheet(filename, expenses):
    try:
        # Write the column names first.
        with open(filename, "w", encoding="utf-8") as output:
            output.write("Date,Category,Amount,Note\n")

            # Write one line for each expense.
            for expense in expenses:
                day = expense["date"]
                category = csv_text(expense["category"])
                amount = expense["amount"]
                note = csv_text(expense["note"])
                output.write(f"{day},{category},{amount:.2f},{note}\n")
        print("Exported expenses.")
    except (OSError, ValueError):
        print("Could not export that file.")
