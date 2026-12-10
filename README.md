# Actividad 6 – Programación Orientada a Objetos

![Universidad Nacional de Colombia](logo_un.png)

**Universidad Nacional de Colombia**

**Nombre de la actividad:** Actividad 6: Interfaz Gráfica y Archivos de Texto (Formulario con botones Create, Read, Update y Delete)

**Nombre completo del estudiante:** Ximena Muñoz Lara

**Nombre completo del docente:** Walter Hugo Arboleda Mazo

## Descripción

Aplicación en Python (con la librería tkinter) con un formulario y cuatro botones, **Create**, **Read**, **Update** y **Delete**,
que gestiona contactos guardados en un archivo de texto. Está basada en el material guía
[File Handling in Java with CRUD operations](https://www.geeksforgeeks.org/java/file-handling-in-java-with-crud-operations/) de GeeksforGeeks.

Los contactos se guardan en el archivo `friendsContact.txt` (se crea automáticamente la primera vez),
una línea por contacto con el formato `Nombre!Número`, por ejemplo:

\`\`\`
abc!1234567890
lmn!3333333333
xyz!4444444444
\`\`\`

| Botón | Qué hace |
|---|---|
| Create | Agrega un contacto nuevo si el nombre y el número no existen. |
| Read | Muestra en la lista todos los contactos del archivo. |
| Update | Cambia el número de un contacto que ya existe (se busca por nombre). |
| Delete | Elimina un contacto por su nombre, con un cuadro de confirmación. |

## Archivos

- Código: [contacto.py](contacto.py), [gestor_contactos.py](gestor_contactos.py), [ventana_contactos.py](ventana_contactos.py), [principal_contactos.py](principal_contactos.py) y [utilidades.py](utilidades.py)
- Diagrama de clases: [clases_6_contactos.png](clases_6_contactos.png)
- Diagrama de casos de uso: [casos_uso_6_contactos.png](casos_uso_6_contactos.png)


## Documento de entrega

El archivo `Actividad6_POO_Python.pdf`, en la raíz del repositorio, contiene la portada, el código fuente,
las imágenes de la aplicación funcionando, el diagrama de clases, el diagrama de casos de uso y el enlace al repositorio.
