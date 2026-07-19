# read biostats.csv

import csv
fileName = 'biostats.csv'
openFile = open(fileName)
readFile = csv.reader(openFile)
contents = list(readFile)


print(contents[2][0])