# Resolución — Ejercicio 1: Probabilidades básicas

[Ver consigna](../../../consignas/gd08/ej1.md)

Resultados (calculados y simulados en [`simulaciones.py`](../simulaciones.py)):
* a) 1 − (5/6)⁴ ≈ **51,8 %**
* b) 2d6 = 7: 6/36 ≈ **16,7 %**; 2d6 ≥ 10: (3 + 2 + 1)/36 = 6/36 ≈ **16,7 %**
* c) 3d6 ≥ 15: (10 + 6 + 3 + 1)/216 = 20/216 ≈ **9,3 %**
* d) 1d20 ≥ 15: 6/20 = **30 %**
* e) n tal que 1 − 0,95ⁿ ≥ q → n = ⌈ln(1 − q) / ln(0,95)⌉ → **14 cofres** para 50 % (51,2 %) y **45 cofres** para 90 % (90,1 %)
* f) 1 − (14/20)² = **51 %**

**Interpretación:** 3d6 concentra los resultados en el centro (los extremos son raros); 1d20 da la misma probabilidad a todos los resultados. Para un sistema **predecible** (el jugador puede planificar), conviene sumar varios dados; para **sorpresa**, un solo dado grande.
