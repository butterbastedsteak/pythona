sum = 0
while True:
  userinput = input("Enter number : ")
  if userinput.lower() == 'q':
    break
  else:
    try:
      sum += float(userinput)
    except ValueError:
      print("Enter a valid number")
print(f"sum : {sum}")



