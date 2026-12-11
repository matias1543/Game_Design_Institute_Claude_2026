# GD01 — Introducción y teoría del juego

> **Departamento:** Game Design · **Profesor responsable:** Profesor de Game Studies · **Clases:** 3 · **Correlativas:** —
>
> **Objetivos de aprendizaje**
> * Entender qué es un juego y qué lo distingue de otras actividades y medios
> * Conocer los marcos teóricos clásicos que usa la disciplina
> * Ubicar la evolución de los videojuegos y de sus géneros en contexto
> * Entender qué hace (y qué no hace) un game designer
>
> **Conocimientos previos:** ninguno

## Clase 1 — ¿Qué es un juego?

### Definiciones
* No existe **una** definición aceptada por todos. Conocer varias ayuda a pensar qué es esencial en lo que diseñamos:
  * **Johan Huizinga** (*Homo Ludens*, 1938): el juego es una actividad libre, separada de la vida corriente, con reglas propias, que se desarrolla dentro de límites de tiempo y espacio
  * **Roger Caillois** (*Los juegos y los hombres*, 1958): el juego es libre, separado, incierto, improductivo, reglado y ficticio
  * **Bernard Suits** (*The Grasshopper*, 1978): jugar es el intento voluntario de superar obstáculos innecesarios
  * **Katie Salen y Eric Zimmerman** (*Rules of Play*, 2003): un juego es un sistema en el que los jugadores participan en un conflicto artificial, definido por reglas, que produce un resultado cuantificable
* Cada definición deja afuera algo: los juegos sin conflicto (*Proteus*), sin resultado medible (*Minecraft* en modo creativo), los juguetes y los "walking simulators"

**Qué problema resuelve:** pensar la definición nos obliga a preguntarnos qué elementos son **esenciales** para la experiencia que queremos crear y cuáles son convenciones del género.

### El círculo mágico
* Concepto de Huizinga popularizado por Salen y Zimmerman: el espacio (físico o mental) donde las reglas del juego tienen sentido y valen más que las de la vida cotidiana
* Dentro del círculo, mover una pieza de madera "es" atacar un castillo
* El círculo es **frágil**: se rompe con un error técnico, una interrupción o una recompensa que se percibe como manipulación
* **Para el diseño**: todo lo que saca al jugador del círculo (cargas largas, bugs, UI confusa, tutoriales que interrumpen) tiene un costo en la experiencia

### Juego, juguete y puzzle
* **Juguete**: objeto que se usa libremente, sin objetivo (una pelota, el modo sandbox)
* **Juego**: juguete + objetivo + reglas
* **Puzzle**: juego con una solución correcta (al encontrarla, no se juega igual otra vez)
* **Paidia y ludus** (Caillois): juego libre e improvisado vs. juego reglado y con objetivos. Muchos videojuegos combinan ambos (*Breath of the Wild*: sistemas libres para jugar + objetivos claros)

## Clase 2 — Tipos de juego y experiencia lúdica

### Las categorías de Caillois
| Categoría | Qué es | Ejemplos |
|---|---|---|
| **Agon** (competencia) | Ganar por habilidad en igualdad de condiciones | Ajedrez, *Street Fighter*, deportes |
| **Alea** (azar) | El resultado depende de la suerte | Ruleta, gachas, tirar dados |
| **Mimicry** (simulacro) | Ser otro, interpretar un rol | Rol, *The Sims*, juegos narrativos |
| **Ilinx** (vértigo) | Alterar la percepción, sensación de desorden | Hamacas, *Tony Hawk*, *Rez* |

* La mayoría de los juegos **combina** categorías: *Slay the Spire* es agon + alea; *Journey* es mimicry + ilinx
* Herramienta de diseño: ¿qué proporción de cada una quiero en mi juego?

### Juegos de mesa como laboratorio
* Los juegos de mesa muestran sus reglas: no hay código que las esconda. Por eso son el mejor lugar para **aprender diseño**
* Juegos para estudiar: ajedrez (información perfecta, sin azar), *Catan* (comercio, azar controlado, catch-up), *Pandemic* (cooperativo, presión creciente), *Love Letter* (16 cartas, deducción), *Dixit* (comunicación), *Azul* (decisiones con información abierta)

### Juego como sistema, como experiencia y como cultura
* **Como sistema**: reglas, estados y retroalimentación (lo vemos en GD05 y GD09)
* **Como experiencia**: lo que siente y vive el jugador (GD02 y GD03)
* **Como cultura**: el juego en su contexto social, histórico y comunicacional (GD04 y GD18)
* Un buen diseñador puede pensar en las tres capas al mismo tiempo

## Clase 3 — Historia y evolución

### Hitos (selección)
* **1958–1962**: *Tennis for Two*, *Spacewar!* — experimentos en laboratorios
* **1972–1983**: arcades y primeras consolas (*Pong*, *Space Invaders*, *Pac-Man*, Atari 2600). Diseño para partidas cortas y "una moneda más"
* **1983**: crisis del videojuego en Estados Unidos
* **1985–1995**: NES, Master System, SNES, Mega Drive. Nacen o se consolidan géneros: plataformas (*Super Mario Bros.*), aventura (*The Legend of Zelda*), RPG de consola (*Dragon Quest*, *Final Fantasy*)
* **PC**: aventuras gráficas (Sierra, LucasArts), estrategia (*Civilization*, *Dune II*), *Doom* (1993) y el shooter en primera persona, *Ultima* y los RPG occidentales
* **1995–2005**: 3D (*Super Mario 64*, *Tomb Raider*, *Half-Life*), multijugador en línea (*Ultima Online*, *EverQuest*, *World of Warcraft*)
* **2005–2015**: distribución digital (Steam, Xbox Live Arcade), mobile (App Store, 2008), auge indie (*Braid*, *World of Goo*, *Minecraft*, *Spelunky*, *FTL*)
* **2010 en adelante**: free-to-play y juegos como servicio, battle royale, streaming, roguelikes y roguelites, revival del boomer shooter, juegos cozy

### Por qué estudiar historia
* Casi todos los "problemas nuevos" ya se resolvieron (o fallaron) antes
* Los géneros son **soluciones acumuladas** a problemas de diseño
* Entender el **contexto** de un juego (hardware, mercado, modelo de negocio) explica muchas decisiones

## El rol del game designer

* El game designer **define la experiencia** y **diseña las reglas y sistemas** que la producen
* No es "el que tiene las ideas": las ideas son baratas. Su trabajo es **convertir intenciones en reglas**, probarlas y ajustarlas con evidencia
* Tareas reales: escribir especificaciones, prototipar, balancear con planillas, diseñar niveles, analizar métricas, coordinar con arte, programación y sonido, y defender o descartar decisiones
* Especialidades: systems, level, combat, narrative, UX, economy, monetization, technical designer (lo vemos en GD19)

**Errores frecuentes al empezar**
* Creer que diseñar es tener una idea original
* Enamorarse de una mecánica sin preguntarse qué experiencia produce
* Copiar la superficie de un juego (el tema, el arte) sin entender sus sistemas
* Pensar como programador: "si funciona, está bien". En diseño, que funcione es lo mínimo

## Actividades prácticas
* [Ejercicios de GD01](../ejercicios/consignas/gd01/README.md)

## Criterios de evaluación
* Uso correcto de los conceptos (círculo mágico, categorías de Caillois, juego/juguete/puzzle)
* Capacidad de aplicar las definiciones a casos límite
* Argumentación propia, no repetición de definiciones

## Bibliografía
* Huizinga, J. — *Homo Ludens*
* Caillois, R. — *Los juegos y los hombres*
* Suits, B. — *The Grasshopper: Games, Life and Utopia*
* Salen, K. y Zimmerman, E. — *Rules of Play: Game Design Fundamentals* (capítulos 7 a 9)
* Schell, J. — *The Art of Game Design: A Book of Lenses* (capítulos 1 a 4)
* Donovan, T. — *Replay: The History of Video Games*
* Schreier, J. — *Blood, Sweat, and Pixels* (para entender cómo se hacen los juegos en la práctica)

## Autoevaluación
1. ¿Qué agrega la definición de Suits que no está en la de Huizinga?
2. Dá un ejemplo de algo que rompa el círculo mágico en un videojuego.
3. Clasificá *Tetris*, *Hearthstone* y *Gran Turismo* según las categorías de Caillois.
4. ¿Por qué un puzzle se juega distinto la segunda vez?
5. Explicá con tus palabras qué hace un game designer en su trabajo diario.
