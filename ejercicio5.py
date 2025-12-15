def agregar_estudiante(estudiantes):
    nombre = input("Nombre: ").strip()
    if not nombre:
        print("Nombre inválido")
        return

    try:
        edad = int(input("Edad: "))
        promedio = float(input("Promedio: "))
    except ValueError:
        print("Edad o promedio inválidos")
        return

    estudiante = {
        "nombre": nombre,
        "edad": edad,
        "promedio": promedio
    }

    estudiantes.append(estudiante)
    print("Estudiante agregado")


def mostrar_estudiantes(estudiantes):
    if not estudiantes:
        print("No hay estudiantes registrados")
        return

    for e in estudiantes:
        print(f"Nombre: {e['nombre']} | Edad: {e['edad']} | Promedio: {e['promedio']}")


def mejor_promedio(estudiantes):
    if not estudiantes:
        print("No hay estudiantes registrados")
        return

    mejor = estudiantes[0]
    for e in estudiantes[1:]:
        if e["promedio"] > mejor["promedio"]:
            mejor = e

    print("Estudiante con mejor promedio:")
    print(f"Nombre: {mejor['nombre']} | Promedio: {mejor['promedio']}")


def buscar_por_nombre(estudiantes):
    nombre = input("Nombre a buscar: ").strip().lower()

    for e in estudiantes:
        if e["nombre"].lower() == nombre:
            print(f"Nombre: {e['nombre']} | Edad: {e['edad']} | Promedio: {e['promedio']}")
            return

    print("Estudiante no encontrado")


def eliminar_por_nombre(estudiantes):
    nombre = input("Nombre a eliminar: ").strip().lower()

    for i in range(len(estudiantes)):
        if estudiantes[i]["nombre"].lower() == nombre:
            estudiantes.pop(i)
            print("Estudiante eliminado")
            return

    print("Estudiante no encontrado")


def menu():
    print("\n--- REGISTRO DE ESTUDIANTES ---")
    print("1. Agregar estudiante")
    print("2. Mostrar estudiantes")
    print("3. Mostrar estudiante con mejor promedio")
    print("4. Buscar por nombre")
    print("5. Eliminar por nombre")
    print("6. Salir")

estudiantes = []

while True:
    menu()
    opcion = input("Seleccione una opción: ").strip()

    if opcion == "1":
        agregar_estudiante(estudiantes)
    elif opcion == "2":
        mostrar_estudiantes(estudiantes)
    elif opcion == "3":
        mejor_promedio(estudiantes)
    elif opcion == "4":
        buscar_por_nombre(estudiantes)
    elif opcion == "5":
        eliminar_por_nombre(estudiantes)
    elif opcion == "6":
        print("Programa finalizado")
        break
    else:
        print("Opción inválida")