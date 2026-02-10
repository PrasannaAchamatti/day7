# Ask for student details
name = input("Enter student name: ")
marks = input("Enter marks: ")

# Append to marks.txt
with open("marks.txt", "a") as file:
    file.write(f"{name} - {marks}\n")

print("Student info saved successfully!")

# Read the file and count lines
with open("marks.txt", "r") as file:
    lines = file.readlines()
    print(f"\nTotal students in file: {len(lines)}")
