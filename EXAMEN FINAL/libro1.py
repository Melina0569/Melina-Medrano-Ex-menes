"""
Escriba un programa donde tendrá los siguientes requisitos (4 ptos):
Reglas:
- Crear una clase llamada Empleado donde sus atributos deben ser
nombre, edad, sueldo y de nacionalidad peruana, tendrá un metodo para
solicitar su nombre y otro para solicitar su edad. Así como un metodo
cumpleaños donde cada vez que invoque aumentará en un año la edad de la
persona.
- Crear la instancia de la clase Empleado y usar el nuevo metodo
aumentoSueldo que incrementar su sueldo en un 30% (mínimo instanciar la
clase 2 veces, mostrar por pantalla dicho sueldo ya incrementado).
- Crear un siguiente metodo prediccion() que retorne un mensaje donde
indique que: “En el año XXXX tendrá XX años”, el año se ingresará por
parámetro y la edad también, realizar una validación si la edad ingresada por
parámetro es menor a la del constructor indicar que no es posible realizar la
operación (Mostrar por pantalla este valor)

"""

class Empleado:
    def __init__(self, nombre, edad, sueldo, nacionalidad = "Peruana"):
        self.nombre = nombre
        self.edad = edad
        self.sueldo = sueldo
        self.nacionalidad = nacionalidad

    def get_nombre(self):
        return self.nombre

    def get_edad(self):
        return self.edad

    def cumpleanios(self):
        self.edad += 1
        print("Feliz cumpleaños estimado(a) {}. Ahora tienes {} años, ¡Viva, jiji!".format(self.nombre, self.edad))


    def aumentoSueldo(self):
        aumento = self.sueldo * 0.30
        self.sueldo = self.sueldo + aumento
        return self.sueldo


    def prediccion(self, anio, edad_predicha):
        if edad_predicha < self.edad:
            return "No es posible realizar la operacion. La edad ingresada {} es menor que la actual {}".format(edad_predicha, self.edad)
        else:
            return "En el año {} tendrá {} años".format(anio, edad_predicha)


class Persona(Empleado):
    def __init__(self, nombre, edad, sueldo, saldo, nacionalidad = "Peruana"):
        super().__init__(nombre, edad, sueldo, nacionalidad)
        self.saldo = saldo

    def mostrar_saldo(self):
        print("El saldo actual de {} es: S/{:.2f}".format(self.nombre, self.saldo))

    def transferencia(self, receptor, monto):
        if monto <= self.saldo:
            self.saldo -=monto
            receptor.saldo += monto
            print("Transferencia exitosa de S/ {:.2f} de {} a {}.".format(monto, self.nombre, receptor.nombre))
        else:
            print("Saldo insuficiente para realizar la transferencia ")




#Instancias
empleado1 = Persona("Melina", 25, 1500, 1000)
empleado2 = Persona("Olga", 30, 2000, 500)
empleado1.mostrar_saldo()
empleado2.mostrar_saldo()
empleado1.transferencia(empleado2, 300)
empleado1.mostrar_saldo()
empleado2.mostrar_saldo()
empleado1.transferencia(empleado2, 1000)


