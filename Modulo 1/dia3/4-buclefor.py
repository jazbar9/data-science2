#BUCLE FOR
#tiene un range (inicio, fin, incrementador)

#MOSTRAR NUMEROS DEL 1 AL 10 USANDO FOR
for count in range (1,11):
    print("Contar del 1 al 10", count)
    
#MOSTRAR NUMEROS DEL 0 AL 3 USANDO FOR
for contador in range (4):
    print("Contar del 0 al 3", contador)

#MOSTRAR NUMEROS DEL 1 AL 10 USANDO FOR CONTANDO DE 2 EN 2
for count in range (1,11,2):
    print("Contar del 1 al 10 contando de 2 en 2", count)
    
    
"""EJERCICIO TABLA DE MULTIPLICAR"""
tabla = int(input("Ingrese la tabla de multiplicar que desea ver: "))
for contad in range (1,13,1):
    resultado = tabla * contad
    print(f"{tabla} x {contad} = {resultado}")