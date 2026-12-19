# Programa 1: Sistema de gestión de mascotas (Programacion Tradicional)

def registrar_mascota():
    """Solicita los datos de una mascota por teclado y los devuelve en un diccionario."""
    print("\n--- Registro de Mascota ---")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (ej. Perro, Gato): ")
    edad = int(input("Ingrese la edad (en años): "))
    
    # Se retorna la información agrupada en una estructura básica (diccionario)
    return {
        "nombre": nombre,
        "especie": especie,
        "edad": edad
    }

def mostrar_informacion(mascota):
    """Muestra de forma organizada los datos de la mascota recibida."""
    print("\n--- Información de la Mascota ---")
    print(f"Nombre : {mascota['nombre']}")
    print(f"Especie: {mascota['especie']}")
    print(f"Edad   : {mascota['edad']} años")

def main():
    """Función principal que controla el flujo del programa."""
    print("=== SISTEMA DE GESTIÓN DE MASCOTAS (TRADICIONAL) ===")
    
    # Registro de mascotas usando funciones
    mascota_1 = registrar_mascota()
    mascota_2 = registrar_mascota()
    
    # Visualización de los datos registrados
    mostrar_informacion(mascota_1)
    mostrar_informacion(mascota_2)

# Punto de entrada del programa
if __name__ == "__main__":
    main()
