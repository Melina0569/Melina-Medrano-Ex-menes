"""
(2 ptos) Crear un programa usando decoradores para mostrar solo la hora
y el minuto del momento que se usa el decorador
Reglas:
- Al ejecutar el decorador mostrará un mensaje: “El decorador está siendo
ejecutado a las H con minutos”
- Crear la función decorador adecuadamente que sumará los elementos de la
función que pasará como parámetro de la función decoradora
- Crear una función, por ejemplo: usando 6 números e indicar el mayor de
todos ellos (o x números) para decorarla con la función anterior.
- Usar la propiedad de N parámetros para la función a decorar usando sus key
y values (**) y visualizar los resultados usando el decorador implementado
con un mínimo tres ejemplos.

"""

from datetime import datetime

def decorador_suma(func):
    def wrapper(**kwargs):
        ahora = datetime.now()
        print("El decorador esta siendo ejecutado a las {} horas con {} minutos".format(ahora.hour, ahora.minute))
        suma = sum(kwargs.values())
        print("La suma de los valores es: {}".format(suma))
        resultado = func(**kwargs)
        return resultado
    return wrapper

@decorador_suma
def mayor_numero(**kwargs):
    mayor = max(kwargs.values())
    print("El número mayor es: {}".format(mayor))
    return mayor

print("Ejemplo 1:")
mayor_numero(a = 10, b = 20, c = 5, d = 40, e = 7, f = 15)

print("Ejemplo 2:")
mayor_numero(x = 100, y = 250, z = 75)

print("Ejemplo 3:")
mayor_numero(n1 = 12, n2 = 33, n3 = 45, n4 = 18, n5 = 27, n6 = 99, n7 = 50)