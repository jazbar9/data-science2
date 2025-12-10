"""Tarea
RETO 1 : CREAR UN PROGRAMA USANDO COMO EJEMPLO EL CODIGO DE LA CALCULADORA 
QUE PERMITA CONVERTIR EL VALOR DE UNA MONEDA DE SOLES A DOLARES Y VICEVERSA,
POR EJEMPLO SI INGRESO CONVERTIR SOLES A DOLARES E INGRESO 3000 SOLES 
DEBERIA MOSTRARME SU VALOR EN DOLARES QUE SERIA 1000 DOLARES CONSIDERANDO 
QUE EL TIPO DE CAMBIO ES 3
"""

#CONVERTIDOR DE MONEDA

salir = "no"
while(salir == "no"):
    print("========CONVERTIDOR DE MONEDA=========")
    print("Escoge la moneda que deseas cambiar. Escoge 1 ó 2")
    print("1. dolares a soles")
    print("2. soles a dolares")
    opcion = int(input("Ingrese moneda a cambiar: "))
    cantidad = int(input("Ingresa la cantidad que deseas cambiar: "))
    if opcion == 1:
        moneda = "$"
        operacion = "soles"
        resultado = cantidad * 3
    elif opcion == 2:
        moneda = "S/."
        operacion = "dolares"
        resultado = cantidad / 3
    else:
        print("Operación no válida, escoge la opcion 1 o 2")
        exit()
    print(f"El cambio de {moneda} {cantidad} es {resultado} {operacion}")
    salir = input("Desea salir? (si/no): ")   
    if salir == "si":
     break
print("Gracias!")
   

