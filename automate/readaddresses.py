import csv

file = 'addresses.csv'
openfile = open(file)
readfile = csv.reader(openfile)

contents = list(readfile)
linenum = 1

for content in contents:
  print(f'{linenum}, {content}')
  linenum += 1

