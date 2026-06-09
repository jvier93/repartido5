from Utils import pedirDatos, menu, guardarDato

# Ejercicio 10 – Sistema de pedidos
# Una empresa recibe pedidos.
# Cada pedido contiene:
# Número de pedido
# Cliente
# Monto
# El programa deberá:
# Registrar pedidos.
# Buscar pedidos por cliente.
# Calcular el monto total vendido.
# Mostrar el pedido de mayor valor.
# Validar los datos ingresados.

pedidos = {}


def registrarPedido():
    numeroPedido = pedirDatos("int", "Ingrese el número de pedido: ")
    cliente = pedirDatos("str", "Ingrese el nombre del cliente: ")
    monto = pedirDatos("int", "Ingrese el monto del pedido: ")
    guardarDato(
        pedidos,
        numeroPedido,
        {"cliente": cliente, "monto": monto},
        debeSerUnico=True,
    )


def buscarPedidosPorCliente():
    cliente = pedirDatos("str", "Ingrese el nombre del cliente a buscar: ")
    pedidosEncontrados = []
    for numeroPedido, datos in pedidos.items():
        if datos["cliente"] == cliente:
            pedidosEncontrados.append((numeroPedido, datos["monto"]))
    if pedidosEncontrados:
        print(f"Pedidos del cliente '{cliente}':")
        for numeroPedido, monto in pedidosEncontrados:
            print(f"Numero de pedido: {numeroPedido}, Monto: {monto}")
    else:
        print(f"No se encontraron pedidos para el cliente '{cliente}'.")


def calcularMontoTotalVendido():
    montoTotal = 0
    for numeroPedido, datos in pedidos.items():
        montoTotal += datos["monto"]
    print(f"El monto total vendido es: {montoTotal}")


def mostrarPedidoMayorValor():
    if not pedidos:
        print("No hay pedidos registrados.")
        return
    pedidoMayorValor = max(
        pedidos.items(), key=lambda valorDePedido: valorDePedido[1]["monto"]
    )

    print(f"El pedido de mayor valor es {pedidoMayorValor}")


opcionesMenu = {
    "1": {"texto": "1. Registrar pedido", "funcion": registrarPedido},
    "2": {"texto": "2. Buscar pedidos por cliente", "funcion": buscarPedidosPorCliente},
    "3": {
        "texto": "3. Calcular total vendido",
        "funcion": calcularMontoTotalVendido,
    },
    "4": {
        "texto": "4. Mostrar pedido mayor",
        "funcion": mostrarPedidoMayorValor,
    },
}
menu(opcionesMenu)
