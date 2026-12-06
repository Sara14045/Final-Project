#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"

# Install packages in a Pipenv virtual environment, then create the tables.
pipenv sync
bash create_database.sh
