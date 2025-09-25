def sumados(a,b=2):
  return a + b
print("sumados(a,b =)", sumados(4))
print("sumados(a,b)=", sumados(4,3))

def sumavarios(*args):
  result=0
  for item in args:
    result += item
  return(result)
print("sumavarios=",sumavarios(1,3,4))

def connombre(**kwargs):
  print("kwargs=",kwargs)
  return kwargs.get('a') + kwargs.get('b')
print("connombre=", connombre(a=5, b=6))