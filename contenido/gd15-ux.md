# GD15 — UX, onboarding y accesibilidad

> **Departamento:** Game Design · **Profesor responsable:** Profesor de UX/UI · **Clases:** 3 · **Correlativas:** GD03, GD14
>
> **Objetivos de aprendizaje**
> * Pensar la experiencia de usuario desde la perspectiva del jugador
> * Diseñar el onboarding y los tutoriales
> * Organizar la información y el feedback
> * Incorporar la accesibilidad desde el diseño
>
> **Conocimientos previos:** GD03, GD14

## Clase 1 — UX en juegos

### Definición
* La **UX** (experiencia de usuario) en juegos busca que la **fricción** que siente el jugador sea solo la **deseada** (el desafío), y no la accidental (no entender un menú, no saber qué hace un botón)
* Celia Hodent la divide en **usabilidad** (que se pueda usar sin confusión) y **engageability** (que motive a seguir jugando)

### Usabilidad: principios
* **Señales y feedback**: cada acción tiene respuesta clara
* **Claridad**: la información importante se destaca
* **Forma sigue a la función**: la apariencia comunica el uso
* **Consistencia**: mismas reglas y convenciones en todo el juego
* **Mínima carga de trabajo**: no pedir más pasos ni memoria de los necesarios
* **Prevención y recuperación de errores**: confirmación en acciones irreversibles, deshacer
* **Flexibilidad**: remapeo de controles, opciones

### Interfaces diegéticas y no diegéticas
| Tipo | Existe en el mundo | Lo ve el personaje | Ejemplo |
|---|---|---|---|
| **No diegética** | No | No | Barra de vida clásica |
| **Diegética** | Sí | Sí | La vida en la espalda de *Dead Space* |
| **Espacial** | En el espacio 3D | No | Contorno de objetos interactivos |
| **Meta** | No | Representa algo del personaje | Sangre en los bordes de la pantalla |

* Lo diegético da inmersión, pero puede **perder claridad**: elegir según la experiencia

## Clase 2 — Onboarding y tutoriales

### Onboarding
* El proceso por el cual el jugador aprende a jugar y decide seguir jugando. Los primeros minutos definen si el jugador sigue
* Principios:
  * **Aprender haciendo**, no leyendo
  * **Una cosa a la vez**, en contexto (cuando se necesita)
  * **Repetir** para fijar
  * **Dejar saltar** el tutorial a quien ya sabe
  * **No interrumpir** el flow con ventanas de texto largas
  * **Recordatorios** contextuales (si el jugador no usó una habilidad en mucho tiempo)

### Tipos de tutoriales
* **Integrado en el nivel** (GD14): el espacio enseña
* **Contextual**: un aviso aparece cuando es relevante
* **Separado**: nivel de práctica (útil en juegos complejos, como los de pelea)
* **Por el ejemplo**: el jugador ve a un NPC o a una demostración

## Clase 3 — Información, feedback y accesibilidad

### Jerarquía de información
* Qué necesita saber el jugador **siempre**, **a veces** y **solo si lo busca**
* HUD mínimo durante la acción; detalle en menús
* Íconos con forma clara + color + texto cuando hace falta

### Feedback
* Cada acción importante tiene feedback **visual**, **sonoro** y a veces **háptico**
* Diferenciar feedback de **éxito**, **error**, **peligro**, **recompensa**
* El feedback tiene que ser **proporcional**

### Accesibilidad
* La accesibilidad permite que más personas jueguen. Es parte del diseño, no un agregado al final
* Recursos de referencia:
  * [Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/): niveles básico, intermedio y avanzado
  * [Xbox Accessibility Guidelines](https://learn.microsoft.com/en-us/gaming/accessibility/guidelines)
  * [AbleGamers](https://ablegamers.org/)
* Áreas:
  * **Motriz**: remapeo, mantener vs. presionar, ajuste de tiempos, asistencia de puntería
  * **Visual**: tamaño de texto, contraste, modos para daltonismo, no depender solo del color
  * **Auditiva**: subtítulos, closed captions, indicadores visuales de sonido
  * **Cognitiva**: recordatorios de objetivos, ritmo ajustable, instrucciones claras
* Ejemplos para estudiar: *The Last of Us Part II* (más de 60 opciones de accesibilidad), modo asistencia de *Celeste*, *Forza Horizon 5* (lenguaje de señas en cinemáticas)

### Errores frecuentes
* Tutoriales de texto al principio que explican todo
* HUD sobrecargado
* Información solo por color o solo por sonido
* Dejar la accesibilidad para el final (muchas cosas ya no se pueden cambiar)

## Actividades prácticas
* [Ejercicios de GD15](../ejercicios/consignas/gd15/README.md)

## Criterios de evaluación
* Evaluación desde el jugador, no desde la estética
* Onboarding que enseña haciendo y en contexto
* Jerarquía de información justificada
* Accesibilidad considerada en las cuatro áreas

## Bibliografía
* Hodent, C. — *The Gamer's Brain*
* Krug, S. — *No me hagas pensar* (usabilidad general)
* Norman, D. — *La psicología de los objetos cotidianos* (affordances, feedback)
* [Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/)
* [Game UI Database](https://www.gameuidatabase.com/)

## Autoevaluación
1. ¿Qué diferencia hay entre fricción deseada y accidental?
2. Clasificá 3 elementos de interfaz de un juego que conozcas (diegético, no diegético, espacial, meta).
3. ¿Qué principios debe seguir un buen onboarding?
4. Nombrá una medida de accesibilidad para cada una de las cuatro áreas.
5. ¿Por qué la accesibilidad no puede dejarse para el final?
