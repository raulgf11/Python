print(len("Hola Mundo")) #longitud de la cadena de texto
print("Hola Mundo".lower()) #convertir en minúsculas
print("Hola Mundo".upper()) #convertir en mayúsculas
print("Hola Mundo".capitalize()) #la primera letra es mayúscula

print("hola mundo".islower()) #todas las letras son minúscula
print("hola mundo".isupper()) #todas las letras son mayúscula

lista = ["Es", "un", "texto", "de", "prueba"]
print(" ".join(lista)) #Unir las palabras de una lista

texto = "Es un texto de prueba"
print(texto.split()) #separar palabras

texto = "Es un texto" + " " + "de prueba"
print(texto)

texto= "hola mundo"
print(texto.replace("hola", "Adiós")) #sustituir palabras

print("Mundo" in "Hola Mundo") 
print("hola Mundo".find("Mundo"))

x=50
texto = f"La variable es igual a {x}"
print(texto)
