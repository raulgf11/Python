def suma(a,b):
  return a + b
print("Suma(a+b)=", suma(16,9))

def resta(a,b):
  return a - b

sumalambda = lambda a,b: a + b
print("sumlambda(a,b)=", sumalambda(16,9))

def resta(a:int, b:int):
  return a - b
print(resta(5,4))