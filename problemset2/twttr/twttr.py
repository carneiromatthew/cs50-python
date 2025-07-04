def main():
    x=input("Input: ")
    y= ""
    vowels=["a","e","i","o","u"]

    for z in x:
        if z.lower()not in vowels:
            y+=z
    print("Output: ", y)

main()




