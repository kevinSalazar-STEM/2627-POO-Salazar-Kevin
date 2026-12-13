# Semana 2 — Taller práctico de POO

**Estudiante:** Kevin Salazar  
**Asignatura:** 2627 - PROGRAMACIÓN ORIENTADA A OBJETOS (C) -- UEA-L-UFB-030-C  
**Docente:** Ing. Edwin Gustavo Fernández Sánchez, Mgs.

## Descripción

Este ejercicio práctico aplica los conceptos iniciales de la Programación Orientada a Objetos mediante la representación de un jugador de **Counter-Strike 1.6**.

La clase `Jugador` funciona como una plantilla para crear personajes con información propia, como su nombre, equipo, vida y munición. El programa crea dos objetos y muestra parte de su estado durante una simulación sencilla.

## Objetivo de la práctica

Representar un elemento del mundo real o de un videojuego mediante una clase, definir sus atributos y métodos, crear objetos a partir de esa clase y ejecutar el programa.

## Elementos de POO utilizados

### Clase

- `Jugador`: plantilla que define los datos y comportamientos de un jugador.

### Atributos

| Atributo | Descripción |
|---|---|
| `nombre` | Nombre o identificación del jugador. |
| `equipo` | Equipo al que pertenece (`CT` o `T`). |
| `vida` | Puntos de vida del jugador. |
| `municion` | Cantidad de munición disponible. |

### Métodos

| Método | Función |
|---|---|
| `recibir_daño(daño)` | Resta a la vida del jugador la cantidad de daño recibida. |
| `disparar()` | Resta una unidad de munición y muestra un mensaje con la munición restante. |

### Objetos creados

El programa crea dos instancias de la clase:

- `jugador1`: GIGN, perteneciente al equipo CT.
- `jugador2`: Elite Crew, perteneciente al equipo T.

Cada objeto tiene sus propios valores de atributos.

## Ejecución

Se necesita Python 3. Desde una terminal ubicada en esta carpeta, ejecutar:

```bash
python jugador.py
```

En algunos sistemas puede ser necesario usar:

```bash
python3 jugador.py
```

No se requieren librerías externas.

## Archivo de la actividad

- [`jugador.py`](jugador.py): contiene la clase, la creación de los dos objetos y la simulación.

## Resultado esperado

Al ejecutar el programa se muestran los datos iniciales del jugador GIGN, dos operaciones de daño sobre ese jugador, una acción de disparo y el estado del jugador Elite Crew.

## Conceptos practicados

- Definición de una clase.
- Uso del constructor `__init__`.
- Atributos de instancia mediante `self`.
- Definición y llamada de métodos.
- Creación de objetos a partir de una clase.
- Independencia de los atributos de cada objeto.

---

Actividad académica de la Semana 2. La documentación describe el código existente; no reemplaza las instrucciones ni los criterios de evaluación establecidos por el docente.
