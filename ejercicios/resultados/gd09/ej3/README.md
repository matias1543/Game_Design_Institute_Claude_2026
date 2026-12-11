# Resolución — Ejercicio 3: Sistema de supervivencia

[Ver consigna](../../../consignas/gd09/ej3.md)

**Ejemplo de reglas:**
* Hambre baja 10 por hora; comer sube 30. Bajo 20 → la energía máxima baja a la mitad
* Temperatura baja 5 por hora de noche; fogata +15 por hora. Bajo 30 → pierde vida
* Energía baja con cada acción; dormir la recupera

**Criterio clave:** si la estrategia óptima es una rutina fija (comer cada 3 horas, prender fuego cada noche), el sistema genera **tareas**, no decisiones. Para generar decisiones hacen falta **conflictos** entre necesidades (salir a buscar comida de noche con frío) y **variación** (clima, eventos).
