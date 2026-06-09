# Constructores en Python
# Constructor: Metodo especial __init__
# que ejecuta al crear un objeto

# def: define un metodo
# init: Constructor
# self: Representa el objeto actual
# nombre, salario : son atributos y permite recibir datos

# creando una clase Empleado
class Empleado:
    def __init__(self, nombre, salario):
        # Self permite acceder a los atributos del objeto
        self.nombre = nombre
        self.salario = salario