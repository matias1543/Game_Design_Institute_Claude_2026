# GD10 — Balanceo y progresión

> **Departamento:** Game Design · **Profesor responsable:** Profesor de Diseño de Sistemas · **Clases:** 4 · **Correlativas:** GD09
>
> **Objetivos de aprendizaje**
> * Entender qué significa "balancear" según el tipo de juego
> * Usar curvas de costo, métricas (DPS, TTK) y planillas para balancear
> * Diseñar balance transitivo e intransitivo
> * Diseñar curvas de dificultad y progresión de poder
>
> **Conocimientos previos:** GD09

## Clase 1 — Qué es el balance

### Definición
* **Balancear** es ajustar los valores y reglas para que el juego produzca la experiencia buscada
* "Balanceado" **no** significa "todo igual". Significa:
  * En **competitivo (PvP)**: equidad; ninguna opción domina; distintos caminos viables
  * En **un jugador (PvE)**: la dificultad acompaña la habilidad; el progreso se siente justo
  * En **cooperativo**: todos los roles aportan
* **Balance vs. diversión**: a veces algo "desbalanceado" es lo más divertido (combinaciones rotas en *Balatro* o *Vampire Survivors*) si es parte de la experiencia de poder

### Tipos de balance
* **Balance de opciones**: ¿las armas, personajes o cartas son todas viables?
* **Balance de dificultad**: ¿el juego desafía a la medida?
* **Balance de economía**: ¿los recursos fluyen bien? (GD11)
* **Balance de tiempo**: ¿cuánto tarda cada cosa?
* **Balance de información**: ¿qué sabe cada jugador?

## Clase 2 — Herramientas de balance

### Curva de costo
* Asignar un **costo** a cada beneficio y verificar que todas las opciones sigan la misma relación costo/beneficio
* Ejemplo (cartas): si 1 de maná = 2 puntos de "poder", una carta de 3 maná debería sumar unos 6 puntos (daño, vida, efectos convertidos a puntos)
* Las cartas o unidades **por encima** de la curva son "buenas"; **por debajo**, "malas". Algunas se ponen deliberadamente fuera de la curva por otros motivos (simplicidad, sinergias)

### Métricas de combate
* **DPS** (daño por segundo) = daño por golpe × golpes por segundo × probabilidad de acierto (+ críticos)
* **TTK** (*time to kill*) = vida del objetivo / DPS efectivo
* **EHP** (vida efectiva) = vida / (1 − reducción de daño)
* Sirven para comparar armas, enemigos y builds con números en lugar de impresiones

**Ejemplo**

| Arma | Daño | Golpes/s | Acierto | DPS | TTK vs 300 HP |
|---|---|---|---|---|---|
| Daga | 12 | 3 | 95 % | 34,2 | 8,8 s |
| Espada | 30 | 1,2 | 90 % | 32,4 | 9,3 s |
| Martillo | 80 | 0,5 | 75 % | 30,0 | 10,0 s |

* DPS parecidos, **sensaciones distintas** (velocidad vs. impacto, riesgo de fallar). Diferencias de DPS se compensan con otros atributos: alcance, movilidad, aturdimiento

### Planillas
* La planilla es la herramienta principal del diseñador de sistemas
* Buenas prácticas:
  * **Una fuente de verdad**: los valores que usa el juego salen de la planilla (exportados a JSON/CSV o ScriptableObjects)
  * Separar **datos de entrada** (diseñados) de **valores derivados** (fórmulas)
  * Gráficos de las curvas
  * Historial de cambios con el motivo
* Plantilla: [planilla de balance](../plantillas/balance-armas.csv)

### Balance intransitivo
* **Transitivo**: A > B > C (una opción es mejor que otra en todo). Necesita **costo** para equilibrar
* **Intransitivo**: A > B > C > A (piedra, papel o tijera). Ninguna domina; la elección depende del rival
* Ejemplos: triángulo de armas de *Fire Emblem*, unidades en juegos de estrategia (caballería > arqueros > infantería con lanzas > caballería)
* **Matriz de pagos**: tabla de resultados de cada opción contra cada otra. Si una fila es siempre mejor o igual, esa opción **domina** y hay que corregirla

### Proceso de balanceo
1. Balance **teórico** con planilla y fórmulas
2. **Simulación** (GD08)
3. **Playtests** dirigidos (GD16)
4. **Telemetría** en versiones más amplias: tasas de uso y de victoria
5. Ajustes **pequeños e incrementales** (cambiar varias cosas a la vez impide saber qué funcionó)

## Clase 3 — Curvas de dificultad

* La dificultad **no** debe crecer en línea recta. Patrones comunes:
  * **Dientes de sierra**: sube dentro de un nivel, baja al empezar el siguiente (alivio), y el pico de cada nivel es más alto que el anterior
  * **Ritmo de tensión y alivio**: después de un pico (jefe), una zona tranquila
  * **Introducir, desarrollar, combinar, dominar**: cada mecánica nueva aparece en un contexto seguro, se complica, se combina con otras y se pone a prueba
* **Dificultad percibida vs. real**: un desafío se siente más justo si se **entiende** por qué se falló
* **Herramientas para distintos jugadores**:
  * Niveles de dificultad
  * **Dificultad dinámica (DDA)**: el juego se ajusta según el desempeño (*Resident Evil 4* ajustaba la dificultad según el desempeño; muchos juegos lo hacen de forma invisible). Riesgo: si el jugador lo nota, siente que su habilidad no importa
  * **Modos de asistencia**: *Celeste* permite ajustar velocidad del juego, invencibilidad o saltos extra, sin juzgar al jugador
  * **Caminos opcionales** de mayor dificultad (coleccionables difíciles, niveles secretos)

## Clase 4 — Progresión

### Tipos de progresión
* **De habilidad** (el jugador mejora): la más valiosa; en juegos como *Celeste* o *Hollow Knight* es central
* **De poder** (el personaje mejora): niveles, equipo, estadísticas
* **De conocimiento**: entender el mundo (*Outer Wilds*: no hay mejoras, solo conocimiento)
* **De contenido**: nuevos niveles, zonas, historia
* **De opciones**: nuevas herramientas o estrategias (metroidvanias: habilidades que abren caminos)

### Curvas de experiencia
* Cuánta XP hace falta para cada nivel. Ejemplos de forma:
  * Lineal: `XP(n) = 100 · n` → cada nivel cuesta lo mismo más 100 (rápido al final)
  * Polinómica: `XP(n) = 100 · n²` → crece rápido
  * Exponencial: `XP(n) = 100 · 1,5ⁿ` → crece muy rápido (sirve con fuentes de XP que también crecen)
* Lo que importa no es la fórmula sino el **tiempo** entre niveles: diseñar "quiero que el nivel 10 llegue a las 3 horas" y ajustar la fórmula para que se cumpla, considerando cuánta XP dan los enemigos en cada zona

### Progresión de poder y el problema de la escala
* Si el jugador y los enemigos escalan igual, la progresión se siente nula (problema del *level scaling* total)
* Si el jugador escala más, el juego se vuelve fácil; si escala menos, frustrante
* Soluciones: zonas con niveles fijos, enemigos nuevos (no solo con más vida), progresión **horizontal** (más opciones, no más números)

### Errores frecuentes
* Balancear "a ojo" sin números ni pruebas
* Balancear el juego para el diseñador (que lo juega todos los días)
* Curva de dificultad lineal sin alivio
* Progresión de poder que reemplaza la de habilidad

## Actividades prácticas
* [Ejercicios de GD10](../ejercicios/consignas/gd10/README.md)

## Criterios de evaluación
* Uso correcto de métricas y planillas
* Balance justificado en función de la experiencia
* Curvas de dificultad con ritmo y alivio
* Progresión que combina tipos y está medida en tiempo de juego

## Bibliografía
* Schreiber, I. y Romero, B. — *Game Balance*
* Schreiber, I. — *Game Balance Concepts* (curso en línea)
* Adams, E. — *Fundamentals of Game Design* (capítulo de balance)
* GDC — charlas de balance de juegos de cartas y de estrategia (buscar "game balance")

## Autoevaluación
1. ¿Qué significa balance en un juego PvP y en uno PvE?
2. Calculá el DPS y el TTK de un arma de 25 de daño, 2 golpes/s, 80 % de acierto, contra 400 de vida.
3. ¿Qué es una matriz de pagos y cómo detecta una estrategia dominante?
4. Describí la curva de dientes de sierra.
5. ¿Qué es la progresión horizontal y qué problema resuelve?
