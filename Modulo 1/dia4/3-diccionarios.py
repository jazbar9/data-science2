# DICCIONARIOS

#son colecciones desordenadas de elementos que almacenan en pares clave-valor
#cada clave es unica y se utiliza para acceder a su valor correspondiente
#se definen utilizando llaves y por pares clave-valor se separan por comas
capitales = {
    "Peru": "Lima",
    "Ecuador": "Quito",
    "Colombia": "Bogota",
    "Argentina": "Buenos Aires"
}

#acceder al valor de una clave
print(capitales['Ecuador'])

#agregar o modificar un nuevo clave-valor
capitales['Chile'] = 'Santiago'
nuevo_capital = {
    "Bolivia": "La Paz"
}

capitales.update(nuevo_capital)
print(capitales)

#eliminar un par clave-valor
del capitales['Argentina']
capital_eliminada = capitales.pop('Mexico','NO EXISTE')
print(capitales)
print(f"Se elimino la capital {capital_eliminada}")

#recorriendo diccionarios
#por claves
for clave in capitales.keys():
    print(clave)

#por valor
for valor in capitales.values():
    print(valor)
    
#por clave y valor
for clave,valor in capitales.items():
    print(f'La capital de {clave} es {valor}')
    