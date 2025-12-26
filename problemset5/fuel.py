def main():
    while True:
        try:
            frac = input("Fraction: ")
            percent = convert(frac)
            print(gauge(percent))
            break
        except (ValueError, ZeroDivisionError):
            pass


def convert(fraction):
    if "/" not in fraction:
        raise ValueError

    x_str, y_str = fraction.split("/")
    x = int(x_str)
    y = int(y_str)

    if y == 0:
        raise ZeroDivisionError
    if x < 0 or x > y:
        raise ValueError

    return round(x / y * 100)


def gauge(percentage):
    if percentage >= 99:
        return "F"
    elif percentage <= 1:
        return "E"
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()
