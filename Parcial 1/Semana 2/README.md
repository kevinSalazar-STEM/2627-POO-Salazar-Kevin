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

## Motivación y relación con mis intereses

Elegí representar un jugador de **Counter-Strike 1.6** porque es un videojuego al que dediqué muchas horas. Conocía sus personajes, equipos y elementos como la vida y la munición, así que utilizar ese contexto me permitió relacionar un concepto nuevo de programación con algo que ya conocía.

No fue solamente un tema para hacer más entretenido el ejercicio: conectar la programación con una experiencia familiar me ayudó realmente a comprender cómo una clase puede servir como plantilla y cómo, a partir de ella, se crean objetos con sus propios atributos y comportamientos.

## Desarrollo del aprendizaje

El ejercicio se construyó paso a paso, priorizando la comprensión de cada parte antes de avanzar:

1. **Identificar la idea de la clase:** primero comprendí que necesitábamos una plantilla general para representar a cualquier jugador.
2. **Definir los atributos:** relacioné características conocidas del videojuego —nombre, equipo, vida y munición— con los datos que tendría cada objeto.
3. **Comprender el constructor `__init__`:** aprendí que permite inicializar los atributos al crear un jugador.
4. **Entender `self`:** trabajé la idea de que cada objeto utiliza `self` para referirse a sus propios datos; por eso, cambiar la vida de un jugador no modifica automáticamente la del otro.
5. **Crear los métodos:** incorporé acciones que puede realizar el jugador, como recibir daño y disparar.
6. **Crear y probar objetos:** instancié dos jugadores, GIGN y Elite Crew, y ejecuté el programa para observar los cambios en la vida y la munición.

Durante el proceso utilicé ChatGPT como apoyo para estudiar y resolver dudas mediante explicaciones sencillas y progresivas. La intención fue comprender el código y construirlo por partes, no limitarme a copiar una solución terminada.

## Reflexión personal

Esta práctica me permitió comprobar que aprender programación resulta más comprensible cuando puedo relacionar los conceptos con experiencias que conozco. Al usar Counter-Strike 1.6 como referencia, pude visualizar mejor la diferencia entre la clase `Jugador` y los objetos creados a partir de ella, así como entender que cada jugador conserva su propio estado.

La actividad también me ayudó a relacionar los atributos con la información de un personaje y los métodos con las acciones que puede realizar. Fue una forma práctica y significativa de acercarme a la Programación Orientada a Objetos.

## Conceptos practicados

- Definición de una clase.
- Uso del constructor `__init__`.
- Atributos de instancia mediante `self`.
- Definición y llamada de métodos.
- Creación de objetos a partir de una clase.
- Independencia de los atributos de cada objeto.

---

Actividad académica de la Semana 2. La documentación describe el código existente; no reemplaza las instrucciones ni los criterios de evaluación establecidos por el docente.
