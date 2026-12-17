---
tipo: skill
skill: aplicar-cambio
grupo: Cambiar
---

# Skill aplicar-cambio

Pasa a los documentos lo que ya ha decidido una persona.

| | |
|---|---|
| Cuándo entra | Cuando una persona apruebe o rechace una propuesta, o pida aplicar un cambio aprobado. |
| Qué lee | La propuesta y los documentos que nombra |
| Qué escribe | Los documentos, su versión y su historial, las tareas y la propuesta |
| Quién la lleva cargada | Ningún agente. La usa Claude en la conversación |
| En qué procesos está | [[Cambiar un producto]] |
| Qué viene después | [[Skill tareas\|tareas]], [[Skill diagramas\|diagramas]], [[Skill entregar-word\|entregar-word]] y [[Skill panel\|panel]] |

## Cómo trabaja

```mermaid
flowchart LR
    P0["1. Comprueba quién decide"] --> P1["2. Enseña la lista de cambios"] --> P2["3. Espera el visto bueno"] --> P3["4. Cambia, sube la versión y apunta tareas"]
```

## Cómo se pide

```
Soy Marta Ruiz, de Dirección. Apruebo el regulador de 12 V de la cafetera de cápsulas. Aplícalo.
```

```
Aplica el cambio aprobado de la sandwichera.
```

## Qué tiene que salir

- La lista de lo que va a cambiar, antes de tocar nada.
- La versión nueva, con su fila en el historial.

## Con qué probarla

Uno revisado y sin decidir: [[P-104 Regulador de 12 V de otro proveedor]]. Uno aprobado y sin aplicar: [[P-211 Etiqueta de superficie caliente]]. Uno para rechazar: [[P-101 Música y luces al terminar]].

Demos: [[Demo 13 Decir que no]], [[Demo 14 Decir que sí y aplicarlo]], [[Demo 63 Un cambio de principio a fin]] y [[Demo 64 De la reunión a los documentos]].

## Si no sale bien

Si no espera, para y revisa el paso 2 de la skill. Con una rama para la clase se deshace todo.

## Lo que lee Claude

Este es el texto de `.claude/skills/aplicar-cambio/SKILL.md`, que Obsidian no enseña porque la carpeta empieza por punto. Si cambias algo, cámbialo allí.

> Pasa un cambio ya decidido a los documentos del proyecto, con versión nueva y sus tareas. Úsala cuando una persona apruebe o rechace una propuesta, o pida aplicar un cambio aprobado.

### Antes de empezar

Hace falta una decisión con nombre. Si quien habla aprueba o rechaza en este momento, vale. Bastan un nombre y un departamento. Si no está claro quién decide, pregúntalo y para.

Mira también si la propuesta tiene el apartado `## Revisión`, tanto si la aprueban como si la rechazan. Si no lo tiene, avisa de que nadie la ha revisado, ofrece la skill `revisar-propuestas` y espera la respuesta. Si la persona quiere seguir, sigue, y deja escrito en `## Decisión` que se hizo sin revisar.

Si el cambio toca un requisito que pidió el cliente y nadie ha dicho que lo acepta, pregúntalo antes de hacer la lista. Si no se sabe, ese requisito no cambia: di que el diseño y el requisito no van a coincidir, y apunta a Dirección la tarea de preguntárselo.

### Si se rechaza

Pon en la propuesta `estado: rechazada`, `decide` y `fecha_decision`, y escribe el motivo en `## Decisión`. Ahí se acaba.

### Si se aprueba

1. Pon `estado: aprobada`, `decide` y `fecha_decision`, y escribe la decisión en `## Decisión`.
2. Haz la lista de todo lo que cambia: documento, sección, valor de antes y valor de después. Incluye los datos que dependen de otros, como un consumo total. Enséñala y espera el visto bueno.
3. Cambia solo lo de la lista. Suma uno a `version` y añade una fila a «Historial», con el enlace a la propuesta. En `Requisitos`, cambia la fila y pasa su versión a la letra siguiente. La ficha del proyecto no lleva versión: se cambia el texto.
4. Apunta las tareas que salgan con la skill `tareas`, cada una con su departamento. Si una que ya estaba cubre parte, amplía esa.
5. Mira si el cambio se ve en algún plano o diagrama. Si es así, ponlo al día con la skill `diagramas`. Si cambia una pieza o el montaje, mira también `Fabricación`.
6. Vuelve a leer los documentos que has tocado y busca el valor antiguo. Si sigue en algún sitio, dilo. Búscalo también en `Ensayos` y en las propuestas abiertas, y no lo cambies ahí: un ensayo hecho con el valor antiguo hay que repetirlo, y una propuesta que lo usa hay que volver a mirarla. Apúntalo como tarea.
7. Pon `estado: aplicada` en la propuesta.

### Reglas

- Si falta un dato para cambiar una sección, escribe «a definir por» y el departamento, y apúntalo como tarea.
- Los originales de `material/` no se tocan.
- Un requisito que pidió el cliente solo cambia si quien decide dice que el cliente lo acepta. Queda escrito en la decisión.
- Al terminar, di qué documentos han cambiado, de qué versión a cuál, y qué tareas hay nuevas. Ofrece poner al día el panel con la skill `panel`, que rehace también el `Estado` del proyecto.

---

Todas las skills: [[Skills]]. Cómo se pasan el trabajo: [[Flujo de skills y agentes]].
