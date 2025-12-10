#CALCULADORA

#ENTRADAS
numero1 = int(input("Ingrese el primer numero: "))
numero2 = int(input("Ingrese el primer numero: "))
operacion = input("Ingrese la Operación a realizar(+,-): ")

#PROCESAMIENTO
#ejemplo1
"""if operacion == "+":
    resultado = numero1 + numero2
else:
    resultado = numero1 - numero2"""

if operacion == "+":
    resultado = numero1 + numero2
elif operacion == "-":
    resultado = numero1 - numero2
elif operacion == "*":
    resultado = numero1 * numero2
elif operacion == "/":
    resultado = numero1 / numero2
else:
    print("Operación no válida")
    exit()

#SALIDA
#print("El resultado es: ", resultado)

#Para print variables y texto se usa f"{variables} {variables}"
print(f"{numero1} {operacion} {numero2} = {resultado}")