# GD09 — Diseño de sistemas

> **Departamento:** Game Design · **Profesor responsable:** Profesor de Diseño de Sistemas · **Clases:** 3 · **Correlativas:** GD05, GD08
>
> **Objetivos de aprendizaje**
> * Pensar el juego como un conjunto de sistemas que interactúan
> * Modelar recursos, flujos, fuentes y sumideros
> * Diagramar sistemas con notación de Machinations
> * Diseñar interacciones entre sistemas que generen emergencia sin perder el control
>
> **Conocimientos previos:** GD05, GD08

## Clase 1 — El juego como sistema

### Definición
* Un **sistema** es un conjunto de elementos que interactúan siguiendo reglas, y cuyo comportamiento como conjunto no se reduce a la suma de sus partes
* En un juego: el sistema de combate, el de economía, el de crafteo, el de IA, el de progresión

### Partes de un sistema
* **Elementos / objetos**: entidades con atributos (un enemigo con vida, daño, velocidad)
* **Estado**: los valores actuales de todo
* **Reglas / relaciones**: cómo cambia el estado
* **Entradas**: acciones del jugador
* **Salidas / feedback**: lo que el jugador percibe

### Qué problema resuelve
* Pensar en sistemas permite prever **cómo se comportará** el juego en situaciones que no diseñamos una por una (y encontrar problemas antes de que los encuentren los jugadores)

### Advertencia si venís de la programación
* La experiencia en arquitectura de software ayuda a modelar, pero **un sistema de juego no se diseña para ser correcto, sino para producir una experiencia**. Un sistema "elegante" en código puede generar dinámicas aburridas

## Clase 2 — Recursos, flujos y Machinations

### Recursos y flujos
* **Recurso**: cualquier cosa que se pueda acumular, gastar o perder (vida, oro, munición, tiempo, cartas, población)
* **Fuente (source)**: genera recursos (enemigos que dejan oro, producción por turno)
* **Sumidero (sink / drain)**: los elimina (comprar, reparar, impuestos, muerte)
* **Conversor**: transforma un recurso en otro (crafteo: madera + hierro → espada)
* **Depósito (pool)**: donde se acumulan
* **Comercio (trader)**: intercambia entre jugadores o entidades

### Machinations
* Lenguaje visual creado por Joris Dormans para diagramar economías y sistemas de juego (libro *Game Mechanics: Advanced Game Design*, con Ernest Adams)
* Existe una herramienta en línea ([machinations.io](https://machinations.io/)) que permite **simular** los diagramas
* Elementos básicos: *pools*, *sources*, *drains*, *converters*, *gates*, conexiones de recursos y de estado
* Uso: diagramar el sistema antes de implementarlo, detectar feedback loops y simular la acumulación de recursos

**Ejemplo en texto** (economía simple de un juego de supervivencia):
```
[Fuente: árboles] --madera--> (Inventario) --2 madera--> [Conversor: fogata] --calor--> (Temperatura)
(Temperatura) --pierde 1 por minuto--> [Sumidero: frío]
si Temperatura < 20: (Vida) pierde 1 por minuto
```

## Clase 3 — Interacciones y emergencia

### Tipos de relación entre sistemas
* **Independientes**: no se afectan (poco interesante)
* **Acoplados**: uno afecta al otro (el clima afecta el movimiento)
* **Retroalimentados**: se afectan mutuamente en loop (población ↔ comida)

### Diseñar para la emergencia
* **Reglas simples y consistentes** que se aplican a todo (en *Breath of the Wild*, el fuego quema cualquier cosa de madera, sea un arma, un puente o pasto)
* **Propiedades compartidas**: materiales (madera, metal), elementos (fuego, agua, electricidad) que todos los objetos tienen
* **Interacciones explícitas en una matriz**: qué pasa cuando A toca B

| | Fuego | Agua | Electricidad |
|---|---|---|---|
| **Madera** | Se quema | Se moja (no se quema) | — |
| **Metal** | Se calienta | — | Conduce |
| **Agua** | Se apaga el fuego / vapor | — | Electrifica el área |

* **Riesgos**: combinaciones que rompen el juego (exploits), soluciones que hacen trivial el desafío, complejidad que el jugador no entiende
* **Control**: limitar el alcance de las interacciones, testear combinaciones con matrices, playtests específicos para "romper" el juego

### Sistemas y narrativa emergente
* Los sistemas generan **historias**: el jugador recuerda "la vez que el dragón quemó el puente justo cuando estaba cruzando"
* Juegos de referencia: *RimWorld* (su "narrador" de IA modula el ritmo de eventos), *Dwarf Fortress*, *Crusader Kings*, *Spelunky*

### Errores frecuentes
* Sistemas que no se tocan: muchos sistemas pero ninguna interacción
* Interacciones invisibles para el jugador (si no las ve, no existen)
* Agregar sistemas para "sumar contenido" sin pilares que los justifiquen
* No tener fuentes y sumideros equilibrados (ver GD11)

## Actividades prácticas
* [Ejercicios de GD09](../ejercicios/consignas/gd09/README.md)

## Criterios de evaluación
* El diagrama identifica correctamente fuentes, sumideros, conversores y loops
* La matriz de interacciones es consistente y anticipa exploits
* Las interacciones son visibles para el jugador

## Bibliografía
* Adams, E. y Dormans, J. — *Game Mechanics: Advanced Game Design*
* Meadows, D. — *Thinking in Systems: A Primer*
* Sylvester, T. — *Designing Games* (capítulos sobre emergencia y narrativa emergente)
* Salen, K. y Zimmerman, E. — *Rules of Play* (unidad sobre juegos como sistemas)
* Machinations — [documentación](https://machinations.io/)

## Autoevaluación
1. ¿Qué diferencia hay entre una fuente, un sumidero y un conversor?
2. Diagramá la economía de un juego de granja simple.
3. ¿Qué es una matriz de interacciones y para qué sirve?
4. Dá un ejemplo de emergencia que pueda romper un juego.
5. ¿Por qué un sistema "elegante" en código puede ser malo como diseño?
