import os
from contacto import Contacto


class GestorContactos:
    def __init__(self, nombre_archivo="friendsContact.txt"):
        # el archivo queda en la misma carpeta que el programa
        if os.path.isabs(nombre_archivo):
            self.ruta = nombre_archivo
        else:
            carpeta = os.path.dirname(os.path.abspath(__file__))
            self.ruta = os.path.join(carpeta, nombre_archivo)

        # si el archivo no existe se crea vacio
        if not os.path.exists(self.ruta):
            open(self.ruta, "w", encoding="utf-8").close()

    @staticmethod
    def validar(nombre, numero=None):
        if nombre == "":
            raise ValueError("Debe ingresar el nombre.")
        # el simbolo ! se usa para separar el nombre del numero
        if "!" in nombre:
            raise ValueError("El nombre no puede contener el símbolo !")
        if numero is not None:
            if numero == "":
                raise ValueError("Debe ingresar el número.")
            if not (numero.isascii() and numero.isdigit()):
                raise ValueError("El número solo puede tener dígitos.")
            if len(numero) > 15:
                raise ValueError("El número no puede tener más de 15 dígitos.")

    def leer_contactos(self):
        # cada linea del archivo es Nombre!Numero
        contactos = []
        with open(self.ruta, encoding="utf-8") as archivo:
            for linea in archivo:
                partes = linea.strip().split("!")
                if len(partes) == 2:
                    contactos.append(Contacto(partes[0], partes[1]))
        return contactos

    def guardar_contactos(self, contactos):
        # se escribe en un archivo temporal y despues reemplaza al original
        temporal = self.ruta + ".tmp"
        with open(temporal, "w", encoding="utf-8") as archivo:
            for c in contactos:
                archivo.write(f"{c.nombre}!{c.numero}\n")
        os.replace(temporal, self.ruta)

    # CREATE
    def crear(self, nombre, numero):
        self.validar(nombre, numero)
        contactos = self.leer_contactos()
        for c in contactos:
            if c.nombre.lower() == nombre.lower() or c.numero == numero:
                raise ValueError("El nombre o el número ya existe.")
        contactos.append(Contacto(nombre, numero))
        self.guardar_contactos(contactos)

    # UPDATE: cambia el numero de un contacto que ya existe
    def actualizar(self, nombre, nuevo_numero):
        self.validar(nombre, nuevo_numero)
        contactos = self.leer_contactos()
        encontrado = False
        for c in contactos:
            if c.numero == nuevo_numero and c.nombre.lower() != nombre.lower():
                raise ValueError("El número ya pertenece a otro contacto.")
            if c.nombre.lower() == nombre.lower():
                c.numero = nuevo_numero
                encontrado = True
        if not encontrado:
            raise ValueError("El nombre ingresado no existe.")
        self.guardar_contactos(contactos)

    # DELETE
    def eliminar(self, nombre):
        self.validar(nombre)
        contactos = self.leer_contactos()
        restantes = [c for c in contactos if c.nombre.lower() != nombre.lower()]
        if len(restantes) == len(contactos):
            raise ValueError("El nombre ingresado no existe.")
        self.guardar_contactos(restantes)
