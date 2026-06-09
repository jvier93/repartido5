from Utils import pedirDatos, menu, guardarDato

# Ejercicio 8 – Tienda de videojuegos
# Se desea almacenar información de videojuegos.
# De cada videojuego:
# Nombre
# Género
# Precio
# El programa deberá:
# Registrar videojuegos.
# Buscar por género.
# Mostrar el videojuego más caro.
# Calcular el precio promedio.
# Manejar errores de ingreso.

viedojuegos = []


def registrarVideojuego():
    nombre = pedirDatos("str", "Ingrese el nombre del videojuego: ")
    genero = pedirDatos("str", "Ingrese el género del videojuego: ")
    precio = pedirDatos("int", "Ingrese el precio del videojuego: ")
    guardarDato(
        viedojuegos,
        None,
        {"nombre": nombre, "genero": genero, "precio": precio},
    )


def buscarPorGenero():
    genero = pedirDatos("str", "Ingrese el género a buscar: ")
    videojuegosEncontrados = []
    for videojuego in viedojuegos:
        if videojuego["genero"] == genero:
            videojuegosEncontrados.append(videojuego["nombre"])
    if videojuegosEncontrados:
        print(f"Videojuegos del género '{genero}':")
        for videojuego in videojuegosEncontrados:
            print(videojuego)
    else:
        print(f"No se encontraron videojuegos para el genero '{genero}'.")


def mostrarMasCaro():
    if not viedojuegos:
        print("No hay videojuegos registrados")
        return
    masCaro = max(viedojuegos, key=lambda x: x["precio"])
    print(f"El videojuego más caro es: {masCaro['nombre']} precio: {masCaro['precio']}")


def mostrarPromedioPrecios():
    if not viedojuegos:
        print("No hay videojuegos registados")
    listaDePrecios = []
    for videjuego in viedojuegos:
        listaDePrecios.append(videjuego["precio"])
    promedio = sum(listaDePrecios) / len(listaDePrecios)
    print(f"El promedio de precios de los videojuegos es: {promedio}")


opcionesMenu = {
    "1": {
        "texto": "1. Registrar videojuego",
        "funcion": registrarVideojuego,
    },
    "2": {"texto": "2. Buscar por genero", "funcion": buscarPorGenero},
    "3": {
        "texto": "3. Mostrar promedio de precios",
        "funcion": mostrarPromedioPrecios,
    },
}

menu(opcionesMenu)
