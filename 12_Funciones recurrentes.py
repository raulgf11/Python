def factorial(n):
  resultado = 1
  for i in range(1, n + 1):
    resultado *= i 
  return resultado
print("factorial(5)=", factorial(5)) #120 = 1*2*3*4*5

#con recursividad
def factorialrecursivo(n):
  if n==1:
    return 1
  else:
    return n * factorialrecursivo(n-1)
print("factorial recursivo(5)=", factorialrecursivo(5))

#Funcion de fibonacci, es una serie matemática que es una serie de número donde el tercer número es la suma de los dos anteriores, ejemplo: 1,1,2,3,5,8,13,21,34...
def fibonacci(n):
  if n ==1 or n==2:
    return 1
  else:
    return fibonacci(n-1)+fibonacci(n-2)
print("fibonacci(5)=", fibonacci(5))

fibonaccilambda = lambda numero:1 if numero==1 or numero==2 else fibonaccilambda(numero - 1) + fibonaccilambda(numero -2)
print(fibonaccilambda(5))

