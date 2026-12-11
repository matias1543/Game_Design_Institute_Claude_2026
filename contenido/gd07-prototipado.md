# GD07 — Prototipado

> **Departamento:** Game Design · **Profesor responsable:** Profesor de Prototipado y Playtesting · **Clases:** 3 · **Correlativas:** GD05
>
> **Objetivos de aprendizaje**
> * Prototipar para **responder preguntas**, no para construir el juego
> * Elegir la fidelidad y la herramienta adecuadas para cada pregunta
> * Prototipar en papel y en Unity con rapidez
> * Decidir qué hacer con un prototipo: seguir, cambiar o descartar
>
> **Conocimientos previos:** GD05

## Clase 1 — Prototipar para aprender

### Definición
* Un **prototipo** es una versión mínima y descartable de una idea, construida para **responder una pregunta** concreta de diseño

### La pregunta del prototipo
* Todo prototipo empieza con una pregunta. Ejemplos:
  * "¿Es divertido empujar enemigos contra obstáculos?"
  * "¿Los jugadores entienden que el color indica el elemento?"
  * "¿Un turno de 30 segundos genera tensión o frustración?"
* Malas preguntas: "¿Funciona el juego?" (demasiado amplia), "¿Le gusta a la gente?" (no dice qué cambiar)
* Al terminar, el prototipo debe dar una **respuesta** (sí / no / depende de X) y una **decisión**

### Tipos de prototipo
| Tipo | Para qué | Ejemplo |
|---|---|---|
| **Papel / físico** | Reglas, sistemas, economía, turnos, decisiones | Cartas y dados para probar un sistema de combate |
| **Digital de mecánica** | Game feel, tiempo real, física | Cubo que salta en un plano |
| **Greybox de nivel** | Espacio, navegación, encuentros | Nivel con bloques grises |
| **Prototipo visual / de arte** | Legibilidad, estilo | Mockup de pantalla |
| **Prototipo de UX** | Flujos de menús, HUD | Wireframes navegables |
| **Vertical slice** | Calidad final de una porción (no es un prototipo descartable) | Un nivel terminado |

### Fidelidad
* **Baja fidelidad**: rápida, barata, fácil de cambiar. Ideal para empezar
* **Alta fidelidad**: más cara, necesaria para preguntas de game feel o legibilidad final
* Regla: usar **la menor fidelidad que responda la pregunta**

## Clase 2 — Prototipo en papel

* Por qué en papel, aunque el juego sea digital:
  * Se cambian las reglas **en segundos**
  * Obliga a que las reglas sean **explícitas** (no hay código que las esconda)
  * Permite probar sistemas (economía, cartas, combate por turnos) **antes** de programarlos
* Materiales: cartas en blanco, dados, fichas, papel cuadriculado, hojas de registro
* El diseñador puede hacer de **"motor del juego"** (*Wizard of Oz*): calcula lo que haría el programa
* Limitaciones: no sirve para tiempo real ni game feel; los números grandes se vuelven tediosos (simplificarlos)
* **Fullerton** propone un proceso iterativo: idea → prototipo físico → playtest → revisión → prototipo digital

## Clase 3 — Prototipo digital en Unity

**Nota del Departamento de Programación:** en este curso no se entregan sistemas completos. Cada estudiante implementa su prototipo; la guía indica **qué** construir, **por qué** y qué **decisiones** tomar. Si no programás, seguí los mismos pasos con **Unity Visual Scripting**, **GDevelop** o **Construct** (ver [prototipar con o sin programación](plan-de-estudios.md#prototipar-con-o-sin-programación)).

### Principios para prototipar rápido
* **Código descartable**: en un prototipo, la velocidad importa más que la arquitectura. No aplicar patrones "por las dudas" (si venís de la programación, este es el error más común)
* **Primitivas** (cubos, cápsulas) y colores planos. Sin arte
* **Exponer los parámetros** para ajustar sin recompilar (campos serializados, un ScriptableObject de configuración)
* **Un prototipo, una pregunta**: si aparecen otras preguntas, anotarlas para otro prototipo
* **Timebox**: decidir de antemano cuánto tiempo se invierte (1 tarde, 2 días)

### Esqueleto de proceso (sin código completo)
1. **Escena vacía** con plano, cámara y luz
2. **Personaje**: cápsula con el componente que mueva al personaje (CharacterController o Rigidbody, según la pregunta: ¿necesitás física o control directo?)
3. **Input mínimo**: solo los verbos que la pregunta necesita
4. **Mecánica en prueba**, con sus parámetros expuestos
5. **Una situación de prueba**: el obstáculo, enemigo o puzzle que pone a prueba la mecánica
6. **Una métrica simple** si sirve: contar intentos, tiempo, errores (`Debug.Log` o un texto en pantalla)
7. **Playtest** con 3 a 5 personas (GD16)

**Pseudocódigo de ejemplo** (prototipo de "empujar enemigos"):
```
al presionar Empujar:
    buscar enemigos dentro de un cono frente al jugador
    para cada enemigo:
        aplicar un impulso en la dirección jugador → enemigo (fuerza configurable)
al chocar un enemigo empujado contra un obstáculo:
    si su velocidad > umbral configurable:
        el enemigo recibe daño
        (feedback: sacudida de cámara breve)
```
* Decisiones que el estudiante debe tomar y justificar: ¿cono o radio? ¿el empuje usa física (Rigidbody) o desplazamiento controlado? ¿cómo sabe el jugador que el choque hizo daño?

### Herramientas alternativas
* **Unity** (con C# o Visual Scripting), **GDevelop** y **Construct** (sin código), **Godot**, **PICO-8** (prototipos muy rápidos con limitaciones fuertes), **Twine** (narrativa), **Figma** (UX), **planillas** (sistemas y economía)

### ¿Qué hacer después de un prototipo?
* **Seguir**: la respuesta es sí y genera nuevas preguntas → siguiente prototipo
* **Cambiar**: la idea tiene algo, pero no así → modificar una variable y repetir
* **Descartar**: no funciona → **documentar por qué** y archivar (puede servir más adelante)
* **Matar ideas** es parte del trabajo. Un prototipo descartado a tiempo ahorra meses

### Errores frecuentes
* Prototipar sin pregunta
* Pulir el prototipo (arte, menús) antes de validar la idea
* Reutilizar el código del prototipo como base del juego sin revisarlo
* Probarlo solo uno mismo
* No decidir nada al terminar

## Actividades prácticas
* [Ejercicios de GD07](../ejercicios/consignas/gd07/README.md)
* Plantilla: [ficha de prototipo](../plantillas/ficha-prototipo.md)

## Criterios de evaluación
* La pregunta es concreta y el prototipo la responde
* La fidelidad es adecuada a la pregunta
* Se tomó una decisión documentada (seguir, cambiar, descartar)
* El tiempo invertido es proporcional

## Bibliografía
* Fullerton, T. — *Game Design Workshop* (capítulos de prototipado y playtesting)
* Gray, K., Gabler, K., Shodhan, S. y Kucic, M. — *How to Prototype a Game in Under 7 Days* (artículo en Game Developer, 2005, del equipo de *Tower of Goo*)
* Schell, J. — *The Art of Game Design* (capítulo sobre prototipado)
* Documentación de Unity: [Unity Learn](https://learn.unity.com/)

## Autoevaluación
1. ¿Por qué todo prototipo necesita una pregunta?
2. Dá un ejemplo de pregunta que se responda mejor en papel y otra que necesite Unity.
3. ¿Qué significa "usar la menor fidelidad que responda la pregunta"?
4. ¿Por qué un desarrollador experimentado puede prototipar más lento que un principiante?
5. ¿Qué tres decisiones se pueden tomar al terminar un prototipo?
