import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    time= r"^(\d{1,2})(?::([0-5]\d))? (AM|PM) to (\d{1,2})(?::([0-5]\d))? (AM|PM)$"
    m = re.fullmatch(time, s)
    if not m:
        raise ValueError




if __name__ == "__main__":
    main()
