# Ask for friend names individually
name1 = input("Enter name of friend 1: ")
name2 = input("Enter name of friend 2: ")
name3 = input("Enter name of friend 3: ")

# Open file in append mode and write names
with open("friends.txt", "a") as file:
    file.write(name1 + "\n")
    file.write(name2 + "\n")
    file.write(name3 + "\n")

print("Friend names saved successfully!")
