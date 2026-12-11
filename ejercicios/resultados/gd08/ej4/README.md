# Resolución — Ejercicio 4: Monte Carlo

[Ver consigna](../../../consignas/gd08/ej4.md)

Script de referencia: [`simulaciones.py`](../simulaciones.py) (200.000 repeticiones).

| Versión | Promedio | Mediana | p90 | p99 | Máximo |
|---|---|---|---|---|---|
| Sin protección | ≈ 10,0 (exacto 10) | 7 | 22 | 44 | > 100 |
| Pity timer en 15 | ≈ 7,9 (exacto 7,94) | 7 | 15 | 15 | 15 |
| Shuffle bag de 10 | 10,0 | 10 | 16 | 19 | 19 |

**Lectura:** sin protección, el 10 % con peor suerte espera **más del doble** del promedio y algunos jugadores esperan muchísimo: eso genera las peores experiencias. El pity timer acota el peor caso a 15 sin cambiar mucho la mediana. La shuffle bag garantiza que el raro aparezca 1 de cada 10, pero entre dos bolsas la espera puede llegar a 19.

**Validación:** la versión 1 coincide con el valor exacto 1/p = 10.
