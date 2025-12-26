def main():
    x=input("Input: ")
    print("Output: ", y)
    y= ""
    vowels=["a","e","i","o","u"]

    for z in x:
        if z.lower()not in vowels:
            y+=z


main()
