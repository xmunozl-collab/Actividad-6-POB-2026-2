import tkinter as tk
from tkinter import messagebox
from gestor_contactos import GestorContactos
from utilidades import centrar_ventana


class VentanaContactos(tk.Tk):
    def __init__(self, gestor):
        super().__init__()
        self.title("Contactos")
        self.resizable(False, False)
        self.gestor = gestor
        # contactos que se estan mostrando en la lista
        self.contactos = []

        tk.Label(self, text="Contactos de amigos (friendsContact.txt)",
                 font=("Segoe UI", 11, "bold")).place(x=20, y=15, width=410, height=25)

        tk.Label(self, text="Nombre:", anchor="w").place(x=20, y=55, width=70, height=23)
        self.campo_nombre = tk.Entry(self)
        self.campo_nombre.place(x=95, y=55, width=200, height=23)

        tk.Label(self, text="Número:", anchor="w").place(x=20, y=85, width=70, height=23)
        self.campo_numero = tk.Entry(self)
        self.campo_numero.place(x=95, y=85, width=200, height=23)

        # los cuatro botones del CRUD
        boton_create = tk.Button(self, text="Create", command=self.crear)
        boton_create.place(x=20, y=125, width=95, height=27)
        boton_read = tk.Button(self, text="Read", command=self.leer)
        boton_read.place(x=125, y=125, width=95, height=27)
        boton_update = tk.Button(self, text="Update", command=self.actualizar)
        boton_update.place(x=230, y=125, width=95, height=27)
        boton_delete = tk.Button(self, text="Delete", command=self.eliminar)
        boton_delete.place(x=335, y=125, width=95, height=27)

        # lista donde se muestran los contactos del archivo
        self.lista = tk.Listbox(self, font=("Consolas", 10))
        self.lista.place(x=20, y=170, width=395, height=170)
        barra = tk.Scrollbar(self, command=self.lista.yview)
        barra.place(x=415, y=170, width=18, height=170)
        self.lista.config(yscrollcommand=barra.set)
        # al seleccionar un contacto sus datos pasan a los campos de texto
        self.lista.bind("<<ListboxSelect>>", self.seleccionar)

        self.estado = tk.Label(self, text="", anchor="w")
        self.estado.place(x=20, y=350, width=410, height=23)

        try:
            self.mostrar_contactos()
        except OSError:
            self.estado.config(text="No se pudo leer el archivo.")

        centrar_ventana(self, 450, 390)

    def leer_campos(self):
        return self.campo_nombre.get().strip(), self.campo_numero.get().strip()

    def limpiar_campos(self):
        self.campo_nombre.delete(0, tk.END)
        self.campo_numero.delete(0, tk.END)

    def mostrar_contactos(self):
        self.contactos = self.gestor.leer_contactos()
        self.lista.delete(0, tk.END)
        for c in self.contactos:
            self.lista.insert(tk.END, f"{c.nombre:<22} {c.numero}")
        self.estado.config(text=f"Contactos en el archivo: {len(self.contactos)}")

    def seleccionar(self, evento):
        seleccion = self.lista.curselection()
        if len(seleccion) == 0:
            return
        contacto = self.contactos[seleccion[0]]
        self.limpiar_campos()
        self.campo_nombre.insert(0, contacto.nombre)
        self.campo_numero.insert(0, contacto.numero)

    # evento del boton Create
    def crear(self):
        nombre, numero = self.leer_campos()
        try:
            self.gestor.crear(nombre, numero)
        except ValueError as e:
            messagebox.showerror("Error", str(e), parent=self)
            return
        except OSError:
            messagebox.showerror("Error", "No se pudo escribir en el archivo.", parent=self)
            return
        messagebox.showinfo("Mensaje", "Contacto agregado.", parent=self)
        self.limpiar_campos()
        self.mostrar_contactos()

    # evento del boton Read
    def leer(self):
        try:
            self.mostrar_contactos()
        except OSError:
            messagebox.showerror("Error", "No se pudo leer el archivo.", parent=self)
            return
        if len(self.contactos) == 0:
            messagebox.showinfo("Mensaje", "No hay contactos guardados en el archivo.", parent=self)

    # evento del boton Update
    def actualizar(self):
        nombre, numero = self.leer_campos()
        try:
            self.gestor.actualizar(nombre, numero)
        except ValueError as e:
            messagebox.showerror("Error", str(e), parent=self)
            return
        except OSError:
            messagebox.showerror("Error", "No se pudo escribir en el archivo.", parent=self)
            return
        messagebox.showinfo("Mensaje", "Contacto actualizado.", parent=self)
        self.limpiar_campos()
        self.mostrar_contactos()

    # evento del boton Delete
    def eliminar(self):
        nombre = self.campo_nombre.get().strip()
        try:
            GestorContactos.validar(nombre)
        except ValueError as e:
            messagebox.showerror("Error", str(e), parent=self)
            return

        # cuadro de dialogo de confirmacion
        if not messagebox.askyesno("Confirmación", f"¿Desea eliminar el contacto «{nombre}»?", parent=self):
            return

        try:
            self.gestor.eliminar(nombre)
        except ValueError as e:
            messagebox.showerror("Error", str(e), parent=self)
            return
        except OSError:
            messagebox.showerror("Error", "No se pudo escribir en el archivo.", parent=self)
            return
        messagebox.showinfo("Mensaje", "Contacto eliminado.", parent=self)
        self.limpiar_campos()
        self.mostrar_contactos()
