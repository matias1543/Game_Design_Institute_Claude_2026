# GD05 — Mecánicas y gameplay loops

> **Departamento:** Game Design · **Profesor responsable:** Profesor de Diseño de Mecánicas · **Clases:** 4 · **Correlativas:** GD02
>
> **Objetivos de aprendizaje**
> * Diseñar mecánicas a partir de verbos y de la experiencia buscada
> * Identificar y diseñar core loops, loops secundarios y metajuego
> * Usar feedback loops positivos y negativos de forma intencional
> * Diseñar para la emergencia y la profundidad con pocas reglas
>
> **Conocimientos previos:** GD02

## Clase 1 — Mecánicas

### Definición
* Una **mecánica** es una regla que define una acción del jugador o del sistema y su efecto sobre el estado del juego
* Varios autores distinguen:
  * **Verbo**: lo que el jugador puede hacer (saltar, disparar, comprar, hablar)
  * **Mecánica**: el verbo con sus reglas (saltar: altura variable según cuánto se mantiene el botón, no se puede saltar en el aire)
  * **Sistema**: conjunto de mecánicas que interactúan (el sistema de movimiento: correr + saltar + agarrarse de paredes)

### Mecánica central (core mechanic)
* La acción que el jugador repite **más veces** y que define el juego
* *Super Mario*: saltar · *Portal*: crear portales · *Tetris*: rotar y colocar · *Katamari Damacy*: rodar y absorber
* **Prueba**: si la mecánica central no es disfrutable sola, en una habitación vacía, todo lo demás va a tapar un problema

### Propiedades de una buena mecánica
* **Clara**: el jugador entiende qué hace y por qué pasó lo que pasó
* **Expresiva**: hay maneras distintas de usarla (habilidad, estilo)
* **Profunda**: se puede seguir aprendiendo con el tiempo
* **Combinable**: interactúa con otras mecánicas
* **Coherente** con la experiencia y la ficción del juego

### Profundidad y complejidad
* **Complejidad**: cantidad de reglas que hay que aprender
* **Profundidad**: cantidad de situaciones distintas e interesantes que surgen
* El objetivo es **mucha profundidad con poca complejidad** (el go: reglas mínimas, profundidad enorme)
* **Elegancia**: cuando una regla resuelve varios problemas a la vez (*Downwell*, GD04)

## Clase 2 — Loops

### Core loop
* Secuencia de acciones que el jugador repite constantemente. Suele tener 3 partes:
  * **Acción** → **Recompensa / resultado** → **Mejora / preparación** → vuelta a la acción

**Ejemplos**
```
Hades:          Pelear en una sala → Elegir recompensa → Siguiente sala (más fuerte)
Stardew Valley: Plantar/cuidar → Cosechar/vender → Comprar semillas y mejoras
Vampire Survivors: Moverse y sobrevivir → Juntar experiencia → Elegir mejora
```

### Loops anidados
* Los juegos tienen loops a distintas **escalas de tiempo**:
  * **Micro loop** (segundos): esquivar y atacar
  * **Core loop** (minutos): una sala, un combate, un día de juego
  * **Loop secundario / meso** (decenas de minutos): un nivel, una partida (*run*)
  * **Meta loop** (horas, días): progresión permanente, desbloqueos, historia
* Cada loop **alimenta** al siguiente: lo que pasa en el micro loop da recursos para el core, que da progreso para el meta

### Errores frecuentes
* Un core loop que no tiene **decisiones** (solo repetición)
* Un meta loop que **reemplaza** la diversión del core loop ("lo hago aburrido porque desbloquea cosas")
* Loops que no se **conectan** (lo que hacés en uno no importa en el otro)

## Clase 3 — Feedback loops

### Positivo (refuerza)
* El que va ganando recibe ventajas que lo hacen ganar más → **acelera el final**, amplifica diferencias
* Ejemplos: *Monopoly* (más propiedades → más dinero → más propiedades), bola de nieve en juegos de estrategia
* Útil para: **cerrar partidas**, dar sensación de poder creciente
* Riesgo: el resultado se decide temprano y el resto es trámite

### Negativo (estabiliza)
* El que va ganando encuentra más dificultad o el que va perdiendo recibe ayuda → **mantiene la partida pareja**
* Ejemplos: los objetos de *Mario Kart* (los últimos reciben mejores objetos), el ladrón de *Catan* (se tiende a usar contra el que va primero)
* Útil para: tensión hasta el final, que jugadores de distinto nivel jueguen juntos
* Riesgo: el jugador siente que su habilidad no importa ("rubber banding" excesivo)

### Combinarlos
* Muchos juegos usan **positivo en el corto plazo** (te sentís poderoso) y **negativo en el largo plazo** (la partida sigue abierta)
* Diseñar intencionalmente: ¿cuándo quiero que la partida se decida?

## Clase 4 — Emergencia y verbos

### Emergencia
* **Comportamiento emergente**: resultados que no fueron programados explícitamente, sino que surgen de la interacción de reglas simples
* Ejemplos: los sistemas de física y química de *Breath of the Wild* (fuego + viento + pasto), las historias de *Dwarf Fortress* o *RimWorld*, los "rocket jumps" de los shooters
* **Emergencia de juego vs. de progresión** (Jesper Juul): juegos de emergencia (reglas simples, muchas situaciones: ajedrez) vs. juegos de progresión (secuencia diseñada de desafíos: aventuras). La mayoría combina ambos

### Diseñar con verbos
* Hacer la **lista de verbos** del jugador y preguntarse:
  * ¿Cuántos verbos tiene el juego? ¿Son pocos y profundos o muchos y superficiales?
  * ¿Cada verbo interactúa con los otros?
  * ¿Los verbos coinciden con la fantasía? (un juego "de sigilo" donde el verbo principal es disparar tiene un problema)
* **Verbos ortogonales**: cada uno hace algo distinto y no se superpone con los demás (en *Into the Breach*, cada mech tiene un rol: empujar, atacar a distancia, proteger)

### Del verbo al juego (ejercicio de proceso)
1. Elegir un verbo (por ejemplo, "empujar")
2. Definir sus reglas (cuánto, cuándo, qué pasa al chocar)
3. Crear un objetivo que use el verbo
4. Agregar un conflicto
5. Agregar un segundo verbo que interactúe con el primero
6. Prototipar y probar (GD07)

## Actividades prácticas
* [Ejercicios de GD05](../ejercicios/consignas/gd05/README.md)

## Criterios de evaluación
* Los loops tienen decisiones y se conectan entre escalas
* Los feedback loops son intencionales y justificados
* La mecánica central se puede probar y disfrutar sola

## Bibliografía
* Adams, E. y Dormans, J. — *Game Mechanics: Advanced Game Design*
* Juul, J. — *Half-Real: Video Games between Real Rules and Fictional Worlds*
* Salen, K. y Zimmerman, E. — *Rules of Play* (capítulos sobre sistemas y emergencia)
* Sylvester, T. — *Designing Games*
* Cook, D. — artículos sobre loops y arcos en Lostgarden

## Autoevaluación
1. ¿Qué diferencia hay entre verbo, mecánica y sistema?
2. Dibujá el core loop de un juego que no sea de los ejemplos.
3. ¿Qué es un feedback loop negativo? Dá un ejemplo y un riesgo.
4. ¿Qué diferencia hay entre complejidad y profundidad?
5. Dá un ejemplo de comportamiento emergente en un juego que conozcas.
