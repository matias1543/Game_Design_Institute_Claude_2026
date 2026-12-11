# Resolución — Ejercicio 3: Curvas de experiencia

[Ver consigna](../../../consignas/gd08/ej3.md)

Resultados con 1.000 XP/h (ver [`simulaciones.py`](../simulaciones.py)):

| Curva | Nivel 10 | Nivel 20 | Del 20 al 21 |
|---|---|---|---|
| Lineal 100·n | 5.400 XP (**5,4 h**) | 20.900 XP (**20,9 h**) | 2.100 XP (126 min) |
| Cuadrática 50·n² | 19.200 XP (**19,2 h**) | 143.450 XP (**143,4 h**) | 22.050 XP (1.323 min) |
| Exponencial 100·1,25^(n−1) | 3.225 XP (**3,2 h**) | 34.194 XP (**34,2 h**) | 8.674 XP (520 min) |

**Para un juego de 20 horas:** la **lineal** llega al nivel 20 en ≈ 21 h con XP constante. La cuadrática es demasiado lenta salvo que la XP por hora crezca mucho. La exponencial empieza muy rápida y después se frena mucho. En la práctica, la XP ganada por hora también **crece** con la zona, así que la curva se diseña **junto** con las fuentes de XP (ver GD10 ej4).
