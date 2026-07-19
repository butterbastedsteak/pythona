def addfunction():
  sum = 0
  while True:
    userinput = input("enter number : ")
    if userinput.lower() == 'q':
      break
    else:
      try:
        sum += float(userinput)
      except ValueError:
        print("Enter a valid input")
  return sum

if __name__ == "__main__":
  print(addfunction())

    