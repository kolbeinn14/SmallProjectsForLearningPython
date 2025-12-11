import random

number = random.randint(0, 100)
tries = 5
while tries > 0:
    user = int(input("random number between 0 and 100: "))
    if user > number:
        print("less!")
    elif user < number:
        print("higher!")
    else:
        print("you win!")
        break
    tries -= 1
    
if tries == 0:
    print("looser!")
