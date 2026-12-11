# GD12 — Combate, enemigos y jefes

> **Departamento:** Game Design · **Profesor responsable:** Profesor de Diseño de Mecánicas · **Clases:** 4 · **Correlativas:** GD06, GD10
>
> **Objetivos de aprendizaje**
> * Diseñar sistemas de combate a partir de la experiencia buscada
> * Diseñar enemigos con roles claros que generen decisiones
> * Diseñar encuentros combinando enemigos y espacio
> * Diseñar jefes con fases, patrones y aprendizaje
>
> **Conocimientos previos:** GD06, GD10

## Clase 1 — Sistemas de combate

### Preguntas iniciales
* ¿Qué **fantasía** de combate? (duelista preciso, horda imparable, táctico frío, superviviente desesperado)
* ¿**Tiempo real** o **por turnos**?
* ¿Qué se pone a prueba: **reflejos**, **posicionamiento**, **planificación**, **gestión de recursos**?
* ¿Cuántos verbos de combate? (atacar, esquivar, bloquear, parry, habilidades)

### Componentes
* **Verbos ofensivos** y **defensivos**, con costos (estamina, tiempo de recuperación, recursos)
* **Ritmo**: ventanas de ataque y de defensa
* **Riesgo y recompensa**: ataques fuertes son más lentos y dejan expuesto
* **Feedback**: hit stop, sonido, animación de daño (GD06)
* **Información**: vida, estados, intenciones del enemigo

### Anatomía de un ataque (para jugador y enemigo)
```
Anticipación (startup) → Activo (hitbox) → Recuperación (recovery)
```
* **Startup**: tiempo antes de que el ataque haga daño (en enemigos = telegrafiado)
* **Activo**: frames en que el ataque puede golpear
* **Recovery**: tiempo después en que el atacante no puede actuar → **ventana de castigo**
* Los juegos de pelea expresan esto en **frames** (60 por segundo) y es la base de su balance

### Tiempo real vs. turnos
* **Tiempo real**: habilidad motriz, reflejos, lectura de patrones (*Hades*, *Dark Souls*, *Devil May Cry*)
* **Por turnos**: planificación, información (*Into the Breach*, *Slay the Spire*, *XCOM*)
* **Híbridos**: pausa activa, ATB (*Final Fantasy* clásicos), timing en turnos (*Paper Mario*, *Sea of Stars*)

## Clase 2 — Diseño de enemigos

### Un enemigo es una pregunta
* Cada enemigo **le pregunta algo** al jugador: "¿sabés esquivar?", "¿sabés priorizar?", "¿sabés usar el escudo?"
* Si dos enemigos hacen la misma pregunta, sobra uno

### Atributos de diseño
* **Rol**: qué función cumple en un encuentro
* **Comportamiento**: patrones, cómo reacciona al jugador
* **Telegrafiado**: cómo avisa lo que va a hacer (pose, sonido, color, tiempo)
* **Debilidad / contra**: cómo se lo vence de forma óptima
* **Amenaza**: daño, velocidad, alcance
* **Lectura**: silueta y color que comunican el rol (ver la carrera de Pixel Art)

### Roles comunes
| Rol | Función | Ejemplo |
|---|---|---|
| **Fodder** (relleno) | Presión baja, da sensación de poder | Zombies lentos |
| **Bruiser / tanque** | Absorbe daño, bloquea el paso | Enemigo con escudo |
| **Rango / artillería** | Obliga a moverse | Arqueros, torretas |
| **Flanqueador / rápido** | Castiga quedarse quieto | Lobos |
| **Soporte** | Mejora a otros (curar, escudar) | Chamán → prioridad |
| **Controlador de área** | Niega espacios | Enemigos que dejan veneno |
| **Élite / mini jefe** | Pico de dificultad | Versión mejorada con nuevo patrón |

### Errores frecuentes
* Enemigos que solo tienen más vida (esponjas de daño)
* Ataques sin telegrafiado o con telegrafiado inconsistente
* Enemigos que no interactúan con las mecánicas del jugador

## Clase 3 — Encuentros

* Un **encuentro** = enemigos + espacio + recursos + objetivo
* La dificultad del encuentro viene de la **combinación**: un arquero solo es fácil; un arquero detrás de un tanque, en una plataforma alta, es un problema táctico
* Variables:
  * **Composición** (roles combinados)
  * **Cantidad** y **oleadas** (todos a la vez o en tandas)
  * **Espacio** (coberturas, alturas, pasillos, arenas)
  * **Recursos disponibles** (munición, curación)
  * **Objetivo** (eliminar a todos, sobrevivir X segundos, escapar, proteger)
* **Presupuesto de dificultad**: asignar un "costo" a cada enemigo y armar encuentros con presupuestos crecientes (método común en juegos de acción y roguelikes)
* **Ritmo** entre encuentros: combate → exploración → combate más difícil → descanso

## Clase 4 — Jefes

### Funciones de un jefe
* **Examen**: pone a prueba lo aprendido en la zona
* **Hito**: marca el progreso y la narrativa
* **Espectáculo**: momento memorable

### Estructura
* **Patrones** que se pueden aprender y leer
* **Fases**: el jefe cambia (nuevos ataques, más velocidad, cambio de espacio) en ciertos umbrales de vida. Cada fase agrega **una** novedad
* **Ventanas de castigo** claras después de sus ataques
* **Variación controlada**: elegir entre varios ataques con reglas (no completamente al azar)
* **Arena** diseñada para el jefe (espacio, obstáculos, peligros)

### Respeto por el jugador
* Reintento rápido (poca distancia entre el punto de guardado y el jefe)
* Muertes que enseñan algo
* Telegrafiado proporcional al daño (ataques que matan de un golpe deben avisar mucho)
* Ejemplos para analizar: jefes de *Hollow Knight*, *Cuphead*, *Sekiro*, *Hades*, *Furi*, *Celeste* (capítulo de Badeline)

### Errores frecuentes
* El jefe es un enemigo común con mucha vida
* Ataques imposibles de evitar sin conocerlos de antemano
* Fases demasiado largas
* Castigar con caminatas largas después de morir

## Actividades prácticas
* [Ejercicios de GD12](../ejercicios/consignas/gd12/README.md)
* Plantilla: [ficha de enemigo](../plantillas/ficha-enemigo.md)

## Criterios de evaluación
* Cada enemigo tiene un rol y una pregunta claros
* Telegrafiado consistente y proporcional
* Encuentros con combinaciones que generan decisiones
* Jefes con fases, ventanas de castigo y reintento justo

## Bibliografía
* Rogers, S. — *Level Up! The Guide to Great Video Game Design* (capítulos de combate y enemigos)
* Swink, S. — *Game Feel*
* GDC Vault — charlas de diseño de combate; por ejemplo *Embracing Push Forward Combat in DOOM* (GDC 2018). Buscar también por juego (*Hades*, *God of War*, *Hollow Knight*)
* Brown, M. — videos de *Game Maker's Toolkit* sobre jefes y enemigos

## Autoevaluación
1. ¿Qué son startup, active y recovery? ¿Qué es una ventana de castigo?
2. ¿Por qué decimos que un enemigo es una pregunta?
3. Armá un encuentro con 3 roles distintos y explicá qué decisión genera.
4. ¿Qué debería cambiar entre la fase 1 y la fase 2 de un jefe?
5. ¿Qué es un presupuesto de dificultad?
