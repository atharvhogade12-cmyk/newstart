import random

# List all the characters we want to use
# A beginner would often type these out manually
letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "1234567890"
symbols = "!@#$%^&*"

print("--- MY PASSWORD GENERATOR ---")

# Ask the user how long the password should be
length = input("How many characters do you want? ")
length = int(length) # Converting text input to a number

# All characters put together
all_chars = letters + numbers + symbols

# This is where we will build the password
password = ""

# Use a simple loop to pick random characters one by one
for i in range(length):
    # Pick one random character from our big string
    random_char = random.choice(all_chars)
    # Add it to our password string
    password = password + random_char

print("Your new password is:")
print(password)
