# GD02 — Fundamentos del Game Design

> **Departamento:** Game Design · **Profesor responsable:** Profesor de Fundamentos del Game Design · **Clases:** 4 · **Correlativas:** GD01
>
> **Objetivos de aprendizaje**
> * Usar el modelo MDA para analizar y diseñar desde la experiencia
> * Identificar los elementos formales de cualquier juego
> * Diseñar decisiones interesantes
> * Definir la experiencia buscada y los pilares de diseño de un proyecto
>
> **Conocimientos previos:** GD01

## Clase 1 — El modelo MDA

### Definición
* **MDA** (*Mechanics, Dynamics, Aesthetics*) es un marco propuesto por Robin Hunicke, Marc LeBlanc y Robert Zubek (2004):
  * **Mecánicas**: las reglas y componentes del juego, lo que el diseñador escribe (saltar, la vida máxima, el costo de una carta)
  * **Dinámicas**: el comportamiento que surge cuando el jugador interactúa con las mecánicas en el tiempo (acampar en un shooter, guardar recursos, "rushear")
  * **Estéticas**: las respuestas emocionales del jugador (tensión, descubrimiento, dominio, compañerismo)

### Qué problema resuelve
* El diseñador **solo controla las mecánicas**, pero lo que le importa al jugador son las **estéticas**
* El diseñador mira el juego de M → D → A; el jugador lo vive de A → D → M
* MDA nos obliga a **empezar por la experiencia** y bajar hasta las reglas que la producen

### Las 8 estéticas del MDA
| Estética | Placer | Ejemplo |
|---|---|---|
| **Sensation** | El juego como placer sensorial | *Rez*, *Tetris Effect* |
| **Fantasy** | Ser otro, mundo imaginario | *Skyrim* |
| **Narrative** | El juego como drama | *The Last of Us* |
| **Challenge** | Superar obstáculos | *Celeste*, *Dark Souls* |
| **Fellowship** | Marco social | *Overcooked*, *Deep Rock Galactic* |
| **Discovery** | Territorio sin explorar | *Outer Wilds* |
| **Expression** | Expresión de uno mismo | *Animal Crossing*, *Minecraft* |
| **Submission** | Pasatiempo | *Stardew Valley*, *Vampire Survivors* |

### Ejemplo aplicado
* *Estética buscada*: tensión en un juego de supervivencia
* *Dinámicas que la producen*: escasez, el jugador tiene que decidir cuándo usar recursos y cuándo huir
* *Mecánicas posibles*: munición limitada, enemigos que no siempre conviene enfrentar, inventario chico, guardado restringido (*Resident Evil*)

### Errores frecuentes
* Usar MDA solo para **describir** y no para **decidir**
* Confundir "estética" con lo visual (en MDA es la experiencia emocional)
* Creer que una mecánica produce siempre la misma dinámica: depende del contexto y de los jugadores
* Críticas al modelo: las 8 estéticas son una lista incompleta; MDA deja poco lugar a la narrativa, el arte y el sonido (marcos posteriores como DDE —*Design, Dynamics, Experience*— lo amplían)

## Clase 2 — Elementos formales

* Según Tracy Fullerton (*Game Design Workshop*), todo juego tiene **elementos formales**:

| Elemento | Pregunta | Ejemplo (*Pac-Man*) |
|---|---|---|
| **Jugadores** | ¿Cuántos? ¿Qué relación tienen? | 1 jugador contra el juego |
| **Objetivos** | ¿Qué intenta lograr el jugador? | Comer todos los puntos |
| **Procedimientos** | ¿Qué acciones puede hacer? | Moverse en 4 direcciones |
| **Reglas** | ¿Qué se puede y qué no? | Un fantasma te toca = perdés una vida; una píldora grande invierte los roles |
| **Recursos** | ¿Qué tiene valor y es escaso? | Vidas, píldoras de poder, tiempo |
| **Conflicto** | ¿Qué se opone al objetivo? | Los fantasmas |
| **Límites** | ¿Dónde termina el juego? | El laberinto |
| **Resultado** | ¿Cómo termina? | Pasar de nivel o perder todas las vidas |

* Y elementos **dramáticos**: desafío, juego (*play*), premisa, personajes, historia
* **Para el diseño**: si un prototipo "no funciona", revisar elemento por elemento ayuda a encontrar qué falta (a menudo: un objetivo claro o un conflicto real)

## Clase 3 — Decisiones interesantes

### Definición
* Frase atribuida a Sid Meier: *un juego es una serie de decisiones interesantes*
* Una decisión es **interesante** cuando:
  * Hay **más de una opción viable** (si siempre conviene la misma, no es decisión)
  * Las opciones tienen **consecuencias** distintas y perceptibles
  * El jugador tiene **información suficiente** para razonar (pero no tanta como para resolverla)
  * Hay **costo de oportunidad**: elegir algo implica renunciar a otra cosa
  * La consecuencia llega en un **tiempo** que permite aprender

### Tipos de decisiones que **no** son interesantes
* **Obvia**: una opción domina a las demás (*dominant strategy*)
* **Ciega**: no hay información para elegir (tirar una moneda)
* **Irrelevante**: el resultado no cambia nada
* **Abrumadora**: demasiadas variables para razonar (parálisis por análisis)

### Ejemplos
* *Slay the Spire*: elegir 1 de 3 cartas al final de un combate; elegir el camino en el mapa (riesgo vs. recompensa visible)
* *Into the Breach*: información perfecta sobre lo que harán los enemigos; la decisión es cómo minimizar el daño
* *FTL*: gastar chatarra en reparar o mejorar
* *Papers, Please*: dejar pasar o no a alguien (eficiencia vs. moral)

### Herramientas para crear decisiones
* **Tensión entre recursos** (vida vs. dinero, tiempo vs. seguridad)
* **Riesgo y recompensa** visibles
* **Corto plazo vs. largo plazo** (gastar ahora o invertir)
* **Información parcial** (ver solo una parte del mapa)
* **Opciones asimétricas** (cada una buena en un contexto distinto)

## Clase 4 — Experiencia del jugador y pilares de diseño

### La experiencia buscada
* Antes de diseñar mecánicas, definir en una frase **qué debe sentir el jugador**
* Ejemplos de declaración de experiencia:
  * "Sentirse un depredador astuto que caza sin ser visto"
  * "La calma de cuidar un jardín, con pequeños descubrimientos diarios"
  * "La tensión de administrar una tripulación al borde del colapso"

### Pilares de diseño
* **Pilares**: 3 a 5 principios que guían todas las decisiones del proyecto
* Sirven para **decidir** qué entra y qué no: si una idea no refuerza ningún pilar, se descarta
* Buenos pilares son **específicos y accionables**:
  * Malo: "Divertido", "Gráficos lindos"
  * Bueno: "Cada combate es un puzzle con información perfecta", "El jugador nunca pierde progreso por más de 2 minutos"
* Ejemplo de pilares (inventados, al estilo de un juego de sigilo):
  1. **Información antes que reflejos**: el jugador siempre puede ver el peligro antes de enfrentarlo
  2. **Cada nivel es un sistema, no un camino**: hay al menos 3 maneras de resolver cada objetivo
  3. **El fracaso enseña**: morir revela algo nuevo del nivel

### Lentes de diseño
* Jesse Schell propone más de 100 **lentes**: preguntas para mirar el diseño desde un ángulo. Ejemplos:
  * *Lente de la experiencia esencial*: ¿qué experiencia quiero que tenga el jugador? ¿Qué es esencial de esa experiencia?
  * *Lente de la sorpresa*: ¿qué sorprende al jugador? ¿Las reglas permiten que los jugadores se sorprendan entre sí?
  * *Lente de la elegancia*: ¿qué elementos del juego tienen un solo propósito? ¿Se pueden combinar?

### Errores frecuentes
* Pilares genéricos que no descartan nada
* Pilares que se contradicen sin que el equipo lo sepa
* Definir la experiencia **después** de tener las mecánicas, para justificarlas

## Actividades prácticas
* [Ejercicios de GD02](../ejercicios/consignas/gd02/README.md)
* Plantilla: [declaración de experiencia y pilares](../plantillas/pilares.md)

## Criterios de evaluación
* El análisis MDA conecta mecánicas con dinámicas y estéticas con relaciones causales explícitas
* Los pilares son específicos, accionables y no se contradicen
* Las decisiones diseñadas tienen al menos dos opciones viables y costo de oportunidad

## Bibliografía
* Hunicke, R., LeBlanc, M. y Zubek, R. — *MDA: A Formal Approach to Game Design and Game Research* (2004, artículo disponible en línea)
* Fullerton, T. — *Game Design Workshop: A Playcentric Approach to Creating Innovative Games* (capítulos 3 y 4)
* Schell, J. — *The Art of Game Design: A Book of Lenses*
* Koster, R. — *A Theory of Fun for Game Design*
* Sylvester, T. — *Designing Games: A Guide to Engineering Experiences*

## Autoevaluación
1. ¿Por qué el diseñador y el jugador recorren el MDA en direcciones opuestas?
2. Nombrá los 8 elementos formales de Fullerton y aplicalos a un juego de cartas.
3. ¿Qué cuatro tipos de decisiones no son interesantes?
4. Escribí 3 pilares para un juego de cocina cooperativo.
5. ¿Qué crítica se le hace al modelo MDA?
