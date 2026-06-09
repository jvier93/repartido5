from Utils import menu, pedirDatos, guardarDato

# Ejercicio 2 – Agenda telefónica
# Una persona desea almacenar contactos.
# El programa deberá permitir:
# Agregar contactos.
# Buscar un contacto por nombre.
# Mostrar todos los contactos registrados.
# Evitar que el programa finalice si se ingresan datos inválidos.

agenda = {}


def agregarContacto():
    nombre = pedirDatos("str", "Ingrese el nombre del contacto: ")
    numero = pedirDatos("int", "Ingrese el número del contacto: ")
    guardarDato(agenda, nombre, numero, debeSerUnico=True)


def buscarContacto():
    nombre = pedirDatos("str", "Ingrese el nombre del contacto a buscar: ")
    if nombre in agenda:
        print(f"El numero de {nombre} es: {agenda[nombre]}")
    else:
        print("Contacto no encontrado.")


def mostrarContactos():
    if agenda:
        print("Contactos registrados:")
        for nombre, numero in agenda.items():
            print(f"{nombre}: {numero}")
    else:
        print("No hay contactos registrados.")


opcionesMenu = {
    "1": {
        "texto": "1. Registrar contacto",
        "funcion": agregarContacto,
    },
    "2": {"texto": "2. Buscar contacto", "funcion": buscarContacto},
    "3": {"texto": "3. Mostrar todos los contactos", "funcion": mostrarContactos},
}

menu(opcionesMenu)
