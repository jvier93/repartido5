from Utils import menu, pedirDatos, guardarDato

# Ejercicio 9 – Análisis de encuestas
# Una encuesta almacena respuestas de varias personas.
# Cada respuesta contiene:
# Edad
# Ciudad
# El programa deberá:
# Registrar respuestas.
# Calcular edad promedio.
# Mostrar cuántas personas hay por ciudad.
# Indicar la ciudad con más respuestas.
# Controlar errores de ingreso.

encuestas = [
    {"edad": 12, "ciudad": "Paysandu"},
    {"edad": 12, "ciudad": "Paysandu"},
    {"edad": 12, "ciudad": "Salto"},
]


def registrarEncuesta():
    edad = pedirDatos("int", "Ingrese edad: ")
    ciudad = pedirDatos("str", "Ingrese ciudad: ")
    guardarDato(encuestas, None, {"edad": edad, "ciudad": ciudad})


def calcularEdadPromedio():
    if not encuestas:
        print("No hay encuestas registradas.")
        return
    listaEdades = []
    for encuestado in encuestas:
        listaEdades.append(encuestado["edad"])
    promedio = sum(listaEdades) // len(listaEdades)
    print(f"El promedio de edad de los encuestados es: {promedio}")


def calcularEncuestadosPorCiudad():
    setCiudades = []
    ciudadesEncuestados = []
    encuestadosPorCiudad = {}

    for encuestado in encuestas:
        ciudad = encuestado["ciudad"]
        ciudadesEncuestados.append(ciudad)
        if ciudad not in setCiudades:
            setCiudades.append(ciudad)

    for ciudad in setCiudades:
        cantidadDeEncuestados = ciudadesEncuestados.count(ciudad)
        encuestadosPorCiudad[ciudad] = cantidadDeEncuestados

    return encuestadosPorCiudad


def calcularCiudadConMasRespuestas():
    encuestadosPorCiudad = calcularEncuestadosPorCiudad()
    ciudadConMasRespuestas = max(encuestadosPorCiudad, key=encuestadosPorCiudad.get)
    print(
        f"La ciudad con más respuestas es: {ciudadConMasRespuestas} con {encuestadosPorCiudad[ciudadConMasRespuestas]} respuestas"
    )


opcionesMenu = {
    "1": {
        "texto": "1. Registrar encuesta",
        "funcion": registrarEncuesta,
    },
    "2": {
        "texto": "2. Calcular edad promedio",
        "funcion": calcularEdadPromedio,
    },
    "3": {
        "texto": "3. Encuestados por ciudad",
        "funcion": calcularEncuestadosPorCiudad,
    },
    "4": {
        "texto": "4. Ciudad con más respuestas",
        "funcion": calcularCiudadConMasRespuestas,
    },
}

menu(opcionesMenu)
