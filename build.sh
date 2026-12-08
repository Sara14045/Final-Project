#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"

# Install the packages listed in Pipfile.
pipenv install
