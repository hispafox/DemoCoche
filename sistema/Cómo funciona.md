---
tipo: sistema
---

# Cómo funciona

El sistema es una carpeta de documentos de texto. Obsidian los enseña, y Claude los lee y los escribe siguiendo unas reglas. No hay base de datos. El único programa es el que hace el panel, y solo necesita Python.

## Las carpetas

En corto. Con todo el detalle, en [[Estructura de carpetas]].

| Carpeta | Qué hay |
|---|---|
| `material/` | Los Word y los Excel originales, tal como llegaron. No se tocan |
| `proyectos/` | Una carpeta por proyecto, con todo en Markdown. Es lo que vale |
| `proveedores/` | Una ficha por proveedor, con los proyectos a los que sirve |
| `familias/` | Los proyectos que se parecen y qué comparten |
| `departamentos/` | De qué responde cada uno y qué mira cuando llega un cambio |
| `procesos/` | Cómo se hace cada cosa, paso a paso |
| `plantillas/` | La forma de cada documento nuevo |
| `informes/` y `entregables/` | Los informes semanales y los Word que salen. Se crean con el primero |
| `.claude/` | Las skills y los agentes |
| `sistema/` y `demos/` | Esta documentación y las demos |

## Lo que tiene cada proyecto

| Documento | Para qué |
|---|---|
| La ficha | La entrada: de qué familia es, en qué fase está y sus enlaces |
| Diseño base | Qué es y cómo está hecho |
| Diagramas | Fotos, esquema eléctrico, montaje, estados del programa y gráficos con sus datos |
| Requisitos | Qué tiene que cumplir, y quién lo pidió |
| Ensayos | Si lo cumple |
| Piezas | De qué está hecho, a quién se compra y cuánto tarda |
| Hallazgos | Lo que alguien ha visto al revisar |
| No conformidades | Lo que ha salido mal |
| Cambios de piezas | Los cambios pequeños, pieza a pieza |
| Estado | Lo hecho, lo que falta y lo siguiente |
| Plan | Las entregas y sus fechas |
| Tareas | Lo que hay que hacer, con su departamento |
| Riesgos | Lo que puede salir mal y quién lo vigila |
| Fabricación | Las órdenes, los pasos de montaje y el control final, si se fabrica |
| `cambios/` y `reuniones/` | Las propuestas y las actas |

## Por qué en Markdown

Claude lo lee sin tener que convertirlo, Obsidian enlaza unos documentos con otros y las tablas, las imágenes y los diagramas se ven. Cuando hay que entregar, la skill [[Skills#entregar-word|entregar-word]] saca el Word.

En `material/` sigue el original de cada documento, y el dato `original` de su cabecera dice cuál es.

## Las imágenes

Una imagen dentro de un Word no se puede consultar desde el chat: el conector de Google Drive lee el texto y se salta las imágenes. Por eso cada imagen va con su descripción al lado, en texto.

| Tipo | Cómo está hecho | Para qué vale |
|---|---|---|
| Planos y esquemas | Dibujados con los datos de los documentos, con su versión | Para trabajar, dentro de lo que es un material de formación |
| Diagramas y gráficos | Texto que Obsidian convierte en dibujo. Se corrigen escribiendo | Para entender y para explicar |
| Capturas y fotos de verdad | Las que traiga cada departamento | Para enseñar cómo va quedando |
| Fotos hechas con IA | Inventadas, y lo dicen | Para hacerse una idea. No prueban nada |

## Consultar y cambiar

![Preguntar es una cosa y cambiar es otra](img/preguntar-o-cambiar.svg)

| | Consultar | Cambiar |
|---|---|---|
| Ejemplo | «¿Qué fusible lleva el coche?» | «Quiero otro fusible» |
| Qué pasa | Se contesta, con el documento y la sección | Se escribe una propuesta |
| Quién decide | Nadie, es un dato | Una persona, con su nombre y la fecha |

## El camino de un cambio

![Los cinco pasos de un cambio](img/camino-de-un-cambio.svg)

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

## En qué se apoya Claude

```mermaid
flowchart TD
    P[Lo que pides] --> C[Claude]
    R[CLAUDE.md<br/>las reglas de siempre] --> C
    C --> S[Skills<br/>cómo se hace cada tarea]
    C --> A[Agentes<br/>quién lo mira]
    A --> S
    S <--> V[(Proyectos,<br/>proveedores<br/>y familias)]
    O[Obsidian] --> V
```

Las reglas valen siempre. Una skill se usa cuando la pregunta encaja con su descripción. Un agente es alguien a quien se le encarga un trabajo, y lleva ya cargadas las skills que necesita.
