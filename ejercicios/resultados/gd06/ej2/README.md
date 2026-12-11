# Resolución — Ejercicio 2: Salto parametrizado en Unity

[Ver consigna](../../../consignas/gd06/ej2.md)

**Guía de implementación (sin código completo, según la metodología del Departamento de Programación):**

1. **Parámetros expuestos**: `alturaSalto`, `tiempoAlApice`, `multiplicadorCaida`, `multiplicadorCorte` (al soltar), `tiempoCoyote`, `tiempoBuffer`, `velocidadHorizontal`
2. **Derivar** gravedad y velocidad inicial en `OnValidate` o al iniciar: `g = 2h / t²`, `v0 = 2h / t`
3. **Gravedad propia**: si usás Rigidbody, desactivá la gravedad del motor y aplicá la tuya en `FixedUpdate` (así controlás subida y caída por separado)
4. **Pseudocódigo de la lógica**:
```
cada frame:
    si se presionó saltar: tiempoDesdePresion = 0 (buffer)
    si está en el piso: tiempoDesdePiso = 0 (coyote)
    sumar delta a ambos temporizadores

    si tiempoDesdePresion <= tiempoBuffer y tiempoDesdePiso <= tiempoCoyote:
        velocidad.y = v0
        consumir ambos temporizadores (para no saltar dos veces)

cada paso de física:
    g_actual = g
    si velocidad.y < 0: g_actual = g * multiplicadorCaida
    si velocidad.y > 0 y no se mantiene saltar: g_actual = g * multiplicadorCorte
    velocidad.y -= g_actual * dt
```
5. **Decisiones a justificar**: ¿Rigidbody o CharacterController? ¿Leer el input en `Update` y aplicar en `FixedUpdate`? (sí: el input se puede perder si se lee solo en `FixedUpdate`) ¿Qué valores iniciales y por qué?
6. **Gimnasio**: plataformas separadas 2, 3, 4 y 5 unidades; alturas de 1 a 4

**Criterios:** el salto cumple la altura y el tiempo configurados (verificalo midiendo); coyote y buffer se pueden activar y desactivar para comparar.

**Ruta sin código:**
* **GDevelop / Construct**: el comportamiento de plataformas ya trae gravedad, salto y velocidad máxima como parámetros. Calculá la gravedad y la velocidad inicial con las fórmulas de la teoría y cargalas. El coyote time y el buffer se arman con eventos y temporizadores ("si dejó el piso hace menos de 0,1 s y presiona saltar → saltar")
* **Unity Visual Scripting**: la misma lógica del pseudocódigo, con nodos (`On Update`, `Timer`, `If`, `Set Velocity`)
