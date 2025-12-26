def main():
    x=input("Input: ")
    print(f"Output: , {shorten(x)}")

def shorten(word):
    result=""
    vowels=["a","e","i","o","u"]

    for char in word:
        if char.lower() not in vowels:
            result += char
    return result



if __name__ == "__main__":
    main()

