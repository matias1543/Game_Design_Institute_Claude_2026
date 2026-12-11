# GD06 — Game Feel

> **Departamento:** Game Design · **Profesor responsable:** Profesor de Diseño de Mecánicas (con participación del Departamento de Programación) · **Clases:** 3 · **Correlativas:** GD05
>
> **Objetivos de aprendizaje**
> * Entender qué es el game feel y de qué depende
> * Diseñar controles responsivos con técnicas de la industria
> * Usar feedback audiovisual ("juice") con criterio
> * Ajustar parámetros con método, no a ojo
>
> **Conocimientos previos:** GD05

## Clase 1 — Qué es el game feel

### Definición
* Steve Swink (*Game Feel*, 2008) lo define como el **control en tiempo real de objetos virtuales en un espacio simulado, con interacciones enfatizadas por el polish**
* Es la sensación de **control y respuesta**: por qué saltar en *Celeste* "se siente bien" y en otro juego se siente "flotante" o "pesado"

### Componentes (Swink)
| Componente | Qué es | Ejemplo |
|---|---|---|
| **Input** | El dispositivo y cómo se lee | Botón digital vs. stick analógico |
| **Response** | Cómo el juego traduce el input en movimiento | Aceleración, velocidad máxima, gravedad |
| **Context** | El espacio donde ocurre el movimiento | Plataformas, distancias, obstáculos |
| **Polish** | Efectos que enfatizan la interacción | Partículas, sonido, animación, cámara |
| **Metaphor** | Lo que el objeto representa | Un auto debería sentirse pesado; un hada, liviana |
| **Rules** | Reglas de alto nivel que dan significado | Daño por caída, objetivos |

### Qué problema resuelve
* Un juego con mecánicas sólidas pero controles malos **se abandona en los primeros minutos**
* El game feel es lo primero que el jugador percibe y lo que más tiempo experimenta

## Clase 2 — Técnicas de control responsivo

### Movimiento
* **Aceleración y desaceleración**: cuánto tarda en llegar a la velocidad máxima y en frenar
  * Muy rápidas → preciso pero "sin peso"
  * Muy lentas → pesado, "patina"
* **Control en el aire**: cuánto se puede cambiar de dirección saltando
* **Salto**:
  * **Altura variable**: soltar el botón antes corta el salto (más control)
  * **Gravedad asimétrica**: caer más rápido que subir da sensación de peso y precisión
  * **Velocidad terminal**: límite de velocidad de caída
  * **Apex**: en el punto más alto, reducir la gravedad un instante da control fino

### Técnicas de "perdón" (forgiveness)
* **Coyote time**: permitir saltar unos milisegundos (unos 0,05–0,15 s) **después** de salir de una plataforma
* **Input buffering**: si el jugador aprieta saltar un instante **antes** de tocar el piso, el salto se ejecuta al aterrizar
* **Corner correction**: si el jugador choca por muy poco con una esquina al saltar, se lo desplaza unos píxeles para que pase
* **Hitboxes generosas** para el jugador y para los objetos que recoge; **estrictas** (o justas) para lo que lo daña
* *Celeste* es un ejemplo documentado por sus desarrolladores de muchas de estas técnicas
* **Principio**: el juego debe hacer lo que el jugador **quiso** hacer, no solo lo que apretó

### Latencia
* El tiempo entre el input y la respuesta visible. Cuanto menor, mejor
* Fuentes: el motor, el renderizado, la pantalla, y **las animaciones** (una anticipación larga antes de un salto se siente como lag)
* **Para el diseño**: en acciones del jugador, la respuesta tiene que empezar en el **primer frame** posible; la anticipación puede ser muy corta o simulada

## Clase 3 — Juice y ajuste

### Juice
* Feedback audiovisual que exagera las acciones (charla *Juice it or lose it* de Martin Jonasson y Petri Purho; charla *The art of screenshake* de Jan Willem Nijman, Vlambeer)
* Técnicas:
  * **Screen shake** (sacudida de cámara) proporcional al impacto
  * **Hit stop / hit pause**: congelar el juego unos milisegundos en el impacto
  * **Squash & stretch** de los sprites
  * **Partículas** (polvo, chispas)
  * **Flash** al recibir daño
  * **Sonido** con capas y variaciones (ver la carrera de Game Audio)
  * **Retroceso** (knockback)
  * **Cámara** que anticipa la dirección de movimiento
* **Con criterio**:
  * Juice **comunica**: si todo tiembla, nada destaca
  * Opciones de **accesibilidad**: reducir sacudidas y destellos (mareo, fotosensibilidad)
  * El juice no arregla una mecánica aburrida

### Ajuste de parámetros (tuning)
* El game feel se ajusta con **números**: velocidad, aceleración, gravedad, tiempos
* Método:
  1. **Exponer** todos los parámetros (en Unity: campos serializados o ScriptableObjects editables en Play Mode)
  2. Empezar desde **referencias**: medir otro juego (cuántos tiles salta, cuánto tarda)
  3. Cambiar **un parámetro a la vez**
  4. Probar con un **nivel de prueba** específico (gimnasio de movimiento: distancias, alturas, pasillos)
  5. **Registrar** los valores y por qué se eligieron
  6. Probar con **otras personas**

### Diseñar desde el salto (ejemplo)
* En lugar de "gravedad" y "fuerza de salto", diseñar con **altura máxima** y **tiempo hasta el ápice**, y derivar los valores físicos:
  * gravedad = 2 · altura / tiempo²
  * velocidad inicial = 2 · altura / tiempo
* Así el diseñador ajusta en unidades que entiende ("salta 3 tiles en 0,4 segundos")

### Errores frecuentes
* Ajustar a ojo, cambiando 5 parámetros a la vez
* Física "realista" que se siente mal
* Animaciones que retrasan el input
* Juice excesivo que tapa la información

## Actividades prácticas
* [Ejercicios de GD06](../ejercicios/consignas/gd06/README.md)

## Criterios de evaluación
* El movimiento es responsivo y coherente con la metáfora del personaje
* Las técnicas de perdón están implementadas y justificadas
* El ajuste está documentado con valores y razones
* El juice comunica y tiene opciones de reducción

## Bibliografía
* Swink, S. — *Game Feel: A Game Designer's Guide to Virtual Sensation*
* Jonasson, M. y Purho, P. — *Juice it or lose it* (charla, 2012)
* Nijman, J. W. — *The art of screenshake* (charla, 2013)
* Pittman, K. — *Math for Game Programmers: Building a Better Jump* (GDC, charla sobre salto parametrizado)
* Thorson, M. — material sobre las técnicas de control de *Celeste* (hilos y charlas públicas)

## Autoevaluación
1. ¿Qué componentes del game feel define Swink?
2. ¿Qué es el coyote time y qué problema resuelve?
3. ¿Por qué una animación de anticipación larga puede arruinar el control?
4. ¿Cuándo el juice se vuelve un problema?
5. Calculá la gravedad y la velocidad inicial para un salto de 3 unidades de alto que llega al ápice en 0,4 s.
