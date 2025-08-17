"""
Utilizar el concepto de módulo necesariamente. Y Escribir un programa
para el manejo de listas el cuál cumplirá los siguientes requerimientos (2
ptos):
Reglas:
- Crear una función que le permitirá almacenar X números aleatorios en una
lista y finalmente los imprimirá por consola al llamar la función. X solo
puede ser entero. No otro tipo de dato. Y también un índice existente en la
lista.
- Crear una función que le permita almacenar los números no repetidos de la
lista anterior, retornar este valor e imprimirlo por consola.
- Crear una función donde se creará una lista para ordenar de mayor a menor
la lista que se creó en el ítem anterior (número no repetidos) y otra lista
para ordenarlas de menor a mayor, retornar este valor e imprimirlos por
consola.
- Crear una función para indicar cuál es el mayor número par de la lista (lista
del ítem 2), retornar este valor e imprimirlo por consola.
- Crear el archivo principal.py, donde solo llamarás las anteriores funciones
que se encontrarán alojadas en un módulo

"""

import random

def generar_lista(x, indice):
    if not isinstance(x, int):
        return "Error: x debe ser un número entero"

    lista = [random.randint(1, 50) for _ in range(x)]
    print(("Lista generada: {}".format(lista)))

    if indice < 0 or indice >= len(lista):
        return "Error: El índice no existe en la lista"
    else:
        print("Elemento en el índice {}: {}".format(indice, lista[indice]))
    return lista

def lista_fuera_repetidos(lista):
    lista_unicos = []
    for num in lista:
        if num not in lista_unicos:
            lista_unicos.append(num)
    print("Lista sin repetidos: {}".format(lista_unicos))
    return lista_unicos

def ordenar_lista(lista):
    lista_menor_mayor = lista[:]
    lista_mayor_menor = lista[:]

    for i in range(len(lista_menor_mayor)):
        min_idx = i
        for j in range(i + 1, len(lista_menor_mayor)):
            if lista_menor_mayor[j] < lista_menor_mayor[min_idx]:
                min_idx = j
        lista_menor_mayor[i], lista_menor_mayor[min_idx] = lista_menor_mayor[min_idx], lista_menor_mayor[i]

    for i in range(len(lista_mayor_menor)):
        max_idx = i
        for j in range(i + 1, len(lista_mayor_menor)):
            if lista_mayor_menor[j] > lista_mayor_menor[max_idx]:
                max_idx = j
        lista_mayor_menor[i], lista_mayor_menor[max_idx] = lista_mayor_menor[max_idx], lista_mayor_menor[i]

    print("Ordenada de menor a mayor: {}".format(lista_menor_mayor))
    print("Ordenada de mayor a menor: {}".format(lista_mayor_menor))
    return lista_mayor_menor, lista_menor_mayor

def mayor_par(lista):
    pares = [num for num in lista if num % 2 == 0]

    if pares:
        mayor = max(pares)
        print("El mayor número par es: {}".format(mayor))
        return mayor
    else:
        print("No hay números pares en la lista")
        return None
