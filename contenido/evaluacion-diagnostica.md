# GD00 — Evaluación diagnóstica

> **Departamento:** Game Design · **Responsable:** Dirección Académica · **Duración:** 1 clase (3 h) + tarea domiciliaria
> **Objetivo:** conocer el nivel real del estudiante en cada área para ajustar la profundidad de la carrera, sin suponer nada por la experiencia previa: saber programar, dibujar o componer no equivale a saber diseñar juegos.

## Cómo se usa

* No tiene nota que apruebe o desapruebe: es una **foto del punto de partida**
* Respondé **sin buscar** las respuestas: lo que no sabés es justamente lo que nos interesa
* Al terminar la carrera se repite la parte A para medir el progreso
* Las respuestas de referencia están en [`ejercicios/resultados/gd00`](../ejercicios/resultados/gd00/README.md). **No las mires antes de responder**

## Parte A — Autoevaluación (escala 0 a 4)

0 = nunca lo escuché · 1 = me suena · 2 = lo puedo explicar · 3 = lo apliqué alguna vez · 4 = lo aplico con criterio

| Área | Tema | 0–4 |
|---|---|---|
| Teoría | Círculo mágico, definición de juego, tipos de juego (Caillois) | |
| Fundamentos | Modelo MDA, elementos formales de un juego, pilares de diseño | |
| Psicología | Motivación intrínseca/extrínseca, flow, curvas de aprendizaje | |
| Mecánicas | Core loop, loops secundarios, feedback loops positivos y negativos | |
| Game feel | Coyote time, input buffering, hit stop, juice | |
| Prototipado | Prototipo en papel, pregunta de prototipo, greybox | |
| Matemática | Probabilidad con dados, valor esperado, varianza, curvas de crecimiento | |
| Sistemas | Fuentes y sumideros (sources/sinks), emergencia | |
| Balanceo | Balance transitivo e intransitivo, curvas de costo, curva de dificultad | |
| Economía | Inflación en juegos, monedas blandas y duras | |
| Combate | Telegrafiado, ventanas de castigo, roles de enemigos | |
| Puzzles | Momento "ajá", introducción de reglas, pistas | |
| Level design | Blockout, flow, landmarks, affordances | |
| UX | Onboarding, jerarquía de información, accesibilidad | |
| Playtesting | Think aloud, observación sin intervenir, sesgos, telemetría | |
| Documentación | GDD, one-page, especificación de una mecánica | |
| Análisis | Analizar un juego con un marco teórico | |
| Industria | Roles de diseño (systems, level, combat, UX, economy designer) | |
| Experiencia previa | Programación (cualquier lenguaje) | |
| Experiencia previa | Motores o herramientas sin código (GDevelop, Construct, Visual Scripting) | |
| Experiencia previa | Dibujo, diseño gráfico o arte digital | |
| Experiencia previa | Música, sonido o producción audiovisual | |

## Parte B — Preguntas conceptuales (45 min)

1. Definí con tus palabras qué es una **mecánica** y en qué se diferencia de una **regla** y de una **dinámica**.
2. ¿Qué es una **decisión interesante**? Dá un ejemplo de un juego que conozcas y uno de una decisión que **no** lo sea.
3. En un juego, el jugador que va ganando recibe más recursos. ¿Qué tipo de feedback loop es? ¿Qué problema puede generar? ¿Cómo lo resolverías?
4. Tirando **2 dados de 6 caras** y sumando, ¿cuál es el resultado más probable? ¿Cuál es la probabilidad de sacar 7 o más?
5. Un enemigo tiene 120 de vida. Tu arma hace 15 de daño por golpe y golpea 2 veces por segundo. ¿Cuánto tarda en morir el enemigo? Si el arma tiene un 20 % de chance de crítico que hace el doble de daño, ¿cuál es el daño esperado por segundo?
6. Nombrá **tres maneras** de enseñarle una mecánica al jugador sin usar texto.
7. En un playtest, un jugador dice "este nivel es aburrido". ¿Qué hacés con esa información?
8. ¿Qué es la **disonancia ludonarrativa**? Dá un ejemplo.
9. ¿Por qué podría ser un problema que un juego dé recompensas aleatorias a intervalos variables? ¿Cuándo es una herramienta legítima?
10. ¿Qué diferencia hay entre diseñar una herramienta útil (una aplicación, un electrodoméstico) y diseñar un juego? Pensá en el lugar que ocupan los **obstáculos**.

## Parte C — Ejercicio práctico (domiciliario, 2–3 h)

Elegí un juego que hayas jugado mucho y escribí un análisis de **1 a 2 páginas**:

* ¿Cuál es el **core loop**? Dibujalo
* ¿Qué **experiencia** busca generar? ¿Cómo lo sabés?
* ¿Qué **decisiones** toma el jugador y cuáles son interesantes?
* Una **mecánica** que funcione muy bien y por qué
* Una **mecánica** que funcione mal y cómo la mejorarías

## Parte D — Diseño rápido (30 min, en clase)

Con estas restricciones, diseñá en papel un juego de **un solo botón**:
* Una sola acción del jugador (presionar o mantener)
* Una partida dura menos de 2 minutos
* Tiene que haber una decisión, no solo reflejos

Escribí: objetivo, regla principal, qué hace el botón, cómo se pierde, cómo aumenta la dificultad y cuál es la decisión del jugador.

## Interpretación de resultados

| Resultado | Qué significa | Ajuste en la carrera |
|---|---|---|
| Parte A ≤ 1 en la mayoría | Punto de partida típico de quien empieza en diseño | Ritmo normal; reforzar GD01–GD03 con lecturas extra |
| Programación ≤ 1 | No programa todavía | Ruta **sin código** para los prototipos (ver [plan de estudios](plan-de-estudios.md#prototipar-con-o-sin-programación)) |
| Programación ≥ 3 | Programa con soltura | Ruta con código; cuidar no sobrediseñar los prototipos; aprovechar en GD08 y GD16 |
| Dibujo o música ≥ 3 | Experiencia artística | Aprovechar en GD06, GD14 y GD15; reforzar GD08–GD11 con planillas |
| Matemática (A, B4, B5) ≥ 3 | Base sólida para sistemas | GD08 se puede acelerar y enfocar en simulación |
| Análisis (C) descriptivo, sin "por qué" | Tendencia a describir en lugar de analizar | Ejercicios extra de análisis desde GD02; foco en GD04 |
| Diseño (D) sin una decisión real | Confusión entre mecánica y desafío de reflejos | Reforzar "decisiones interesantes" en GD02 y GD05 |
| B7 con respuesta "lo cambio" | Tendencia a tomar el feedback literal | Foco especial en GD16 |

* El resultado se registra en el [registro de progreso](../plantillas/registro-progreso.md)
