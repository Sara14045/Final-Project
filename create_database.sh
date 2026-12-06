#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"

# Run database setup using the dependencies installed by Pipenv.
pipenv run python src/mysql_box.py create
