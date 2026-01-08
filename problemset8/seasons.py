from datetime import date
import inflect #converts numbers to words
import sys

p= inflect.engine()

def main():
    dob_str= input("Date of Birth: ").strip()
    try:
        dob= parse_date(dob_str)
    except ValueError:
        sys.exit("Invalid date")
    minutes = minutes_since(dob, date.today())
    words = p.number_to_words(minutes).replace(" and ", " ")
    print(f"{words.capitalize()} minutes")



def parse_date(s):
   try:
    year_str,month_str,day_str = s.split("-")
    if len(year_str) != 4 or len(month_str) != 2 or len(day_str) != 2:
            raise ValueError
    year, month, day = int(year_str), int(month_str), int(day_str)
    return date(year,month,day)
   except Exception as e:
       raise ValueError from e

def minutes_since(dob: date, today: date):
    return (today - dob).days * 24 * 60


if __name__ == "__main__":
    main()
