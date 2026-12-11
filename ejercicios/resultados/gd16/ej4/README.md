# Resolución — Ejercicio 4: Telemetría básica

[Ver consigna](../../../consignas/gd16/ej4.md)

**Guía de implementación (sin sistema completo):**
1. Definir los **eventos** antes de programar: `muerte(posicion, causa, tiempo)`, `seccion_completada(id, tiempo)`, `opcion_elegida(id, opcion)`
2. Una clase estática o un componente que acumule eventos en una lista y la escriba en un archivo al salir (`Application.persistentDataPath`)
3. Formato CSV: `sesion,evento,tiempo,x,y,detalle`
4. Mapa de calor: leer los CSV de todas las sesiones y graficar las posiciones de muerte sobre una captura del nivel (Python con matplotlib, o una planilla con gráfico de dispersión)

**Pseudocódigo:**
```
al morir el jugador:
    Telemetria.Registrar("muerte", tiempoDeJuego, posicion, causa)
al salir del juego:
    Telemetria.GuardarCSV()
```
**Privacidad:** informar al participante qué se registra; no guardar datos personales.

**Conclusión esperada:** los datos muestran **dónde** se muere; las observaciones explican **por qué**.

**Ruta sin código:** planilla con columnas `sesión, evento, tiempo, x, y, detalle` que completa un observador; el mapa de calor se arma con un gráfico de dispersión de la planilla sobre una captura del nivel.
