"""
3.Usando el concepto de funciones (3 ptos):
Reglas:
- Se requiere verificar una lista de números de diferentes países, el
área de soporte al cliente recibe diariamente ciento de números en
distintos formatos. Estos números pueden venir con o sin código,
espacios, guines, paréntesis, o hasta textos no válido

- Crear la función de normalizar_telefonos(numeros, pais_defecto) la
cual para sus parámetros tendrá las siguientes especificaciones:
numeros: lista con números telefónicos
pais_defecto: en caso no tenga un número un prefijo lo agrega de
acuerdo al país ( “PE”->”+51”, “AR”->”+54”, “CL”->”+56”)
Si el prefijo no existe entre los ya mencionados indicar un mensaje
que no es válido y que debe ingresar un prefijo válido

- Devolverá un dict con:
“válidos”: una lista de números con formato: +<código><numeroNacional>
“invalidos”: lista con los números o valores inválidos y al inicio de esa
lista agregar el valor de “NO VÁLIDOS”
- No mutará la lista de entrada original
"""

def normalizar_telefonos (numeros, pais_defecto):
    if pais_defecto == "PE":
        prefijo = "+51"
    elif pais_defecto == "AR":
        prefijo = "+54"
    elif pais_defecto == "CL":
        prefijo = "+56"
    else:
        print("País no válido, por favor ingresar un prefijo válido (PE, AR, CL). ")
        return None

    validos = []
    invalidos = ["NO VÁlIDOS"]

    for num in numeros:
        telefono = str(num)
        limpio = ""

        for c in telefono:
            if c != " " and c != "-" and c != "(" and c != ")":
                limpio += c

        tiene_prefijo = False
        if len(limpio) > 0 and limpio[0] == "+":
            tiene_prefijo = True

        def solo_numeros(texto):
            for ch in texto:
                if ch < '0' or ch > '9':
                    return False
            return True

        if tiene_prefijo:
            if solo_numeros(limpio[1:]):
                validos.append(limpio)
            else:
                invalidos.append(num)

        else:
            if solo_numeros(limpio):
                validos.append(prefijo + limpio)
            else:
                invalidos.append(num)

    return {"válidos": validos, "inválidos": invalidos}

cantidad = int(input("¿Cuántos números telefónicos desea ingresar?: "))

numeros = []

for i in range(cantidad):
    numero = input("Ingrese el número #{}: ".format(i+1))
    numeros.append(numero)

pais_defecto = input("Ingrese el código del país (PE, AR, CL): ")

if pais_defecto == "PE" or pais_defecto == "AR" or pais_defecto == "CL":
    resultado = normalizar_telefonos(numeros, pais_defecto)

    if resultado is not None:
        print("Números válidos: ")
        for v in resultado["válidos"]:
            print(v)

        print("Números inválidos: ")
        for iv in resultado["inválidos"]:
            print(iv)

else:
    print("País no válido.")




