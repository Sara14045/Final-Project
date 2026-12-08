# Spending Log

This program keeps a list of expenses. You can save it as JSON or in MySQL and export it as CSV.

## Set up MySQL

Start your MySQL server and make sure the `mysql` command works in your terminal. If you use MAMP, add its MySQL client folder to your PATH if needed.

From the project folder, run the following command. This example uses the usual MAMP port. Use the host, port, and user for your setup. The `-p` option asks for your MySQL password.

```bash
bash db/create_database.sh -h 127.0.0.1 -P 8889 -u root -p
```

The script creates the database and its two tables. The category ID in each expense links to a row in the categories table.

To delete the database and all its saved expenses, use the command below and type `DROP` when asked. Both scripts work with the MySQL client alone.

```bash
bash db/drop_database.sh -h 127.0.0.1 -P 8889 -u root -p
```

## Run the Python program

1. Install Python and Pipenv.
2. To use MySQL in the program, run `cp configuration/database.example.yaml configuration/database.yaml`. Open the new file and enter the same connection details you used above. 
3. Run `bash build.sh` to install the Python packages.
4. Run `pipenv run python src/main.py`.

## Try the sample data

Choose **O**, then **F**, and enter `data/expenses.json`. Choose **L** to list the expenses and see the total. The sample CSV, `data/expenses.csv`, opens in Excel.

- **A** adds an expense. Use YYYY-MM-DD for dates.
- **F** finds expenses by date or category. Leave a field blank to skip it.
- **S** saves to JSON, MySQL, or both. A confirmed MySQL save replaces the old saved list.
- **O** opens a JSON file or the MySQL list and replaces the current list.
- **C** exports the current list as CSV.
- **Q** quits. 
