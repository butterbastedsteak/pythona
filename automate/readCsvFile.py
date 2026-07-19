# read a csv file

import csv
months = ['jan', 'mar', 'dec']
with open('airtravel.csv', newline='') as file:

  reader = csv.reader(file)
  for row in reader:
    for month in months:
      if month.upper() in row:

        print(row)