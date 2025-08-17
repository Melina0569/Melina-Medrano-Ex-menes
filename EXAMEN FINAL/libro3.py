"""
Crear un decorador conteo.
Reglas:
- El decorador retornará la cantidad de parámetros que hayas usado en la
función y que a su vez evaluará que deba ser mayor que 1 para procesar esta
lógica, caso contrario indicarlo con un mensaje respectivamente.
- Al final de la función decorada indicará mediante un mensaje que la función
fue ejecutada.
- La función que vas a crear va a capturar, la edad, nombre de un alumnos y la
hora y el minuto en que fue registrado (usar la librería correspondiente de
tiempo)
Mostrando un mensaje siguiente: “Pedro de 30 años ha sido registrado a las
16 horas con 20 minutos”
- La función que será decorada también estará pasando 4 notas que calculará
la media del estudiante.
"""

from datetime import datetime

def conteo(func):
    def wrapper(*args, **kwargs):
        cantidad = len(args) + len(kwargs)
        if cantidad <= 1:
           return "La función necesita más de 1 parámetro para poder ejecutarse"

        resultado = func(*args, **kwargs)

        print("La función fue ejecutada correctamente")
        return resultado
    return wrapper

@conteo
def registrar_alumno(nombre, edad, hora, minuto, n1, n2, n3, n4):
    media = (n1 + n2 + n3 + n4) / 4
    print("{} de {} años ha sido registrado a las {} horas con {} minutos".format(nombre, edad, hora, minuto))
    print("Su promedio es: {:.2f}".format(media))
    return media

ahora = datetime.now()
hora_actual = ahora.hour
minuto_actual = ahora.minute

registrar_alumno("Pedro", 30, hora_actual, minuto_actual, 15,18,12,20)