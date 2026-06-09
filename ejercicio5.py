from Utils import menu, pedirDatos, guardarDato, mostrarDatos

# Ejercicio 5 – Inventario de biblioteca
# Una biblioteca necesita registrar libros.
# De cada libro se conoce:
# Código
# Título
# Cantidad disponible
# El programa deberá:
# Registrar libros.
# Buscar un libro por código.
# Actualizar la cantidad disponible.
# Mostrar todos los libros registrados.
# Controlar errores de ingreso.

libros = {}


def registrarLibro():
    codigo = pedirDatos("int", "Ingrese el código del libro: ")
    titulo = pedirDatos("str", "Ingrese el título del libro: ")
    cantidadDisponible = pedirDatos("int", "Ingrese la cantidad disponible: ")
    guardarDato(
        libros,
        codigo,
        {"titulo": titulo, "cantidad": cantidadDisponible},
        debeSerUnico=True,
    )


def buscarLibro():
    codigo = pedirDatos("int", "Ingrese el código del libro a buscar: ")
    if codigo in libros:
        print(f"Datos del libro con código {codigo}:")
        mostrarDatos(libros[codigo])
    else:
        print("Libro no encontrado.")


def actualizarCantidad():
    codigo = pedirDatos("int", "Ingrese el código del libro a actualizar: ")
    if codigo in libros:
        nuevaCantidad = pedirDatos("int", "Ingrese la nueva cantidad disponible: ")
        libros[codigo]["cantidad"] = nuevaCantidad
        print(f"Cantidad del libro con código {codigo} actualizada.")
    else:
        print("Libro no encontrado.")


def mostrarLibros():
    if libros:
        mostrarDatos(libros)
    else:
        print("No hay libros registrados.")


opcionesMenu = {
    "1": {"texto": "1. Registrar libro", "funcion": registrarLibro},
    "2": {"texto": "2. Buscar libro", "funcion": buscarLibro},
    "3": {"texto": "3. Actualizar cantidad disponible", "funcion": actualizarCantidad},
    "4": {"texto": "4. Mostrar todos los libros", "funcion": mostrarLibros},
}

menu(opcionesMenu)
