import random
a= random.randint(1,6)
choice=int(input("we rolled a dice , try to find what was the outcome: "))
if a==choice:
    print("Well done you got it right")
else:
    print("Unfortunately you are wrong ")
print(f"The outcome was {a}")