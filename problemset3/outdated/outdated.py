def main():
    months= {
        "January": 1,
        "February":2,
        "March":3,
        "April":4,
        "May":5,
        "June":6,
        "July":7,
        "August":8,
        "September":9,
        "October":10,
        "November":11,
        "December":12}
    while True:
        try:
            date=input("Date: ").strip()
            if "/" in date:
                month,day,year=date.split("/")
            else:
                month_str, day_year,=date.split(" ",1) #1= split one time
                day, year= day_year.split(",")
                month=months[month_str]

            day=int(day)
            month=int(month)
            year=int(year)

            if 1<=month <=12 and 1<= day <=31:
                print(f"{year:04}-{month:02}-{day:02}")#04 is the nº of digits
                break
        except (ValueError,KeyError):
            continue
main()

