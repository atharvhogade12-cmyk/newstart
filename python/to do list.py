# A simple list to hold my stuff
my_list = []

print("WELCOME TO MY TO DO LIST")

# Use a simple while loop
while True:
    print("What do you want to do?")
    print("Type 1 to see list")
    print("Type 2 to add something")
    print("Type 3 to quit")
    
    answer = input("Your choice: ")
    
    if answer == "1":
        print("Here is your list:")
        print(my_list) # Beginners usually just print the whole list at once
        
    if answer == "2":
        thing = input("What do you want to add? ")
        my_list.append(thing)
        print("Done!")
        
    if answer == "3":
        print("Bye bye!")
        break # This stops the loop
