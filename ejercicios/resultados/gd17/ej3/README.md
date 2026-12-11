# Resolución — Ejercicio 3: Reescribir una especificación ambigua

[Ver consigna](../../../consignas/gd17/ej3.md)

**Ejemplo de reescritura:**

**Dash**
* **Objetivo**: esquivar ataques con precisión; refuerza el pilar "el combate premia la lectura del enemigo"
* **Funcionamiento**: al presionar Dash, el personaje se desplaza **4 unidades** en **0,15 s** en la dirección del stick (o hacia donde mira si el stick está neutro)
* **Invulnerabilidad**: desde el frame 1 hasta los **0,12 s** (los últimos 0,03 s son vulnerables)
* **Recarga**: **0,6 s** desde que termina el dash; máximo **2 cargas** que se recuperan de a una
* **Casos límite**: se puede usar en el aire (1 vez hasta tocar el piso); no atraviesa paredes; cancela la recuperación de un ataque pero no la anticipación
* **Feedback**: estela del personaje, sonido corto, indicador de cargas en el HUD; al esquivar un ataque en los últimos 0,1 s, efecto especial ("dash perfecto")
* **Parámetros ajustables**: distancia (3–6), duración (0,1–0,25), invulnerabilidad (0–100 % de la duración), recarga (0,3–1,5), cargas (1–3)
* **Métricas**: % de ataques esquivados con dash, uso por minuto
