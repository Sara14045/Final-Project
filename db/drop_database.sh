#!/usr/bin/env bash

# Ask before deleting the database and all its expenses.
read -r -p "Type DROP to delete the expense tracker database: " answer
if [ "$answer" != "DROP" ]; then
    echo "Database kept."
    exit 0
fi

mysql "$@" -e "DROP DATABASE IF EXISTS expense_tracker;"
