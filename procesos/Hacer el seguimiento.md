---
tipo: proceso
---

# Hacer el seguimiento

Que los retrasos y las decisiones pendientes se vean cada semana.

| | |
|---|---|
| Quién | Quien lleva los proyectos |
| Skills | [[Skills#informe-semanal\|informe-semanal]], [[Skills#riesgos\|riesgos]] y [[Skills#panel\|panel]] |
| Qué queda escrito | Un informe por semana, en la carpeta `informes` |

```mermaid
flowchart LR
    A[Plan, tareas<br/>y riesgos] --> B[Informe<br/>semanal]
    B --> C[Reunión de<br/>seguimiento]
    C --> D[Acta]
    D --> A
```

## Paso a paso

1. El agente `gestor` pone al día el panel y prepara el informe.
2. La reunión empieza por lo que hay que decidir, y después va lo que se retrasa.
3. Del acta salen tareas y fechas nuevas.
4. La semana siguiente, el informe parte de ahí.

Todos los procesos: [[Procesos]].
