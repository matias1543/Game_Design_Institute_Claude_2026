# GD17 — Documentación de diseño

> **Departamento:** Game Design · **Profesor responsable:** Profesor de Fundamentos del Game Design · **Clases:** 2 · **Correlativas:** GD05
>
> **Objetivos de aprendizaje**
> * Escribir documentación que el equipo realmente use
> * Elegir el formato adecuado según el objetivo y la audiencia
> * Especificar mecánicas y sistemas de forma implementable
> * Mantener la documentación viva durante el proyecto
>
> **Conocimientos previos:** GD05

## Clase 1 — Para qué y para quién

### Qué problema resuelve
* La documentación alinea a un equipo: todos entienden **qué** se construye y **por qué**
* También sirve al diseñador para **pensar**: escribir obliga a precisar

### El GDD tradicional y sus problemas
* El **Game Design Document (GDD)** clásico era un documento enorme escrito al inicio
* Problemas: nadie lo lee, queda desactualizado en semanas, describe ideas que el prototipado después cambia
* Hoy se prefieren documentos **cortos, vivos y modulares**

### Tipos de documentos
| Documento | Para qué | Extensión |
|---|---|---|
| **Concepto / one-page** | Comunicar la idea en 1 minuto | 1 página |
| **Pitch** | Convencer (publisher, equipo, inversor) | 10–15 diapositivas |
| **GDD vivo (wiki)** | Fuente de verdad del diseño | Modular, por sistema |
| **Especificación de feature** | Que programación y arte puedan implementar una mecánica | 1–5 páginas por feature |
| **Diagramas** | Loops, flujos, máquinas de estado, economía | Visual |
| **Planillas** | Datos y balance | Tablas |
| **Beat chart / mapa de nivel** | Diseño de niveles | Visual + tabla |

* El **one-page** (concepto popularizado por Stone Librande) resume en una sola página visual lo esencial de un sistema o del juego

## Clase 2 — Escribir una especificación

### Estructura de una especificación de mecánica
1. **Resumen**: qué es en una oración
2. **Objetivo de diseño**: qué experiencia busca y qué pilar refuerza
3. **Descripción del funcionamiento**: reglas, estados, condiciones
4. **Parámetros** con valores iniciales y rango (para ajustar)
5. **Interacciones** con otros sistemas
6. **Casos límite** (*edge cases*): qué pasa si...
7. **Feedback**: visual, sonoro, UI
8. **Requisitos de arte, animación y sonido**
9. **Métricas** para evaluar si funciona
10. **Preguntas abiertas**
11. **Historial de cambios**

* Plantilla: [especificación de mecánica](../plantillas/especificacion-mecanica.md)

### Buenas prácticas
* **Escribir para el lector**: el programador necesita reglas y casos límite; el artista, referencias y estados
* **Imágenes y diagramas** antes que párrafos
* **Precisión**: "el personaje salta 3 unidades en 0,4 s", no "el personaje salta bastante alto"
* **Separar el qué del cómo**: el diseñador define el comportamiento; el programador decide la implementación (con diálogo)
* **Una fuente de verdad**: si los valores están en la planilla, el documento enlaza a la planilla
* **Versionar** y fechar

### Según tu experiencia previa
* Si venís de la programación, la experiencia con historias de usuario, criterios de aceptación y documentación técnica es una **ventaja**. Si venís del arte o la música, tu ventaja es **comunicar visualmente** (diagramas, mockups, referencias). En ambos casos, la diferencia es que la especificación de juego también tiene que transmitir la **intención de experiencia**, no solo el comportamiento

### Errores frecuentes
* Documentos enormes escritos antes de prototipar
* Prosa ambigua sin números
* Documentación desactualizada que contradice al juego
* Escribir sin preguntar qué necesita el equipo

## Actividades prácticas
* [Ejercicios de GD17](../ejercicios/consignas/gd17/README.md)
* Plantillas: [one-page](../plantillas/one-page.md) · [GDD vivo](../plantillas/gdd.md) · [especificación de mecánica](../plantillas/especificacion-mecanica.md)

## Criterios de evaluación
* Documento adecuado al objetivo y al lector
* Precisión (valores, reglas, casos límite)
* Conexión explícita con la experiencia y los pilares
* Brevedad y claridad

## Bibliografía
* Librande, S. — *One-Page Designs* (GDC 2010)
* Fullerton, T. — *Game Design Workshop* (capítulo de documentación)
* Rogers, S. — *Level Up!* (capítulos sobre documentos de diseño)
* Bates, B. — *Game Design* (capítulo sobre el documento de diseño)

## Autoevaluación
1. ¿Por qué el GDD tradicional cayó en desuso?
2. ¿Qué secciones tiene una especificación de mecánica?
3. Reescribí con precisión: "El enemigo ataca seguido y hace bastante daño".
4. ¿Qué es un one-page y para qué sirve?
5. ¿Qué parte de tu experiencia previa (programación, arte, música, escritura u otra) te sirve para documentar y qué parte no alcanza?
