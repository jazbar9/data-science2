def saludar(nombre):
    mensaje = f"Hola {nombre}"
    return mensaje
usuario = input('Hola, como te llamas? ')
print(saludar(usuario))