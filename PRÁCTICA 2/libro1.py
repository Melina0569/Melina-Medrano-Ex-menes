"""
1. Escriba un programa donde tendrá los siguientes requisitos (4 ptos):
Reglas:
- Crear una función llamada procesar_notas(estudiantes) la cual va a recibir
un diccionario donde las claves serán los nombres de los estudiantes y sus
valores serán listas con 3 notas.
- Calcular el promedio de cada estudiante.
- Devolver un nuevo diccionario donde la clave sea el nombre del estudiante
y el valor sea otro diccionario con:
promedio: que será el promedio de notas
estado: “aprobado” si es mayor o igual a 11, “desaprobado” si es menor
- Mostrar en pantalla el estudiante con mayor promedio
"""

def procesar_notas(estudiantes):
    resultado = {}
    pro_m = -1
    estudiante_m = ""

    for nombre in estudiantes:
        notas = estudiantes[nombre]
        promedio = sum(notas)/len(notas)
        if promedio >= 11:
            estado = "Alumno aprobado."

        else:
            estado = "Alumno desaprobado."
        resultado[nombre] = {"promedio": promedio, "estado": estado}

        if promedio > pro_m:
            pro_m = promedio
            estudiante_m = nombre

    return resultado, estudiante_m, pro_m

alumnado = int(input("Ingrese la cantidad de alumnos: "))

alumnos = {}

for i in range(alumnado):
    nombre = input("Ingrese el nombre del estudiante {}: ".format(i+1))
    notas = []
    for j in range(3):
        nota = float(input("Ingrese la nota {} de {}: ".format(j+1, nombre)))
        notas.append(nota)
    alumnos[nombre] = notas

resultado, estudiante_m, pro_m = procesar_notas(alumnos)

print("--------Notas de alumnos----------")

for nombre in resultado:
    notas = alumnos[nombre]
    promedio = resultado[nombre]["promedio"]
    estado = resultado[nombre]["estado"]
    print("{}: Notas = {}, Promedio = {:.2f}, Estado = {}".format(nombre, notas, promedio, estado))

print("\nEstudiante con mayor promedio: {} con {:.2f}".format(estudiante_m, pro_m))




