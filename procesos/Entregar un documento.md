---
tipo: proceso
---

# Entregar un documento

Que lo que sale fuera sea la última versión y tenga la forma de la casa.

| | |
|---|---|
| Quién | Quien lo entrega |
| Skills | [[Skills#entregar-word\|entregar-word]] |
| Qué queda escrito | Un Word en `entregables/`, con la versión en el nombre |

```mermaid
flowchart LR
    A[Documento<br/>en Markdown] --> B{¿Cambios aprobados<br/>sin aplicar?}
    B -- Sí --> C[Se aplican<br/>antes]
    B -- No --> D[Word]
    C --> D
    D --> E[Una persona<br/>lo lee]
    E --> F[Se entrega]
```

## Paso a paso

1. Se pide el Word del documento.
2. Claude avisa si hay algo aprobado que todavía no está aplicado.
3. Una persona lo lee antes de mandarlo.
4. Si hay que corregir, se corrige el Markdown y se saca otro.

Todos los procesos: [[Procesos]].
