#lista ordena elementos de cualquier tipo.
mi_lista = ["azul", "amarillo", "negro"]
print(mi_lista)
print(mi_lista[0]) #para imprimir el elemento que quieras de la lista, empieza siempre por el 0#
print(mi_lista[-1]) #para acceder al último elemento de la lista#
print(mi_lista[:2]) #para acceder a los dos primeros números
mi_lista[0] = "blanco" #para modificar cualquier valor de mi lista
print(mi_lista)
mi_lista = mi_lista + ["rosa"]
print(mi_lista)

#conjuntos contienes datos desordenados y únicos, no almacena valores duplicados.
mi_conjunto = {1,2,3}
mi_conjunto.add(3) #no se añadiría ya que en los conjuntos solo permite valores únicos sin repetir
print(mi_conjunto)

#diccionario almacena datos clave-valor relacionados entre sí.
mi_diccionario = {"Enero" : 1, "Febrero" : 2, "Marzo" : 3}
print(mi_diccionario["Enero"]) #se asignan claves a los valores

#Tuplas No modifican sus valores, ideales para valores estáticos.
mi_tuplas= ("manzana", "pera", "cereza") #una vez creada a diferencia de la lista no se puede modificar
