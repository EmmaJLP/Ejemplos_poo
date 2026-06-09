# Atributo y metodos de clase en python
# Atributos de clase:  Compartidos por todos los objetos

# se crea una clase llamada Empleado
# Servira para crear objetos
class Empleado:
    # Se crea un atributo de clase
    # Este atributo pertenece a todo la clase
    # y no a un objeto especifico
    # todos los empleados compartiran este mismo valor
    empresa = "Intelaf"


    # indica que el metodo es de clase
    # el metodo trabajaraq coin la clase y no con
    # objetos individuales
    @classmethod

    # se define un metodo de clase llamada mostrar_empresa
    # cls representa la clase Empleado
    def mostrar_empresa(cls):

        # devuelve el valor del atributo de clase empresa
        return cls.empresa

