dia1 = "Lunes"
dia2 = "Martes"
dia3 = "Miercoles"

# Lista ->almacenar conjunto de datos// similar a los arreglos
dias = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes"]
#recuperar info de la lista
print(dias[0]) #Imprime lunes

#agregar elementos a la lista
dias.append("Sabado")
dias.append("Domingo")

#imprimir o mostrar todos los valores de lista dias
for dia in dias:
    print(dia)
    
#podemos eliminar elementos de la lista
#1 forma   pop para eliminar 1 valor
dias.pop(2)
print(dias)

#2forma para eliminar por rango
del dias[0:2]
print(dias)

dias[0] = "Lunes"
print(dias)