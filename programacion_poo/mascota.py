# Definición de la clase Mascota (Programación Orientada a Objetos)

%%writefile mascota.py
class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        print("\n--- Ficha de la Mascota ---")
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} años")

    def hacer_sonido(self):
        especie_min = self.especie.lower()
        if especie_min == "perro":
            print(f"{self.nombre} dice: ¡Guau, guau!")
        elif especie_min == "gato":
            print(f"{self.nombre} dice: ¡Miau!")
        else:
            print(f"{self.nombre} hace un sonido característico de {self.especie}.")
