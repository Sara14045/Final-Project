#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"

# Ask first because dropping the database removes all its saved expenses.
read -r -p "Type DROP to remove the expense_tracker database: " answer
if [ "$answer" = "DROP" ]; then
    pipenv run python src/mysql_box.py drop
else
    echo "Database drop cancelled."
fi
