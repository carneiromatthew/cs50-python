import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    try:
        start, end = s.split(" to ")
        return f"{convert_one(start)} to {convert_one(end)}"
    except Exception:
        raise ValueError


def convert_one(t):
    time, period = t.split(" ")

    if period not in ("AM", "PM"):
        raise ValueError

    if ":" in time:
        hour_str, min_str = time.split(":")
    else:
        hour_str, min_str = time, "00"

    if not hour_str.isdigit() or not min_str.isdigit():
        raise ValueError

    hour = int(hour_str)
    minute = int(min_str)

    if not 1 <= hour <= 12 or not 0 <= minute <= 59:
        raise ValueError

    if ":" in time and len(min_str) != 2:
        raise ValueError

    if period == "AM":
        if hour == 12:
            hour = 0
    else:  # PM
        if hour != 12:
            hour += 12

    return f"{hour:02}:{minute:02}"


if __name__ == "__main__":
    main()
