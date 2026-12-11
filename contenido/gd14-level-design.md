# GD14 — Level Design

> **Departamento:** Game Design · **Profesor responsable:** Profesor de Level Design · **Clases:** 4 · **Correlativas:** GD05, GD07
>
> **Objetivos de aprendizaje**
> * Diseñar espacios que comuniquen, enseñen y generen emociones
> * Usar el proceso profesional: papel → blockout → iteración
> * Controlar flow, pacing y orientación del jugador
> * Usar el entorno para enseñar y contar
>
> **Conocimientos previos:** GD05, GD07

## Clase 1 — Qué hace un level designer

### Definición
* El **level design** es el diseño del **espacio** donde ocurren las mecánicas: su forma, sus desafíos, su ritmo y lo que comunica
* Un nivel es una **experiencia secuenciada**: qué ve, aprende, enfrenta y siente el jugador, y en qué orden

### Objetivos de un nivel
* **Enseñar** o poner a prueba mecánicas
* **Generar emociones** (tensión, calma, asombro)
* **Contar** algo del mundo
* **Ofrecer decisiones** (caminos, estrategias)

### Proceso profesional
1. **Intención**: qué mecánicas, emociones y momentos clave
2. **Diagrama de flujo / beat chart**: lista de momentos ("beats") en orden con su intensidad
3. **Mapa en papel**: forma general, conexiones, ubicación de beats
4. **Blockout / greybox**: el nivel jugable con formas simples, **en el motor**, con las métricas reales
5. **Playtest e iteración**
6. **Arte y polish** (con el equipo de arte), sin romper la jugabilidad

## Clase 2 — Blockout y métricas

### Métricas del personaje
* Antes de construir, medir: altura y ancho del personaje, altura y distancia máxima de salto, velocidad, altura de las coberturas, ancho de pasillos
* Construir un **gimnasio de métricas**: una escena con distancias marcadas (saltos de 2, 3, 4 unidades, alturas, pasillos)
* Todo el nivel se construye **sobre esas métricas**: un salto "casi imposible" a propósito debe estar al límite medido

### Blockout en Unity
* Herramientas: **ProBuilder** (incluido en Unity) para modelar formas básicas dentro del editor; cubos con escala; grilla (*snapping*) activada
* Colores con significado (convención del equipo): gris = piso, rojo = peligro, verde = objetivo, amarillo = interactivo
* Sin detalle visual: si el nivel funciona en gris, va a funcionar con arte. Si no funciona en gris, el arte no lo salva

### Errores frecuentes
* Saltar el blockout y construir con arte final (cada cambio cuesta mucho)
* Ignorar las métricas ("se ve bien" pero no se puede saltar)
* Construir el nivel completo antes de probar la primera sección

## Clase 3 — Flow, pacing y orientación

### Flow espacial
* Cómo **se mueve** el jugador por el espacio. Estructuras:
  * **Lineal**: un camino (control total del ritmo)
  * **Lineal con desvíos**: camino principal + secretos
  * **Hub y radios** (*hub and spoke*): un centro con ramas
  * **Red / abierto**: muchas conexiones (exploración)
  * **Metroidvania**: red con bloqueos que se abren con habilidades (*backtracking* con nuevas capacidades)
* **Loops**: caminos que vuelven a zonas conocidas (atajos en *Dark Souls*): dan sensación de dominio del espacio

### Pacing
* El ritmo de intensidad a lo largo del nivel. Herramientas:
  * **Gráfico de intensidad** (beat chart): combate, exploración, puzzle, narrativa, descanso
  * Alternar **tensión y alivio**
  * **Momentos memorables** en puntos clave (vista panorámica, jefe, revelación)

### Orientación del jugador
* El jugador tiene que saber **dónde está**, **adónde ir** y **qué puede hacer**:
  * **Landmarks**: elementos grandes y únicos visibles desde lejos (una torre, un árbol enorme)
  * **Líneas guía**: caminos, cables, luces, formas que dirigen la mirada
  * **Luz y contraste**: el jugador va hacia la luz
  * **Color** consistente para interactivos (pintura amarilla en escaleras escalables en muchos juegos modernos, aunque es un recurso discutido)
  * **Weenies** (término de Walt Disney): objetos atractivos a lo lejos que invitan a caminar hacia ellos
  * **Respiración** del espacio: espacios abiertos después de pasillos
* **Affordances**: lo que un objeto "comunica" que se puede hacer con él (una cornisa con borde claro "dice" que se puede agarrar). Tienen que ser **consistentes** en todo el juego

## Clase 4 — Enseñar y contar con el espacio

### Tutorialización mediante el entorno
* **Nivel 1-1 de *Super Mario Bros.***: el primer Goomba enseña que los enemigos dañan, el bloque "?" invita a golpearlo, el hongo enseña que se puede crecer, y el espacio está construido para que todo pase **sin texto**
* **Kishōtenketsu** aplicado a niveles (Koichi Hayashida, director de *Super Mario 3D Land*, describió en una entrevista de 2012 un enfoque de 4 pasos inspirado en esa estructura narrativa; luego se popularizó en análisis de otros juegos de Mario):
  1. **Introducción** de un elemento en un contexto seguro
  2. **Desarrollo**: el elemento en una situación más compleja
  3. **Giro** (*twist*): un uso inesperado
  4. **Conclusión**: un desafío final que lo pone a prueba
* **Patrón "seguro → peligroso"**: mostrar la mecánica sin riesgo y después con riesgo

### Environmental storytelling
* Contar la historia con el espacio: objetos, rastros, ubicación, luz
* Ejemplos: escenas armadas en *Fallout* y *BioShock*, la arquitectura de *Dark Souls*, *What Remains of Edith Finch*
* Principio: **mostrar, no decir**; dejar que el jugador **deduzca**

### Distribución de recursos y encuentros
* Ubicar curación, munición y guardado según el pacing
* Encuentros que usan la geometría (GD12)
* **Secretos y recompensas** por explorar

### Rejugabilidad
* Múltiples caminos, objetivos opcionales, contrarreloj, generación procedural de partes del nivel

## Actividades prácticas
* [Ejercicios de GD14](../ejercicios/consignas/gd14/README.md)
* Plantilla: [beat chart de nivel](../plantillas/beat-chart.md)

## Criterios de evaluación
* El nivel respeta las métricas y fue construido con blockout
* Pacing con tensión y alivio, visible en el beat chart
* Orientación clara sin depender de texto
* Enseña mecánicas con el espacio

## Bibliografía
* Totten, C. — *An Architectural Approach to Level Design*
* Rogers, S. — *Level Up!* (capítulos de level design)
* Kremers, R. — *Level Design: Concept, Theory, and Practice*
* Lynch, K. — *La imagen de la ciudad* (orientación y landmarks, desde el urbanismo)
* GDC Vault — *Level Design Workshop* (varias ediciones)
* Unity — [ProBuilder](https://unity.com/features/probuilder)

## Autoevaluación
1. ¿Qué es un blockout y por qué se hace antes del arte?
2. ¿Qué son las métricas del personaje y cómo se usan?
3. Explicá qué enseña el nivel 1-1 de *Super Mario Bros.* sin texto.
4. Nombrá 4 herramientas de orientación del jugador.
5. ¿Qué es una affordance? Dá un ejemplo en un juego.
