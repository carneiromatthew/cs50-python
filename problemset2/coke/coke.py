def vending_machine():
    n=50
    while n>0:
        print("Amount Due:", n)
        x=int(input("Insert Coin: "))
        if x in [25,10,5]:
            n -= x #or n= n-x
    if n<=0:
        print("Change Owed:", abs(n))






vending_machine()
