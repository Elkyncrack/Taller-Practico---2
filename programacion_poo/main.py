from mascota import Mascota

def main():
    print("=== SISTEMA DE GESTIÓN DE MASCOTAS (POO) ===")
    
    mascota_1 = Mascota("Max", "Perro", 4)
    mascota_2 = Mascota("Luna", "Gato", 2)
    
    mascota_1.mostrar_informacion()
    mascota_1.hacer_sonido()
    
    mascota_2.mostrar_informacion()
    mascota_2.hacer_sonido()

if __name__ == "__main__":
    main()
