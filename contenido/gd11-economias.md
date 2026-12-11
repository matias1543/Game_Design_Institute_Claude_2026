# GD11 — Economías de videojuegos

> **Departamento:** Game Design · **Profesor responsable:** Profesor de Diseño de Sistemas · **Clases:** 2 · **Correlativas:** GD10
>
> **Objetivos de aprendizaje**
> * Diseñar economías internas con fuentes y sumideros equilibrados
> * Detectar y prevenir inflación y exploits
> * Entender la relación entre economía y monetización, con criterio ético
>
> **Conocimientos previos:** GD10

## Clase 1 — Economías internas

### Definición
* La **economía** de un juego es el sistema de recursos que se generan, intercambian, transforman y consumen
* Puede ser **cerrada** (un jugador, sin comercio) o **abierta** (entre jugadores, con mercados)

### Elementos
* **Monedas**: una o varias (oro, gemas, fragmentos)
* **Bienes**: lo que se compra o fabrica
* **Precios**: fijos (tienda) o dinámicos (oferta y demanda, subastas)
* **Fuentes y sumideros** (GD09)
* **Tiempo** como recurso: muchas economías convierten tiempo de juego en recursos

### Equilibrio entre fuentes y sumideros
* Si entra más de lo que sale → **inflación**: los recursos pierden valor, los precios suben (en economías entre jugadores) o el jugador puede comprar todo y las decisiones desaparecen
* Si sale más de lo que entra → **deflación / escasez**: frustración, sensación de "grind"
* **Sumideros comunes**: reparaciones, consumibles, impuestos, costos de viaje, mejoras con costo creciente, cosméticos, apuestas internas, durabilidad
* En juegos de un jugador, el problema típico es que **a mitad del juego sobra el dinero**: diseñar sumideros que escalen (mejoras caras, objetos de lujo opcionales)

### Crafteo
* Sistema de conversores: recetas, materiales, rareza
* Preguntas de diseño: ¿el crafteo agrega decisiones o solo pasos? ¿los materiales tienen usos que compiten entre sí (decisión) o cada uno sirve para una sola cosa?

### Economías entre jugadores
* Mercados, comercio, subastas (*EVE Online*, *World of Warcraft*, *Path of Exile*)
* Problemas: inflación, *gold farming*, bots, duplicación de objetos por bugs
* Algunos juegos contrataron economistas para estudiar sus economías (CCP Games contrató a un economista para *EVE Online*, Eyjólfur Guðmundsson)

## Clase 2 — Economía y monetización

### Monedas blandas y duras
* **Moneda blanda (soft currency)**: se gana jugando (oro)
* **Moneda dura (hard currency)**: se compra con dinero real (gemas) o se gana muy lentamente
* La conversión entre ambas y entre la moneda dura y el dinero real es una decisión de diseño **con impacto ético**

### Modelos de negocio y su impacto en el diseño
| Modelo | Cómo influye en el diseño |
|---|---|
| **Premium** (pago único) | El diseño busca la mejor experiencia; la economía es solo de juego |
| **Premium + DLC / expansiones** | Contenido adicional que debe sentirse como valor agregado |
| **Free-to-play** | La economía interactúa con la tienda; riesgo de diseñar fricción para vender soluciones |
| **Suscripción** | Retención a largo plazo; contenido continuo |
| **Pase de batalla** | Progresión con temporadas; puede generar FOMO |
| **Publicidad** | Recompensas por ver anuncios; afecta el ritmo |

### Principios éticos de la academia
* **Transparencia**: precios reales visibles, probabilidades publicadas
* **No vender la eliminación de fricción creada a propósito**
* **Pay-to-win**: si el dinero compra ventaja competitiva, el juego competitivo pierde sentido
* **Cuidado con menores** y con personas vulnerables
* Cumplir la **regulación vigente** de cada mercado (cambia con frecuencia: consultarla siempre)
* La monetización se estudia en profundidad en el Departamento de Negocios e Industria

### Errores frecuentes
* No medir cuánto dinero gana el jugador por hora en cada etapa
* Sumideros que el jugador no ve como valiosos
* Una única moneda que sirve para todo (las decisiones desaparecen)
* Diseñar la economía al final del proyecto

## Actividades prácticas
* [Ejercicios de GD11](../ejercicios/consignas/gd11/README.md)

## Criterios de evaluación
* Fuentes y sumideros modelados y medidos en el tiempo
* Inflación anticipada y mitigada
* Postura ética explícita sobre monetización

## Bibliografía
* Schreiber, I. y Romero, B. — *Game Balance* (capítulos de economía)
* Castronova, E. — *Synthetic Worlds: The Business and Culture of Online Games*
* Lehdonvirta, V. y Castronova, E. — *Virtual Economies: Design and Analysis*
* Fields, T. — *Mobile & Social Game Design: Monetization Methods and Mechanics*

## Autoevaluación
1. ¿Qué pasa en una economía con más fuentes que sumideros?
2. Nombrá 5 sumideros posibles en un RPG de un jugador.
3. ¿Qué diferencia hay entre moneda blanda y dura?
4. ¿Por qué el pay-to-win afecta al diseño competitivo?
5. ¿Qué pregunta te harías antes de agregar un sistema de crafteo?
