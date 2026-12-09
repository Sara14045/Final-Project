# Import datetime to check dates.
from datetime import datetime


def valid_date(value):
    # Check that the date exists and uses YYYY-MM-DD.
    try:
        day = datetime.strptime(value, "%Y-%m-%d")
        return day.date().isoformat() == value
    except (TypeError, ValueError):
        return False


class SpendingBook:
    def __init__(self):
        # Keep each expense as a dictionary in this list.
        self.rows = []

    def add(self, day, group, amount_text, detail):
        # Tell the caller what went wrong without adding an incomplete row.
        if not valid_date(day):
            raise ValueError("Use a valid date in YYYY-MM-DD format.")
        if not group:
            raise ValueError("Enter a category.")

        try:
            amount = float(amount_text)
            amount = float(f"{amount:.2f}")
        except ValueError:
            raise ValueError("Enter a numeric amount.")

        # A blank, infinite, or negative amount cannot be used in the total.
        if not amount > 0 or str(amount) == "inf":
            raise ValueError("Enter an amount of at least 0.01.")

        # Add the expense as a dictionary.
        self.rows.append({
            "date": day,
            "category": group,
            "amount": amount,
            "note": detail,
        })

    def between(self, first, last, group):
        # When a date is blank, there is no limit on that side.
        if first and not valid_date(first):
            raise ValueError("Check the first date.")
        if last and not valid_date(last):
            raise ValueError("Check the last date.")
        if first and last and first > last:
            raise ValueError("The first date must be on or before the last date.")

        # Keep matching expenses in a new list.
        chosen = []
        for row in self.rows:
            day = row["date"]

            # YYYY-MM-DD strings follow the same order as calendar dates.
            in_range = (not first or day >= first) and (not last or day <= last)
            # Compare categories without checking capitalization.
            same_group = not group or row["category"].lower() == group.lower()
            if in_range and same_group:
                chosen.append(row)

        # Give the console a separate list so the full list can still be saved.
        return chosen
