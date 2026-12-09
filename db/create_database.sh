#!/usr/bin/env bash

# Run from the project folder. Create the database before creating its tables.
mysql "$@" < db/create_database.sql || exit 1
mysql "$@" < db/create_tables.sql
