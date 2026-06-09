def menu(opciones):
    while True:
        print("Opciones")
        for numero, opcion in opciones.items():
            print(opcion["texto"])
        seleccion = input("Seleccione una opción: ")

        if seleccion not in opciones:
            print("Error, ingrese una opción válida")
            continue
        resultado = opciones[seleccion]["funcion"]()
        if resultado is "Volver":
            break


def pedirDatos(tipoDeDato, mensaje, rango=False):
    while True:
        try:
            if tipoDeDato == "str":

                dato = input(mensaje)

                return dato
            elif tipoDeDato == "int":
                dato = int(input(mensaje))
                if rango:
                    if dato not in range(rango[0], rango[1] + 1):
                        raise ValueError("El valor debe estar en rango")
                return dato
            elif tipoDeDato == "intList":
                dato = input(mensaje)
                lista_dato = []

                for valor in dato.split(","):
                    valor = valor.strip()
                    numero = int(valor)
                    lista_dato.append(numero)
                return lista_dato
        except ValueError:
            print("Error, ingrese un valor válido")


def guardarDato(fuenteDeDatos, clave=None, valor=None, debeSerUnico=False):
    if clave is None:
        fuenteDeDatos.append(valor)
    else:
        if debeSerUnico and clave in fuenteDeDatos:
            print("Error, el valor ya existe")
            return False
        fuenteDeDatos[clave] = valor


def mostrarDatos(fuenteDeDatos):
    for clave, valor in fuenteDeDatos.items():
        print(f"{clave}: {valor}")
