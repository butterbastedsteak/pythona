import csv


file = 'dat.csv'
openfile = open(file)
fileread = csv.reader(openfile)
contents = list(fileread)
for content in contents:
    print(content)
