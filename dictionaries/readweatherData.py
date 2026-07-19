# using csv

import csv
import matplotlib.pyplot as plt
filename = 'weatherData.csv'
with open(filename.lower()) as f:
  reader = csv.reader(f)
  headerrow = next(reader)
  for i in headerrow:
    print(i)