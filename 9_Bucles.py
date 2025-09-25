for i in range(1,6): #los números del 1 al 6
  print(i)

for i in ["rojo", "amarillo","azul"]:
  print(i)

for index, item in enumerate(["rojo", "amarillo","azul"]):
  print(index, item)

#bucles en una sola linea
[print(i) for i in ["rojo", "amarillo","azul"]]

mi_lista = [i*2 for i in range(5)]
print(mi_lista)

x=4
while x<5:
  print(x)
  x += 1

for i in range(5):
  if i == 3:
    break #poner fin al bucle
  elif i== 2:
    continue #evita el codigo que existe debajo
  print(i)
print("Salir")