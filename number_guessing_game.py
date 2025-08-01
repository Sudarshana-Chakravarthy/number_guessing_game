import random

print(f"|||||GUESS THE NUMBER|||||")
print(f"Type 'quit' to exit the game at any time")

number = random.randint(0,100)

guess = None
count = 0

while(True): 

    user_input = input("Enter a number between 0 and 100\n")

    if user_input.lower() == "quit":
        print(f"Thank you for playing")
        break

    try:
        guess = int(user_input)
    except:
        print(f"Please enter a valid integer\n")
        continue
    count += 1

    if guess < 0 or guess >100:
        print(f"Enter numbers between 0 and 100")
        continue
    elif guess == number:
        print(f"\nYou have guessed it!")
        print(f"It took you {count} times")
        break
    elif (guess < number):
        print(f"Go higher\n")
    else:
        print(f"Go lower\n")
     

