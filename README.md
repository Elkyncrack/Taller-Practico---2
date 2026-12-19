# Comparación entre Programación Tradicional y Programación Orientada a Objetos (POO)

**Nombre:** Elkyn Indio Rivera  
**Asignatura:** Programación Orientada a Objetos - Semana 3  

## Descripción de los programas

1. **Programación Tradicional:**  
   Implementa un sistema básico de registro de mascotas utilizando funciones independientes (`registrar_mascota`, `mostrar_informacion`) y estructuras de datos simples (diccionarios) para almacenar el nombre, la especie y la edad ingresados por teclado.

2. **Programación Orientada a Objetos (`programacion_poo/`):**  
Resuelve el mismo problema aplicando abstracción y encapsulamiento. En `mascota.py` se define la clase `Mascota` con los atributos `nombre`, `especie` y `edad`, junto con los métodos `mostrar_informacion()` y `hacer_sonido()`. En `main.py` se instancian los objetos y se ejecutan sus comportamientos.

## Reflexión sobre las diferencias encontradas

**Organización del código:** En la programación tradicional, los datos y las funciones están separados; las funciones reciben diccionarios externos para operar. En POO, los datos (atributos) y las acciones (métodos) se agrupan dentro de una misma entidad lógica llamada clase.
**Escalabilidad y mantenimiento:** Al separar la definición de la clase (`mascota.py`) de la ejecución (`main.py`), el código orientado a objetos resulta más modular y fácil de ampliar (por ejemplo, agregar un método `hacer_sonido()` propio de cada mascota) sin alterar la lógica principal del programa.
**Reutilización:** Crear nuevas mascotas en POO consiste simplemente en instanciar nuevos objetos a partir de la plantilla `Mascota`, reduciendo la repetición de código y mejorando la legibilidad.
