def main():
    camel = input("camelCase: ")
    snake = ""  # begins the program as a blank word and is then added onto via this loop 

    for c in camel:
        if c.isupper():
            snake += "_" + c.lower()
        else:
            snake += c
    print("snake_case: ", snake)
main()

