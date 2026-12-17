---
tipo: proceso
---

# Pasar de fase

Que la fase de un proyecto diga la verdad, y que nadie empiece un prototipo sin planos.

| | |
|---|---|
| Quién | Lo pide quien lleva el proyecto y lo decide Dirección |
| Skills | [[Skills#pasar-de-fase\|pasar-de-fase]] |
| Qué queda escrito | La fase, en la ficha, y las tareas de lo que falte |

```mermaid
flowchart LR
    I[Idea] -- requisitos --> D[Diseño]
    D -- revisión y planos --> P[Prototipo]
    P -- prototipo montado --> V[Validación]
    V -- ensayos y expediente --> F[Producción]
```

## Paso a paso

1. Se pregunta qué le falta al proyecto para pasar.
2. Claude lo comprueba en el plan, los hallazgos, las piezas y los ensayos.
3. Cada departamento resuelve lo suyo.
4. Una persona lo decide, con su nombre, y la ficha cambia.

## Qué hace falta para entrar en cada fase

| Fase | Entregado en el plan | Además |
|---|---|---|
| Diseño | Requisitos aprobados | Fecha de entrega y coste objetivo en la ficha |
| Prototipo | Revisión de diseño y planos para prototipo | |
| Validación | Prototipo montado | Las piezas críticas tienen proveedor |
| Producción | Informe de ensayos y expediente técnico | Los requisitos, ensayados y sin muestras que no cumplan |

En todas, sin hallazgos que bloqueen. Los proyectos que hoy no cumplen lo de su fase están en [[Gestión]].

## Cómo se pide

```
¿Qué le falta al coche para pasar a Validación?
```

Todos los procesos: [[Procesos]].
