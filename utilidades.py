def centrar_ventana(ventana, ancho=None, alto=None):
    # si no se da el tamaño, la ventana toma el que necesitan sus componentes
    ventana.update_idletasks()
    if ancho is None:
        ancho = ventana.winfo_reqwidth()
    if alto is None:
        alto = ventana.winfo_reqheight()
    x = (ventana.winfo_screenwidth() - ancho) // 2
    y = (ventana.winfo_screenheight() - alto) // 2
    ventana.geometry(f"{ancho}x{alto}+{x}+{y}")
