import sys
import csv
from tabulate import tabulate

def main():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    filename=sys.argv[1]

    if not filename.endswith(".csv"):
        sys.exit("Not a CSV file")
    try:
        with open(filename, newline="") as f:  ## newline is just give me the code as is
            reader = csv.reader(f)
            rows = list(reader)
    except FileNotFoundError:
        sys.exit("File does not exist")

    print(tabulate(rows[1:], headers=rows[0], tablefmt="grid"))


if __name__ == "__main__":
    main()
