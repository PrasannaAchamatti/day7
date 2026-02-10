import csv

with open("Company_data.csv",mode="r") as file:
    csv_file = csv.reader(file)
    for lines in csv_file:
        print(lines)