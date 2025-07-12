import random

def main():
  #level part
    while True:
        try:
            n=int(input("Level: "))
        except ValueError:
            continue
        if n>0:
            break

    level=random.randint(1,n)
    #guess part
    while True:
      try:
        guess=int(input("Guess: "))
      except ValueError:
         continue
      if guess<1:
         continue
      if guess > level:
         print("Too large!")
      elif guess < level:
         print("Too small!")
      elif guess == level:
         print("Just right!")
         break

if __name__== "__main__":
    main()






