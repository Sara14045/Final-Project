#!/usr/bin/env bash

# Run from the project folder. Dropping the database deletes its expenses.
mysql "$@" < database/drop_database.sql
