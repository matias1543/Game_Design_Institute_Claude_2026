# Resolución — Ejercicio 4: Curva de XP por tiempo

[Ver consigna](../../../consignas/gd10/ej4.md)

Solución numérica (ver [`simulaciones.py`](../../gd08/simulaciones.py)):
* Condición: total(20) / total(10) = 4 → se resuelve k por bisección → **k ≈ 1,051**
* Con 3 h × 600 XP/h = 1.800 XP al nivel 10 → **a ≈ 30,26**
* XP por nivel: nivel 2 ≈ 63, nivel 5 ≈ 164, nivel 10 ≈ 340, nivel 15 ≈ 521, nivel 20 ≈ 705
* Verificación: nivel 10 a las 3,00 h y nivel 20 a las 12,00 h

**Lectura:** con XP constante por hora, la curva necesaria es casi **lineal** (k ≈ 1). Si la XP por hora creciera con las zonas, k tendría que ser mayor. Diseñar desde el **tiempo** es más útil que elegir una fórmula "estándar".
