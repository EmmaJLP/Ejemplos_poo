# Enmcapsulamiento y Metodos Get/Set en python
# Encapsulamiento: Ocultar los atributos para protegerlos
# get_ y set _ nos permite controlar el acceso a atributos privados

# creando una clase llamada "Empleado"
class Empleado:

    # Constructor de la clase
    # se ejecuta automaticamente cuando se crea el objeto
    # recibe el parametro nombre
    def __init__(self, nombre):

        # se crea un atributo privado llamado __nombre
        # los 2 guiones bajos indican encapsulamiento
        # guarda el valor recibido en el parametro nombre
        self.__nombre = nombre

    # Este metodo sirve para obtener el nombre del empleado
    def get_nombre(self):
        # devuelve el valor almacenado en el atributo privado
        return self.__nombre

    # Este metodo "set" sirve para modificar el nombre del empleado
    # recibe un nuevo valor en el parametro nuevo
    def set_nombre(self, nuevo):

        # Cambia el valor del atributo privado __nombre
        # por el nuevo nombre recibido
        self.__nombre = nuevo