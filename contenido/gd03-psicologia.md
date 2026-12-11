# GD03 — Psicología del jugador

> **Departamento:** Game Design · **Profesor responsable:** Profesor de Psicología del Jugador · **Clases:** 4 · **Correlativas:** GD02
>
> **Objetivos de aprendizaje**
> * Entender qué motiva a los jugadores y cómo el diseño puede apoyarlo o dañarlo
> * Aplicar los conceptos de flow, aprendizaje y carga cognitiva
> * Diseñar sistemas de recompensa con criterio ético
> * Usar modelos de tipos de jugador sin convertirlos en estereotipos
>
> **Conocimientos previos:** GD02

**Advertencia del profesor:** la psicología aplicada a juegos tiene modelos con distinto grado de respaldo científico. Vamos a distinguir **teorías con evidencia** (autodeterminación, flow, condicionamiento) de **modelos útiles pero discutidos** (tipos de Bartle) y de **mitos** de la industria.

## Clase 1 — Motivación

### Teoría de la autodeterminación (SDT)
* Propuesta por Edward Deci y Richard Ryan. Tres **necesidades psicológicas básicas**:
  * **Competencia**: sentir que uno mejora y domina algo
  * **Autonomía**: sentir que uno elige
  * **Relación** (*relatedness*): sentirse conectado con otros
* Aplicada a juegos (Scott Rigby y Richard Ryan, *Glued to Games*; modelo PENS):
  * Competencia → curvas de dificultad bien diseñadas, feedback claro
  * Autonomía → opciones reales, estilos de juego, exploración
  * Relación → cooperación, comunidad, personajes con los que conectar

### Motivación intrínseca y extrínseca
* **Intrínseca**: la actividad es gratificante en sí misma (jugar porque es divertido)
* **Extrínseca**: se hace por una recompensa externa (puntos, logros, premios)
* **Efecto de sobrejustificación**: en ciertas condiciones, agregar recompensas externas a una actividad que ya era intrínsecamente motivadora puede **reducir** el interés intrínseco cuando la recompensa desaparece
* **Para el diseño**: las recompensas funcionan mejor cuando **informan** (te dicen que mejoraste) que cuando **controlan** (te obligan a hacer algo)

### Modelos de motivación del jugador
* **Bartle (1996)**: 4 tipos en MUDs — *Achievers*, *Explorers*, *Socializers*, *Killers*. Útil como punto de partida histórico; Bartle mismo advirtió que nació de un contexto específico (MUDs) y no es un instrumento validado para todos los juegos
* **Quantic Foundry** (Nick Yee): modelo basado en encuestas a cientos de miles de jugadores, con motivaciones agrupadas en Acción, Social, Dominio (*mastery*), Logro, Inmersión y Creatividad
* **Las 4 claves de la diversión** (Nicole Lazzaro): *hard fun* (desafío), *easy fun* (curiosidad), *serious fun* (cambio de estado, relajarse), *people fun* (social)
* **Uso correcto**: no "clasificar" jugadores, sino recordar que **distintas personas buscan cosas distintas** y decidir a quién le hablamos

## Clase 2 — Flow y curva de aprendizaje

### Flow
* Concepto de Mihaly Csikszentmihalyi: estado de concentración total y disfrute, en el que se pierde la noción del tiempo
* Condiciones: **objetivos claros**, **feedback inmediato**, **equilibrio entre desafío y habilidad**
* Si el desafío supera la habilidad → **ansiedad**. Si la habilidad supera el desafío → **aburrimiento**
* El "canal de flow" no es una línea recta: los mejores juegos alternan **tensión y alivio** (ver curvas de dificultad en GD10)

### Aprendizaje
* Raph Koster (*A Theory of Fun*): la diversión es el placer de **aprender** y dominar patrones. Cuando ya no queda nada por aprender, el juego aburre
* Ciclo de aprendizaje en juegos:
  1. Ver un desafío nuevo
  2. Formar una hipótesis
  3. Probar
  4. Recibir feedback
  5. Ajustar
  6. Dominar
* **Átomos de habilidad** (Daniel Cook, *The Chemistry of Game Design*): cada habilidad se aprende en un loop de acción → simulación → feedback → modelo mental
* **Para el diseño**: introducir una cosa nueva a la vez, darle tiempo al jugador para dominarla, y después **combinarla** con otras

## Clase 3 — Cognición: atención, memoria y percepción

* Celia Hodent (*The Gamer's Brain*) aplica la psicología cognitiva al diseño de juegos y UX:
  * **Percepción**: lo que el jugador percibe es subjetivo; diseñar para que lo importante se **destaque** (contraste, movimiento, sonido)
  * **Atención**: es limitada. En un momento de tensión el jugador no lee tooltips. *Ceguera por falta de atención*: puede no ver algo que está en pantalla
  * **Memoria**: la memoria de trabajo es chica (pocos elementos a la vez). No esperar que el jugador recuerde reglas que vio una vez hace 3 horas
* **Carga cognitiva**: cuantas más cosas hay que pensar al mismo tiempo, menos espacio queda para disfrutar y decidir
* **Modelos mentales**: el jugador construye una idea de cómo funciona el juego. Si el juego se comporta distinto de lo que el jugador espera (sin explicarlo), se siente injusto
* **Para el diseño**: reglas consistentes, feedback claro, información en el momento en que se necesita, "aprender haciendo" en vez de leer

## Clase 4 — Recompensas y ética

### Condicionamiento y calendarios de refuerzo
* Del conductismo (B. F. Skinner): el comportamiento que es recompensado tiende a repetirse
* **Calendarios de refuerzo**:
  * *Razón fija*: recompensa cada N acciones (subir de nivel cada 100 XP)
  * *Razón variable*: recompensa después de un número variable de acciones (*loot* aleatorio). Produce las tasas de respuesta más altas y persistentes
  * *Intervalo fijo / variable*: recompensa por tiempo
* La **razón variable** está detrás de la tensión del botín aleatorio... y de mecánicas de apuesta

### Dark patterns
* **Patrones oscuros**: diseños que manipulan al jugador en contra de su interés:
  * *Loot boxes* pagas con probabilidades poco claras
  * Monedas intermedias que ocultan el precio real
  * Timers que castigan no volver (*FOMO*)
  * Presión social artificial
  * Diseño que explota la falacia del costo hundido
* Algunos países regularon las loot boxes (por ejemplo, Bélgica las restringió). **Las regulaciones cambian**: hay que consultar la normativa vigente de cada mercado
* **Postura de la academia**: las mismas herramientas psicológicas sirven para hacer juegos más claros y gratificantes o para explotar a las personas. El diseñador es **responsable** de esa elección

### Recompensas bien diseñadas
* **Informativas**: muestran progreso real
* **Ligadas a la habilidad o a la exploración**, no solo al tiempo
* **Variadas**: no solo números (nuevas habilidades, lugares, historia, cosméticos)
* **Proporcionales** al esfuerzo
* **Intrínsecas al juego**: la mejor recompensa de un juego de plataformas es un nivel nuevo y desafiante

## Actividades prácticas
* [Ejercicios de GD03](../ejercicios/consignas/gd03/README.md)

## Criterios de evaluación
* Uso preciso de los conceptos (no confundir flow con "estar entretenido")
* Distinción entre modelos con evidencia y modelos discutidos
* Postura argumentada frente a dark patterns

## Bibliografía
* Hodent, C. — *The Gamer's Brain: How Neuroscience and UX Can Impact Video Game Design*
* Rigby, S. y Ryan, R. — *Glued to Games: How Video Games Draw Us In and Hold Us Spellbound*
* Csikszentmihalyi, M. — *Fluir (Flow): una psicología de la felicidad*
* Koster, R. — *A Theory of Fun for Game Design*
* Bartle, R. — *Hearts, Clubs, Diamonds, Spades: Players Who Suit MUDs* (artículo, 1996)
* Quantic Foundry — artículos sobre el modelo de motivación de jugadores (quanticfoundry.com)
* Lazzaro, N. — *Why We Play Games: Four Keys to More Emotion Without Story* (artículo, 2004)
* Cook, D. — *The Chemistry of Game Design* (artículo en Lostgarden)

## Autoevaluación
1. ¿Cuáles son las tres necesidades de la teoría de la autodeterminación? Dá un ejemplo de diseño para cada una.
2. ¿Qué es el efecto de sobrejustificación y cómo afecta al diseño de recompensas?
3. ¿Qué condiciones necesita el flow?
4. ¿Por qué el calendario de razón variable es tan poderoso y tan delicado?
5. ¿Por qué no conviene usar los tipos de Bartle como clasificación rígida?
