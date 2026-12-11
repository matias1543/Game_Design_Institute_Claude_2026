# Resolución — Ejercicio 4: Prototipo de enemigo

[Ver consigna](../../../consignas/gd12/ej4.md)

**Guía de implementación (sin sistema completo):**

1. Estados: `Patrulla`, `Persecución`, `Anticipación`, `Ataque`, `Recuperación`. Para un enemigo, un `enum` + `switch` alcanza; un patrón State con clases es **sobreingeniería** en este caso
2. Parámetros: `tiempoAnticipacion`, `tiempoAtaque`, `tiempoRecuperacion`, `distanciaDeteccion`, `distanciaAtaque`
3. Pseudocódigo:
```
según estado:
  Patrulla:     moverse entre puntos; si ve al jugador → Persecución
  Persecución:  ir hacia el jugador; si distancia < distanciaAtaque → Anticipación
  Anticipación: detenerse, feedback visible (color, pose, sonido);
                al pasar tiempoAnticipacion → Ataque
  Ataque:       activar hitbox durante tiempoAtaque → Recuperación
  Recuperación: vulnerable, sin moverse; al pasar tiempoRecuperacion → Persecución
```
4. Telegrafiado: cambio de color progresivo o una animación simple de "cargar" en primitivas
5. Playtest: medir cuántos golpes recibe el jugador antes de aprender la ventana. Si nunca aprende, el telegrafiado no se lee o la ventana es muy corta

**Ruta sin código:** en GDevelop o Construct, una variable de texto `estado` y un evento por estado con un temporizador; en Unity, **State Graph** de Visual Scripting, que ya es una máquina de estados visual.
