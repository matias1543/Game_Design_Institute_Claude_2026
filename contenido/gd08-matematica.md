# GD08 — Matemática y probabilidad aplicada al diseño

> **Departamento:** Game Design · **Profesor responsable:** Profesor de Diseño de Sistemas · **Clases:** 4 · **Correlativas:** GD02
>
> **Objetivos de aprendizaje**
> * Calcular probabilidades y valores esperados para tomar decisiones de diseño
> * Entender cómo perciben el azar los jugadores (y por qué difiere de la matemática)
> * Usar funciones y curvas para progresión y balance
> * Simular sistemas (Monte Carlo) con una planilla o con código
>
> **Conocimientos previos:** GD02; matemática de secundaria. Si la evaluación diagnóstica mostró buena base, esta materia se acelera y se enfoca en simulación

## Clase 1 — Probabilidad básica

### Conceptos
* **Probabilidad** de un evento: casos favorables / casos posibles (si todos son igual de probables)
* **Eventos independientes**: P(A y B) = P(A) · P(B)
* **Eventos excluyentes**: P(A o B) = P(A) + P(B)
* **Complemento**: P(no A) = 1 − P(A). Muy útil para "al menos una vez":
  * P(al menos un éxito en n intentos) = 1 − (1 − p)ⁿ

### Dados
* 1d6: cada cara 1/6 → distribución **uniforme**
* 2d6 (sumar dos dados): 36 combinaciones; el 7 es lo más probable (6/36 ≈ 16,7 %) → distribución **triangular**
* 3d6: forma de campana (se acerca a la distribución normal)
* **Para el diseño**: más dados = resultados más **predecibles** (menos varianza relativa). 1d20 es muy aleatorio; 3d6 es más consistente

**Ejemplo:** probabilidad de sacar 7 o más con 2d6 = 21/36 ≈ 58,3 %

### Ejemplo de "al menos una vez"
* Un cofre tiene 10 % de chance de dar un objeto raro. ¿Cuál es la probabilidad de conseguirlo al menos una vez en 10 cofres?
* 1 − 0,9¹⁰ ≈ 1 − 0,349 = **65,1 %** (no 100 %, como muchos jugadores creen)

## Clase 2 — Valor esperado, varianza y azar percibido

### Valor esperado
* **Valor esperado (EV)**: el promedio a largo plazo. EV = Σ (valor · probabilidad)
* Ejemplo: un arma hace 10 de daño con 80 % de probabilidad de acierto → EV = 8 por ataque
* Con críticos: 15 de daño, 20 % de crítico que hace ×2 → EV = 15 · 0,8 + 30 · 0,2 = **18**

### Varianza
* Mide **cuánto se dispersan** los resultados respecto del promedio
* Dos armas con el mismo valor esperado pueden sentirse muy distintas: una consistente, otra impredecible
* **Para el diseño**: alta varianza = emoción y sorpresa, pero también frustración. Elegir la varianza según la experiencia (un roguelike puede tener más que un juego de pelea competitivo)

### Azar percibido vs. azar real
* Los jugadores **no** perciben bien la probabilidad:
  * Un 90 % de acierto que falla se siente "injusto"
  * Rachas malas parecen trampas, aunque sean normales
  * **Falacia del jugador**: creer que después de muchos fallos "toca" un acierto
* Soluciones de diseño:
  * **Pseudo-random distribution (PRD)**: la probabilidad aumenta después de cada fallo y se reinicia al acertar (usado en juegos como *Dota 2*)
  * **Bad luck protection / pity timer**: garantizar el premio después de N intentos
  * **Bolsas (shuffle bags)**: como un mazo de cartas: sale cada resultado una vez antes de repetir (el "7-bag" de muchas versiones modernas de *Tetris*)
  * **Mostrar la información**: en *XCOM* los porcentajes son visibles (y aun así se perciben "mentirosos"; varios juegos de la serie ajustan las probabilidades a favor del jugador en dificultades bajas)
* **Azar de entrada (input randomness)** vs. **azar de salida (output randomness)** (concepto difundido por Geoff Engelstein, *GameTek*):
  * **De entrada**: el azar ocurre **antes** de decidir (qué cartas te tocan) → el jugador se adapta. Suele sentirse justo
  * **De salida**: el azar ocurre **después** de decidir (si el ataque acierta) → puede anular la decisión. Más frustrante

## Clase 3 — Funciones y curvas

### Tipos de crecimiento
| Función | Forma | Uso típico |
|---|---|---|
| **Lineal** `y = a·x + b` | Crece igual siempre | Daño por nivel en juegos simples |
| **Exponencial** `y = a·bˣ` | Crece cada vez más rápido | Costos en juegos incrementales, XP necesaria por nivel |
| **Polinómica** `y = a·xᵏ` | Crece rápido, pero menos que exponencial | Curvas de XP (muchos RPG usan potencias) |
| **Logarítmica** `y = a·log(x)` | Crece cada vez más lento | Rendimientos decrecientes (armadura, estadísticas) |
| **Sigmoide / curva S** | Lento → rápido → lento | Curvas de aprendizaje, progresión de dificultad |

### Rendimientos decrecientes
* Evitan que una estadística se vuelva absurda al acumularse
* Fórmula común de reducción de daño: `reducción = armadura / (armadura + K)`. Con K = 100: 100 de armadura → 50 %, 300 → 75 %, nunca llega a 100 %

### Porcentajes y multiplicadores
* **Aditivos**: +10 % + 10 % = +20 %
* **Multiplicativos**: ×1,1 × 1,1 = ×1,21
* La diferencia se vuelve enorme con muchos bonus: definir **una regla** en el juego y comunicarla

## Clase 4 — Simulación (Monte Carlo)

* Cuando el sistema es demasiado complejo para calcular a mano, se **simula**: correr el sistema miles de veces con números aleatorios y mirar los resultados
* Se puede hacer **sin programar** (una planilla con `ALEATORIO()` y miles de filas) o con unas pocas líneas de código si sabés programar
* Preguntas que responde:
  * ¿Cuántos combates tarda en promedio un jugador en conseguir un objeto?
  * ¿Cuál es la probabilidad de que un mazo haga una combinación en el turno 3?
  * ¿Qué tan seguido una partida se decide en los primeros 5 minutos?
* Herramientas: una planilla (función `ALEATORIO()` / `RAND()`), Python, o C# en un proyecto de consola o en un script de editor de Unity
* **Proceso**:
  1. Definir la pregunta y la métrica
  2. Modelar **solo** las reglas que afectan la pregunta
  3. Correr muchas repeticiones (10.000 o más)
  4. Mirar **la distribución**, no solo el promedio (percentiles: ¿qué le pasa al 10 % con peor suerte?)
  5. Validar la simulación con un caso que se pueda calcular a mano

**Pseudocódigo** (¿cuántos cofres hacen falta para un objeto raro con 10 % y pity timer en 15?):
```
repetir 100.000 veces:
    intentos = 0
    hacer:
        intentos += 1
        si intentos == 15 o aleatorio() < 0.10: salir
    guardar intentos
mostrar promedio, mediana, percentil 90
```

### Errores frecuentes
* Mirar solo el promedio y no la distribución
* Olvidar que los jugadores perciben el azar de forma distinta
* Mezclar bonus aditivos y multiplicativos sin regla
* Simular un sistema sin validar la simulación

## Actividades prácticas
* [Ejercicios de GD08](../ejercicios/consignas/gd08/README.md)
* Script de referencia: [`simulaciones.py`](../ejercicios/resultados/gd08/simulaciones.py)

## Criterios de evaluación
* Cálculos correctos y explicados paso a paso
* Interpretación de los números en términos de **experiencia del jugador**
* Uso adecuado de simulación y validación

## Bibliografía
* Schreiber, I. y Romero, B. — *Game Balance* (capítulos de probabilidad y curvas)
* Engelstein, G. — *GameTek: The Math and Science of Gaming*
* Elias, G. S., Garfield, R. y Gutschera, K. R. — *Characteristics of Games*
* Schreiber, I. — *Game Balance Concepts* (curso en línea gratuito, 2010)

## Autoevaluación
1. Calculá la probabilidad de sacar al menos un 6 en 4 tiradas de 1d6.
2. ¿Por qué 3d6 se siente más predecible que 1d20?
3. ¿Qué es el valor esperado de un ataque con 75 % de acierto y 20 de daño?
4. Explicá la diferencia entre azar de entrada y de salida, con un ejemplo de cada uno.
5. ¿Por qué conviene mirar el percentil 90 y no solo el promedio en una simulación de recompensas?
