#!/usr/bin/env bash

# Use the source directory from the project folder.
SRC_DIR="src"

install() {
    # Install the packages in Pipfile.
    pipenv install
}

runmain() {
    # Pass the optional configuration argument to main.py.
    pipenv run python "$SRC_DIR/main.py" "$@"
}

# Choose the action requested on the command line.
case "$1" in
    --install)
        install
        ;;
    --runmain)
        shift
        runmain "$@"
        ;;
    *)
        echo "Usage: bash build.sh --install or bash build.sh --runmain [-c CONFIGFILE]"
        ;;
esac
