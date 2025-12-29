import sys

def main():
    if len(sys.argv) != 2:
        print("Too few or too many command-line arguments")
        sys.exit(1)

    filename = sys.argv[1]

    if not filename.endswith(".py"):
        print("Not a Python file")
        sys.exit(1)

    count=0
    try:
        with open(filename) as file:
            for line in file:
                stripped = line.strip()

                if stripped == "":
                    continue
                if stripped.startswith("#"):
                    continue

                count +=1
    except FileNotFoundError:
        print("File does not exist")
        sys.exit(1)

    print(count)

if __name__ == "__main__":
    main()







