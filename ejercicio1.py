from Utils import menu

# Ejercicio 1
# Crear un programa que permita:
# Registrar las temperaturas de los 7 días.
# Mostrar la temperatura máxima.
# Mostrar la temperatura mínima.
# Calcular el promedio.
# Manejar posibles errores si el usuario ingresa datos incorrectos.

print("Bienvenido registro de temperaturas")


# Fuente de datos
registroTemperaturas = {
    "Lunes": [None, None],
    "Martes": [None, None],
    "Miércoles": [None, None],
    "Jueves": [None, None],
    "Viernes": [None, None],
    "Sábado": [None, None],
    "Domingo": [None, None],
}


def registrarTemperatura(dia):
    print("Registrar temperatura para", dia)
    try:
        inputTemperaturas = input(
            "Ingrese temperatura minima,maxima separadas por una ',': "
        )
        listaInputTemperaturas = inputTemperaturas.split(",")
        temperaturas = [int(x) for x in listaInputTemperaturas]
        registroTemperaturas[dia] = temperaturas
        print("Registrado:", dia, registroTemperaturas[dia])
    except ValueError:
        print("Debe ingresar minimo,maximo válidos separados por ','")


opcionesRegistroTemperaturas = {
    "1": {"texto": "1. Lunes", "funcion": lambda: registrarTemperatura("Lunes")},
    "2": {"texto": "2. Martes", "funcion": lambda: registrarTemperatura("Martes")},
    "3": {
        "texto": "3. Miércoles",
        "funcion": lambda: registrarTemperatura("Miércoles"),
    },
    "4": {"texto": "4. Jueves", "funcion": lambda: registrarTemperatura("Jueves")},
    "5": {"texto": "5. Viernes", "funcion": lambda: registrarTemperatura("Viernes")},
    "6": {"texto": "6. Sábado", "funcion": lambda: registrarTemperatura("Sábado")},
    "7": {"texto": "7. Domingo", "funcion": lambda: registrarTemperatura("Domingo")},
    "q": {"texto": "q. Volver", "funcion": lambda: "Volver"},
}


def seleccionarDia():
    menu(opcionesRegistroTemperaturas)


def calcularPromedio():
    temperaturasParaPromedio = []

    for dia, temperaturas in registroTemperaturas.items():
        if not temperaturas[0] is None and not temperaturas[1] is None:
            temperaturasParaPromedio.append(temperaturas[0])
            temperaturasParaPromedio.append(temperaturas[1])

    if temperaturasParaPromedio:
        promedio = sum(temperaturasParaPromedio) / len(temperaturasParaPromedio)
        print(f"El promedio de las temperaturas registradas es: {promedio}")
    else:
        print("No hay temperaturas registradas para calcular el promedio.")


def mostrarMinimoMaximo():
    min = None
    max = None

    for dia, temperaturas in registroTemperaturas.items():
        temperaturaMinimaDelDia = temperaturas[0]
        temperaturaMaximaDelDia = temperaturas[1]
        if temperaturaMinimaDelDia is not None:
            if min is None or temperaturaMinimaDelDia < min:
                min = temperaturaMinimaDelDia
        if temperaturaMaximaDelDia is not None:
            if max is None or temperaturaMaximaDelDia > max:
                max = temperaturaMaximaDelDia

    if not min is None:
        print(f"La temperatura minima registrada en la semana fue: {min}")
    else:
        print("No hay temperatura minima registrada")

    if not max is None:
        print(f"La temperatura máxima regisrada en la semana fue {max}")
    else:
        print("No hay temperatura maxima registrada")


opciones = {
    "1": {
        "texto": "1. Registrar temperatura para un día",
        "funcion": seleccionarDia,
    },
    "2": {"texto": "2. Calcular promedio", "funcion": calcularPromedio},
    "3": {"texto": "3. Mostrar minimo y maximo", "funcion": mostrarMinimoMaximo},
}


menu(opciones)
