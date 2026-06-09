from Utils import pedirDatos, menu, guardarDato, mostrarDatos

# Ejercicio 7 – Sistema de calificaciones
# Un docente desea registrar las notas de varios estudiantes.
# El programa deberá:
# Registrar nombre y lista de notas de cada estudiante.
# Calcular el promedio de cada estudiante.
# Mostrar quién obtuvo el mejor promedio.
# Mostrar los estudiantes que tienen promedio menor a 7.
# Validar todos los datos ingresados.

estudiantes = {}


def registrarEstudiante():
    nombre = pedirDatos("str", "Ingrese el nombre del estudiante: ")
    notas = pedirDatos(
        "intList", "Ingrese las notas del estudiante separadas por comas: "
    )
    guardarDato(estudiantes, nombre, notas)


def calcularPromedio(nombre):
    notas = estudiantes[nombre]
    promedio = sum(notas) // len(notas)
    return promedio


def mostrarMejorPromedios():
    mejorPromedio = 0
    estudianteMejorPromedio = None
    estudiantesReprobados = []
    for nombre in estudiantes:
        promedio = calcularPromedio(nombre)
        if promedio > mejorPromedio:
            mejorPromedio = promedio
            estudianteMejorPromedio = nombre
        if promedio < 7:
            estudiantesReprobados.append(nombre)
    if estudianteMejorPromedio is not None:
        print(
            f"El estudiante con el mejor promedio es: {estudianteMejorPromedio} con un promedio de {mejorPromedio}"
        )
    else:
        print("No hay estudiantes registrados.")
    if estudiantesReprobados:
        print("Estudiantes reprobados:")
        for nombre in estudiantesReprobados:
            print(f"{nombre}: {calcularPromedio(nombre)}")


opcionesMenu = {
    "1": {"texto": "1. Registrar estudiante", "funcion": registrarEstudiante},
    "2": {
        "texto": "2. Mostrar mejor promedio y estudiantes reprobados",
        "funcion": mostrarMejorPromedios,
    },
}

menu(opcionesMenu)
