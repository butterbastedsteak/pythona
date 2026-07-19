# read cities csv file

import csv
fileName = 'cities.csv'
openFile = open(fileName)
readFile = csv.reader(openFile)
contents = list(readFile)
line = 1
for content in contents:
    print(f'#{line}, {content}')
    line += 1
