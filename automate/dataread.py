import csv

fileName = 'pcg64-testset-2.csv'
openedfile = open(fileName)
fileread = csv.reader(openedfile)
contents = list(fileread)
for content in contents:
    print(content)





