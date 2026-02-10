name = input("Enter your name: ")
goal = input("Enter your Daily Goal: ")
'''
with open("journals.txt", "w") as file:

    file.write(f"Name: {name}, Daily Goal: {goal}\n")

print("Entry saved to journals.txt")
'''

with open("journals.txt", "a") as file:
    
    file.write(f"Name: {name}, Daily Goal: {goal}\n")

print("Entry saved to journals.txt")

