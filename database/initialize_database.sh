#!/usr/bin/env bash

# Run from the project folder. Create the database before creating its tables.
mysql "$@" < database/create_database.sql || exit 1
mysql "$@" < database/create_tables.sql
