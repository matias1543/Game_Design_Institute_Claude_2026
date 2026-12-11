# Resolución — Ejercicio 2: Matriz de interacciones

[Ver consigna](../../../consignas/gd09/ej2.md)

**Ejemplo de celdas:** fuego + madera = se quema (se destruye en N segundos, propaga a madera cercana) · agua + electricidad = electrifica el área (daña a todo lo que esté adentro) · hielo + agua = congela la superficie (se puede caminar) · fuego + carne = daño continuo (quemadura).

**Posibles exploits:** fuego propagándose sin límite (limitar alcance y duración) · congelar agua para cruzar cualquier río (limitar a superficies chicas o con duración) · electrificar agua para eliminar enemigos en masa sin riesgo (el jugador también recibe daño si está mojado).

**Comunicación al jugador:** efectos visuales y sonoros consistentes, tutoriales en el entorno, enemigos que demuestran la interacción.
