"""Start the Expense Tracker."""

from argparse import ArgumentParser
from console import start


def main():
    # Read the optional path to the database settings.
    parser = ArgumentParser(description="Start the Expense Tracker.")
    parser.add_argument("-c", "--configfile", help="Path to the MySQL YAML file.")
    args = parser.parse_args()

    # The console module runs the menu.
    start(args.configfile)


if __name__ == "__main__":
    main()
