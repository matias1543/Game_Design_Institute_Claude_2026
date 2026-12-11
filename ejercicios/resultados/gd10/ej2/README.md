# Resolución — Ejercicio 2: Balance intransitivo

[Ver consigna](../../../consignas/gd10/ej2.md)

**Ejemplo:** caballería > arqueros > lanceros > caballería, y una cuarta unidad **asedio** (gana a estructuras, pierde contra caballería, empata con el resto).

| | Caballería | Arqueros | Lanceros | Asedio |
|---|---|---|---|---|
| **Caballería** | 0 | +1 | −1 | +1 |
| **Arqueros** | −1 | 0 | +1 | 0 |
| **Lanceros** | +1 | −1 | 0 | 0 |
| **Asedio** | −1 | 0 | 0 | 0 |

**Ojo:** en esta tabla la caballería tiene más victorias que el asedio en combate directo. Para que el asedio sea viable, su valor tiene que venir **de otro eje** (estructuras, alcance) o costar menos. La matriz de pagos muestra solo el combate: el balance real incluye costo y función.
