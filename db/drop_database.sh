#!/usr/bin/env bash

# Run from the project folder. Dropping the database deletes its expenses.
mysql "$@" < db/drop_database.sql
