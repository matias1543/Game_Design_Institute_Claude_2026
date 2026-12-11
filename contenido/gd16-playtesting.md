# GD16 — Playtesting y Game User Research

> **Departamento:** Game Design · **Profesor responsable:** Profesor de Prototipado y Playtesting (con el Profesor de Game User Research) · **Clases:** 3 · **Correlativas:** GD07
>
> **Objetivos de aprendizaje**
> * Planificar playtests con objetivos e hipótesis
> * Observar sin intervenir y registrar evidencia
> * Distinguir errores técnicos, problemas de diseño, de usabilidad y preferencias personales
> * Usar métricas y telemetría para validar decisiones
>
> **Conocimientos previos:** GD07

## Clase 1 — Planificar un playtest

### Definición
* **Playtesting**: hacer jugar el juego a otras personas para obtener **evidencia** sobre si produce la experiencia buscada
* **Game User Research (GUR)**: la disciplina que aplica métodos de investigación (de psicología y UX) al desarrollo de juegos

### Playtest ≠ QA
* **QA** busca errores técnicos (el juego hace lo que **debería**)
* **Playtest** busca si el diseño funciona (lo que el juego hace, ¿produce la experiencia?)

### Plan de playtest
1. **Objetivos**: qué queremos saber (no "si les gusta")
2. **Hipótesis**: "creemos que los jugadores entienden el doble salto en el primer minuto"
3. **Participantes**: cuántos y de qué perfil (¿público objetivo? ¿nunca jugaron el género?)
4. **Método**: observación, think aloud, encuesta, entrevista, métricas
5. **Tareas o situación**: qué van a jugar
6. **Qué vamos a medir**: tiempo, errores, muertes, abandonos, puntuaciones
7. **Criterio de éxito**: qué resultado confirma o refuta la hipótesis

* Plantilla: [plan de playtest](../plantillas/plan-playtest.md)
* **Cuántos participantes**: para encontrar problemas de usabilidad, **5 personas** suelen revelar la mayoría de los problemas importantes (heurística difundida por Jakob Nielsen para usabilidad; para métricas cuantitativas hacen falta muchos más)

## Clase 2 — Métodos

### Observación
* **Mirar sin ayudar**: el impulso de explicar es enorme; cada explicación invalida lo que querías saber
* Registrar **qué hace** el jugador, no solo lo que dice
* Notas con **marca de tiempo**; grabar pantalla y cara/voz (con consentimiento)

### Think aloud (pensar en voz alta)
* El jugador narra lo que piensa mientras juega
* Revela **modelos mentales** y confusiones
* Desventaja: cambia la forma de jugar (más lento); no sirve para medir tiempos

### Encuestas y entrevistas
* **Después** de jugar
* Preguntas **abiertas** y no sugestivas:
  * Mal: "¿No te pareció genial el salto?"
  * Bien: "¿Cómo describirías el movimiento del personaje?"
* Escalas (1 a 5 o 1 a 7) para comparar entre versiones
* Preguntar por **experiencias y comportamientos**, no por soluciones ("¿qué agregarías?" da ideas, no evidencia)

### Sesgos a cuidar
* **Sesgo de confirmación**: ver solo lo que confirma la hipótesis
* **Sesgo del participante amable**: amigos y familia son "buenos" con el juego
* **Sesgo del diseñador**: el diseñador sabe demasiado del juego; nunca puede jugarlo como un jugador nuevo
* **Efecto observador**: la gente juega distinto cuando la miran

## Clase 3 — Interpretar y métricas

### Clasificar el feedback
| Tipo | Ejemplo | Qué hacer |
|---|---|---|
| **Error técnico (bug)** | El personaje atraviesa una pared | Reporte de bug a programación |
| **Problema de usabilidad** | No encuentra el botón de inventario | Revisar UX |
| **Problema de diseño** | Todos usan la misma estrategia y se aburren | Revisar mecánicas y balance |
| **Preferencia personal** | "No me gustan los juegos de terror" | Registrar; ver si el jugador es del público objetivo |

### Del síntoma a la causa
* "Este nivel es aburrido" es un **síntoma**. Hay que buscar la causa observando:
  * ¿Es repetitivo? ¿Es fácil? ¿No hay decisiones? ¿No se entiende el objetivo? ¿Es largo?
* **Lo que dicen** los jugadores sobre el problema suele ser valioso; **las soluciones** que proponen, mucho menos
* Buscar **patrones** entre varios participantes, no reaccionar a uno solo

### Métricas y telemetría
* **Telemetría**: datos que el juego registra automáticamente (dónde mueren, cuánto tardan, qué eligen, dónde abandonan)
* Ventaja: muchos jugadores, comportamiento real. Desventaja: dice **qué** pasa, no **por qué**
* Visualizaciones: **mapas de calor** de muertes, embudos de abandono (*funnels*), tasas de uso de armas
* **Combinar** métodos cualitativos (por qué) y cuantitativos (cuánto)
* **Sin programar** también se puede medir: un observador anota en una planilla dónde muere el jugador, cuánto tarda en cada sección y qué elige, y después se grafica
* Si sabés programar, la telemetría automática es un buen lugar donde aportar (diseñar los eventos, procesar datos, dashboards)
* Recordar **privacidad**: informar y pedir consentimiento según la normativa vigente

### De la evidencia a la decisión
1. Listar problemas observados
2. Priorizar por **gravedad** (¿bloquea? ¿frustra? ¿molesta?) y **frecuencia** (¿cuántos lo sufrieron?)
3. Proponer cambios
4. Volver a testear

### Errores frecuentes
* Testear solo con amigos o con uno mismo
* Explicar el juego durante el test
* Hacer preguntas sugestivas
* Cambiar el juego por el comentario de una persona
* Testear demasiado tarde, cuando ya no se puede cambiar

## Actividades prácticas
* [Ejercicios de GD16](../ejercicios/consignas/gd16/README.md)
* Plantillas: [plan de playtest](../plantillas/plan-playtest.md) · [registro de observación](../plantillas/registro-observacion.md) · [encuesta post-sesión](../plantillas/encuesta-playtest.md)

## Criterios de evaluación
* Plan con objetivos, hipótesis y criterios de éxito
* Observación sin intervención, con registro detallado
* Clasificación correcta del feedback
* Decisiones basadas en patrones de evidencia

## Bibliografía
* Drachen, A., Mirza-Babaei, P. y Nacke, L. (eds.) — *Games User Research*
* Hodent, C. — *The Gamer's Brain* (capítulos de investigación de usuarios)
* Fullerton, T. — *Game Design Workshop* (capítulo de playtesting)
* Nielsen, J. — *Why You Only Need to Test with 5 Users* (artículo, Nielsen Norman Group, 2000)
* Steve Bromley — *How To Be A Games User Researcher*

## Autoevaluación
1. ¿Qué diferencia hay entre QA y playtesting?
2. Escribí una hipótesis de playtest para una mecánica de tu elección.
3. Transformá esta pregunta sugestiva en una neutral: "¿Te gustó el nuevo jefe?"
4. Clasificá: "Me quedé trabado porque no vi la palanca", "El juego se colgó", "Prefiero los juegos con más historia".
5. ¿Qué te dice la telemetría y qué no?
