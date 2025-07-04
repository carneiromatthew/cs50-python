def main():
    items={}
    while True:
        try:
            item= input().strip().upper()
            if item in items:
                items[item] +=1 #im checking whether the item already exists, if so we add one
            else:
                items[item]=1 #initialize the count
        except EOFError:
            break
    print()
    for item in sorted(items):
        print(f"{items[item]} {item}")
main()
