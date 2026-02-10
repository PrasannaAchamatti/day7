# Ask user for filename
filename = input("Enter the filename: ")

try:
    with open(filename, "r") as file:
        lines = file.readlines()  # Read all lines
        total_lines = len(lines)  # Count lines

    print(f"Total lines in '{filename}': {total_lines}")

except FileNotFoundError:
    print("Oops! That file doesn't exist.")
