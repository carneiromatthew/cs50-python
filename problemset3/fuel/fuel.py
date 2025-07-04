def main():
    while True:
        try:
            frac=fraction()
            if frac >=99:
                print("F")

            elif frac <=1:
                print("E")

            else:
                print(f"{frac}%")
            break
        except (ValueError, ZeroDivisionError):
            pass



def fraction():
    s = input("Fraction: ")
    if "/" not in s:
        raise ValueError
    x_str,y_str=s.split("/")
    x=int(x_str)
    y=int(y_str)
    if y==0:
        raise ZeroDivisionError
    if x<0 or x>y:
        raise ValueError
    return round(x/y*100)

main()
