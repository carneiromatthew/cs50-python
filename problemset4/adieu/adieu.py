import sys
import inflect

def main():
    names= []
    try:
        while True:
            names.append(input("Name: "))
    except EOFError:
        pass

    x=inflect.engine()
    farewell=x.join(names)

    print(f"Adieu, adieu, to {farewell}")
if __name__== "__main__":
    main()


