def add():

  sum = 0
  firsttime = True
  while True:
    if firsttime:
      userinput = input("Enter number : ")
      firsttime = False
    else: 
      userinput = input(": ")
    if userinput.lower() == 'q':
      return sum
    try:
      sum += float(userinput)
    except ValueError:
      print("Enter a valid value")


if __name__ == "__main__":
    print(f"Rs:",add())
  
