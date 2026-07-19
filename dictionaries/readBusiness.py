import csv
filename = 'businessData.csv'
with open(filename, newline='') as file:
  reader = csv.DictReader(file)
  for row in reader:
    month = row['Month']
    revenue = row['Revenue']
    costOfGoodsSold = row['CostofGoodsSold']
    operatingCost = row['OperatingCosts']
    taxRate = row['TaxRate']
    

    print(month, revenue, costOfGoodsSold, operatingCost, taxRate)
    
