import time
for i in range(1, 101):
  if i >= 5 and i <= 10:
    print('=', end="", flush= True)
    time.sleep(1)
  else:
    print('-', end="", flush= True)
    time.sleep(0.2)
