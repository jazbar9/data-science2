import csv

with open('alumnos.csv', 'w', newLine = '') as archivo:
    escritor = csv.writer(archivo)
    escritor.writerow('dni', 'nombre', 'email')
    escritor.writerow('4545454545', 'Jose Perez', 'jperes@hotmail.com')