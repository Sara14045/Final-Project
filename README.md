# Expense Tracker | Project 3

This project extends Project 2. Add, print, and filter expenses in the console. Save or open JSON, export CSV, and save or open the list in MySQL.

## Run the project

1. Install Python and Pipenv. Run `bash build.sh --install` from the project folder to create the virtual environment and install the packages.
2. Start MySQL in MAMP. Make sure the MAMP `mysql` client works in Git Bash or your terminal.
3. Create the database and tables. Use your own MAMP host, port and user if they differ from this example.

   ```bash
   bash database/initialize_database.sh -h 127.0.0.1 -P 8889 -u root -p
   ```

   MySQL may ask for your password for each SQL file.

   To add optional test expenses, run the following once after initialization.

   ```bash
   mysql -h 127.0.0.1 -P 8889 -u root -p < database/insert_test_data.sql
   ```

4. Copy `configuration/database.example.yaml` to a YAML file of your choice and enter your connection settings. Keep your personal copy out of Git. The example below uses the ignored filename `configuration/database.yaml`.

   ```bash
   bash build.sh --runmain -c configuration/database.yaml
   ```

   For file-only use, run `bash build.sh --runmain`.

## Use the menu

- **A** adds an expense. Use YYYY-MM-DD for the date.
- **L** prints all expenses and their total.
- **F** filters by date range, category, or both. Leave a filter blank to skip it.
- **S** saves to a JSON file, MySQL, or both. A confirmed database save replaces the list in MySQL.
- **O** opens a JSON file or loads the MySQL list. Try opening `data/expenses.json` through the file option.
- **C** exports the current list as CSV for Excel.
- **Q** quits.

## Project structure

- `src/main.py` reads command-line arguments and starts the application.
- `src/console.py` displays the menu and handles user choices.
- `src/spending_book.py` holds the `SpendingBook` class and filters expenses.
- `src/local_files.py` handles JSON and CSV files.
- `src/mysql_box.py` holds the `MySQLBox` class and handles database access.
- `database/` holds the separate Bash and SQL scripts. Each expense links to a category using `category_id`.

## Drop the database

From the project folder, run this command only when you intend to delete all expenses saved in MySQL.

```bash
bash database/drop_database.sh
```

This uses the MySQL client connection configured in Chapter 22. Both Bash scripts pass any supplied connection arguments to the MySQL client.
