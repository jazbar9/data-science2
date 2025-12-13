def sumar(a,b):
    return a + b
print(sumar(1,2))

#lista args
def sumar_todos(*args):
    print(args)
    resultado = 0
    for numero in args:
        resultado = resultado + numero
        return resultado
    
suma1 = sumar_todos(1,2,3,4,5)
print(suma1)

print(sumar_todos(20,30,50))