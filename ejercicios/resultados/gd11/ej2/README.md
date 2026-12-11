# Resolución — Ejercicio 2: Economía de una granja

[Ver consigna](../../../consignas/gd11/ej2.md)

Simulación de referencia: [`granja.py`](../granja.py).

| Día | Parcelas (original) | Parcelas (con sumideros) |
|---|---|---|
| 30 | 21 | 14 |
| 60 | 52 | 18 |
| 90 | 127 | 21 |

* **Feedback loop positivo**: más parcelas → más oro → más parcelas. A 30 días parece moderado, pero el crecimiento es **exponencial** (se duplica cada ≈ 25–30 días) y a los 90 días la granja es enorme
* **Sumideros de la versión 2**: mantenimiento de 2 de oro por parcela por día + cada parcela nueva cuesta 15 % más. El crecimiento pasa a ser casi lineal y **comprar una parcela vuelve a ser una decisión** (compite con otros gastos)

**Criterio:** los sumideros propuestos se justifican por las decisiones que generan, no solo por "frenar" al jugador.
