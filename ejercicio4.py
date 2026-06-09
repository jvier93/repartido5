from Utils import pedirDatos, guardarDato, menu

# Ejercicio 4 – Gestión de estudiantes
# Se dispone de una lista de estudiantes.
# Para cada estudiante se debe almacenar:
# Nombre
# Nota final
# El programa deberá:
# Registrar varios estudiantes.
# Mostrar el promedio del grupo.
# Mostrar quién obtuvo la nota más alta.
# Mostrar únicamente los estudiantes aprobados.
# Validar que las notas estén entre 1 y 12.


estudiantes = {}


def registrarEstudiante():
    nombre = pedirDatos(
        "str",
        "Ingresar nombre: ",
    )
    nota_final = pedirDatos("int", "Ingresar nota final (entre 1,12): ", [1, 12])
    guardarDato(estudiantes, nombre, nota_final)


def mostrarPromedioDelGrupo():
    promediosValidos = []

    for nombre, nota_final in estudiantes.items():
        promediosValidos.append(nota_final)
    promedio = sum(promediosValidos) / len(promediosValidos)
    print(f"El promedio del grupo es: {promedio} ")


def mostrarNotaMasAlta():

    if not estudiantes:
        print("No hay estudiantes registrados")
        return
    else:
        idNotaMasAlta = max(estudiantes, key=estudiantes.get)
        print(
            f"El estudiante con la nota mas alta es: {idNotaMasAlta} con una nota de {estudiantes[idNotaMasAlta]}"
        )


def mostrarAprobados():
    estudiantesAprobados = []

    for nombre, nota_final in estudiantes.items():
        if nota_final >= 6:
            estudiantesAprobados.append(nombre)

    if estudiantesAprobados:
        print("Estudiantes aprobados:")
        for estudiante in estudiantesAprobados:
            print(estudiante)
    else:
        print("No hay estudiantes aprobados")


opcionesMenu = {
    "1": {
        "texto": "1. Registrar estudiante",
        "funcion": registrarEstudiante,
    },
    "2": {"texto": "2. Mostrar promedio del grupo", "funcion": mostrarPromedioDelGrupo},
    "3": {
        "texto": "3. Mostrar estudiante con nota más alta",
        "funcion": mostrarNotaMasAlta,
    },
    "4": {"texto": "4. Mostrar estudiantes aprobados", "funcion": mostrarAprobados},
}

menu(opcionesMenu)
