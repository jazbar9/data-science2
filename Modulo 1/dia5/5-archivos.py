#ESCRIBIR UN ARCHIVO
with open('alumnos.txt', 'w') as archivo:
    archivo.write("cesar mayta")
    archivo.write("\n")
    archivo.write("carlos mayta")
    
#leer archivo
with open('alumnos.txt', 'r') as archivo:
    contenido = archivo.read()
    print(contenido)


with open('alumnos.txt', 'r') as archivo:
    for linea in archivo:
        print(linea.strip())
        
#agregar contenido a un archivo existente
with open('alumnos.txt', 'a') as archivo:
    nueva_linea = 'nueva texto'
    archivo.write("\n")
    archivo.write(nueva_linea)