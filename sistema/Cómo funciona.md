---
tipo: sistema
---

# Cómo funciona

El sistema es una carpeta de documentos de texto. Obsidian los enseña, y Claude los lee y los escribe siguiendo unas reglas. No hay programa que instalar ni base de datos.

## Las carpetas

| Carpeta | Qué hay |
|---|---|
| `material/` | Los Word y el Excel originales, tal como llegaron. No se tocan |
| `proyectos/` | Una carpeta por proyecto, con todo en Markdown. Es lo que vale |
| `proyectos/…/cambios/` | Las propuestas, una por documento |
| `departamentos/` | De qué responde cada uno y qué mira cuando llega un cambio |
| `plantillas/` | La forma de una propuesta, un proyecto, un documento y una lista de tareas |
| `entregables/` | Los Word que salen para entregar. Se crea con el primero |
| `.claude/` | Las skills y los agentes |
| `sistema/` | Esta documentación |

## Por qué en Markdown

Claude lo lee sin tener que convertirlo, Obsidian enlaza unos documentos con otros y las tablas, las imágenes y los diagramas se ven. Cuando hay que entregar, la skill [[Skills#entregar-word|entregar-word]] saca el Word.

En `material/` sigue el original de cada documento, y el dato `original` de su cabecera dice cuál es.

## Consultar y cambiar

| | Consultar | Cambiar |
|---|---|---|
| Ejemplo | «¿Qué fusible lleva el coche?» | «Quiero otro fusible» |
| Qué pasa | Se contesta, con el documento y la sección | Se escribe una propuesta |
| Quién decide | Nadie, es un dato | Una persona, con su nombre y la fecha |

## El camino de un cambio

```mermaid
stateDiagram-v2
    [*] --> propuesta: proponer-cambio
    propuesta --> revisada: revisar-propuestas
    revisada --> aprobada: lo decide una persona
    revisada --> rechazada: lo decide una persona
    aprobada --> aplicada: aplicar-cambio
    aplicada --> [*]
    rechazada --> [*]
```

El estado está en la cabecera de cada propuesta, y en [[Inicio]] se ven las que están por decidir.

## Los tres sitios donde se apoya

```mermaid
flowchart TD
    R[CLAUDE.md<br/>las reglas de siempre] --> C[Claude]
    S[Skills<br/>cómo se hace cada tarea] --> C
    A[Agentes<br/>los cinco departamentos] --> C
    C <--> P[(proyectos)]
    O[Obsidian] --> P
```
