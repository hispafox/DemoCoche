---
tipo: proceso
---

# Cambiar un producto

Que ningún cambio llegue a los documentos sin que lo sepan los que se ven afectados y sin que alguien lo firme.

| | |
|---|---|
| Quién | Lo propone cualquiera. Lo decide Dirección |
| Skills | [[Skills#proponer-cambio\|proponer-cambio]], [[Skills#revisar-propuestas\|revisar-propuestas]] y [[Skills#aplicar-cambio\|aplicar-cambio]] |
| Qué queda escrito | La propuesta con su revisión y su decisión, la versión nueva del documento y las tareas |

```mermaid
flowchart TD
    A[Alguien propone] --> B[Propuesta<br/>en «cambios»]
    B --> C[Revisión de los<br/>departamentos]
    C --> D{Decide una<br/>persona}
    D -- No --> E[Rechazada,<br/>con el motivo]
    D -- Falta un dato --> F[Tarea para<br/>quien lo tiene] --> C
    D -- Sí --> G[Lista de lo que<br/>va a cambiar]
    G --> H[Documentos con<br/>versión nueva]
    H --> I[Tareas]
```

## Paso a paso

1. Quien tiene la idea la cuenta, y se escribe aparte.
2. Se revisa. Cada departamento dice qué le supone, sin saber lo que opinan los demás.
3. Una persona decide, con su nombre y la fecha.
4. Si es que sí, se enseña todo lo que va a cambiar antes de tocarlo.
5. Se cambian los documentos y cada departamento recibe sus tareas.

Todos los procesos: [[Procesos]].
