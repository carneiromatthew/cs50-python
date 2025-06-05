def convert(x):
    result=x.replace(":)","🙂").replace(":(","🙁")
    return result

def main():
    text = input()
    print(convert(text))
main()
