import sys
from pathlib import Path

import mysql.connector
import yaml


# Find database.yaml next to the project scripts.
SETTINGS_FILE = Path(__file__).resolve().parent.parent / "database.yaml"


class MySQLBox:
    def connect(self):
        # Read the host, port, user and password from the same file every time.
        with SETTINGS_FILE.open(encoding="utf-8") as file:
            settings = yaml.safe_load(file)

        if not isinstance(settings, dict):
            raise ValueError("Expected MySQL settings in database.yaml.")

        # Setup also uses this connection, before the database exists.
        return mysql.connector.connect(
            host=settings["host"],
            port=int(settings["port"]),
            user=settings["user"],
            password=settings["password"],
            connection_timeout=5,
        )

    def save(self, expenses):
        try:
            with self.connect() as connection:
                connection.database = "expense_tracker"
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
                connection.database = "expense_tracker"
                with connection.cursor() as cursor:
                    # The ID connects each expense with its category name.
                    cursor.execute(
                        "SELECT expenses.spent_on, categories.name, "
                        "expenses.amount, expenses.note "
                        "FROM expenses JOIN categories "
                        "ON expenses.category_id = categories.id "
                        "ORDER BY expenses.id"
                    )
                    for day, name, amount, note in cursor:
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

    def create(self):
        with self.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    "CREATE DATABASE IF NOT EXISTS expense_tracker "
                    "CHARACTER SET utf8mb4"
                )
            connection.database = "expense_tracker"

            with connection.cursor() as cursor:
                # Make the categories first because expenses point to these IDs.
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS categories (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        name TEXT NOT NULL
                    ) ENGINE=InnoDB
                """)
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS expenses (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        spent_on DATE NOT NULL,
                        category_id INT NOT NULL,
                        amount DECIMAL(30, 2) NOT NULL,
                        note LONGTEXT NOT NULL,
                        FOREIGN KEY (category_id) REFERENCES categories(id)
                    ) ENGINE=InnoDB
                """)

    def drop(self):
        with self.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute("DROP DATABASE IF EXISTS expense_tracker")


# The Bash scripts call this file for database setup and removal.
if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("create", "drop"):
        sys.exit("Usage: python src/mysql_box.py create|drop")

    database = MySQLBox()
    try:
        if sys.argv[1] == "create":
            database.create()
            print("Database and tables are ready.")
        else:
            database.drop()
            print("Database dropped.")
    except (mysql.connector.Error, OSError, yaml.YAMLError, KeyError, TypeError, ValueError) as error:
        sys.exit(f"Database command failed. {error}")
