def main():
    time=input("What time is it? ")
    decimal_time= convert(time)
    if 7 <= decimal_time <= 8:
        print("Breakfast Time")
    elif 12 <= decimal_time <= 13:
        print("Lunch Time")
    elif 18 <= decimal_time <= 19:
        print("Dinner Time")
    else:
        print(" ")



def convert(time):
    hours, minutes = time.split(":")
    return int(hours) + int(minutes) /60

if __name__ == "__main__":
    main()
