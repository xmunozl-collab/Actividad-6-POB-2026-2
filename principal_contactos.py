from gestor_contactos import GestorContactos
from ventana_contactos import VentanaContactos


class Principal:
    def main():
        gestor = GestorContactos()
        ventana = VentanaContactos(gestor)
        ventana.mainloop()


if __name__ == "__main__":
    Principal.main()
