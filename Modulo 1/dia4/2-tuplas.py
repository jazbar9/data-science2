#las duplas son inmutables
#es decir que no se puede agregar otros valores
dias = ("Lunes", "Martes", "Miercoles", "Jueves", "Viernes")
print(f"Tipo de datos original: {type(dias)}")
dias = list(dias)
print(f"Tipo de dato modificado: {type(dias)}")
dias.append("Sábado")
dias = tuple(dias)

print(dias)

