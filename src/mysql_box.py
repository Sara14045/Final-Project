"""Read and write the expense list in MySQL."""

import mysql.connector
import yaml


class MySQLBox:
    def __init__(self, config_file):
        # Remember the path passed to main.py.
        self.config_file = config_file

    def connect(self):
        # The file features also work without a database configuration.
        if not self.config_file:
            raise ValueError("Start with -c and the path to your YAML file.")

        # Read the connection settings from YAML.
        with open(self.config_file, "r", encoding="utf-8") as file:
            settings = yaml.safe_load(file)

        if not isinstance(settings, dict):
            raise ValueError("The YAML file must contain MySQL settings.")

        # Connect to the database named in the settings.
        return mysql.connector.connect(
            host=settings["host"],
            port=settings["port"],
            user=settings["user"],
            password=settings["password"],
            database=settings["database"],
        )

    def save(self, expenses):
        try:
            with self.connect() as connection:
                with connection.cursor() as cursor:
                    # Replace the saved list in one transaction. Saving the same
                    # list twice gives the same rows instead of adding duplicates.
                    cursor.execute("DELETE FROM expenses")
                    cursor.execute("DELETE FROM categories")
                    category_ids = {}

                    for expense in expenses:
                        name = expense["category"]

                        # Reuse the category ID for each exact category name.
                        if name not in category_ids:
                            cursor.execute(
                                "INSERT INTO categories (name) VALUES (%s)",
                                (name,),
                            )
                            category_ids[name] = cursor.lastrowid

                        # Pass values separately from SQL, so notes can contain quotes.
                        cursor.execute(
                            "INSERT INTO expenses (spent_on, category_id, amount, note) "
                            "VALUES (%s, %s, %s, %s)",
                            (expense["date"], category_ids[name],
                             f"{expense['amount']:.2f}", expense["note"]),
                        )

                # Commit only after every row was written. Closing the connection
                # after an error rolls back the unfinished transaction.
                connection.commit()

            print("Saved expenses to MySQL.")
        except (mysql.connector.Error, OSError, yaml.YAMLError, KeyError, TypeError, ValueError) as error:
            print("Could not save to MySQL.", error)

    def load(self):
        expenses = []

        try:
            with self.connect() as connection:
                with connection.cursor() as cursor:
                    # The ID connects each expense with its category name.
                    cursor.execute(
                        "SELECT expenses.spent_on, categories.name, "
                        "expenses.amount, expenses.note "
                        "FROM expenses JOIN categories "
                        "ON expenses.category_id = categories.id "
                        "ORDER BY expenses.id"
                    )
                    for day, name, amount, note in cursor.fetchall():
                        # Use the same format as the original JSON files.
                        expenses.append({
                            "date": day.isoformat(),
                            "category": name,
                            "amount": float(amount),
                            "note": note,
                        })
        except (mysql.connector.Error, OSError, yaml.YAMLError, KeyError, TypeError, ValueError) as error:
            print("Could not open expenses from MySQL.", error)
            return None

        return expenses
