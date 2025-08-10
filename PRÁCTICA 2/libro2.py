"""
2. Usando el concepto de funciones (3 ptos):
Reglas:
- Crear una función normalizar_nombres(nombres)
- El parámetro recibe una lista de string de nombres (6 como mínimo)
- Este quitará el espacio antes y después si lo hubiera
- Convierte en tipo título
- Si hubiera más nombre los debe separar (si debe haber el caso)
- Devuelve también eliminando duplicados manteniendo el orden de la primera
- No mutará la lista original
"""

def normalizar_nombres(nombres):
    resultado = []
    vistos = []

    for nombre in nombres:
        nombre_limpio = nombre.strip()
        nombre_titulo = nombre_limpio.title()
        partes = nombre_titulo.split()

        for parte in partes:
            esta_en_vistos = False
            for v in vistos:
                if v == parte:
                   esta_en_vistos = True
                   break

            if not esta_en_vistos:
                vistos.append(parte)
                resultado.append(parte)

    return resultado

cantidad = int(input("Ingrese la cantidad de nombres: "))

lista_nombres = []

for i in range(cantidad):
    nombre = input("Ingrese el nombre # {}: ".format(i+1))
    lista_nombres.append(nombre)

resultado = normalizar_nombres(lista_nombres)

print("Nombres normalizados sin duplicados: {}".format(resultado))


