# adding items to a dictionary

redmi = {'brand': 'redmi', 'manufactured place': 'china', 'color': ['black', 'white', 'blue'], 'display': 'amoled'}
redmi['5g'] = False

for key, value in redmi.items():
  print(f'{key}: {value}'.title())