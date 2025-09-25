frutas = ["platano", "coco", "fresa"] #concatenar en listas
frutas = frutas + ["kiwi", "sandía"]
print(frutas)

frutas.append("melón") #añadir
print(frutas)

frutas.insert(1, "naranja") #insertarlo en la posición que queramos
print(frutas)

print(frutas.extend(["otro"]))
print(frutas)

lista = [1,7,5,4,12,3]
lista.sort() #de menos a mayor
print(lista)
lista.sort(reverse=True) #de mayor a menor
print(lista)

lista = [1,7,5,4,12,3]
lista = sorted(lista)
print(lista)
lista = sorted(lista, reverse=True)
print(lista)

#operaciones en conjuntos
c1 = {1,2,3,4,5,6}
c2 = {2,4,6,8,10}
print(c1|c2) #unir dos conjuntos
print(c1.union(c2))

print(c1 & c2) #intersección, coger los elementos comunes
print(c1.intersection(c2))

print(c1-c2) #los diferentes
print(c1.difference(c2))

print(c1^c2) #aquellos elementos de c1 y c2 que no están en ninguno en los dos
print(c1.symmetric_difference(c2))

meses = {"Enero":1, "Febrero":2, "Marzo":3}
print(meses)

for key in meses:
  print(key, meses[key])

print(meses.keys())
print(meses.values())
print(meses.items())