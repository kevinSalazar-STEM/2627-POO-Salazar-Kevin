# Semana 3 — Comparación entre Programación Tradicional y POO

**Estudiante:** Kevin Salazar  
**Asignatura:** 2627 - PROGRAMACIÓN ORIENTADA A OBJETOS (C) -- UEA-L-UFB-030-C  
**Docente:** Ing. Edwin Gustavo Fernández Sánchez, Mgs.

## Descripción de la actividad

Esta práctica desarrolla un pequeño sistema para registrar y mostrar información básica de una mascota. El mismo problema se resuelve mediante dos enfoques: Programación Tradicional y Programación Orientada a Objetos (POO).

Los datos utilizados son:

- **Nombre:** identificación de la mascota.
- **Especie:** tipo de animal.
- **Edad:** edad expresada en años.

El propósito es observar cómo cambia la organización del programa cuando se utilizan funciones y variables, frente a una solución que agrupa datos y comportamientos en una clase.

## Estructura de archivos

```text
Semana 3/
├── README.md
├── programacion_tradicional/
│   └── tradicional.py
└── programacion_poo/
    ├── main.py
    └── mascota.py
```

## Programa 1: Programación Tradicional

Archivo: [`programacion_tradicional/tradicional.py`](programacion_tradicional/tradicional.py)

Esta versión utiliza variables y funciones, sin definir clases ni crear objetos.

| Elemento | Función |
|---|---|
| `registrar_mascota()` | Solicita por teclado el nombre, la especie y la edad; devuelve los tres datos mediante `return`. |
| `mostrar_informacion(nombre, especie, edad)` | Recibe los datos como parámetros y los presenta de forma organizada. |
| Variables | Almacenan temporalmente los datos ingresados por el usuario. |
| `input()` | Permite solicitar los datos mediante el teclado. |

La edad se convierte a entero mediante `int()` para poder mostrarla como un número de años.

### Ejecución

Desde la raíz del repositorio:

```bash
python "Parcial 1/Semana 3/programacion_tradicional/tradicional.py"
```

El programa solicita los datos de una mascota y luego muestra la información registrada.

## Programa 2: Programación Orientada a Objetos

La solución POO está separada en dos archivos para distinguir la definición de la clase del programa que crea y utiliza sus objetos.

### Clase `Mascota`

Archivo: [`programacion_poo/mascota.py`](programacion_poo/mascota.py)

La clase `Mascota` funciona como una plantilla que reúne los datos y comportamientos comunes de una mascota.

**Atributos**

| Atributo | Descripción |
|---|---|
| `nombre` | Nombre de la mascota. |
| `especie` | Especie de la mascota. |
| `edad` | Edad de la mascota en años. |

**Métodos**

| Método | Función |
|---|---|
| `__init__(self, nombre, especie, edad)` | Constructor que inicializa los atributos de cada objeto. |
| `mostrar_informacion()` | Muestra los datos de la mascota. |
| `hacer_sonido()` | Muestra un sonido según la especie: para perro, «¡Guau, guau!»; para gato, «¡Miau!»; para otras especies, un mensaje general. |

### Programa principal

Archivo: [`programacion_poo/main.py`](programacion_poo/main.py)

El archivo importa la clase `Mascota` y crea dos objetos:

- `mascota1`: Max, perro de 5 años.
- `mascota2`: Michi, gato de 3 años.

Después llama a los métodos `mostrar_informacion()` y `hacer_sonido()` de cada objeto.

### Ejecución

Desde la raíz del repositorio:

```bash
python "Parcial 1/Semana 3/programacion_poo/main.py"
```

No se necesitan librerías externas; basta con tener Python 3 instalado.

## Comparación entre los dos enfoques

| Aspecto | Programación Tradicional | Programación Orientada a Objetos |
|---|---|---|
| Organización | Se estructura mediante funciones y variables. | Se estructura mediante clases y objetos. |
| Datos | Se almacenan en variables y se pasan a las funciones. | Se guardan como atributos de cada objeto. |
| Comportamientos | Se definen como funciones independientes. | Se definen como métodos de la clase. |
| Uso en esta actividad | Registra una mascota mediante teclado y muestra sus datos. | Crea dos objetos y ejecuta los métodos de cada uno. |
| Reutilización | Las funciones pueden recibir datos diferentes en cada llamada. | La misma clase permite crear varios objetos con datos propios. |

## Conceptos de POO identificados

- **Clase:** `Mascota`, que define la estructura y los comportamientos comunes.
- **Objeto:** cada instancia creada a partir de `Mascota`, como `mascota1` y `mascota2`.
- **Atributos:** `nombre`, `especie` y `edad`; representan el estado de cada objeto.
- **Métodos:** `mostrar_informacion()` y `hacer_sonido()`; representan acciones asociadas a la clase.
- **Abstracción:** la clase reúne los datos y las operaciones relevantes para representar una mascota, sin necesitar modelar todos los detalles de un animal real.

## Reflexión personal

Al desarrollar las dos versiones pude observar que ambas resuelven el mismo problema, pero organizan el código de manera diferente. En la versión tradicional, los datos se solicitan y se pasan a funciones para mostrarlos. En la versión orientada a objetos, en cambio, los atributos y los métodos se agrupan dentro de la clase `Mascota`.

La práctica me ayudó a comprender mejor la diferencia entre una clase y un objeto. La clase funciona como una plantilla, mientras que cada objeto tiene sus propios valores para el nombre, la especie y la edad. También entendí que los métodos permiten definir acciones relacionadas con esos datos.

Comparar los dos programas fue útil porque pude reconocer cuándo estoy trabajando con funciones y cuándo estoy utilizando los conceptos de POO. Además, separar `main.py` de `mascota.py` me permitió distinguir dónde se define la clase y dónde se crean y utilizan sus objetos.

## Herramientas utilizadas

- **Python 3:** desarrollo y ejecución de los programas.
- **Visual Studio Code:** escritura y organización de los archivos.
- **ChatGPT:** apoyo para estudiar los conceptos, resolver dudas paso a paso y revisar la documentación.
- **Git y GitHub:** control de versiones y publicación del proyecto.

---

Actividad académica de la Semana 3. Esta documentación describe los archivos incluidos en esta carpeta.
