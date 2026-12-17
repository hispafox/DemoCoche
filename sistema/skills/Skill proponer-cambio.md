---
tipo: skill
skill: proponer-cambio
grupo: Cambiar
---

# Skill proponer-cambio

Escribe una idea aparte, sin tocar el documento que vale.

| | |
|---|---|
| Cuándo entra | Cuando alguien quiera cambiar, añadir o quitar algo de un producto, o diga que se le ha ocurrido una mejora. |
| Qué lee | Los documentos afectados y `cambios/` |
| Qué escribe | Una propuesta en `cambios/` |
| Quién la lleva cargada | Ningún agente. La usa Claude en la conversación |
| En qué procesos está | [[Cambiar un producto]] |
| Qué viene después | [[Skill revisar-propuestas\|revisar-propuestas]] |

## Cómo trabaja

```mermaid
flowchart LR
    P0["1. Pregunta lo que falte"] --> P1["2. Mira si ya existe"] --> P2["3. Busca qué cambiaría"] --> P3["4. Escribe la propuesta"]
```

## Cómo se pide

```
Quiero proponer que el coche lleve una luz de marcha atrás. Soy de Calidad.
```

## Qué tiene que salir

- Pregunta el motivo.
- Un documento nuevo, con `estado: propuesta`.
- Los diseños, como estaban.

## Con qué probarla

Cualquier proyecto. Para ver que encuentra las repetidas, propón la música de la tostadora, que ya está.

Demos: [[Demo 12 Escribir una propuesta]], [[Demo 63 Un cambio de principio a fin]], [[Demo 64 De la reunión a los documentos]] y [[Demo 65 Del proveedor a la solución]].

## Si no sale bien

Si cambia el diseño directamente, deshazlo y revisa la regla de `CLAUDE.md` sobre los cambios.

## Lo que lee Claude

Este es el texto de `.claude/skills/proponer-cambio/SKILL.md`, que Obsidian no enseña porque la carpeta empieza por punto. Si cambias algo, cámbialo allí.

> Escribe una propuesta de cambio de un proyecto, aparte de los documentos que valen. Úsala cuando alguien quiera cambiar, añadir o quitar algo de un producto, o diga que se le ha ocurrido una mejora.

Recoge la idea con las palabras de quien la tiene, sin juzgarla. De revisarla se encarga `revisar-propuestas`.

### Pasos

1. Averigua el proyecto, quién lo propone y por qué. Pregunta solo lo que falte, y todo de una vez.
2. Busca en `cambios/` si ya hay una propuesta igual. Si la hay, enséñala y pregunta si se añade ahí. Si ya estaba revisada, cambia el título de esa parte a `## Revisión anterior`, pon `estado: propuesta` y di que hay que volver a revisarla.
3. Busca qué documento y qué sección habría que cambiar.
4. Crea `cambios/<código> <título>.md` desde `plantillas/Propuesta de cambio.md`, con `estado: propuesta` y la fecha de hoy.
5. Enseña la propuesta y di qué queda por mirar y a quién le toca.

### Reglas

- Los documentos del proyecto no se tocan.
- Lo que la persona no ha mirado va en «Lo que no hemos mirado», con su departamento.
- `decide` y `fecha_decision` se dejan vacíos.
- Si lo que quiere es un dato, contéstaselo y no crees nada.

---

Todas las skills: [[Skills]]. Cómo se pasan el trabajo: [[Flujo de skills y agentes]].
