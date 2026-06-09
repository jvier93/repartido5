from Utils import pedirDatos, menu

# Ejercicio 6 – Estadísticas de palabras
# Solicitar al usuario una frase.
# El programa deberá:
# Separar las palabras.
# Mostrar cuántas palabras tiene la frase.
# Mostrar la palabra más larga.
# Mostrar cuántas veces aparece cada palabra.
# Manejar posibles errores.


def analizarFrase(frase):

    palabras = frase.split()
    cantidadPalabras = len(palabras)
    palabraMasLarga = max(palabras, key=len)
    cnatidadDeVecesPalabra = {}
    for palabra in palabras:
        if palabra in cnatidadDeVecesPalabra:
            cnatidadDeVecesPalabra[palabra] += 1
        else:
            cnatidadDeVecesPalabra[palabra] = 1

    print(f"La frase tiene {cantidadPalabras} palabras.")
    print(f"La palabra más larga es: '{palabraMasLarga}'")
    print("Cantidad de veces que aparece cada palabra:")
    for palabra, frecuencia in cnatidadDeVecesPalabra.items():
        print(f"'{palabra}': {frecuencia} {"veces" if frecuencia > 1 else "vez"}")


print("Bienvenido al analizador de frases.")
frase = pedirDatos("str", "Ingrese una frase: ")
analizarFrase(frase)
