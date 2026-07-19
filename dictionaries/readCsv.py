# reading data from a csv file 
import csv

with open('data.csv', newline='') as file:
  reader = csv.DictReader(file)
  for row in reader:
    name = row['Name']
    age = row['Age']
    print(f'{name.title()} is {age.title()} years old')