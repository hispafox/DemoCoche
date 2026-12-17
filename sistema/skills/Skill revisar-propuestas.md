---
tipo: skill
skill: revisar-propuestas
grupo: Cambiar
---

# Skill revisar-propuestas

Pregunta a los departamentos, comprueba los choques y recomienda.

| | |
|---|---|
| Cuándo entra | Cuando pidan revisar propuestas o sugerencias, o preguntar a los departamentos por un cambio. |
| Qué lee | Las propuestas, los documentos y `departamentos/` |
| Qué escribe | El apartado «Revisión» de cada propuesta |
| Quién la lleva cargada | Ningún agente. La usa Claude en la conversación |
| En qué procesos está | [[Cambiar un producto]] |
| Qué viene después | [[Skill aplicar-cambio\|aplicar-cambio]] |

## Cómo trabaja

```mermaid
flowchart LR
    P0["1. Reúne las propuestas"] --> P1["2. Pregunta a los agentes a la vez"] --> P2["3. Comprueba los choques"] --> P3["4. Recomienda y pregunta quién decide"]
```

## Cómo se pide

```
Revisa las propuestas de la tostadora de dos ranuras.
```

## Qué tiene que salir

- Una tabla con las cuatro y una recomendación para cada una.
- La tercera ranura choca con el cliente: 1.350 W con un límite de 900.

## Con qué probarla

Cuatro propuestas abiertas en la tostadora y cuatro en el coche. Dos del coche se tocan: la rueda y la batería.

Demos: [[Demo 36 Los departamentos a la vez]], [[Demo 37 Cuatro propuestas de una vez]], [[Demo 38 Dos propuestas que se tocan]], [[Demo 63 Un cambio de principio a fin]] y [[Demo 64 De la reunión a los documentos]].

## Si no sale bien

Si no lanza agentes, estás en el chat: hace el mismo recorrido, un departamento detrás de otro.

## Lo que lee Claude

Este es el texto de `.claude/skills/revisar-propuestas/SKILL.md`, que Obsidian no enseña porque la carpeta empieza por punto. Si cambias algo, cámbialo allí.

> Compara las propuestas de cambio con los documentos que valen y recomienda qué hacer con cada una, para que decida una persona. Úsala cuando pidan revisar propuestas o sugerencias, o preguntar a los departamentos por un cambio.

Junta lo que opina cada departamento y deja la decisión preparada.

### Pasos

1. Reúne las propuestas con `estado: propuesta`. Si piden una, solo esa.
2. De cada una, decide a qué departamentos les afecta. Calidad entra siempre, y Fabricación, si cambia una pieza o el montaje.
3. Pregunta a esos departamentos:
   - Si puedes lanzar agentes, lanza a la vez los de `.claude/agents/`. A cada uno dale la ruta de la propuesta y la carpeta del proyecto, y nada de lo que opinan los demás.
   - Si no puedes, ponte en el sitio de cada departamento, uno detrás de otro, con su documento de `departamentos/`.
4. Comprueba tú los choques que encuentren: abre el documento y la sección que citan.
5. Mira si dos propuestas se tocan entre sí, o si gastan el mismo margen. Si es así, se deciden juntas.
6. Mira en `Tareas` si ya hay algo en marcha que conteste a lo que falta.
7. Escribe en cada propuesta el apartado `## Revisión`, con la fecha, lo que dice cada departamento y tu recomendación. Cambia el estado a `revisada`.

### Cómo se entrega

Una tabla con una fila por propuesta:

| Propuesta | Choca con | Afecta a | Recomendación |
|---|---|---|---|

La recomendación es una de estas tres:

- **Adelante:** no choca con nada, o el choque tiene arreglo y se dice cuál.
- **Falta un dato:** con ese dato se podría decidir. Di cuál y quién lo tiene.
- **Descartar:** choca con algo que no se puede mover, o no resuelve ningún problema del producto.

Al final, pregunta quién decide.

### Reglas

- Aprobar y rechazar es cosa de una persona. No pongas `aprobada` ni `rechazada` si no te lo dice alguien con su nombre.
- Un choque con un requisito del cliente o de seguridad se pone el primero.
- Si dos departamentos no están de acuerdo, se cuentan las dos opiniones.

---

Todas las skills: [[Skills]]. Cómo se pasan el trabajo: [[Flujo de skills y agentes]].
