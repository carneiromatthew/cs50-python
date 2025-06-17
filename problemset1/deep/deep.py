
def deep():
    x =input("What is the Answer to the Great Question of Life,the Universe, and Everything? ")
    if answer(x):
        print("Yes")
    else:
        print("No")

def answer(n):
    if n.lower().strip() in ["42", "forty-two" , "forty two"]:
        return True
    else:
        return False

deep()
