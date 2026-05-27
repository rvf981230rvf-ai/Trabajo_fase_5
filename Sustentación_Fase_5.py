# Cantidad de sesiones iniciales
CANT_SESIONES = 5

# Inicializar matriz de sesiones
def inicializar_sesiones():
    sesiones = [
        ["C001", 240, 12],
        ["C002", 45, 2],
        ["C003", 120, 5],
        ["C004", 300, 10],
        ["C005", 80, 1]
    ]
    return sesiones


# Función para clasificar compromiso
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


# Mostrar sesiones
def mostrar_sesiones(sesiones):
    print("\n--- Lista de Sesiones ---")
    for sesion in sesiones:
        print(f"ID: {sesion[0]}, Duración: {sesion[1]}s, Clics: {sesion[2]}")


# Generar informe de compromiso
def generar_informe(sesiones):
    print("\n--- Informe de Compromiso ---")
    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        nivel = clasificar_compromiso(duracion, clics)

        print(f"Cliente: {id_cliente} -> Compromiso: {nivel}")


# Agregar nueva sesión
def agregar_sesion(sesiones):
    try:
        id_cliente = input("Ingrese ID del cliente: ")
        duracion = int(input("Ingrese duración (segundos): "))
        clics = int(input("Ingrese cantidad de clics: "))

        sesiones.append([id_cliente, duracion, clics])
        print("Sesión agregada correctamente.")

    except ValueError:
        print("Error en los datos ingresados.")


# Menú principal
def menu_principal():
    sesiones = inicializar_sesiones()
    opcion = 0

    while opcion != 4:
        print("\n====================")
        print("Menú: Análisis de Sesiones")
        print("====================")
        print("1. Mostrar Sesiones")
        print("2. Agregar Sesión")
        print("3. Generar Informe")
        print("4. Salir")

        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            print("Opción no válida.")
            continue

        if opcion == 1:
            mostrar_sesiones(sesiones)

        elif opcion == 2:
            agregar_sesion(sesiones)

        elif opcion == 3:
            generar_informe(sesiones)

        elif opcion == 4:
            print("\nFin del programa. ¡Gracias!")

        else:
            print("Opción no válida.")


# Ejecutar programa
if __name__ == "__main__":
    menu_principal()