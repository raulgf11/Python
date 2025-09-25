x= 100
if x < 5:
  print("Es menor que 5")
else:
  print("el número no es menor que 5")

if x < 5:
  print("el número es menor que 5")
else:
  if x > 5:
    print("el número es mayor que 5")
  else:
    print("el número es 5")

if x<5:
  print("El número es menor que 5")
elif x > 5:
  print("El número es mayor que 5")
elif x == 5:
  print("El número es igual a 5")

  #if en una única línea
y = "el número es menor que 5" if x < 5 else "el número es mayor que 5"
print(y)
y = "el número es menor que 5" if x < 5 else ("el numero es mayor que 5" if x>5 else "el numero es 5")
print(y)