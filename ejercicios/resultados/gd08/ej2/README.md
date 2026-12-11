# Resolución — Ejercicio 2: Valor esperado y varianza

[Ver consigna](../../../consignas/gd08/ej2.md)

Resultados (ver [`simulaciones.py`](../simulaciones.py)):

| Arma | Valor esperado | Desvío estándar | P(matar 40 HP en 2 ataques) |
|---|---|---|---|
| A | 20,00 | 0,00 | **100 %** |
| B | 20,00 | 20,00 | **75 %** |
| C | 20,25 | 10,01 | **35,4 %** |

**Lectura de diseño:** con valores esperados casi iguales, las tres armas se comportan muy distinto. La C tiene el **mayor** daño promedio pero la **menor** probabilidad de cumplir un objetivo concreto (40 en 2 golpes), porque necesita críticos. El promedio no alcanza para balancear: hay que mirar la **distribución** en las situaciones reales del juego.
* A: confiable, para jugadores que planifican
* B: apuesta, emoción y frustración
* C: daño sostenido; brilla contra enemigos con mucha vida
