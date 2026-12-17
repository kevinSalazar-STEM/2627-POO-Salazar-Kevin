
# Programa de gestión de mascotas
# Enfoque: Programación Tradicional

def registrar_mascota():
    """Solicita y almacena los datos de una mascota."""

    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie: ")
    edad = int(input("Ingrese la edad: "))

    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """Muestra los datos registrados de la mascota."""

    print("\n--- INFORMACIÓN DE LA MASCOTA ---")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} años")


# Programa principal
nombre, especie, edad = registrar_mascota()

mostrar_informacion(nombre, especie, edad)
