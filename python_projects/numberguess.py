import random

# 1. The computer picks a secret number between 1 and 100
secret_number = random.randint(1, 100)
tries = 0

print("--- WELCOME TO THE GUESSING GAME ---")
print("I am thinking of a number between 1 and 100.")

# 2. Keep asking the user until they get it right
while True:
    guess = input("Take a guess: ")
    guess = int(guess) # Turn the text input into a number
    tries = tries + 1  # Keep track of how many turns it takes
    
    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print("CONGRATULATIONS!")
        print("You found it in " + str(tries) + " tries!")
        break # This stops the game
