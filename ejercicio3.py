from Utils import menu, pedirDatos, guardarDato, mostrarDatos

# Ejercicio 3 – Control de ventas
# Una tienda registra las ventas de sus productos.
# Cada venta contiene:
# Nombre del producto
# Cantidad vendida
# Precio unitario

# El sistema deberá:
# Registrar varias ventas.
# Calcular el total vendido.
# Mostrar cuál fue el producto con mayor recaudación.
# Manejar errores de ingreso.


ventas = {}


def registrarVenta():
    nombreProducto = pedirDatos("str", "Ingrese el nombre del producto: ")
    cantidadVendida = pedirDatos("int", "Ingrese la cantidad vendida: ")
    precioUnitario = pedirDatos("int", "Ingrese el precio unitario: ")
    idVenta = len(ventas) + 1
    guardarDato(
        ventas,
        idVenta,
        {
            "nombre": nombreProducto,
            "cantidad": cantidadVendida,
            "precio_unitario": precioUnitario,
        },
    )
    print(f"Venta registrada con ID: {idVenta}")


def mostrarVentas():
    if ventas:
        print("Ventas registradas:")
        mostrarDatos(ventas)
    else:
        print("No hay ventas registradas.")


def mostrarMayorRecaudacion():
    mayorRecaudacion = 0
    productoMayorRecaudacion = None
    for idVenta, venta in ventas.items():
        recaudacion = venta["cantidad"] * venta["precio_unitario"]
        if recaudacion > mayorRecaudacion:
            mayorRecaudacion = recaudacion
            productoMayorRecaudacion = idVenta
    if not productoMayorRecaudacion is None:
        print(ventas[productoMayorRecaudacion])
    else:
        print("No hay ventas")


def calcularTotalVendido():
    totalVendido = 0
    for idVenta, datosVenta in ventas.items():
        totalVendido += datosVenta["cantidad"] * datosVenta["precio_unitario"]
    print(f"El total vendido es: {totalVendido}")


opcionesMenu = {
    "1": {
        "texto": "1. Registrar venta",
        "funcion": registrarVenta,
    },
    "2": {"texto": "2. Mostrar ventas", "funcion": mostrarVentas},
    "3": {"texto": "3. Calcular total vendido", "funcion": calcularTotalVendido},
    "4": {
        "texto": "4. Mostrar producto con mayor recaudacion",
        "funcion": mostrarMayorRecaudacion,
    },
}

menu(opcionesMenu)
