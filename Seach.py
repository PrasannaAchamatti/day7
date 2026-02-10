# Ask user for the name to search
search_name = input("Enter the name to search: ")

try:
    with open("friends.txt", "r") as file:
        # Read all lines and remove newline characters
        friends = [line.strip() for line in file]

    if search_name in friends:
        print("Found")
    else:
        print("Not Found")

except FileNotFoundError:
    print("Oops! friends.txt does not exist.")
